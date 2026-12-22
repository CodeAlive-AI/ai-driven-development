## SYSE.16 - Recover the Systems and Conditions Needed for a Use Decision

> **Status:** Stable

### SYSE.16:0 - Use This When

Use this pattern when an engineering decision concerns an actual System or intended System referent selected for engineering, but everything outside it
has been reduced to one box called *environment*, *stakeholders*, *users*, *the business*, or *the platform*.
The decision needs to know which larger Systems contain it, which other Systems interact with it, which
transformation flows and interfaces matter, and which outside conditions can change the result.

Begin with the receiving engineering decision and the uses it covers. One use situation is enough for a question confined to it. For several uses, establish whether each must succeed separately, whether they depend on one another, or whether the same configuration must support them together. Recover the Systems, relations, conditions and evidence needed for that decision.

The first useful result is a **bounded engineering-use account**. It describes how an actual System participates, or how an intended System would participate, in the use or uses on which this decision depends. The account is an episteme. Actual Systems, their containing wholes and the relations obtaining in use are its world-side subjects.

Stop with the relations that answer the use decision. Use the governing FPF
pattern directly when one known relation—such as parthood, interface, interaction, flow, or an architecture
relation—answers the question. Use `SYSE.1` when the relation between that engineering subject and the product SoI is unclear. A creator retains its own engineering-use question while serving the product use.

#### SYSE.16:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| engineering subject and product SoI | The actual System or intended referent examined here can be the product, a component or a creator. For a creator, retain the products and intended uses that ground its required capability. Engineering subject, product role, identity and existence are separate claims. |
| use situation | A bounded actual situation in which the System participates, or a described possible-future situation in which the intended referent would participate. A scenario or diagram is a description of that situation. |
| containing whole | An actual System of which the selected System is a proper part under a stated relation, or a possible-future whole in a proposed proper-part claim. One System can belong to several relevant wholes under different relations. |
| suprasystem | Optional source wording for a containing whole. Use it only when the proper-part claim is stated. |
| other System in the use situation | An actual System, or intended referent, connected by a named non-part relation that matters to the decision. Examples include an interaction or transfer between named Systems; observation of one System by another; access granted by a provider System to a receiving System; supply of a named result from provider to receiver; receipt or use of that result; a commitment between named Agents; or a consequence relation. |
| operating condition | A fact or assumption about the use situation that could change the answer. For example, state the load on a feeder, the temperature in a room or the available hours of a service. Identify any Systems involved separately. Check which price, rule or agreement applies when the decision depends on it. |
| functional organization | Selected transformation flows, interactions, and contributions, with the Systems that contribute or are proposed to do so. |
| constructive organization | Selected actual or proposed parts, bearers, modules, interfaces, and connections. Establish its parthood and connection relations independently of functional contribution. |
| engineering-use account | The episteme returned here: selected Systems, relations, structures, conditions, evidence, unsupported assumptions, and reopen conditions for one use decision. |

### SYSE.16:1 - Problem Frame

Engineering choices—such as choices about System functions, architecture, interfaces, offerings, assurance,
or change—depend on larger working situations. Teams nevertheless often begin with an inside representation,
such as a product boundary, organization chart, component list, list of requested features or model repository. Outside
Systems appear only as labels around a box.

Distinguish the functional transformation and interaction, constructive parts and interfaces, boundary relations,
operating conditions and possible changes that matter to the decision. Use representations that keep these
distinctions usable.

### SYSE.16:2 - Problem

Which outside System can the engineer count on for each contribution? A single box labelled *environment* hides the relations that would answer that question. For example, the customer may own the System while another Agent operates it. An operator can interact with the System without having it as a part. A building can house a device whose output goes to a different System. A cloud service outside the product boundary can be part of the offer. A regulator can constrain Work from outside the operating System.

When those relations remain implicit, a plausible concept can fail in use, an interface can be assigned to the
wrong bearer, a provider can promise a result no arrangement can deliver, or later evidence can have no clear
decision to reopen.

### SYSE.16:3 - Forces

Recurring tensions include:

- An account must be broad enough for the decision while affordable to obtain and maintain.
- Project boundaries simplify Work, while outside Systems and conditions can still change the engineering choice.
- One System can participate in several wholes and selected structures at once.
- Functional transformation and constructive structure must correspond without being collapsed.
- Design choices concern possible futures; claims about actual participation or observed conditions concern what has happened or currently holds.
- Relevant surroundings continue to change—for example, providers, users, infrastructure, rules, competing
  offerings, or operating conditions.
- Existing vocabulary helps communication but can import ownership, lifecycle, or stakeholder assumptions that do
  not match the current relation.

### SYSE.16:4 - Solution

**Work back from the result in use.** What will the recipient need the System to do, where and when? Identify what has to be available outside it for that to happen. Follow each exchange to what supplies the contribution and to what uses it. If a part contributes to the result of a larger System, establish how that whole works, including the other parts on which the result depends.

**Try the same arrangement in use.** When several results are needed, can the same System in the proposed configuration provide them? Which combinations can arise together? Work through a shared demand at its most restrictive. Three concurrent uses can exhaust a resource even when any two fit. Find out whether the operator can tell when to change modes, how long the change would take and who can authorize it. If different configurations can serve the uses separately, identify when each is due. Where the System must switch between them, check what has to continue during the switch.

Return the supported answer or identify what still prevents the decision. A discovery about another System can also change the proposed use. Take that consequence to `SYSE.17` and return to the choice that depends on it.

Reuse an adequate existing account or direct relation result for the same decision and conditions.
Use the bounded recovery below when a missing connection prevents that answer. If the operating situations
themselves need development or agreement, use a suitable scenario or concept-of-operations Method;
obtain any missing specialist result from its domain before relying on it.

#### SYSE.16:4.1 - Perform the Move

1. **Bound the use and decision.** State which actual or intended System is being engineered, the use or uses, the decision, configuration, place, period and sources. For a creator, show which product uses call for this contribution and what counts as local acceptance. Which differences could change the answer? Hold the reported result for a part fixed and change how it works with the other parts. Then hold the reported result for the whole fixed and change who receives how much and when. Trace a difference that matters back to the arrangement or operation. Stop where the same supported answer covers the alternatives.
2. **Find the containing and receiving Systems that bear on the decision.** Identify the larger Systems whose part–whole relations matter and those whose receipt or use of a result could change the answer. Account for every recipient when complete coverage is commissioned. For each relevant connection, establish whether it is actual or proposed.
3. **Recover functional organization.** Identify the transformation flows, interactions, and contributions in
   which the System participates, including the changed or receiving Systems and conditions. Use `A.6.F` for
   function-like claims and `E.18.NET` when a transformation-flow network is needed.
4. **Recover constructive organization.** Identify the structures that matter to this use—for example, parts,
   bearers, modules, interfaces, or connections. Use `A.22` for each selected structure and `A.6.M` only when
   module or interface claims obtain. Do not infer constructive parthood from a functional contribution.
5. **Identify who can provide what the use depends on.** What could interrupt a transfer, restrict access or take up capacity? For each contribution that could change the answer, identify the supplying and receiving Systems, what passes between them, and how the receiver uses it. What is already available? What, if anything, has the provider undertaken to supply, to whom and by when? Who has permission to act? Who can actually gain access? Check the terms that apply to this use. If the work is planned, identify the proposed performer and Method and the grounds for expecting the performer to succeed. For completed Work, establish who did what, when and by which Method. Check production, delivery, receipt and use of the result separately where they affect the choice. Include any further operating condition that could change the result.
6. **Work back from use to the contribution needed.** What work will the recipient have to do with the result? Identify what each operation needs from the provider and when. For a delivery, work back from the time the recipient needs to finish, allowing time for the work that depends on it. For a continuing service, identify any periods when an interruption would prevent the use. Compare what the provider can supply with what the recipient needs. Where a commitment exists, could the provider meet its terms and still leave the recipient unable to finish? Consider changing the offer, moving some work between the parties (`SYSE.8`) or changing the design if that would close the gap.
   Establish what supports each claim. Check the basis for any commitment or permission separately from the grounds for expecting successful performance. Distinguish what has been observed from what the design proposes. For a proposed interface or containing whole, which connections already exist? What assumptions support the prediction that the arrangement will work?
7. **Test the uses together and vary the surroundings.** Cover the permitted combinations in the same configuration over the relevant period. Identify conflicts, the response available to the operator and its effects on the other uses. What change outside the System could overturn the result? Consider, for example, a changed connection, a withdrawn service or a new regulation. Identify what would reveal it and which concept, architecture, offering, assurance or configuration decision to reopen.
8. **Return the result needed by the decision.** Supply the supported relations and conditions, or the material
   mismatch, alternative, evidence need or unresolved assumption, to the receiving engineering Work.

The numbered steps explain the Method. Determine Work order from the dependencies and conditions of the work. Observation,
concept development, architecture development and trials can overlap and recur while outside Systems change.

#### SYSE.16:4.2 - Record the Result

| Field | What the decision depends on |
| --- | --- |
| focus and decision | Actual System or intended referent being engineered, its use, receiving decision, configuration, relevant place and horizon; for a creator, the product uses and contribution that ground its capability and local acceptance. |
| containing and receiving Systems | Each larger or receiving System and the proper-part, transfer, interaction, or other direct relation that matters. |
| functional organization | What each participant supplies or changes, which flows and interactions connect them, and how one configuration could support the uses due together or during a change of mode. |
| constructive organization | Selected parts, bearers, interfaces, modules, and connections needed by the use. |
| other Systems and conditions | Providers, users, resources, constraints, and their stated obtaining or possible-future relations. |
| decisions and terms | What is proposed or already chosen, what each party has undertaken or authorized, and where those terms apply. |
| grounds for reliance | What the use calls for, what the proposed arrangement would provide and any shortfall. Give the observations and other evidence for each claim, the predictions they support and any unsupported assumptions. |
| co-change and return | Outside changes that reopen the decision, evidence that would reveal them, and the supported result, mismatch, alternative, or missing result supplied to receiving Work. |

One containing or neighbouring System can suffice for a first decision. Identify the relation or condition that matters, what supports the claim about it and what the engineer can decide on that basis. If an unknown could change the answer, say which choice remains open. Use several representations when needed, keeping them distinct from the use situation and System whole they describe.

#### SYSE.16:4.3 - What Changes in Practice

Engineers can now identify the outside contribution on which a choice depends, who can provide it and what could interrupt it. They can check whether one arrangement would support the uses that have to continue together. If it would not, they know which interaction, design choice or proposed service to reconsider.

### SYSE.16:5 - Worked Case: Upgrading an Occupied Building's Heat-Pump Plant

A systems engineer tracing the surroundings of a proposed change starts with the result the change must deliver. What outside the item can help produce that result, prevent it or experience another consequence? Follow the relevant transfers and interactions across the item boundary. Check who can supply information or work needed for the decision. A possible consequence, a promise to inspect it and an observation of it each support a different conclusion.

For example, the operator of an existing heat-pump plant, `HeatPumpPlant-HP1`, is considering a controller upgrade, `ControllerConfig-C2`, for the next heating season. The grid company would like the plant to reduce its electrical load on request. How much could it reduce the load and for how long while keeping occupied rooms within the selected temperature range? Define the proposed reduction relative to the load the plant would otherwise draw at the same meter. The parties have yet to agree which requests the operator would accept.

- **Actual System and containing whole.** The plant is part of the building heating System, `BuildingHeatingSystem-BH1`. The team is considering a new controller for the plant. Its design calls for a response to grid signals. To predict the effect on the rooms, follow how the heating System works in the occupied building.
- **Functional transformation and transfers.** An electricity-distribution System transfers electrical energy
  through the feeder. A signal channel transmits demand-response information. The plant transfers thermal energy
  to the hydronic loop, and the loop and radiators transfer it to room air. Envelope heat transfer and occupant
  control actions also change room temperature.
- **Constructive organization.** The feeder, sensors and controller cabinet are physical bearers. The account
  also identifies the hydronic connections, proposed controller interface and signal channel. The cabinet position determines how much space remains for maintenance. Establish the part and connection relations independently of the functional-flow description.
- **Inspection before the decision.** Under `MaintenanceCommitment-14`, maintenance company `HeatCare-7` has promised the building operator `BuildingOperator-1` an inspection result, `ControllerInspectionResult-14`, before the operator decides on the upgrade. The operator has granted plant-room access during specified windows. Technician `T-4` is to inspect the existing installation in `ControllerInspectionWork-14`. The inspection is still pending. Can the technician gain access and finish in time? Establish when the provider sends the result, when the operator receives it and what it tells the operator about the proposed change.
- **Systems that may bear consequences.** Residents in a nearby building may experience increased low-frequency
  noise during night cycling. A model supports this possible consequence; no night measurement has established
  an observed effect.
- **What remains uncertain.** The team still needs to establish the sensor delay and how occupants might override the controls during a proposed load reduction. After the planned insulation work the rooms may cool more slowly. Revisit the thermal model if that could change the offer. A drawing gives an estimate of cabinet clearance. The team has yet to check it in the plant room.

Follow a request during a cold period. Reducing compressor power can lower heat input. How long can the heating System maintain the occupied rooms within range at that power? At what point would restoring heat also restore the electrical load? If the only way to maintain the rooms within range calls for restoring the previous electrical load before the requested interval ends, that response would protect the rooms at the cost of cutting the grid service short. Establish which requests the operator could accept and which would call for a different way to supply heat or a change in the offer. Retain the uncertainty about thermal response and the time needed to intervene.

For the cabinet location, work out the space needed to install the equipment, open the cabinet and reach the service points. Compare it with the space available at that position. A current drawing can settle the question if it represents the actual obstacles with adequate accuracy. If a discrepancy could reverse the choice, find out which measurement on site would settle it and who could interpret the result.

Suppose the operator will decide on the upgrade, including the cabinet position, at 14:00. The promised inspection result includes the measurement. To use it in that decision, the operator needs a specialist’s assessment. The specialist needs 20 minutes to assess the measurement and report back. The latest start is 13:40 if the operator can act immediately on the assessment. Allow earlier time for interpreting it, forwarding the measurement and securing the specialist’s availability. Receipt by the operator at 13:50 would meet the promise to deliver before the decision but leave only ten minutes. Can the technician gain access, measure and send the result early enough? If the timing is uncertain, compare arranging earlier delivery, asking the provider to supply the assessment as well and postponing the choice.

In this example the time needed to use the inspection result changes the service the operator may need to arrange (`SYSE.8`). The team can investigate who could experience nighttime noise or lose maintenance access (`SYSE.17`) and compare quieter operation or a different cabinet location (`SYSE.2`). Where occupant actions or grid requests remain unclear, develop the operating scenarios before relying on the proposed response. Remote monitoring would add a separate service. Establish who could supply it, what authority they would need and what they would undertake.

The general test is whether the outside contribution enables the intended use. When the proposed arrangement would suffice, establish whether the participants can carry it out. When even full performance would leave the recipient unable to finish, revisit the division of work or the design.

**When the full pattern is unnecessary.** If the current question is only whether one already identified sensor
is a proper part of one known controller under an admitted relation, use the direct System and parthood patterns.
A broader engineering-use account adds no value.

### SYSE.16:6 - Bias Annotation

A source or representation—such as an official context diagram, stakeholder list, standard, or organization
chart—does not by itself establish that a relation obtains or a Method is effective. Any capable and authorized
Agent may develop the account. Capability and authority require grounds appropriate to that Work; a professional
title, substrate or organization label is not sufficient on its own.
Specialist Methods and evidence remain with their domains—for example, electrical, building, safety, legal,
environmental, or financial practice. Agents with the relevant authority make the corresponding decisions.

### SYSE.16:7 - Conformance Checklist

- [ ] The account covers the System or intended referent, configuration, receiving decision, horizon and the separate or connected uses on which that decision depends. A creator retains its product-use grounds and bounded acceptance.
- [ ] Actual Systems and intended referents remain distinct from accounts, models, scenarios, and diagrams.
- [ ] *Suprasystem* is used only with a stated actual or possible-future proper-part relation.
- [ ] Functional transformation remains separate from constructive parts, bearers, and interfaces.
- [ ] Other Systems and conditions appear only when a named relation can change the decision.
- [ ] When the decision depends on several uses, the account explains whether one arrangement supports them together or what separates them, including any change of mode. It identifies any conflict still open.
- [ ] The engineer distinguishes proposed and adopted designs, identifies what supports each forecast or claim about current practice, and names unsupported assumptions.
- [ ] Where the decision relies on a provider’s contribution, the account identifies any commitments and permissions and their basis. Does the proposed or agreed contribution leave the recipient enough information, resources and time to finish? Can the participants do their work in time? The account gives the grounds for each answer or identifies the missing evidence.
- [ ] Outside changes and evidence that reopen the decision are stated.
- [ ] The account supplies the relations and conditions sufficient for the receiving decision, or identifies
      a material mismatch, alternative, evidence need or unresolved assumption.

### SYSE.16:8 - Common Failures and Repairs

These recurring abstractions hide a relation that changes the engineering decision:

| Failure | Repair |
| --- | --- |
| Everything outside becomes one environment box | Recover only the wholes, other Systems, conditions, and direct relations used by the decision. |
| Stakeholders stand for operational structure | Identify actual Systems and relations; use `SYSE.17` for consequence-bearing Systems. |
| Every larger or influential object is called suprasystem | Require a proper-part claim or use the actual relation. |
| Function is treated as a component | Keep transformation flows and constructive structures separate and state their correspondence. |
| Diagram is treated as reality | Keep the representation, subject, currentness, and evidence distinct. |
| Outside Systems are held constant | Record co-change and reopen evidence for the relevant horizon. |
| Environment analysis becomes an early phase | Revisit the account when concepts, architecture, evidence, configuration, or outside Systems change. |
| The team models surroundings that cannot change the decision | Stop when the bounded account sufficiently supports the receiving decision or identifies the missing result. |

### SYSE.16:9 - Consequences

Engineering alternatives become comparable in the use that gives them meaning. Interface choices expose their
bearers and receiving Systems, outside changes gain reopen conditions, and System or offering concepts no longer
rely on an unexplained environment label.

The cost is maintaining the selected structures, conditions and their correspondence. A bounded account
accepts incomplete coverage of other uses; broaden the work when an omitted situation can change the decision.

### SYSE.16:10 - Rationale

Systems matter through part, interaction, transformation, interface, transfer, and consequence
relations under conditions. FPF supplies the general ontology for those claims. The engineering specialization is
the repeatable move from one use decision to the outside relations and conditions that can change concept,
architecture, offering, assurance, configuration, or continuing development.

### SYSE.16:11 - SoTA and Source Use

**Working question:** Which Method should an engineer use when different relations hidden inside an
"environment" label prevent one use decision?

The selected answer depends on what is missing. Use an adequate existing account or the direct relation
Method when it settles the question. Use this bounded recovery when the needed result depends on connecting
several Systems, relations and conditions. A developed concept-of-operations (ConOps) Method is an
alternative when operational situations or agreement about intended use still need to be constructed.
It develops and challenges scenarios; identifying a few relations cannot supply that broader result.

The bounded connection accepts limited coverage in exchange for concentrating the account on one decision.
It needs the applicable evidence and specialist contributions. Section :4 makes this choice at entry;
steps 1–6 recover the missing connections, and steps 7–8 return changed conditions to the affected decision.
The bounded result in :4.2 is sufficient only within that use. In :5, cabinet location returns a spatial-evidence
question, whereas unsettled occupant/grid behaviour returns scenario development. An adequate earlier answer
can be reused in either branch.

| Source answer and comparison role | Disposition, operative contribution and limit |
| --- | --- |
| Current FPF `A.22:4.1`, with the direct subject patterns named in :12: a supplying Method and a direct-use alternative | **Adopt** independent constituent, relation, constraint and use identification. **Adapt** that selection to the engineering decision in steps 1–6 and the :4.2 account. A spatial condition keeps its own meaning even when the same decision also needs a bearer or interface. The engineering-use account connects these selections to the receiving decision. |
| [NASA Systems Engineering Handbook, §4.1.1.2.2–4.1.1.2.5](https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/): a developed professional alternative | **Adapt** elicitation, operational scenarios and agreement about use when those results are missing at :4's entry. Follow significant nominal and off-nominal situations into interfaces and operator/support contributions. The handbook's mission-specific organization is not imposed on every thin account. |

Reopen the Method choice when
a sufficient account becomes available, an omitted condition defeats the receiving use, the question expands
to other scenarios, or a supported alternative offers a preferable combination of coverage and effort.
Retain qualified evidence for unaffected claims while revising the dependent conclusions.

### SYSE.16:12 - Relations

- `SYSE.1` can supply the engineering subject and its product-use grounds, decision, boundary question, alternatives and reopening evidence. A creator is usable as the engineering subject without another SoI designation. These result dependencies do not prescribe when to do the work.
- `A.1.SCR` distinguishes an actual acting or changed System from a designation, role word, description, process,
  or organization label.
- `A.22` governs each selected structure. `A.6.F` restores function, bearer, capability, Work, and
  MethodDescription distinctions; `A.6.M` applies only to an obtaining module or interface claim.
- `E.18.NET` applies when the use needs a network of transformation-flow structures. It identifies the
  selected structure; use `E.18.2` for its graph or other mathematical description. Neither the network nor
  its description is the containing whole or a lifecycle.
- Agents applying `SYSE.17`, `SYSE.8`, or `SYSE.2` can use the account's consequence, provider, or concept
  results. Each Agent rechecks subject, configuration, horizon, evidence, and compatibility for the receiving use.
- Application profiles retain domain Methods and evidence—for example, Methods and results for operating physics,
  safety, legal compliance, medical use, finance, software, electrical systems, buildings, or ships.

### SYSE.16:End
