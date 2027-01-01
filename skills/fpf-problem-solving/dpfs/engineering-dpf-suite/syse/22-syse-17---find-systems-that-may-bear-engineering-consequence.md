## SYSE.17 - Find Systems That May Bear Engineering Consequences

> **Status:** Stable

### SYSE.17:0 - Use This When

**What could the new layout obstruct? Who could be affected by a change in operation?** Use this when someone may have been left out of the design or its tests. Start from what changes, including changes for those who neither ordered the system nor use it.

One credible consequence can be enough to retain another design. A complete list of affected systems needs a reason why none could be missing. A decision about the design may instead call for a test that protects a whole class without naming its members.

Use an adequate account directly. Where it may miss someone, [trace the consequences](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd41---perform-the-move). Here, work back from a possible effect to the feature that could cause it. The first result can be a condition on the design, a test or a question that must stay open while the choice can still change. Keep the evidence and its limits with that result.

Use [C.28](../../../sections/09-part-c---kernel-extension-specifications/56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c284---solution) for a question of causation alone. If the missing answer is what someone wants, how the parties intend to work or who may agree to a change, establish that with them or obtain the appropriate specialist result.

#### SYSE.17:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| focus of inquiry | The proposed change, the system and configuration concerned and the choice still open. An observation can prompt that inquiry. |
| consequence-bearing System | A system whose state or relevant characteristic could change. Someone observed but unidentified was there. A system yet to be built figures in a prediction. Where even existence is uncertain, say so. |
| unresolved bearer reference | What we do not yet know about the identity, boundary or existence of an affected system. To treat a population as one system, establish what makes it a whole. |
| supported obtaining relation occurrence | An interaction or other relation for which we can establish what actually held between which parties, to the stated precision. |
| modal consequence-path claim | How a change could reach another system, under which conditions. A line on a drawing can suggest such a path. |
| consequence claim | What changed or could change, for whom, when and on what grounds. An affected-System claim identifies the system bearing that consequence. |
| value-qualified consequence claim | How someone judges that change, for whom and by what criterion. |
| engineering consequence account | What we can say about the consequences for this choice, with any unresolved decision need: the missing result or relation that could affect it. |

### SYSE.17:1 - Problem Frame

A system can work as intended and still take away space, access or a signal another system depends on. Building, testing or servicing it can do the same. The engineer may have to commit to a layout before the first effect can be observed. Which alternatives should remain open, and what could we learn in time to choose?

### SYSE.17:2 - Problem

The work to be improved often determines whom we consult and what we observe. Yet the design can also change **who gets to take part**. A trial limited to successful entrants can hide the very people the change excludes. Conversely, a list of everyone nearby gives little guidance on what to change. We need to find the connection and show what difference the design could make.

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

Start with a design choice still open. If its intended use succeeds, **where else would conditions change?** Follow the change in both directions. From the proposed configuration find the systems it could affect. From what must remain possible for each, find the configurations to rule out or test. Apply the same reasoning to the means of building, checking and maintaining the system.

Use [A.1.CSD §4.1](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd41---perform-the-move) to find who could be missing, trace direct effects and competition for a shared provision, and decide how far to investigate. Reuse the supported results. The engineering question is how they change the [acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd) and the design.

#### SYSE.17:4.1 - Perform the Move

1. **Find what the design could disturb.** Compare the arrangements over the same period under comparable outside conditions. Include how each is made, installed, used, repaired and taken out of use. What would enter, leave or no longer reach the places and interfaces involved? Try failure, misuse, restoration and later modification. Include the effects of any proposed protection.

   Look from the receiving side. What depends on the space, supply, signal or opportunity to act that would change? Trace the operation to what it needs and compare that with what the design leaves available. Use records of the work for claims about actual practice. Where a consequential uncertainty remains, check it with those doing the work or observe the relevant step. Let the design change the demands and responses it generates. To check a changed interface, find who relies on the particular feature or meaning that could change, including those outside the project.

2. **Which cases would the trial omit?** Start before the designs could change who appears. Trace which uses each admits, displaces or creates. Could either version record the same use more reliably or filter it out? Compare the selection rules on the same possible uses. Look for a use one version could miss altogether. If actual coverage matters, use the available records and establish what could be missing from them. If the trial compares responses to requests and both versions can evaluate the new rule, mark each qualifying request in each version using that rule with the inputs and state at that instant. In the control do this without changing the reply (**counterfactual logging**). In the new version check actual delivery against the marks. Keep qualifying requests even when delivery fails. Could the design have altered or prevented the request? Even for an identical request, could it have changed the state used to decide eligibility? If so, the mark tells you only how the rule applies to the observed request and state. [Compare from the earlier need](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1752---observed-pedestrians-and-a-not-yet-installed-locker) or limit the claim.

   For effects on users, first check that the version could not already have affected who qualified or when. If it could, compare from before that influence or limit the result to a description of the observed groups. With a common basis for selection, compare versions among users with a marked request, starting at their first such request. For users without a marked request there is no such starting event. Compare versions over a common period from a point before either could have affected participation. Include users absent from the request logs, including organisations or automated clients where the claim covers them. An effect there challenges a claim to cover everyone affected. In a randomised trial, if the selected group unexpectedly departs from the planned split, check the selection before interpreting the difference. Could the experiment itself affect both versions? Compare the instrumented control with ordinary operation untouched by the experiment, using outcomes visible in both. What could go undetected, including effects on those absent from both records? For a loss, establish what the same party could have done without the change. For an absolute condition, test the proposed arrangement itself. A claim about **every** use needs evidence covering even those that leave no trace. A count or mean can hide a change of recipients. For a complete list, a register, a group notice or an inference from silence, [check the evidence for that claim (A.1.CSD §4.1, step 7)](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd41---perform-the-move). State whom you observed, who is still to come and whose identity or presence remains open.

3. **Find a trial that could change the design.** From the use that could be lost or gained, identify the effect to secure or prevent and for whom. Distinguish a proposed protection from any applicable rule or agreement. Specify the circumstances the protection must cover, where and when to observe the effect and whether equality at a limit is acceptable. On paper, try to meet every existing test and still miss the intended effect or produce the harm. Trace that possibility back to a feature you can alter. Could another placement, connection or way of making the system prevent it? For a choice of position, [work back from the uses to preserve](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse17411---where-can-we-put-the-equipment-and-keep-access). [Test the alternatives](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). When the proposed protection can itself exclude a use, repeat the inquiry for that change.

   Keep evidence of the occurrence, the prediction and the [claim about its cause](../../../sections/09-part-c---kernel-extension-specifications/56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c284---solution) distinct. For a benefit or loss judgement ask whose criterion applies and to whom. Keep differences between affected parties visible before combining any results. Establish separately who can speak or decide for them.

4. **Can the design support the response it relies on?** Establish at least one situation in scope. For each situation try the change and the response together. Check the means of detecting it, conveying the finding and completing the intervention in time. What else must still work during and after it? [Would a warning suffice?](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1753---whose-movement-does-an-exit-warning-protect) On [what can be known in time](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice), [find an authorised response](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) common to situations the decision maker cannot yet distinguish, with a way to finish as events unfold.

   If work competes for capacity, [check what can be done together](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1043---choose-the-smallest-adequate-service-analysis). For the design, reproduce the combinations the installation must withstand. A permitted case can defeat a prescribed response. To rule out a guarantee, account for every allowed response rule. If success turns on a distinction unavailable in time, compare changing the means of detection with removing the need to choose ([§5.1](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1751---quiet-consequence-bearers-of-a-heat-pump-upgrade)).

5. **Which choice can still change?** For each option still open, when could the decision maker use a finding? Allow time to obtain it, decide and act. Retain any inspection already owed. Compare [what further inquiries could establish together and at what cost](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value). Obtain any needed specialist judgement [within its authority](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/25-a-15-9---use-or-request-a-bounded-result-from-another-practi.md#a1594---solution). Where an effect will appear only later, what can we still leave adjustable? Specify what to observe in service, who could act then and how to test the remedy. If no effective remedy could remain, resolve the matter before commitment or return the risk to those entitled to decide.

   Stop with the answer or the uncertainty that bears on the choice. Apply the decision rule for the step in question. Permission to try an alternative with a known uncertainty leaves the effect open. Revisit the affected choices if a new use, a newly identified party, a changed design, a conflict of interests or a failed premise about the effect or authority could change them.

##### SYSE.17:4.1.1 - Where can we put the equipment and keep access?

Find the space each affected operation needs. Include the full movement, what the equipment carries and the clearance to be kept. Where contact is forbidden, **find all placements that would bring any point of the equipment into that space**. For a fixed orientation mark a reference point on the equipment. For every point at offset *a* from the mark and every protected point *b*, exclude position *b − a* of the mark. Placing it there would put the two points together. Conversely every contact gives such a pair. Repeat for each orientation under consideration.

Test the space that must be free **at the same time**. For a fixed installation combine the exclusions over the entire operation. For moving equipment compare positions at the same instant on the same possible course. Overlap between the spaces swept out at different times need not prevent either movement. Include what can happen between observations. An enclosing shape can rule out contact when it stays clear. Overlap of the enclosures alone calls for a closer check.

**Which placements would take away the use?** Before adding the equipment, trace the people, vehicles or loads from the required starting positions to the places they must reach. Use the layout and limits on movement to try routes, including approaches from another side. Keep those feasible under the other conditions. To rule out access, account for every permitted way. Take each way in turn and mark the placements that would obstruct it.

- If the performer must remain free to use **any** of these ways, exclude a placement marked even once.
- If **one** way will do and the performer can select it in time, exclude a placement only where all the ways are blocked. At every other position at least one way is left. If there was no way to start with, a duty to provide access requires a new one.

Exclude the resulting positions for **each** protected use. The remainder passes this test if clearance alone decides access, the alternatives cover the permitted ways and the selections can be made together. Where ways interfere, take each combination of choices that the participants must remain free to make. Can the others still finish together? Could they tell in time which way to proceed? Where the choice must precede that information, look for a way that works across the situations still indistinguishable. For later choices use [§4.1, step 4](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1741---perform-the-move). If moving the equipment changes the operation itself, determine the paths and occupied space afresh ([§5.2](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1752---observed-pedestrians-and-a-not-yet-installed-locker)).

#### SYSE.17:4.2 - Record the Result

Keep the [consequence account](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd43---make-the-account-recoverable-for-use) with the design choice it informs. Which configuration and use did you examine? What change or uncertainty matters to which system? What supports the claim, what else could be true and how could we tell? Include the grounds for any claim of complete coverage. Keep conflicting judgements and the scope of specialist advice visible.

Keep the condition on the design with the test or other evidence it needs. What can you decide now? What would reopen the choice? One qualified effect with a named uncertainty can suffice. A bounded expert estimate can guide a choice whose rules allow it. Give the grounds and limits of the estimate. It is neither a measurement nor an observed frequency.

#### SYSE.17:4.3 - What Changes in Practice

Engineers can discover a lost use before fixing the design. The discovery can change what they test, where they put equipment or which alternatives they keep open. A record of those who used the new arrangement may never reveal who could no longer reach it.

### SYSE.17:5 - Archetypal Grounding

#### SYSE.17:5.1 - Quiet Consequence Bearers of a Heat-Pump Upgrade

This example shows how one intervention can protect one System and change the service another receives. For the proposed controller in `SYSE.16:5`, trace what could happen during a request to reduce electrical load and when the plant resumes heating. The engineering team examines the same configuration, building and heating season. Its original list of users and owners omits some of the Systems below.

| Possible bearer and change | Claim and evidence status | Engineering decision contribution |
| --- | --- | --- |
| Heat-pump plant: increased compressor cycling and wear | The current command relation obtains. Manufacturer data support a conditional wear estimate; the proposed configuration has not run for a heating season. | Compare the predicted wear with the service life sought. If it puts that life at risk, compare limiting the cycle rate with changing control or maintenance. Check that any monitoring service can be provided before relying on it. |
| Maintenance provider `HeatCare-7` could spend more time on inspections and have less time for recovery work | Service records identify the work it performs. Its undertaking to supply the pre-decision inspection result covers that inspection. The extra service is still a proposal. | Establish whether extra calls would compete with existing recovery work. Compare ways to obtain the additional service using `C.38`. Use `SYSE.8` to develop the offer, and `SYSE.24` if the choice turns on how to obtain an engineering contribution. Check what each provider can and will undertake. |
| Maintenance technician: reduced cabinet clearance and greater exposure during inspection | Current geometry is described by drawings; the reduction under the proposed cabinet position remains unmeasured. | Determine the working space needed for safe inspection. If the drawings cannot resolve the margin, verify the available space on site. Obtain the specialist assessment needed for this choice. |
| Individual residents in a nearby building could experience more low-frequency noise at night | An acoustic model predicts a possible increase. Nighttime exposure at individual dwellings remains unmeasured. | Keep a quieter alternative available. Find out what evidence of exposure the choice still needs. Obtain separate judgements on compliance or acceptability where the decision calls for them. |
| Occupants could experience temperatures outside the chosen range during load reduction | A room may cool sooner than the building average suggests. The engineers still need the sensor delay, occupants’ possible interventions and how quickly each exposed room could leave the range. | Compare the time available with the time to detect the change, decide on an override and restore effective heating. Identify what that override would do to electrical load during the same request. |
| The electricity-distribution System could see a smaller reduction than requested or a new peak when heating resumes | Meter history covers prior operation. A simulation predicts the proposed response. | Check the load at the proposed measurement point during the request and on recovery. Honour any metering agreement. Consider further measurement if its result could change the choice enough to justify its cost. |

Now consider the last two rows together. Suppose the operator sees the same average room temperature and the same request for a reduction on two cold mornings. On one morning all occupied rooms could stay within range throughout the requested reduction. On the other an occupied corner room would need more heat before the interval ends. The operator has no other information to tell the cases apart before answering the request. A rule to accept whenever the average reaches that value would accept on both mornings. An override might protect the occupants and still interrupt the promised load reduction. Would a reading from that room reach the operator before acceptance? Would it distinguish a room that will stay warm enough throughout from one that will need heat sooner? Rooms at the same temperature can cool at different rates. Check how long the room can stay in range under the proposed reduction, allowing for uncertainty in heat loss. Compare earlier observation with limiting the offer to intervals the plant can sustain or providing heat another way. If the operator can decline, specify which requests the service will actually cover. Return the proposed terms to the parties who can agree them.

For the separate cabinet decision, suppose a site measurement and specialist interpretation together could rule out a position before the team commits to it. Work back from the choice through the time needed to interpret and pass on the measurement (`SYSE.16:5`). If the result will be usable in time and avoiding a costly change warrants the effort, arrange the assessment. Retain any inspection already agreed. A seasonal noise study cannot finish by then. Keep the low-noise alternative available and the noise prediction conditional. Check which findings and permissions the release decision will need.

Now test the proposed protection. Would a second heat source let the room stay warm without the control having to predict which morning it is? Try it under the same cold conditions. Measure the building’s draw with both sources connected. If the second draws electricity behind the same meter, it can undo the reduction ([§4.1, steps 3–4](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1741---perform-the-move)).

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
can be worth doing if it can improve the choice or its grounds in time. Retain any inquiry owed separately. If access priority is unsettled, identify who can decide it and for which periods. Develop the scenario if replenishment and crossing arrangements are still to be
defined. These inquiries may change which layouts the team considers. To settle clearance, obtain the
missing physical evidence. If an existing qualified geometry and access account settles the
narrow choice, use it directly.

**Where could the locker go?** Suppose a survey later establishes that two approaches to the loading bay need clear strips along a wall, from 3 to 4 m and from 5 to 6 m. These include the required clearance. Each approach would work on its own. Consider obstruction by the locker alone. It extends 2 m to the right from its left edge. Touching a strip is forbidden.

Apply [§4.1.1](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse17411---where-can-we-put-the-equipment-and-keep-access). To reach the first strip the right edge must reach 3 m and the left edge must be at or before 4 m. Thus a left edge anywhere from 1 to 4 m blocks it. The second excludes 3 to 6 m. To leave the driver both approaches, avoid **1 to 6 m**. If the driver can see the installation and either approach suffices, avoid **3 to 4 m**. Include the endpoints in each exclusion. With the edge at 2 m only the second approach remains. If the van must tow a trailer which needs the first approach, that position fails.

**Who disappeared from the count?** A camera at the bay might show every arriving van unloading. Watching the approach could reveal vans turning back. For each existing booking, would the assigned vehicle get through with the locker’s left edge at 2 m? Mark those that would not, leaving the bookings unchanged. But a carrier who knows the new layout might decline a trip with a trailer before it is booked. Start with the need for delivery before either layout affects the order or the offer. Could another vehicle make the same delivery? Which deliveries could go ahead under the old layout but not the new one? For a claim about all deliveries, include those that neither layout admits. Check separately whether waiting carts could block the footpath. Where a van and a pedestrian must both get through, try their movements together at the same locker position. The two strips settle only the stated question about the van.

Now place the left edge beyond 6 m to leave the driver both approaches. A waiting cart can pull into one of two recesses, leaving one approach clear. Suppose each recess blocks a different approach. With early notice of the driver’s choice the cart can leave that approach clear. If it has to settle first and cannot move again, neither recess protects the free choice. Could we set one recess back far enough to clear both?

#### SYSE.17:5.3 - Whose movement does an exit warning protect?

[Waymo describes](https://waymo.com/blog/2023/05/keeping-riders-and-other-road-users/) audible and visible alerts for passengers about to get out as another road user approaches. It reports studying the feature with riders. [Tesla’s Model 3 manual](https://www.tesla.com/ownersmanual/model3/en_eu/GUID-ADA05DFF-963D-477D-9A51-FA8C8F6429F1.html) describes a response that can also inhibit opening on the first press. It describes an override and warns against assuming the door will stay locked.

Consider a design trial, not a result reported by either company. Work back from the cyclist’s passage. In simulation, vary the approach and the passenger’s attempt to get out. When would the door first enter the space the cyclist needs? Could the passenger notice the warning and still arrest the movement in time? For a system that can delay release, try another press. Check the cyclist’s passage and the passenger’s ability to get out, including when the detection is wrong. Changing how the door moves can change the space to check. The same alert test can pass throughout ([§4.1](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1741---perform-the-move)).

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
- [ ] Each material consequence informs a named engineering choice. Could every existing test pass and still miss this effect? Where access matters, is it the result or the choice of how to obtain it that must be preserved?
- [ ] The claim about absence, coverage or joint effects has grounds at the stated scope. Could the change itself hide someone? If the design relies on a response, can those responsible act in time?
- [ ] The account states what can be done under remaining uncertainty, what further inquiry is warranted and what would reopen the choice.

### SYSE.17:8 - Common Failures and Repairs

These recurring failures hide a bearer, relation, claim status, or decision contribution:

| Failure | Repair |
| --- | --- |
| Only purchasers, owners, formal roles, or influential participants appear | Trace the proposed alternative or change outward and challenge the current boundary. |
| An affected-System claim is read as a project role | State the System and consequence; add a role or assignment only when that separate relation obtains. |
| A System is ignored because it cannot object | Discover bearers from possible consequences, whether or not they can object or are represented in project governance. |
| A diagram arrow becomes an actual relation | Identify the relation the arrow asserts and what would establish it for these systems at the time in question. For a delivery, match dispatch to receipt. For competition over a shared resource, check which uses drew on the same supply and whether one constrained the other. Keep predicted or unverified connections conditional. |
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

A design change can alter who gets to use the system, who else is affected and which of those effects a trial can reveal. Compare from before the change could select who or what appears in the evidence. A successful trial inside a changed boundary can miss the loss outside. Tracing the change gives us a place to test and, in the other direction, a condition on the design.

### SYSE.17:11 - SoTA and Source Use

**Whose use should change the design?** In §4.1, step 2, adapt [Microsoft’s counterfactual logging and separate unmodified control](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/) and its [comparison within and outside the selection](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/). In the Skype trial the modified version logged calls more reliably. In the [MSN trial](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/), interactions were recorded correctly but a bot filter excluded highly active users, reversing the apparent effect. Reuse adequate evidence and use [A.1.CSD §4.1](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd41---perform-the-move) to decide where further observation is worth its cost.

**When must we ask the people concerned?** Where needs, terms of use or agreement are open, reach beyond the engineering account. [Waymo’s plan for work with wheelchair users](https://waymo.com/community/articles/waymo-teams-up-with-the-northern-california-spinal-cord-injury-foundation-to/) includes the partner providing the vehicle and feedback during and after the journey. Adopt that reach in §4.1. [NASA §§4.1.1.2.1–4](https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/) also invite inquiry into affected parties and exceptional situations. We retain those questions without requiring a separate statement of requirements. Compare the effort of a fuller trial with what it could change. Participation alone gives no authority to represent others.

**Which effects count?** Adapt [Volden and Welde §§2.2–2.3](https://doi.org/10.1016/j.ijproman.2022.06.006): distinguish delivery, outcomes in use and wider effects. Keep conflicting valuations visible. The three public projects in [Williams et al.](https://doi.org/10.1080/09537287.2023.2256287) prompt us to revisit beneficiaries as uses evolve. From [Thabit, Sancino and Mora](https://doi.org/10.1111/puar.13877) adopt the distinction between representation and the distribution of benefits. These contributions inform steps 3 and 5. They supply neither a complete list nor a judgement on this design.

**Can protection rely on a warning?** Adapt Levenchuk’s *Systems Engineering* (R8, ch. 8, monitoring) in step 4. Test what can still happen after the signal. The two designs in [§5.3](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1753---whose-movement-does-an-exit-warning-protect) motivate different tests of that response. Neither description establishes the outcome for the passing cyclist.

**Where is access still possible?** For a shift without rotation, adopt [LaValle, *Planning Algorithms*, §4.3.2](https://www.lavalle.pl/planning/ch4.pdf#page=18). In §4.1.1 we use the forbidden positions to distinguish preserving a use from preserving a choice of routes. [NVIDIA’s cuRobo](https://nvlabs.github.io/curobo/v0.7.6/get_started/2c_world_collision.html) checks motion between poses and uses geometric approximations. Compare the saving from a simple enclosure with the placements it could needlessly exclude. Recheck coverage when the shape, load or motion changes.

### SYSE.17:12 - Relations

- [A.1.CSD §4.1](../../../sections/05-part-a---kernel-architecture-cluster/06-a-1-csd---discovering-systems-that-may-bear-consequences.md#a1csd41---perform-the-move) supplies discovery. Take the resulting condition on the configuration to [SYSE.2 §4.3](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). Check the effect of a changed selection rule on [service evidence](../../../sections/12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/18-f-12-evaluate-promise-fulfilment-from-work-evidence.md#f1261---what-can-we-still-establish-after-changing-which-cases-get-through).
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
