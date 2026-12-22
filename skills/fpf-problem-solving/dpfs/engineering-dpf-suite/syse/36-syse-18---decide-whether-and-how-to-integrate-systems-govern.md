## SYSE.18 - Decide Whether and How to Integrate Systems Governed by Different Agents

> **Status:** Stable

### SYSE.18:0 - Use This When

Use this pattern when one use depends on several actual Systems, but decisions that can change that use—for
example, a constituent's operating condition, configuration, commitment, interface, or later modification—belong
to different Agents. The integrating Agent cannot command every change that can defeat the use.

Begin with the shared use and the conditions on which it depends. A contributor matters when its action changes the result alone or in combination with other permitted actions. Recover who controls the relevant decisions, what substitutes or joint contributions are available, and the interfaces, commitments and evidence the use requires. An existing coordination decision can suffice if its scope still applies. For an open choice, compare the arrangements and distinguish changes within the deciding Agent's authority from proposals requiring another decision.

The first useful result can be a comparison that identifies the terms still to negotiate. A **bounded constituent-integration decision** states the selected coordination alternative,
the deciding Agent’s authority, accepted losses, any required decisions from other Agents, remaining unsupported dependencies
and any next Work. If integration Work occurs, identify it and the transformation or new relation it
produces. Ground any later claim about observed coordination separately from the decision.

Use ordinary architecture and integration patterns when one deciding Agent controls every constituent change
that can alter the use. Use the neighboring practice that owns a different question—for example, Organization
Change when an organization is the System being changed, Corporate Governance for ownership and governing-body
decisions, Operations Management for continuing allocation and coordination Work, or a configuration or other
specialist pattern for its own subject.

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

A System described, for example, as an owner, operator, integrator, supplier, or decision maker is an Agent only
when the agency claim is warranted. State the direct predicate and participants for every relied-on claim. Use the
applicable pattern when the decision depends on agency, authority, a commitment, performed Work, capability, or
evidence; state constituent participation and the shared use separately.

### SYSE.18:1 - Problem Frame

For example, district drainage can depend on separately governed pump stations, gates, drainage networks,
dispatch Systems, provider organizations, and public infrastructure. A product can likewise depend on independently
evolving software, communication, payment, and energy Systems or regulatory organizations. Each constituent can
remain useful elsewhere and change for reasons outside the integrating project.

Drawing a larger boundary does not create authority or interoperability. A model or interface description can
carry claims. An agreement can institute a commitment. A meeting is Work. A governing body is a System whose
participating Agents may make authorized decisions. For constituent Work, identify its performing Agent; for
another Agent's decision, identify that Agent's authority.

### SYSE.18:2 - Problem

An integrating team needs answers to seven practical questions:

1. Which shared use, conditions, interval, and engineering decision are at issue?
2. Which actual Systems can defeat the use by changing, failing, withdrawing, or withholding a result?
3. Which direct relation connects each System to the shared use, and what does that relation change?
4. Which Agent controls each relevant decision, and what authority, permission, or escalation relation obtains?
5. Which configurations, interfaces, capacities, timings, commitments, and evidence make coordination possible?
6. What can the integrating Agent change, and which decisions must come from other Agents?
7. If the decision relies on coordination in use, what evidence supports that claim and what observation, if any, is missing?

Missing answers produce four recurring errors: interface syntax is mistaken for interoperability, an agreement
for performance, a constituent label for parthood, or an integration team for authority over Systems it does not
govern.

### SYSE.18:3 - Forces

Recurring tensions include:

- The shared use needs coherent results; constituents retain other uses, priorities, owners, and decision centres.
- Integration benefits from stable interfaces and commitments; Systems and environments continue to change.
- Receiving decisions need comparable evidence; every source keeps its provenance, limits, and authority.
- One Agent can compare shared-use options while several Agents separately permit constituent changes.
- Some coordination can be agreed in advance; operating conditions can require continuing reconfiguration.
- A broad account reveals dependencies, while the current decision must remain feasible within the deciding Agent’s authority.

### SYSE.18:4 - Solution

Start with the result the systems have to achieve together. Which decisions can each participant still make independently? Look for a combination of those decisions that would defeat the intended use. What does another participant need to know, receive or have available to prevent that loss? Work out how much freedom each participant can keep and which changes need agreement. Choose within the authority you have.

#### SYSE.18:4.1 - Perform the Move

1. **Bound the shared use.** State the result, operating conditions, interval and decision to be made. Identify
   the losses that this decision may accept and the conditions it must preserve. Begin with an adequate current
   account when one exists; use this Method only for the missing or changed connection.
2. **Recover the contributions on which the use depends.** Work back to the necessary results and the systems that can supply, constrain or substitute for one another. A single withdrawal may be harmless when a backup can serve. Check which withdrawals or changes may occur together and whether the remaining contributors can still deliver. Establish how a system participates or supplies an external result before calling it a part. Preserve relevant distinctions among an unidentified observed participant, uncertain existence and a merely planned system.
3. **Trace the relied-on connection.** Follow one representative use through the constituent results and
   interfaces. Match what the receiving operation needs with what the supplying System can provide, under the
   same configuration and conditions. Section :4.1.1 explains how to turn a mismatch into a design question.
4. **Recover the relevant decisions.** Identify who can change each decisive condition, what authority or
   permission obtains, and which other uses constrain that choice. An unresolved authority claim can leave
   comparison possible while preventing authorization of the corresponding change.
5. **Construct any missing alternatives.** Keep a sufficient existing arrangement available. Where a mismatch
   matters, develop alternatives by varying the receiving operation, supplied result, interface, allocation,
   timing or means of recovery. For a change controlled by another Agent, identify the decision needed and what
   refusal or delay would mean. See :4.1.2 for the comparison.
6. **Select a bounded continuation.** Compare admissible alternatives for the same result and interval. State
   which changes the deciding Agent can authorize now. For a selected arrangement, explain what it gains, what it gives up and what could still prevent its use.
   Reuse sufficient analysis. Select further inquiry by what it could change and its attainable cost and delay,
   using `SYSE.9` and `C.11.DUA` when needed. A required permission or physical qualification governs use.
7. **Make the comparison or decision usable.** Explain the proposals, any choice, consequences and remaining freedom to
   those who must decide or perform the affected work. Resolve a consequential mismatch of understanding
   through :4.1.3. Record any decision within the deciding Agent's authority. Include any required outside decisions,
   accepted losses and next Work, and state when to reconsider the decision.
8. **Follow authorized enactment and selective change.** When integration Work occurs, retain its performer, Method, actual change,
   resulting configuration and evidence. For an operating claim, use observations that cover the shared use and obtain any
   missing observations it needs. Section :4.1.4 connects changed conditions to the decision that relied on them.

Constituent operation, engineering, governance, and integration can be simultaneous; only stated dependencies
and temporal relations establish order. Finish when the current decision and its useful continuation are
supported. An integration decision need not wait for the later installation or operating observation.

##### SYSE.18:4.1.1 - Find the condition that breaks the shared use

Start with the shared result. Work back to what each system needs from another and follow one occurrence forwards. At each interface identify what is produced, when it reaches the recipient, how the recipient uses it and when the effect is needed. If the effect would come too late, work backwards from the latest useful time. Allow for the time the recipient needs to act and for any delay in conveying the information. Distinguish a promise to send a message from one to have it reach the recipient. For a change of provider, ask what event ends the gap in service. If an announcement of readiness still leaves work to do, include the time until the recipient can actually use the substitute.

For example, suppose a provider undertakes to give notice that reaches the receiver at least four hours before an interruption. The receiver may need six hours after receipt to bring an alternative into operation. If those two limits can occur together, the proposed arrangement can leave two hours uncovered. Earlier receipt, faster preparation and temporary provision during the gap would each change a different participant's work.

To decide what to negotiate, hold the other contributions fixed and work out how late each participant could act without losing the shared result. Separate allowances can use the same margin twice. Check the combined effect of all changes the participants could choose independently. To set the limits, hold one party’s proposed freedom fixed. Keep only choices on the other side compatible with the entire offer. If none remain, revise the offer or agree on joint choices. Otherwise reconsider the first side in turn (`C.32.LCA:4.4`). Let an agreement depend on a signal only where the participants can choose their parts from the signals they will actually have. Who has the means to make the proposed change? Who can agree to it? What will the recipient do if actual performance falls short of the agreement? Use the commitment to identify what is due and evidence about provision to judge what is likely or assured.

Include a constituent's competing uses when they consume the same capacity or determine its availability.
Two individually sufficient offers may be incompatible when they reserve the same resource at the same time.
Use `SYSE.13` for configuration correspondence, `SYSE.9` for a needed specialist result and `SYSE.20` when the
issue is joint Work or resource use. Retain a compatible supplied result rather than repeating its production.
If the necessary condition cannot be established, carry that precise dependency into the comparison.

##### SYSE.18:4.1.2 - Compare arrangements that could actually supply the use

Generate an alternative by changing the connection that failed. Work forwards to the result in use. For example, if a buffer could cover an interruption, derive how much it must hold, where, for how long and how it will be ready again. Then work backwards from the available capacity. How long a gap can it cover over the stated range of loads? That tells the parties how much earlier to give notice or how much faster to respond if the buffer is all they have.

For a replacement provider, follow the new result through transfer and qualification into the receiving operation. For a changed commitment, establish who would have to agree and what each participant would have to do. If the proposal reduces the service, identify what the recipient loses and who may accept that change.

Separate three questions for each proposal: would the arrangement satisfy the required use under its stated
premises; can its necessary changes be authorized and supplied in time; and does its benefit warrant the
whole burden? A technically workable proposal awaiting another Agent's agreement can remain a conditional
alternative. It cannot serve as an already available fallback. Conversely, a requested change refused by one
Agent does not preclude an admissible change within another's authority.

Eliminate a proposal from the present operating choice when it violates a protected condition. Compare the
remaining arrangements on the same horizon, including acquisition, transition, operation and later reversal
where they matter. Keep unlike losses explicit. A weighted score is useful only with an applicable comparison
rule; it cannot turn missing permission or an unacceptable physical consequence into a compensable cost.
`SYSE.6:4` supplies the fuller comparison when the choice fixes project-shaping structures across later work.
Here the additional question is which independent decisions and commitments make each arrangement possible.

**Who can settle the choice?** If the alternatives shift work between participants, compare what each would gain and give up. Ask who may accept each loss and whether the parties have agreed how to decide between the proposals. They can prefer different arrangements even when they agree on every estimate. Report a tie only where the applicable rule gives the alternatives equal preference. If the facts are known and the parties lack a way to settle the trade-off, put the competing proposals to those who can agree on it. If a proposal depends on an outstanding decision or technical finding, state that dependency and what decision, specialist result or affordable inquiry could resolve it.

Stop when the parties have enough to make the decision now due. State its limits. Prefer a sufficient unchanged arrangement over a new one whose extra burden buys no needed result.

##### SYSE.18:4.1.3 - Explain the technical choice and resolve its effect on others

Explain the proposed arrangement to the affected decision makers and practitioners. Include the shared result, the conditions
that support or defeat it, the alternatives considered and any proposed change to their contribution. Where a consequential
interpretation is unresolved, ask them to apply the arrangement to a representative occurrence and a relevant failure or
change. What would each do, what input would they rely on and what would they return to the next participant?

Compare these accounts at the consequential joins. If one participant interprets an acknowledgement as a
promise of capacity while another means only receipt of a message, repair that misunderstanding before relying
on the exchange. If everyone understands but a provider cannot reserve the resource, the missing result is
provision or a different arrangement. If a participant lacks the professional means to perform the action,
obtain that contribution or revise the proposal. More explanation alone cannot supply either resource or skill.

Keep a substantive objection available to change the technical choice. Resolve the local decision within
established authority; obtain another participant's decision for the part they control. Use the relevant
negotiation, organization or governance Method when that becomes the unresolved question. Agreement to discuss
a proposal does not commit a participant to carrying it out. The explanation can finish when the affected
participants can use the same conditions and identify their own decisions, actions and return conditions;
it need not make every participant an expert in every constituent System.

##### SYSE.18:4.1.4 - Follow changes through the connection that depended on them

Select observations for the reliance being made. Description consistency can support a model comparison. A claim
that the configured Systems coordinate in operation needs operating evidence. `SYSE.11` supplies the integration
and qualification Method. Reuse evidence for the claim, Systems, use, configuration, conditions and interval it covers. Record any later
observed-coordination claim separately from the earlier decision and from evidence of each commitment’s fulfilment.

When a constituent changes, identify which relied-on condition changes and follow its receiving uses. Revised
notice time can invalidate a buffer's duration even when the buffer's measured capacity remains valid. A new
interface version can require qualification of an exchange without reopening unrelated ownership decisions.
Continue through affected dependencies until a compatible result or explicit gap bounds the consequence.
Retain unaffected claims and independent work.

For a fallback, find the first sign of trouble that the deciding agent can actually observe. If that signal might never arrive, what else can trigger the switch, and when? At the trigger, does the agent still have authority, means and time to switch? Which result can the fallback still supply? Where the answer changes as systems evolve, work with the operators to decide what to observe and who may act. Before automating the choice, establish how the proposed mechanism will handle the changes it is meant to cover. Use the results of an exercise within the configurations and interruptions it covers.

#### SYSE.18:4.2 - Record the Result

| Field | Required content |
| --- | --- |
| shared use | Result or use, conditions, interval, affected Systems, current decision, and deciding Agent. |
| constituent Systems and relations | Actual Systems, configurations, other uses, reasons for inclusion, and one direct relation or stated gap for every relied-on contribution or constraint. |
| decisions and authority | Ownership and other governing relations, deciding Agents, assignments when relevant, authority, permissions, conflicts, escalation, and decision-centre boundaries. |
| commitments and interoperability | The commitments, bearers, conditions, interfaces, capacities, timings, notice, withdrawal and recovery provisions on which the decision relies. For a claim about actual interoperability, identify the evidence of usable exchange under the relevant configuration. |
| alternatives and choice | Arrangements compared for the same result and interval; decisive conditions, whole burden and accepted losses; what each participant can decide, any selection and its limits, any unsupported dependencies and what remains open for negotiation, investigation or further Work. |
| later integration, when current | Performing Agent, Method, dated Work, change or new relation and resulting configuration. For a claim about coordination in use, give the relevant observations and their limits. |
| decision use and reopen | What the decision supports in the receiving work, the grounds for any later observed-coordination claim, any available fallback or remaining gap, and the conditions for reconsidering affected claims. |

A preparation decision can be made before implementation. If integration Work follows, distinguish it from the decision. If coordination in use is claimed,
give the observations that support that claim. An observation of joint operation establishes fulfilment of a particular commitment only if
the evidence covers that duty and its conditions.

#### SYSE.18:4.3 - What Changes in Practice

Engineers can explain why a proposed arrangement could support the shared use, compare the available ways to
repair a failed connection, and identify which decisions and professional results each way still needs. The
receiving practitioner gets the reason for the choice and the condition that would change it. An unsupported
dependency has a specific consequence and next question; an already sufficient arrangement can be retained.

### SYSE.18:5 - Worked Case: Emergency Discharge Across Four Independently Governed Systems

This example illustrates how to derive the change to seek from another participant and how to design an alternative under one's own control. The decision concerns one planned interruption. The quantities, permissions and technical qualifications are given for this comparison.

Four systems are involved. The station owner controls the pumping station. The river agency sets the limits on operation of the upstream gate. The municipal operator decides when the drainage network can receive water. The regional agency controls the dispatch system that mobilizes the fallback. The owner authorizes the station integrator to install qualified equipment at the station, arrange the on-site checks and invoke the agreed dispatch escalation. The integrator has no authority to vary the gate limits or the municipal operator's commitments.

For the agreed use, the systems together have to accommodate inflow up to **50 m³/h** while meeting the stated hydraulic, water quality and gate limits. Assume the river agency's limits allow the full inflow to continue and the integrator cannot count on reducing it at the gate. The municipal operator has undertaken to have notice reach the station at least four hours before planned reception stops. Allow up to six hours from receipt at the station for the fallback to take the full inflow, including dispatch, escalation for a missed acknowledgement and the changeover. If reception continues beyond that time, the fallback can take over as soon as it stops. An unannounced outage calls for a different contingency.

#### SYSE.18:5.1 - Derive and compare the alternatives

Here the limits can occur together. Notice can arrive exactly four hours before reception ends, the fallback can take the full inflow six hours after receipt, and the full 50 m³/h can continue with no other outflow. With notice delivered as agreed, the longest unsupported interval is two hours. An initially empty buffer therefore needs **50 m³/h × 2 h = 100 m³** of usable storage to cover every admitted case. For varying flows, follow the contents from the actual starting volume, adding inflow and subtracting actual discharge as each occurs. Size for the highest volume reached over all covered intervals. A later drawdown can hide an earlier overflow in an end-of-period total.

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
| Have the fallback take the full inflow within four hours of receipt when needed | Could remove the same interval | Six hours is the supported upper bound. Full transfer within four hours remains unverified. | Establish how dispatch and changeover could meet the shorter time and what would qualify that arrangement. |
| Install the qualified 120 m³ buffer | Holds the required 100 m³ and retains 20 m³ of additional usable capacity | Within the integrator's authority and date; adds hire, installation, inspection and later removal | Feasible for the declared use. |
| Narrow the offered discharge provision | May reduce the required storage or avoid the interval | The receiving authority has not accepted the lost coverage | A different result requiring a scope decision. |
| Stop the proposed service increment | Makes no unsupported service promise | Leaves the receiving need unmet | Retain if no admissible arrangement can be supplied. |

Only the buffer proposal lets the integrator cover the gap in time with the authority and budget available. The integrator accepts the extra cost and maintenance. An agreement to give the station earlier notice could change that choice. The engineering question for negotiation is how much notice would suffice with the equipment the station could have in place.

#### SYSE.18:5.2 - Connect the decision to performance and a changed condition

The integrator explains the timeline and choice to station, municipal and dispatch participants. In their
walkthrough, dispatch initially treats acknowledgement as confirmation that the fallback has taken over. The station team asks where the water will go while the crew mobilizes. The participants agree to track dispatch from acknowledgement and confirm separately when the fallback takes the full inflow. They correct the receiving instruction and retain the escalation for a missed acknowledgement. The municipality's four-hour commitment remains unchanged.

The integrator arranges installation and the checks covered by the station owner’s authorization. When the team has installed the buffer, it checks the connections and available storage. The team then exercises the transition to the fallback and recovery under the stated load. In this example the checks and the exercise succeed. `SYSE.11` can use the observations as evidence of capacity and coordination for the configuration tested.

Now suppose the municipality proposes reducing notice to **two hours**. The four-hour commitment remains in force during negotiations. Under the proposal the gap could grow to four hours. At the full inflow, an initially empty buffer would need **50 m³/h × 4 h = 200 m³**. The qualification of the existing 120 m³ buffer still holds.

What terms could the integrator propose instead? At full inflow the empty buffer covers 120 ÷ 50 = 2.4 hours, or 2 hours 24 minutes. With up to six hours from receipt to full transfer, notice reaching the station at least **3 hours 36 minutes** before interruption would suffice. With two hours' notice, the fallback would have to take the full inflow within **4 hours 24 minutes** of receipt. These figures assume the full usable capacity is free, the limiting times and inflow can coincide and there is no other outflow during the gap.

The integrator can ask the participants what earlier notice or faster transfer they can agree to and how they would provide it. Other possibilities are to seek more qualified storage, combine changes or ask the recipient to accept a narrower service. Until enough provision is secured, the two-hour proposal leaves a possible shortfall. A late notice in actual operation would call for reassessing the remaining time and capacity even if the original commitment still stood.

For an example of what still needs agreement, suppose both alternatives are feasible. The municipal operator could have notice reach the station at least 3 hours 36 minutes before reception stops. Suppose it must fix the interruption time by the notice deadline and delivery is immediate. It would give up 96 minutes of planning time compared with its two-hour proposal, though it would gain 24 minutes compared with the current agreement. Alternatively, with two hours of notice, the dispatch agency and station operator could arrange for the fallback to take the full inflow within 4 hours 24 minutes of receipt. This could require a standby crew. The integrator can put both proposals to the parties. Keep the times paired. Taking two hours’ notice from one offer and six hours to transfer from the other would require 200 m³, beyond the 120 m³ available. They can agree on the times and still disagree on who should carry the burden.

For another interruption under the original terms, check how much usable storage will be free when reception stops and whether the qualifications and permissions still apply. To cover the two-hour gap the station needs 100 m³ free. If the operating limits allow it, up to 20 m³ can remain in the buffer. With 30 m³ left, only 90 m³ would be free and the station could have to accommodate another 10 m³ elsewhere. Reuse the earlier assessment where its premises still hold. Reconsider the affected connections where they have changed.

#### SYSE.18:5.3 - A different mismatch needs a different remedy

The same reasoning can tell the parties how long one system needs to keep a result available while another finishes its work. For example, a seller wants to guarantee a buyer an item while a payment provider confirms payment. Does the stock provider reserve the item, and until when? Work back from the latest time by which the seller can confirm payment and make the sale effective at the stock provider, with no gap in protection. A report of current stock gives the seller no period of reserved use. Queuing the reply merely stores that report.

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
- [ ] For a selection, check that each deciding Agent can authorize its part. Identify outstanding decisions by others. Can the practitioners explain why this choice was made and what to do? Address objections, missing resources and missing professional means where they affect the work.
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
| Model federation is treated as physical integration | Separate description consistency, actual configuration, integration Work, and operating evidence. |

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

When different Agents control constituent changes and resources, compare feasible arrangements for the
same shared use and identify the independent decisions each requires. A sufficient arrangement can
continue. Develop any missing connection that matters to the decision. The worked comparison illustrates
the scope of this approach. The alternatives below show when more detailed analysis can change
the choice.

A serious alternative is a formal mission-configuration analysis. [Raz et al. 2024](https://doi.org/10.1109/JSYST.2024.3409231),
sections III–V, connect a mission description, spatial and temporal feasibility, and analysis of candidate
configurations. That connected construction is useful when several allocations and shared resources make
informal comparison unreliable. Their example is notional and the analytical choice remains domain-specific.
Section :4.1.2 retains feasibility before preference; it adds the independent authorization and provision needed
for the present engineering use.

For the four-System case, both approaches can expose the two-hour interval. The short timeline and comparison
already settle the current bounded choice with the supplied engineering results. A new formal model would add
construction and maintenance without a demonstrated change to this decision. This comparison leaves wider combinations of interacting configurations
unexamined. Reconsider the depth of analysis when multiple concurrent demands,
alternative constituent allocations or coupled changes defeat the inspectability of the small comparison.
Use the fuller analysis when its result could change the choice or show that the choice is justified under different conditions. A model requires compatible source data
and its outputs do not grant a participant's permission.

The following contributions answer different parts of the problem:

| Source and question | Contribution used here | Retained boundary |
| --- | --- | --- |
| [Baldwin et al. 2024](https://doi.org/10.1111/psj.12518), context–operations–outcomes–feedbacks framework; [Papadopoulos, Tortola and Geyer](https://doi.org/10.1080/13597566.2024.2334470), online 2024, issue 2025 | Compare interacting decision centres, outcomes and adjustment, rather than preferring centralization or decentralization by label; :4.1.3–:4.1.4 retain the affected participants and returns. | Governance reviews do not supply a hydraulic design or guarantee beneficial distributed governance. |
| [Swickline, Mazzuchi and Sarkani 2024](https://doi.org/10.1002/sys.21727), model-federation contribution | Where constituent descriptions are separately maintained, preserve their source responsibility and compare compatible configuration claims before using them together. | The SysML/Cameo treatment supplies description integration; it does not establish installed interoperability. Use it for a material description problem, not as a prerequisite for the timeline case. |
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
