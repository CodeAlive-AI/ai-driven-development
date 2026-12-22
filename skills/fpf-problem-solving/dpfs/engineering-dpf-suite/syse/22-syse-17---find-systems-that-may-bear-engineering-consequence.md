## SYSE.17 - Find Systems That May Bear Engineering Consequences

> **Status:** Stable

### SYSE.17:0 - Use This When

Use this pattern when a decision about a proposed System, configuration, or use change names some
participants—for example, users, owners, operators, or interacting Systems—but may omit bearers of
consequences. Their states or decision-relevant characteristics could change through Work or events such as
realization, operation, maintenance, misuse, failure, recovery, retirement, or later modification. Retain existing
bearers even when their identities are only partly known. Qualify not-yet-present bearers as intended System
referents in modal claims.

Begin with the engineering decision. Does the team need one reason to keep another design available, the identity of every System meeting an agreed criterion, or assurance about a property of the configuration in use? Establish which uses, intervals and changes matter to that decision. Reuse a sufficient account. Where its coverage is in question, follow what the proposal changes. What else depends on the same supply, space or service? Who could lose access when the project takes it up, or gain access when the project frees it? Follow such dependencies across contractual, organizational and interface boundaries. Distinguish observed relations and changes, possible effects, value judgements and specialist decisions. When the missing result is a participant’s preference, an agreement, or an account of how a proposed
operation would work, use a corresponding elicitation or scenario result, or return that missing input to the
decision. Tracing consequences alone cannot supply it.

The first useful result is a **bounded engineering consequence account**. It identifies material consequence
bearers as far as the evidence permits, preserves unresolved identity or existence questions, qualifies each
consequence, and connects it to an action or unresolved need in the receiving decision—for example, a constraint,
alternative, probe, safeguard, specialist question, monitoring condition, or explicit gap. The account is an
episteme; the Systems and changes it describes remain world-side. Add a value or representation claim only when
the receiving decision uses it and its own grounding is available.
`A.1.CSD` supplies the general discovery move. This pattern specializes it for engineering choices: start from a
proposed System, configuration, or use change and connect qualified consequences to the named engineering
decision.
Use `C.28` when one identified causal claim is the whole question. Obtain a result from the applicable
specialist practice whenever the decision relies on authority outside Systems Engineering.

#### SYSE.17:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| focus of inquiry | A proposed engineering alternative or change, together with the actual System or intended System referent and configuration to which it applies. If an observed result prompts the inquiry, use it as evidence for a newly stated change question. |
| consequence-bearing System | An actual System whose state or decision-relevant characteristic may change under the proposed alternative or change. Its identity may be only partly known. A not-yet-present bearer remains an intended System referent inside a modal claim. |
| unresolved bearer reference | A reference whose identity, boundary, or existence is not established to the extent needed by the decision. State which question is unknown. Unknown personal identity does not erase evidence that someone was present. |
| supported obtaining relation occurrence | An actual relation occurrence under stated conditions, supported by evidence about its participants and predicate. Preserve any limits on participant identification: an observed encounter can be supported while personal identities remain unknown. A line in a diagram is only a representation. |
| modal consequence-path claim | An episteme describing relations and changes that may connect the proposed alternative or change to a bearer, with candidate participants, conditions, evidence, uncertainty, and the limit that matters to the receiving decision. Support each relation claimed to have occurred with evidence of that occurrence. |
| consequence claim | A claim about a possible or observed change, bearer, conditions, direction, time, evidence, uncertainty, and causal status. The claim and its world-side change have separate identities. |
| value-qualified consequence claim | A descriptive consequence plus a stated value judgement—for example, benefit, harm, burden, or opportunity—under a named value frame, bearer, scope, and evidence. |
| affected-System claim | A consequence claim that identifies the System bearing the possible or observed change. It supports that bearer–consequence statement; establish any project assignment, authority, or other relation separately when the decision needs it. |
| unresolved decision need | An episteme naming a result or relation that the receiving decision needs but does not yet have—for example, additional evidence, a specialist result, an authority relation, an authorized representative, or a safeguard. |
| engineering consequence account | The episteme returned here: focus, examined situations, bearer references, supported obtaining relations, modal path claims, consequence claims, evidence, uncertainty, decision contributions, unresolved needs, and reopen conditions. |

Test System identity when the claim relies on treating a bearer as one System—for example, when attributing a
consequence to a population as a whole. Candidate bearers include people, organizations, technical Systems, and
ecological Systems. Preserve evidence of an actual bearer even when its name or full boundary is unknown. Use an
intended System referent for a not-yet-present bearer, and state when the bearer’s existence is
unestablished. A project assignment or decision authority requires its own grounding.

### SYSE.17:1 - Problem Frame

Engineering decisions and descriptions guide realization, operation, maintenance, and modernization Work. The
resulting changes can reach Systems outside the project's influence and formal organization—for example, a
downstream resident, future operator, maintenance provider, ecological System, supplier, bystander, competing
resource user, or later user. Discover such a bearer from the consequence claim rather than from a stakeholder
label.

The engineering problem is to discover enough consequence-bearing Systems, qualify the claims about them, and
return unresolved consequences while the receiving engineering decision can still be altered.

### SYSE.17:2 - Problem

Stakeholder lists are commonly built from cues such as visibility, power, contracts, interfaces, or organization
charts. Those cues can miss, for example, quiet, weakly represented, future, indirect, non-human, or cross-boundary
consequence bearers.
The opposite error is to call every mentioned party affected without naming a change, evidence basis, or decision
use.

A plausible arrow from a proposed change to a possible bearer can be mistaken for an actual relation or
causal effect. Treat the arrow as a representation and ground the represented relation's participants and predicate
separately. Scale words such as *person*, *team*, *organization*, *society*, and *ecosystem* provide candidate
scopes; recover actual Systems, whole–part relations, causal relations, and observed changes from their own
evidence.

Too little discovery can leave material cost or harm outside the decision. Unbounded inquiry can consume the
resources needed to act, especially when possible consequences are treated as equally established.

### SYSE.17:3 - Forces

Recurring tensions include:

- Consequences can cross boundaries of contract, ownership, organization, interface or project.
- Early choices need expert judgement; exhaustive measurement is often unavailable or uneconomic.
- A weakly supported possibility can justify a cheap probe or reversible design, but not an observed-effect claim.
- A descriptive consequence claim, a value judgement, and a deontic or governance claim use different predicates
  and evidence.
- Constituent, containing, neighbouring, and later reidentified Systems can change differently; aggregates can
  hide those distributions.
- Specialist safeguards must inform the engineering decision without Systems Engineering claiming authority it
  does not have.

### SYSE.17:4 - Solution

**Who or what could be affected, and through which change?** What could change in the System itself? Follow each change across its boundary. Which other Systems would receive something different or lose something they use? Follow the consequences of that difference, including the effects of a response meant to protect the first System. Check shared resources as well as direct transfers. Two Systems can compete for the same provision without exchanging anything with each other.

Use the available account where it answers the engineering question. If a missing consequence or bearer could change the choice, apply the steps below (`A.1.CSD`). If the choice depends on how somebody values a change, who can represent them, what the parties have agreed or how they would operate the System, seek evidence for that particular claim. Use an existing result or weigh the usefulness and cost of obtaining it in step 8. State which decision still depends on a missing answer.

Retain consequence claims that support, change or hold open the named engineering decision, and state what supports each.
Use the decision's acceptance rule to establish whether the remaining uncertainty permits the proposed choice. A design may enter a trial with an unresolved consequence when the trial is authorised on those terms. A claim that the consequence cannot occur needs grounds for exclusion.
Identify the last point at which the design can still change. Work back from it to decide which observations could inform that choice. Where an effect will become observable only later, ask what can remain adjustable and who could act on the finding.

#### SYSE.17:4.1 - Perform the Move

1. **Name the focus and receiving decision.** State the proposed alternative or change, the actual System or
   intended System referent and configuration to which it applies, the use situation, relevant scope and horizon,
   and the engineering decision that can use the result. Establish what qualifies a System for inclusion, which scope choices belong to the engineer, and the configuration for comparison if the decision depends on a difference. Use the same horizon and comparable external conditions while allowing the proposed change to alter its own demands.
2. **Generate consequence-producing situations.** Consider Work and events that may expose the alternative's
   consequences—for example, realization, intended use, maintenance, plausible misuse, failure, recovery,
   retirement, or later modification. Retain situations whose consequences bear on the receiving decision. Follow the relation by which the proposed change could alter something a recipient relies on. Hold fixed what the current description says and vary an admitted use, connection or interpretation. For a whole described by a total, different distributions among users or times can matter. For a changed interface, identify which receiving Systems depend on the feature or meaning that changed. Keep the distinction needed for the engineering choice, or establish a sufficient conclusion across the alternatives. A System outside the project can bear a consequence.

3. **Trace each change to the System that could experience it.** What crosses the boundary, who receives it and what could change there? Follow effects that pass through other Systems. Include those who depend on what would no longer arrive. For example, trace a transfer of material, energy or information, exposure, access, resource use or an economic or institutional relationship. For each link, identify what already occurs and what the proposal could bring about, under what circumstances, with what evidence and uncertainty. Record what this changes for the choice. Decide separately whether to investigate further.
4. **Identify the bearer to the extent needed by the claim.** Keep an observed participant actual even if its
   name or full identity is unknown; refer to the observation, place, and time that support the claim. Keep a
   not-yet-present bearer as an intended System referent in a modal claim. If existence itself is uncertain,
   retain that uncertainty. Test System identity and boundary when the consequence claim depends on that
   classification, especially for a collection treated as one whole. A role label or an appointment to represent a group
   does not establish the group’s identity or boundary. Return any unresolved recognition question that matters to the decision.

   For a complete list, show why tracing the effects across these places and times would reveal every qualifying System, including indirect recipients. Compare with independent evidence, resolve omissions and check each entry. Where coverage remains open, identify the list as partial. A named register needs recoverable identities. For an authorised group notice, establish reach and delivery.

   **Which question would an empty list answer?** For example, if the list is to include Systems that would lose access, a design that preserves everyone’s existing access leaves it empty. If the question is which Systems would lack access, check who already lacks it and would still do so. Use the comparison with the previous arrangement for a claim about change. Check the proposed arrangement itself for a claim about the resulting state.
5. **Qualify the consequence.** State the characteristic or condition that may change, bearer, configuration,
   conditions, direction or magnitude cue when known, interval, and uncertainty. Distinguish an observed occurrence
   from a modal claim. State the evidence basis—for example, observation, measurement, simulation, model-based
   prediction, or a bounded expert estimate—and its limits. Use `C.28` when reliance depends on a causal,
   intervention, or counterfactual claim.

   To report that a material effect is absent, name the property being protected, the criterion defining the change and the evidence excluding it over the relevant configurations in use. For a numerical threshold, place the equality case on the correct side. A bound on the mean and protection for every individual use can lead to different design decisions. A negative log can exclude a past occurrence when every such occurrence would have left a recognisable signal and the record rules those signals out. Where detection is imperfect, use any justified bound or risk estimate at its stated scope.
6. **Add value and specialist claims only when needed.** Name the bearer and value frame for a value-qualified
   consequence—for example, a claimed benefit, harm, burden, opportunity, or accepted loss. Preserve conflicts and
   distributions. Select any specialist acquisition through A.15.9 and C.11.DUA before sending the question with
   its System, claim, evidence, and receiving decision; keep the returned authority boundary visible.
7. **Connect consequences to the engineering choice.** Add or revise a decision contribution—for example, a constraint, alternative,
   probe, safeguard, monitoring condition, reversible step, refusal, or escalation. When that contribution relies
   on permission, authority, responsibility, or representation, establish the required relation separately.

   **When several uses depend on the same provision**, establish when their demands can coincide or accumulate. Which resource, service or feature of the whole connects their consequences? Determine whether it can meet the joint demand. A bound for the whole can settle that question even if some users are unnamed. Apply each forecast to the situation it describes. Separate peak demands may occur at different times.

   **When the proposal promises a response**, identify at least one operating situation the offer covers. Who could notice the change, and what would reach the operator in time to act? Try two situations that the operator could still confuse. A failure in one can rule out a proposed response. To promise an outcome, find a response the operator can choose and carry out for **all** situations still possible on the information available. Before committing, check what the response itself would change, what the operator could learn next and whether there would still be time and authority to protect each promised result (`C.43:4.2` and `C.43:4.3`). A different response can be used once the operator can tell the situations apart. Ruling out the guarantee altogether calls for grounds covering every available way of responding.
8. **Finish with the useful answer and its material uncertainty.** A qualified consequence account, constraint,
   alternative, or explicit unknown can complete this use. Retain any inspection already owed. Select additional discretionary inquiry through C.11.DUA
   only when its obtainable contribution warrants the full preparation, access, performer, interpretation,
   delay, displacement, and downside. Compare what each proposed observation and the combined inquiry could contribute with the resources they would require in the available decision window. Retain the residual and reopen condition that matter to the receiver.
   Reopen the account when a new bearer, changed use or configuration, conflicting value judgement, or failed assumption could alter the decision. Revisit any action that depends on authority if you learn that the authority is missing or has changed. If the intended use, the needs of those affected or their entitlements remain unclear, decide whether a broader inquiry or a more developed operating scenario could settle the outstanding question.

Discovery, design, trial, specialist inquiry, and consequence observation can overlap and reopen one another.
A receiving decision needs the claims and evidence on which it relies. An observed encounter can support an
account before personal identities are known; a claimed future consequence remains conditional on its path and
conditions. Select any further inquiry separately from identifying that possible consequence.

#### SYSE.17:4.2 - Record the Result

| Field | What the decision depends on |
| --- | --- |
| focus and receiver | Proposed alternative or change; actual System or intended System referent and configuration to which it applies; use, scope, horizon, and receiving engineering decision. |
| examined situations | The uses and events relevant to the decision and the grounds for any claim of complete coverage. For combined effects, identify the shared constraint or property, timing and applicable rule. For a choice during operation, identify who could detect the change, what each decision maker would know by the time they had to act and what they could still do. |
| bearer references | Actual bearers with the evidence and limits of identification; intended System referents for not-yet-present bearers; explicit unknowns where identity, boundary, or existence remains unresolved. Include a System-recognition basis when the consequence claim relies on that classification. |
| relations and modal paths | Supported obtaining relation occurrences; separately stated modal consequence-path claims; conditions, evidence, uncertainty, any selected probes, and missing-relation blockers. |
| consequence claims | Changed characteristic or condition, bearer, configuration, time, direction or magnitude cue, observed-or-modal status, evidence basis, uncertainty, and causal status. |
| value and specialist results | When the decision uses a value judgement, state the grounds for the judgement, the value frame and its source, and any conflict. When it needs a specialist result, give that result and the limits of the specialist’s authority, or identify what is missing. |
| engineering decision contribution | What supports, changes or holds open the receiving decision—for example, a constraint, alternative, probe, safeguard, monitoring condition, reversible step, refusal, escalation, an authorized representative or the need for one, or protection result. |
| residual and reopen | Missing bearer references or modal paths and the concrete change that matters to a later receiving use. Include a discretionary further action only when its obtainable contribution warrants the complete inquiry burden. |

An initial account can contain one qualified consequence and one named uncertainty—for example, an
unidentified bearer, unsupported relation, or missing specialist result—when they matter to the choice.
A bounded expert estimate can be usable when better evidence is not affordable, provided it meets the receiving
decision’s criteria for admissible evidence. Label it as judgement with its basis and uncertainty rather than measurement
or prevalence evidence.

#### SYSE.17:4.3 - What Changes in Practice

Visibility, influence, contracts and project roles can help identify possible bearers. When the decision may omit a material consequence, engineers trace the proposed
alternative or change to the Systems that bear or could bear it, including bearers the existing list overlooks. They retain supported occurrences even when identities remain
partly unknown. They distinguish obtaining relations from modal path claims and feed uncertain but material
consequences back into decisions while change remains affordable.

### SYSE.17:5 - Worked Cases

#### SYSE.17:5.1 - Quiet Consequence Bearers of a Heat-Pump Upgrade

This example shows how one intervention can protect one System and change the service another receives. For the proposed controller in `SYSE.16:5`, trace what could happen during a request to reduce electrical load and when the plant resumes heating. The engineering team examines the same configuration, building and heating season. Its original list of users and owners omits some of the Systems below.

| Possible bearer and change | Claim and evidence status | Engineering decision contribution |
| --- | --- | --- |
| Heat-pump plant: increased compressor cycling and wear | The current command relation obtains. Manufacturer data support a conditional wear estimate; the proposed configuration has not run for a heating season. | Compare the predicted wear with the service life sought. If it puts that life at risk, compare limiting the cycle rate with changing control or maintenance. Check that any monitoring service can be provided before relying on it. |
| Maintenance provider `HeatCare-7` could spend more time on inspections and have less time for recovery work | Service records identify the work it performs. Its undertaking to supply the pre-decision inspection result covers that inspection. The extra service is still a proposal. | Establish whether extra calls would compete with existing recovery work. Use `SYSE.8` or `SYSE.24` to compare ways of obtaining any additional service and determine who can provide it and what they will undertake. |
| Maintenance technician: reduced cabinet clearance and greater exposure during inspection | Current geometry is described by drawings; the reduction under the proposed cabinet position remains unmeasured. | Determine the working space needed for safe inspection. If the drawings cannot resolve the margin, verify the available space on site. Obtain the specialist assessment needed for this choice. |
| Individual residents in a nearby building could experience more low-frequency noise at night | An acoustic model predicts a possible increase. Nighttime exposure at individual dwellings remains unmeasured. | Keep a quieter alternative available. Find out what evidence of exposure the choice still needs. Obtain separate judgements on compliance or acceptability where the decision calls for them. |
| Occupants could experience temperatures outside the chosen range during load reduction | A room may cool sooner than the building average suggests. The engineers still need the sensor delay, occupants’ possible interventions and how quickly each exposed room could leave the range. | Compare the time available with the time to detect the change, decide on an override and restore effective heating. Identify what that override would do to electrical load during the same request. |
| The electricity-distribution System could see a smaller reduction than requested or a new peak when heating resumes | Meter history covers prior operation. A simulation predicts the proposed response. | Check the load at the proposed measurement point during the request and on recovery. Honour any metering agreement. Consider further measurement if its result could change the choice enough to justify its cost. |

Now consider the last two rows together. Suppose the operator sees the same average room temperature and the same request for a reduction on two cold mornings. On one morning all occupied rooms could stay within range throughout the requested reduction. On the other an occupied corner room would need more heat before the interval ends. The operator has no other information to tell the cases apart before answering the request. A rule to accept whenever the average reaches that value would accept on both mornings. An override might protect the occupants and still interrupt the promised load reduction. Would a reading from that room reach the operator before acceptance? Would it distinguish a room that will stay warm enough throughout from one that will need heat sooner? Rooms at the same temperature can cool at different rates. Check how long the room can stay in range under the proposed reduction, allowing for uncertainty in heat loss. Compare earlier observation with limiting the offer to intervals the plant can sustain or providing heat another way. If the operator can decline, specify which requests the service will actually cover. Return the proposed terms to the parties who can agree them.

For the separate cabinet decision, suppose a site measurement and specialist interpretation together could rule out a position before the team commits to it. Work back from the choice through the time needed to interpret and pass on the measurement (`SYSE.16:5`). If the result will be usable in time and avoiding a costly change warrants the effort, arrange the assessment. Retain any inspection already agreed. A seasonal noise study cannot finish by then. Keep the low-noise alternative available and the noise prediction conditional. Check which findings and permissions the release decision will need.

An action that protects one System can change what another receives. Follow that response to the other Systems before relying on it. Separate choices can proceed on different evidence and dates wherever the design still allows the results to be combined.

#### SYSE.17:5.2 - Observed Pedestrians and a Not-Yet-Installed Locker

This example distinguishes evidence that a System could be affected from evidence about what would happen to it. A team must decide tomorrow whether to fix the geometry of an east-side delivery-cart route across an existing
public footpath. Its participant list names the operator, supplier, and customer. Video shows people crossing
between 07:30 and 08:00, but their names are unknown. A maintenance log records a van using the loading bay at
07:45. The proposed locker has not been built or installed, and the carts have not operated there. A simulation
predicts short cart queues near the proposed locker; a west-side route is only a sketch.

The people and van were present on the occasions recorded. Their use of the crossing and loading bay identifies access that future carts could obstruct. The team can investigate that possibility without learning anyone’s name or treating the pedestrians as one System. Find out who depends on access, what governs it and who can agree to a change. For the proposed locker, the relevant question is whether its future location and operation would let a cart queue impede replenishment. Check whether carts and other users could need the same space at the same time.

The team can now compare the effects of the proposed layouts on pedestrian, maintenance and replenishment access. If a service agreement reserves a morning access window, check whether each layout keeps it available. If the timing is open, compare other windows with a different route. The observations, conditional queue prediction and unresolved geometry leave the ranking and physical
clearance open. The team can compare a layout that preserves room for later access correction, if feasible, with
deferring the irreversible geometry choice; operating approval remains a separate decision.

Suppose the only qualified engineer has 45 minutes before the decision. A proposed 30-minute geometry walkthrough
is attainable only if access, preparation, and interpretation also fit that window. If entry requires a
70-minute induction, withdraw that proposal and return the qualified account already available. A larger inquiry
is warranted only when it can help settle the choice. If access priority is unsettled, identify who can decide it and for which periods. Develop the scenario if replenishment and crossing arrangements are still to be
defined. These inquiries may change which layouts the team considers. To settle clearance, obtain the
missing physical evidence. If an existing qualified geometry and access account settles the
narrow choice, use it directly.

For a separate example of a shared limit, suppose two departments may each submit a request to one reception desk at opening. Each request needs eight minutes of the sole clerk’s undivided attention. They share no work and are due fifteen minutes after opening. Either request fits on its own. Both together take sixteen minutes. No order of service can guarantee both deadlines in that permitted case. If the offer instead covers at most one request at opening and the clerk is available for eight consecutive minutes before the deadline, the desk can meet it. A record of a particular day would answer which requests actually arrived and when they finished.

In consequence discovery, follow the change to the uses that can compete. Then check whether the work or space they need together is available when they can actually coincide.

**When the full pattern is unnecessary.** If the available account answers the decision at its required
scope and strength, return that answer. If one identified causal claim about one identified System is
the whole question, use `C.28` and the direct subject pattern.

### SYSE.17:6 - Bias Annotation

Trace consequences from proposed engineering alternatives and changes rather than institutional visibility.
Quiet or unidentified people can bear consequences. Preserve their supported involvement without inventing
preferences, representatives, or agreement.

Use affordable evidence. A bounded expert estimate, simulation, or modal path claim can justify a reversible probe;
an observed-effect claim needs observation. Include any actual System or intended System referent whose qualified
consequence can change the decision. For a decision requiring specialist authority, establish who holds it under the applicable assignment.

### SYSE.17:7 - Conformance Checklist

- [ ] One proposed alternative or change, its actual System or intended System referent, configuration, use,
      horizon, and receiving decision are stated.
- [ ] Bearers are found by tracing the proposed alternative or change. Observed participants remain actual when
      personal identity is unknown; not-yet-present bearers remain intended referents in modal claims.
- [ ] Unknown identity, boundary, or existence is explicit where it matters. System recognition is performed when
      the consequence claim relies on that classification.
- [ ] Supported obtaining relation occurrences remain distinct from modal consequence-path claims and
      missing-relation blockers.
- [ ] Every affected-System claim states the qualified consequence and bearer; every further relation used by the
      decision is grounded separately.
- [ ] Every material claim states bearer, changed characteristic or condition, configuration, time, evidence,
      uncertainty, and causal status.
- [ ] Every value-qualified consequence names its bearer and value frame, and any conflict remains explicit.
- [ ] Each retained consequence supports, changes or holds open an engineering choice through a named decision contribution.
- [ ] Any complete, negative or combined finding supplies coverage for the criterion, Systems and configurations actually claimed. Where a response is promised, the account explains how the operator can choose it in time across the situations covered, or identifies the unresolved cases. The result states which action, if any, the decision rule permits under the remaining uncertainty and what would reopen it. A discretionary further inquiry earns its place by its attainable contribution and whole burden.

### SYSE.17:8 - Common Failures and Repairs

These recurring failures hide a bearer, relation, claim status, or decision contribution:

| Failure | Repair |
| --- | --- |
| Only purchasers, owners, formal roles, or influential participants appear | Trace the proposed alternative or change outward and challenge the current boundary. |
| An affected-System claim is read as a project role | State the System and consequence; add a role or assignment only when that separate relation obtains. |
| A System is ignored because it cannot object | Discover bearers from possible consequences, whether or not they can object or are represented in project governance. |
| A diagram arrow becomes an actual relation | Keep the represented relation conditional until its occurrences and conditions are supported. |
| Scale labels become a System hierarchy | Recover actual Systems and the relations used to organize them; a scale label is only a search cue. |
| Every mentioned party is called affected | Require a decision-relevant possible or observed change under stated conditions. |
| Consequence list becomes an ethical verdict | Refer a consequential value conflict to those whose judgement or decision the undertaking requires. Establish their authority under the applicable arrangements. |
| Simulation becomes causal proof | Use `C.28` and retain the narrower supported claim. |
| Inquiry produces no usable result until definitive research exists | Use a bounded expert estimate or uncertainty claim when it improves a reversible choice. |
| An unidentified observed person becomes an intended future bearer | Preserve the observed occurrence and the identity gap; qualify the possible future consequence separately. |

### SYSE.17:9 - Consequences

Engineers can compare benefits to visible participants with consequences borne elsewhere.
Quiet and future bearers enter through qualified consequence claims. Those claims can change the decision through,
for example, a probe, safeguard, specialist result, monitoring condition, or unresolved decision need.

Examining possible consequences and maintaining an account of uncertain claims take time and resources.
Retain a bearer or possible path if its consequence supports or could change the decision, affects what evidence or probe is needed, or changes when to reconsider the choice.

### SYSE.17:10 - Rationale

`A.1.CSD` supplies the transdisciplinary discovery action. Systems Engineering adds a recurring subject-specific
move: start from a proposed System, configuration, or use change, examine physical and operational consequences,
and connect qualified claims to the engineering decision that can still change the choice.

For a decision reserved to a specialist role, identify who holds that authority for this system and choice.

### SYSE.17:11 - SoTA and Source Use

The practice question is how much consequence discovery an engineering choice needs when the visible participant
list may omit those who bear its effects. Three approaches answer different missing questions:

| Approach | Use when | Result and tradeoff |
| --- | --- | --- |
| Use an adequate existing account | Its bearers, configuration, use, horizon, and evidence answer the current decision. | Reuse the qualified answer. Its scope must still fit the choice; a familiar participant list alone is insufficient. |
| Bounded consequence discovery in this pattern | A possible omitted bearer or consequence could change a named engineering choice, while enough is known about the alternative and use to trace that consequence. | Return supported occurrences, modal paths, and a decision contribution or explicit gap. Accept residual uncertainty without claiming complete preferences, representation, or operating scenarios. |
| Broader stakeholder elicitation and operational-scenario development | Needs, conflicting expectations, agreement, or the way an operation would work are themselves missing inputs. | Develop those inputs and revisit the consequence account. The broader work can expose alternatives and consequences that a narrow trace misses; its access, participant effort, and delay must be justified for the receiving decision. |

NASA's [Stakeholder Expectations Definition](https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/),
especially §§4.1.1.2.1–4.1.1.2.4, connects stakeholder identification and elicitation with expectations, agreement,
and nominal and off-nominal operational scenarios. Adopt its attention to affected participants and operating
situations. Adapt that broader practice to the present question: stop with a sufficient bounded answer when it
settles the engineering use, and request elicitation or scenario development when that is the missing result.
Consequence tracing cannot establish someone's preference or agreement.

`A.1.CSD` supplies the discovery and claim distinctions: actual occurrences, intended future referents, and
unresolved recognition questions remain separate from modal consequences. This pattern adapts that move to
configuration choices and physical and operational situations. `A.15.9` and `C.11.DUA` govern acquiring further
results: compare attainable decision contributions with the complete burden, including competing use of the
same resources and decision window.

The research contributions qualify how the account is used. [Volden and Welde](https://doi.org/10.1016/j.ijproman.2022.06.006)
distinguish delivery performance from outcomes and wider effects, with context-dependent indicators and valuations.
Carry relevant valuation differences into step 6 before any aggregation selected for the decision.
[Williams et al.](https://doi.org/10.1080/09537287.2023.2256287) examine changing interpretations and continuing benefits
in three public projects; use that contribution to reconsider beneficiaries and consequences when use changes,
without assuming the same evolution in every project. [Thabit, Sancino, and Mora](https://doi.org/10.1111/puar.13877)
synthesize public-administration work on representation and benefit distribution. Preserve those as distinct
questions in step 6 and in any later authority claim; that review does not supply a complete engineering-harm
discovery method.

Apply the comparison at entry and when deciding whether to continue discovery: a sufficient direct account can
finish the use, a material bearer gap opens bounded discovery, and an unsettled operating situation can require
broader work. In the cart case, the
observations already restore omitted access uses; the unavailable walkthrough supplies no further result.
Reopen only the affected claims when a new bearer, changed use, conflicting concern, required authority, or failed
premise changes what the decision needs.

### SYSE.17:12 - Relations

- `A.1.CSD` supplies the general discovery move and bounded consequence account. This pattern adds engineering
  alternatives, configuration, physical and operational situations, decision contributions, and specialist
  interfaces.
- `SYSE.1` supplies the System and candidate boundary; `SYSE.16` supplies use structures, other Systems,
  conditions, and unsupported assumptions. Equivalent qualified direct sources can be used without implying a
  temporal order.
- `A.1`, `A.14`, `B.1`, `B.1.2`, and `C.13` govern Systems, wholes, collections, delimitation, crossings, and
  constructive facts. Treat a scale word only as a cue until those objects and relations are grounded.
- `C.28` qualifies a causal-use claim. The Agent performing consequence-discovery Work applies this pattern to
  identify the Systems that may bear consequences and supplies the resulting account to the receiving engineering
  decision.
- `D.1`–`D.5` govern value frames, actual conflicts, mediation, and audits when those questions arise. An
  affected-System claim states the qualified consequence and bearer.
- A compatible consequence account can inform `SYSE.2`, `SYSE.8`, `SYSE.4`, `SYSE.6`, `SYSE.10`, `SYSE.14`, and
  specialist practices. Each receiver rechecks focus, configuration, use, horizon, evidence, and authority.
- Application profiles retain their own consequence-discovery Methods—for example, safety, security, medical,
  ecological, legal, economic, software, electrical, building, or transport specializations.

### SYSE.17:End
