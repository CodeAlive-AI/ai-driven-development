## SYSE.11 - Integrate a System for One Bounded Use

> **Status:** Stable

### SYSE.11:0 - Use This When

Use this pattern to design the progression by which contributions will form a usable whole, to carry out that integration, or to assess the use an
actual engineered System can support. The commission determines the result to deliver. Integration is the broader engineering concern;
this pattern develops the bounded move from available contributions to a configuration that supports
one receiving use. It includes choosing the integration progression, correcting discovered incompatibilities
and assessing the resulting whole.

Begin with the use and what already exists. For a change, identify the existing System and its current configuration. For a first assembly, identify the existing constituents, the intended whole and the relations that must first obtain for that whole to exist. Use any applicable integration strategy or assessment already available. A strategy can supply the grouping, assembly and check order directly. A
current qualified result covering the same configuration and use can finish an assessment directly. If the order requires a new assembly, connection or witnessed run, establish which occurrence must be performed and what the authorized recipient can accept. A ready configuration can settle its own fitness in advance. For integration work still needed, choose a sufficient joint change, expose consequential interactions and assess the resulting System with evidence applicable to it.

A **proposed integration strategy** can finish a design commission when the receiving engineer can use its grouping, order and criteria to decide when to proceed, correct or stop.
For an assessment of use, the first useful result is a **bounded usability assessment** of the actual System in its configuration, with grounds, operating conditions, interval and any limits or needed fallback.
The changed System, the Work and transformations that produced its configuration, and this assessment remain
distinct. Permission and release are separately governed decisions.

Finish when that result answers the receiving question. If a further change or inquiry could improve a live
decision, use C.11.CRC when its finite contribution comparison is missing, then C.11 for the choice. A lack of
information about an optional feature does not by itself require further observation.

Use SYSE.14 for authorization or release, SYSE.4 for a load-bearing assurance claim, and Operations Management
for continuing queues, allocation or operating control. Specialist assembly, protection and test techniques
remain with the practices that qualify them; the integration strategy connects their results and conditions.

#### SYSE.11:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| increment | A project-relative name for an identified actual System under one resulting configuration, selected for a receiving use. The same System, the transformations that changed it, and configuration claims remain separately identified. |
| usable | A bounded claim that the System in this configuration supports one named use under declared conditions and evidence window. State benefit, assurance, permission, release, reliability or completeness separately when the decision needs them. |
| integration | Dated Work that establishes the relations needed by the intended configuration. A merge, assembly record, installation flag or interface description can supply evidence; the needed relations must obtain. |
| integration progression | The selected grouping and order of integration and checks, with the conditions for proceeding, correcting, revising the grouping or stopping. It can include concurrent Work and intermediate configurations that are useful for learning but not yet usable for the receiving purpose. |
| Work and transformation | An Agent performs dated Work by a Method. A transformation is the actual change of a continuing subject across time. Work can cause or participate in a transformation; the two occurrences remain distinct. |
| actual configuration | The decision-relevant constituents, obtaining relations and characteristic values of an identified System as it exists over an interval, as governed by SYSE.13. A configuration description carries claims about that configuration. |
| modernization | Continuing engineering of an existing System through separately identified bounded changes and resulting configurations. The System's reidentification rule decides whether it continued or another System began. |
| MVP or continuous engineering | Source-local cues. Recover whether MVP means, for example, a market probe, demonstrator or usable engineering configuration. For continuous, name the overlapping Work and actual changes intended by the source. |

### SYSE.11:1 - Problem Frame

Engineering Work often produces local completion before it produces a usable whole. A manufactured part can
match its drawing while failing an installed interface. Software can satisfy component-test conditions while, for
example, its controller interface, sensor relation, physical plant, operator procedure, or evidence basis remains
incompatible. A prototype can demonstrate one effect without supporting the configuration and operating envelope
needed by the next decision.

No one lifecycle or cadence governs all of these dependencies. Work on, for example, physical parts, software, evidence,
platforms, suppliers, configuration, and operation can overlap at different cadences. Engineers
identify the integration boundary, connect the contributing Work and transformations to it, and use observations
of the System to assess the bounded use. Make further observations when the assessment needs them.

### SYSE.11:2 - Problem

For a strategy, establish which interactions the planned progression must expose, when it must expose them and what result would justify the next step. To assess an actual increment for a decision, the responsible engineers need answers to the following questions.

1. Which existing System and configuration will change, or from which actual constituents will the first configuration of the intended whole be formed?
2. Which receiving use, operating conditions, affected Systems, and interval bound the result?
3. Which changes belong inside the increment—for example, physical, software, description, procedure, or
   interface changes—and which remain alternatives?
4. Which input results are needed—for example, results from realization, platform, constituent coordination,
   configuration, specialist, or authority Work—and were they available before the Work that relied on them?
5. Which Agents performed which dated Work by which Methods, and which actual transformations and relations
   obtained?
6. What integration and operating observations support usability, and what claims remain unsupported?
7. What fallback or stop applies, which separate assurance or release decisions are needed, and what later change could reopen the assessment?

Without these distinctions, *done* becomes a proxy for actuality. Engineers can ship incompatible parts,
overread a component test, confuse a release record with use, or keep adding features without producing a
configuration that anyone can use.

### SYSE.11:3 - Forces

- A small increment shortens feedback, while its use can depend on relations outside the changed parts.
- Software and descriptions may change quickly; Work involving, for example, procurement, fabrication, access,
  integration, and physical observations often changes more slowly.
- A local result can settle a whole-use question when the connection is established. Otherwise identify which interactions or external contributions still need support.
- Some changes are easy to reverse; others alter scarce equipment, permits, safety conditions, or independently
  governed Systems.
- Automated tools can help Agents assemble records, compare configurations, and run checks rapidly. Establish
  the governed use, acceptable loss, and authority boundary separately.
- The receiving use needs a supported System configuration while engineers preserve alternatives for future
  change.

### SYSE.11:4 - Solution

Work back from the receiving use to the relations that must hold together. Use a suitable integration strategy or choose a feasible progression that can expose consequential incompatibilities before they become more costly to correct.
For a commission to design the progression, show why the proposed grouping, order and transition criteria serve the receiving use. That strategy can be delivered before assembly.
When the commission includes integration, establish the remaining relations and correct discrepancies. For an assessment of the resulting configuration, use the evidence already adequate for its intended use and obtain what is missing.

#### SYSE.11:4.1 - Perform the Move

For a strategy, use the design operation in :4.1.1 and supply the conditions and decisions the integration team will need. For an assessment, use sufficient evidence of the configuration and its intended use. It can settle the question before any new integration. Apply the steps concerning assembly, change or a witnessed test when the commission includes that work or the decision still needs it.


1. **Name the System and use.** For a continuing System, identify its starting configuration. For a first assembly, identify the actual constituents, intended System and the conditions under which they first constitute it. On completion, establish that the required relations obtained in that assembly. Bound the receiving use, affected Systems, operating conditions, interval, behaviour and deciding Agent. A demonstrated episode supports a claim about later use only with grounds for that extension.
2. **Recover a sufficient strategy or construct the missing connection.** When a specialist plan is available, check
   that it covers the same starting state, intended configuration, interactions and use. Follow it where it is adequate.
   Where the grouping or progression remains unsupported, use :4.1.1 to connect the needed behavior to the joint
   change, intermediate configurations, integration Work and checks.
3. **Establish the inputs before relying on them.** Use realization, platform, coordination, configuration and specialist results within their supported scope. If an input concerns a different configuration, show what connects the pertinent interface, load or other property to this use. Retain a missing consequential connection as a blocker or use another qualified source. A result obtained later was unavailable to the earlier
   decision. Resolve conflicting demands on shared equipment, access or the same performers before scheduling both uses.
4. **Prepare the next integration and its test of progress.** Name the actual items, relations and starting
   conditions, available means, expected behavior, unacceptable result, stop and practical fallback. Select the
   specialist procedure and observations that can distinguish a successful integration from a consequential
   mismatch. Reuse sufficient existing evidence; a planned check alone establishes nothing about the result.
5. **Perform Work and identify actual change.** Keep the performing Agents, dated Work, enacted Methods and
   results traceable to the relevant subjects. Identify the actual transformations and resulting configuration
   separately from Work records and descriptions.
6. **Check the interaction and act on the result.** Use :4.1.2 to proceed, correct and reintegrate, revise the
   progression or stop. Carry an intermediate result forward only within its demonstrated or otherwise
   justified scope. Perform the remaining whole-use observation when the assessment needs it.
7. **Construct the usability assessment.** Use SYSE.10:4.1 steps 6–8 and SYSE.10:4.1.1 for a missing trial-to-use
   inference or join between results; :4.1.3 below identifies its inputs here. Return the supported use, limits,
   any unsupported claims, fallback and condition for reconsideration. Obtain separately governed assurance,
   permission, release or specialist results when the receiving decision needs them.
8. **Choose later work only when it can matter.** A repair needed for the current integration returns through
   step 6. A further modernization or inquiry is a separate choice. Use C.11.CRC when the finite contribution of
   realizable alternatives is unclear, and C.11 to compare that contribution with cost, delay and reversibility.
   Select optional further observation only when a feasible result could change the live choice or its warranted use.
   Otherwise finish with the current assessment.

Fabrication, software integration, preparation of the trial environment and assessment construction may overlap.
Reliance requires the particular input to be established before the Work or decision that uses it.

##### SYSE.11:4.1.1 - Choose the Joint Change and Integration Progression

**Derive the boundary from the behavior.** Follow the needed behavior through the available architecture and interaction account. What receives the demand, what acts, what does it act on, and what feedback or external participation makes the result possible? Locate where a proposed change invalidates an existing relation or assumption.

For example, a controller change can call for a new sensor mapping and an amended operating procedure even when neither is listed as a feature. An additional diagnostic sensor can stay outside the change if the existing protection and evidence suffice for this use. Retain unchanged contributions on their applicable grounds. Check that the proposed combination covers every interaction needed for the intended behavior.

If the behavior or an essential interaction is unknown, return that concrete question to the responsible
design or specialist work. SYSE.3 can develop an unsupported realization branch; it does not turn an unknown
interaction into a feasible integration merely by placing it in a WorkPlan. An unavailable required item
prevents the dependent step, but may leave independent preparation or a useful partial integration possible.
Keep the partial result's purpose explicit.

**Choose what to bring together first.** Look for an interaction whose failure would defeat the use or make
later rework costly. Select an available configuration sufficient to exercise that interaction meaningfully. Allow for availability, total preparation time and the cost of delaying other checks. It may be an actual subset, an existing test rig with a qualified substitute, or the whole System.
Identify the behavior the substitute can reproduce. For example, a controller rig can expose reversed signal polarity while leaving hydraulic loading untested. Where that matters in use, obtain the missing result from an applicable assessment or plan a check that can establish it.

Compare feasible progressions where the choice matters. One whole assembly can avoid the expense of substitutes
and repeated setup when the few interactions are already well understood. Integration by functional subsets
can expose an uncertain interaction sooner and allow independent Work to continue, but needs suitable tools,
interfaces between subsets and a final check of their joint behavior. Adding items as they arrive can shorten
waiting, yet lose that advantage if it hides the critical interaction or repeatedly dismantles scarce equipment.
Use the architecture, expected fault localization, availability, safe access, total setup and correction burden,
and the receiving deadline to choose.

**Can the team still recover if the next check fails?** What service must continue during the change? If an interruption is agreed, when must service resume and at what capacity? For each stage where the answer could differ, check what the partly changed system can still do, what could take over and for how long. A change can remove the means of restoring the previous configuration.

Work back from the time service is needed. Allow for the time to decide, mobilize, switch and check the fallback. If other teams could need the same support at that time, use `SYSE.12:4.1` to establish how much work the provider would have to complete before service resumes. From the proposed sequence, find when the deciding Agent would learn enough to proceed or switch (see `SYSE.18:4.1.4` for independently governed systems). What if the expected report never arrives? Agree who can initiate recovery and on what evidence or at what time. If the decision would come too late, bring the check forward, secure other coverage, change the order or defer the affected work.

If a check or its meaning changes, [find where the team can resume the integration plan](43-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20417---change-a-system-in-service-when-the-grounds-for-the-next-step-change). A new preparation may let you keep the transfer sequence. Can you still restore service if the operator calls for it during that preparation?

**Connect each step to the next.** For each consequential intermediate configuration, explain what it lets the
engineers learn or perform, what counts as sufficient progress, and which later operation uses that result.
Include the enabling means and any external commitments on which that step depends. Identify which interactions the check actually covered. For example, a software check can leave the installed wiring untested. Reuse a check result while its grounds hold. If integration can invalidate it, establish whether the new configuration meets the affected criterion. Repeat the check if it can settle the question at justified cost. Perform any separately agreed check on its terms, for example before the customer’s witness.

The resulting strategy needs only enough detail to guide the actual Work and justify its progression. When
an existing strategy already makes these choices adequately, use it directly. When a delivery delay, changed
interface or new operating condition defeats its rationale, revise the affected grouping or order before
continuing; the calendar alone cannot authorize the next step.

##### SYSE.11:4.1.2 - Correct a Discrepancy and Establish Progress

Compare the observed interaction with the expected behavior under the identified configuration and test
conditions. If they agree, establish the progression condition and continue. If they disagree, contain the
affected operation using its qualified stop or fallback and preserve the observation that distinguishes the
failure. Keep independent successful results available.

Work along the interaction from a known input. Where do the accounts first differ? Check what is installed and connected, what each party takes the signal or material to mean, and how the test produced the observation. Before changing the equipment, ask what else could produce the discrepancy. Where would the explanations predict different observations? Check there or seek a specialist diagnosis. An incorrect description calls for correcting the account and revisiting the decisions that used it (`SYSE.7`, `SYSE.19`). A faulty test calls for a valid check. Repair the interaction where the observations establish an incompatibility. Several repairs can be necessary.

Give the responsible engineering practice the demonstrated discrepancy and the behavior to restore. For example, correcting a mapping can be local, while a newly discovered pressure interaction can call for redesign and fabrication. Identify the resulting configuration. What does the correction change about the grounds for the earlier findings? Establish that the corrected interaction works and revisit the other findings that depend on the change. Repeat a check when the decision still needs it or the governing procedure or agreement calls for it. Use applicable evidence for the rest.


Proceed when the corrected interaction meets the next step's condition and no unresolved discrepancy can
defeat that reliance. If correction is infeasible in the available
window, reconsider the boundary, substitute or fallback under its own supported use, or stop. Repeated fixes
that expose the same unmodelled interaction reopen the architecture or strategy, rather than just adding
another repetition of the same test.

##### SYSE.11:4.1.3 - Turn Integration Evidence into a Bounded Use Assessment

Start with what the system has to do in use. For each part of that performance, what did the team observe in the actual configuration, and what lets the engineer extend that finding to the proposed use? Apply SYSE.10 to the observations and the relevant specialist results. A result that already covers the whole use may settle the question.

When combining results, try to find a case in which all the observations hold but the use fails. For example, a controller can pass a test on a rig while the wiring at the pumping station differs from the wiring on the rig. Inspect the installed connections or test the interaction there. Even when the station passes its trial, a service it relied on may be unavailable at the next event. Establish how the operator will confirm availability. In each case identify the premise that still needs support. Check that the evidence for the separate contributions applies together to the same configuration and operating conditions for as long as the user needs them.

Give the recipient the supported use and describe any restriction. If the proposed use remains open, identify what would settle it. If the evidence establishes a failure, give the affected behavior and the circumstances in which it failed. When a premise changes, reconsider the conclusions that depended on it and retain independent findings. Use SYSE.4 for a separate assurance claim.

#### SYSE.11:4.2 - Record the Result

Use the existing configuration, integration and assessment records where they already carry the needed
content. Use the rows that support the commissioned result. A strategy prepared before integration can identify proposed configurations, transition criteria and evidence to obtain. A conclusion about an achieved change depends on the configuration and work that actually occurred.

| Content | What the receiving engineer needs |
| --- | --- |
| System and use | Starting configuration or constituents and first-assembly criteria, intended receiving use, affected Systems and conditions. For an assessment of achieved usability, identify the resulting System and configuration, relevant interval and deciding Agent. |
| Boundary and progression | Why the changes belong together, which intermediate configurations are required, when to proceed or stop, and which fallback is available or was used. |
| Supplied inputs | Results relied on, their applicability and evidence windows, and any unresolved blocker or qualified substitute. |
| Work and actual change, when at issue | Dated Work, Agents, Methods, subjects, results, transformations and obtaining relations, including discrepancies, corrections and their resulting configurations. |
| Usability | What each observation or qualified result supports, the consequential inference to the use claim, limits, any unsupported claims and conditions for reconsideration. |
| Separate decisions | Any assurance, permission, release or specialist decisions that remain to be made for the receiving use. |
| Later work, when selected | The separate comparison and choice, attainable contribution, burden, alternatives and reopen condition. No later-work record is required when the assessment completes the current question. |

#### SYSE.11:4.3 - What Changes in Practice

Engineers choose integration Work to expose the interactions that determine whole-System use. They can explain
what a partial result permits, what needs repair after a mismatch, and whether the final evidence supports
the selected use. Sufficient existing strategies and assessments remain usable directly. Finishing the
increment does not depend on starting another modernization.

### SYSE.11:5 - Worked Case: A Flood-Pump Station for Bounded Emergency Discharge

This example illustrates how to choose an integration sequence and judge which uses a trial can support. The case stipulates the specialist procedures and their results. The numerical values belong to this example.

#### SYSE.11:5.1 - The Use Determines What Must Change Together

A municipal flood-pump station operates in C18. For the next flood-risk month, engineers are asked whether an
updated configuration can discharge at least 0.75 m³/s during an attended emergency episode lasting no more than
30 minutes, within the specified inlet-level, head, power and fluid envelope E. Correct response to the pressure
signal and the station's stop function are also required. The request for a month of readiness must distinguish
conditional fitness for an episode from a guarantee of availability throughout that month.

The new discharge manifold changes the hydraulic resistance. The selected controller package supplies the
corresponding operating settings, and its pressure-input mapping must match the installed transmitter. Those
three changes belong together: retaining the old settings or an incompatible mapping would defeat the hydraulic
qualification for the new manifold. The operator's existing procedure receives the changed configuration and
limits. The proposed bearing-temperature sensor remains outside: existing qualified protection and maintenance
conditions already cover this bounded duty, and no required behavior currently depends on the added sensor.

The engineers recover the realization arrangement, integration platform readiness, temporary collector-buffer
commitment and current configuration basis. An earlier unsupported fixture-and-weld branch has been resolved
through feasibility Work: a fixture design and current toolmaking/welding capability now support the chosen
fabrication Method. The fixture and manifold have yet to be made. Platform evidence is available
before the controller trial; later participation will supply its own observations.

The station remains the same actual System under its reidentification rule: its stable boundary, foundation and
pump train continue. C19 names the resulting configuration, not another System or the description of the change.
Restoring C18 remains feasible with the retained manifold, settings and a qualified four-hour reinstatement
procedure. It restores only C18's previously supported lower-duty use; it neither instantly undoes C19 nor meets
the new minimum discharge of 0.75 m³/s. An urgent need outside either supported use requires a separate municipal response.

#### SYSE.11:5.2 - Expose the Interaction Before the Scarce Station Window

The manifold needs two days of fabrication; the controller, input hardware and existing qualified integration
rig are available now. The station has one planned outage window. The engineers compare two strategies.
Waiting and testing everything only after assembly would avoid a rig setup, but a signal incompatibility found
then would consume the scarce outage and could require reinstatement. An early pressure-input/controller/drive
check costs half a day on the existing rig and can distinguish that incompatibility while fabrication continues.
They choose the early rig check. A new full hydraulic simulator would add cost. The planned station trial and
available hydraulic qualification can address the remaining hydraulic questions.

**Example of finding the latest time to act.** Suppose the municipality covers the interruption for ten hours. By the end of that window, the station has to resume at least its former duty. Assume the team can restore C18 from each planned intermediate configuration in four hours, including checks and clearance for that duty. The old equipment and crew remain available. From the moment the agreed signal or deadline calls for reinstatement, allow up to half an hour for the operator to call and the crew to start work. The crew must therefore start restoring C18 by hour six, and the operator must know by hour five and a half whether to call them. Even a check that finishes at hour six can come too late.

The team can do the rig check during fabrication. Suppose this leaves time for installation, on-site checks, the trial and a release decision to reach the operator by hour five. The operator has authority to order reinstatement. The operator and crew agree to start the return if C19 fails during the trial or if clearance for the required service has not reached the operator by hour five and a half. At either trigger the operator calls the crew, which starts work within the half hour already allowed. If the municipality needs the higher discharge by hour ten, restoring C18 would leave that need unmet. The team would have to arrange other provision or reconsider the changeover.

| Progression | Work, useful result and condition for continuing |
| --- | --- |
| Fabricate the manifold and fixture while checking the controller interaction. | The fabrication team produces and inspects the physical assembly by its qualified Method. The controls team uses the actual input hardware, selected software and drive interface on the existing rig, with a qualified pressure-signal source. Independent results can proceed concurrently. |
| Resolve the signal discrepancy on the rig. | An increasing test input produces a decreasing pressure indication and the wrong control response. The controls team pauses the dependent activation. Is the input already reversed when it reaches the conversion, or does the conversion reverse it? The team checks the source against the transmitter convention. The raw reading rises as expected but the converted value falls. The team corrects the reversed mapping and repeats the range, direction and stop checks it could affect. All three meet the rig procedure's criteria. |
| Establish the installed configuration. | After fabrication acceptance, the team installs the manifold and corrected controller/mapping. Inspection confirms the hydraulic geometry used by the qualification; an installed signal check confirms the actual transmitter, wiring and mapping. The rig result alone would not cover that wiring. The independent station stop check also passes. |
| Exercise the whole station in the bounded trial. | The municipality makes the temporary buffer available, the operator enacts the applicable procedure, and the engineering team observes discharge and control behavior in C19. The trial result and qualified extension in :5.3 support the assessment. |

Each device could have passed its own test using its own signal convention. The comparison at the interface locates the error in the conversion. The team changes the mapping in the package to be installed. At the time of the rig correction the station is still in C18. The manifold geometry is unaffected. A hydraulic mismatch could instead send the team back to design or fabrication. The fabrication and controls teams record what each did and when. Follow the physical changes separately, from welding and cooling the manifold through any rework to the conversion of the station from C18 to C19.

Correct range, direction and stop response permit the subsequent
installed check, which then permits the whole-use trial under its own conditions. If the manifold arrives
late, the rig result remains useful for its tested
configuration, but neither C19 nor emergency-discharge fitness has thereby been established. The team revises
the outage plan instead of treating software completion as permission to proceed.

#### SYSE.11:5.3 - Explain the Trial-to-Use Inference

The whole-station trial lasts 30 minutes at the reference condition in E. Its lowest indicated discharge is 0.82 m³/s. With a qualified bound of 0.02 m³/s covering measurement error and any dips between readings, the lower bound for the trial is 0.80 m³/s. The team also confirms the pressure response and independent stop in the installed configuration. To assess an episode later in the month the engineers now need grounds for extending all three findings.

The available specialist result H19 supplies the missing hydraulic extension. For this installed geometry,
controller settings and correct pressure mapping, it bounds the reduction from the trial's lower flow bound
to any permitted episode in E at 0.03 m³/s. Its qualified scope includes the pump's allowed service condition
and the stated one-month application window, with a current pre-use condition check and confirmation of the
buffer relation. It includes the relevant interaction and model uncertainty; the trial's measurement bound is
handled separately. How those hydraulic and service bounds were established remains the specialist's work,
not a number inferred from the short trial. If H19 is unavailable or does not cover these conditions, that
extension remains unsupported.

Following SYSE.10:4.1.1, the engineers ask how much flow the station could lose from the trial lower bound and still meet 0.75 m³/s. The difference is 0.05 m³/s. The engineers compare the installed geometry, controller settings and signal mapping with those covered by H19. All three match. With the service condition and buffer confirmed, H19 allows a reduction of at most 0.03 m³/s. The resulting bound is 0.80 − 0.03 = 0.77 m³/s, a margin of 0.02 m³/s.

What about control and stopping? Assume the controls specialists have separately qualified the pressure response and independent stop for C19 over E for that month, subject to the same service checks. Inspection identifies the control and stop arrangements they qualified, and the installed checks confirm that both respond as expected at the reference condition. If the specialists had checked only the reference condition, the engineers would still have to establish how control and stopping work over the rest of E before recommending the station for that range.

Together the results support **an attended episode of at most 30 minutes in E during the named month, in unchanged C19, with its qualified service condition and buffer participation confirmed before use**. The municipal decision-maker can now judge fitness for such an episode. Readiness for every event that month also depends on station, power and buffer availability throughout the period. That question remains open. Greater head, longer operation and all-season reliability fall outside the assessment. Use SYSE.14 for the separate release decision and identify who can authorize operation.

#### SYSE.11:5.4 - Change One Premise and Keep the Surviving Result

Suppose the buffer operator exercises an agreed right to end the commitment for the rest of the month. The municipality loses the basis for counting on that commitment when planning. A report that the buffer is out of service changes the operating decision even if the duty to supply it continues. In either case the test observations, corrected mapping, installed configuration, controls qualification and H19 remain applicable within their stated limits.

The engineers withdraw the recommendation to count on C19 under the former arrangement. For planning, establish a dependable replacement arrangement. Before each use, confirm that the buffer will actually participate as qualified. Repeating the trial with the buffer present today would answer the earlier performance question again. A different discharge route calls for checking its hydraulic conditions. Returning to C18 takes the reinstatement work described in :5.1 and restores only the lower duty.

For the original completed integration, no extra load-window observation is selected merely because the
bearing-sensor option lacks evidence. Another run in E would not qualify that sensor's placement or maintenance,
and H19 already supplies the required flow extension. With no live challenge to that basis, repeating it
does not justify another buffer reservation for the current choice. The engineers finish with the supported
C19 assessment and its limits. A later proposal for longer duty, a changed service condition or a credible sensor alternative can
create a new choice; then C.11 compares a feasible inquiry's decision effect with its burden. The later buffer
withdrawal creates a concrete coordination problem, not a generic obligation to collect more pump data.

**Countercase.** A document bundle is approved while no actual configuration, integration Work or supporting
use evidence exists. Identify the missing contribution; approval alone does not produce a usable increment.

### SYSE.11:6 - Bias Annotation

A passed gate or successful software build can be mistaken for evidence of whole-System use. Recover what
its underlying checks establish. Supply any missing interaction or applicability grounds needed for the receiving use. Conversely,
waiting for a complete physical assembly can postpone feedback that an available subset could already provide.
Choose the integration boundary from the useful evidence and its total burden.

Institutional status and labels supplied by, for example, vendors, tools, or standards can support particular
claims, but they do not establish actual integration or use. Automation can support bounded Work and checks; the
receiving Agent selects the use and any authority relation remains separately supported.

### SYSE.11:7 - Conformance Checklist

- [ ] The proposed strategy identifies its starting conditions, constituents, receiving use and criteria for forming or changing the whole. A claim about achieved usability identifies the actual resulting System and configuration for the named use, conditions, interval and deciding Agent.
- [ ] Where integration is required, the needed behavior and interactions justify the proposed joint change and progression. An existing strategy can supply those grounds.
- [ ] Inputs apply to the receiving subjects, uses and evidence windows directly or on a justified correspondence, and were available before the Work or decisions that relied on them.
- [ ] A commissioned assembly, change or witnessed operation is accounted for under its acceptance terms. Where integration or correction was needed, evidence of the actual change establishes what the next step can rely on. An existing result can complete a separate assessment within its scope.
- [ ] Work, transformation, actual configuration and the claims in its description remain distinguishable.
- [ ] Where a progression is proposed, can the engineer tell when to proceed, correct a mismatch or stop, and what observation would distinguish a faulty test or description from a faulty interaction? For a conclusion about use, what supports each part of the promised behavior over the stated range and period, and what makes those results applicable together? Use a sufficient direct result or the reasoning in SYSE.10.
- [ ] If the recipient relies on a fallback, which service can it sustain? Who can authorize the switch? What triggers action if no report arrives? Can the participants recognize the need and complete recovery in time from each relevant intermediate configuration? Unresolved discrepancies or unsupported claims that affect the decision have a concrete stop or return.
- [ ] Separately governed assurance, permission, release and specialist decisions retain their own grounds.
- [ ] If later modernization or inquiry is selected, its separate comparison and choice justify the attainable contribution and burden. Otherwise the current result can finish.
- [ ] Reopen conditions identify the configuration, use, evidence or relation whose change matters.

### SYSE.11:8 - Common Failures and Repairs

| Failure | Repair |
| --- | --- |
| Treat a sprint, merge, release or document bundle as the increment | Identify the actual System, resulting configuration and grounds for its use. |
| Assemble everything before exposing a consequential uncertain interaction | Compare a useful early subset with the whole-assembly strategy, including substitutes, setup, correction burden and the receiving deadline. |
| Correct the visible symptom and continue without establishing the new interaction | Diagnose the discrepancy, identify the changed configuration, and recheck the failed interaction and the other results whose premises changed. |
| Infer whole-System usability from a component test | Establish the part–whole correspondence and missing joint evidence through the integration and assessment Methods. |
| Treat platform availability as participation | Keep pre-use capability and condition claims distinct from actual provision or participation Work and its later evidence. |
| Put every change into one cadence | Preserve independent physical, software and operating Work while enforcing the actual dependencies at integration. |
| Treat modernization as feature accumulation | Compare what a feasible change contributes to the receiving use, including repair, rollback and keeping the current configuration. |
| Order another trial because a field is empty | Check whether that run is due. For an optional run, weigh what it can establish for the decision against its cost. |
| Treat a decision record as actual change | Keep the decision and its result separate from later Work and transformation. |

### SYSE.11:9 - Consequences

An early interaction check can expose a repair while independent Work continues. Intermediate configurations
also cost setup, qualification and repeated checks; they are worthwhile when that burden is justified by what
they reveal or make possible. A sufficient existing strategy can avoid new planning, and a simple well-understood
assembly may need no intermediate rig. The assessment preserves which use has support when a configuration or
external relation changes. These are conditional engineering gains, not a measured universal reduction in time
or failure rate.

### SYSE.11:10 - Rationale

An engineered System changes through actual Work and transformations. A bounded increment can expose compatibility
and use evidence before a larger commitment. Apply the reidentification rule to decide whether modernization
continues the same System. Use evidence from each change in subsequent engineering decisions.

### SYSE.11:11 - SoTA and Source Use

**How can the available parts and local results support an assessment of the resulting System for its intended use and conditions?**
A specialist may already have supplied a suitable integration strategy and assessment. Where a consequential interaction remains
unestablished, determine how to integrate and check it.

The selected line combines use-driven integration progression with explicit assessment of the resulting
whole. It adopts established interaction engineering rather than deriving a strategy from the vocabulary of
Work or evidence alone. NASA's Product Integration and SEBoK's System Integration are substantive candidates
for this work: they develop the choice and execution of an integration strategy. DORA's CI/CD line is a serious
alternative for software changes, with a potentially reusable rapid-feedback contribution in mixed systems.
The conditional choices below compare those complete arrangements under the same available inputs.

| Situation and receiving question | Selected complete arrangement and serious alternative | Consequence and accepted burden |
| --- | --- | --- |
| An established domain strategy and its qualified assessment already cover this configuration, use and interval. What remains to obtain the result? | Use those results directly for the assessment and perform any assembly or fresh trial separately ordered. The alternative is to reconstruct a separate SYSE.11 plan and repeat observations. | No missing engineering contribution justifies the latter. Sections :0 and :4.1 preserve the direct path; extra documentation or trials would add burden without answering another question. The source's terminology need not be replaced to use a sufficient result. |
| The pump's fabrication plan and local controller checks exist, but the installed interaction and whole-use inference do not. How should the team use its one outage window? | Adapt the specialist integration-strategy line: check the available control interaction while fabrication proceeds, establish installed correspondence, then assess the whole trial using H19. The competent alternative is one planned whole-station assembly and trial, with the same protection, diagnostic capability, qualified assessment and restoration provision. | The latter saves the half-day rig setup and avoids substitute-to-installation transfer. Here it leaves a consequential uncertain signal interaction to the scarce outage. The selected arrangement accepts the setup and correspondence check to expose that fault earlier; :4.1.1–:4.1.3 and :5.2–:5.4 develop the decision, correction and inference. If the uncertainty is already resolved, or the rig cannot represent it, the extra stage loses this reason. |
| A software change has a qualified automated integration and acceptance environment that represents the receiving use. How can small changes remain usable? | Use the established CI/CD arrangement, its feedback and restoration practices, and the applicable release decision. For a mixed physical change, retain that software contribution and supply the remaining physical integration and whole-use grounds. | Rebuilding a separate physical-style progression adds no value to the covered software use. Conversely, software deployability alone leaves the pump's hydraulic and external-buffer premises unanswered. The added physical Work follows those particular gaps, not a claim that CI/CD is merely a merge or demands deployment of every change. |

The source choices have bounded roles:

- **Adopt and adapt:** [NASA, Product Integration, §5.2.1.2](https://www.nasa.gov/reference/5-2-product-integration/)
  supplies preparation, assembly/activation order, enabling means, interface checks and revision when delivery
  conditions change. It supports the construction in :4.1.1–:4.1.2. Its programme documentation and lifecycle
  organization are not mandatory outputs of this bounded pattern.
- **Adopt and adapt:** [SEBoK, System Integration, Integration Strategy and Process Approach](https://sebokwiki.org/wiki/System_Integration)
  supplies intermediate aggregates, strategy alternatives and their risk, availability and test burdens.
  Its distinction between developmental integration and production assembly remains source-local. SYSE.11
  instead follows the named actual System and receiving use, including a modification in operation; the
  qualified assembly and design practices supply their own Methods.
- **Adopt within software scope; adapt the feedback contribution where correspondence holds:**
  [DORA, Continuous integration](https://dora.dev/capabilities/continuous-integration/) connects small integrated
  changes with rapid tests and prompt repair or reversion after failure.
  [Continuous delivery](https://dora.dev/capabilities/continuous-delivery/) develops deployability on demand,
  supported by technical, organizational and architectural capabilities. It is distinct from deploying every
  change. Reject transferring a software cadence or automated test's coverage to unrepresented physical use.
- **Adopt the concurrent and iterative application principle:**
  [SEBoK, Applying the Systems Approach, Application Principles](https://sebokwiki.org/wiki/Applying_the_Systems_Approach#Application_Principles)
  supports concurrent, iterative and evolutionary work. Its lifecycle presentation does not establish a fixed
  serial order of execution. Section :4.1 preserves overlap while making particular reliance
  dependencies explicit.

The construction here connects the selected integration results to SYSE.10's ordinary assessment and,
only when another choice is live, to C.11. The worked margin and changed buffer premise show the bounded
consequence of that connection. They do not establish empirical superiority over a competent professional
integration programme. Every arrangement depends on qualified domain models, equipment and tests where the use requires them. Include the cost of obtaining the
qualification it needs.

Reopen the comparison when a qualified existing strategy covers a previously missing interaction, an earlier
check fails to represent the installed relation, the cost or timing of intermediate integration changes, or a
different use invalidates the assessment's extension. A demonstrated lower-burden arrangement preserving the
same useful result also changes the selection. A newer source or a faster tool alone does not.

### SYSE.11:12 - Relations

- A compatible `SYSE.3` result supplies only the realization arrangement needed by this increment. Every relied-
  on unsupported branch must be closed, replaced by a qualified result, or retained as a blocker before Work
  uses it.
- A compatible `SYSE.12` result supplies pre-use platform capability and condition claims. Evidence produced by
  later participation or provision Work was not available to support the earlier decision.
- A compatible `SYSE.18` decision identifies the selected constituent arrangement and any unresolved
  dependencies. Rely on an obtaining commitment or observed coordination only when the accompanying evidence
  supports that claim; the decision alone supplies neither. `SYSE.13` supplies configuration and effectivity
  claims for the same Systems and use. Constituent outputs and the receiving Agent's authority need their own basis.
- `A.15.1`, `A.2.1`, and `A.3.1` distinguish Work, assignment, and enacted Method. `A.3.4` distinguishes actual
  transformations, and `A.15.PROD` governs claimed result production.
- `C.11.CRC` constructs a finite contribution comparison when a proposed change's contribution relative to the
  current configuration is not already explicit. `C.11` governs the next choice. Neither result is the later Work
  or transformation.
- SYSE.10:4.1 steps 6–8 and SYSE.10:4.1.1 supply the ordinary assessment inference and combination of results.
  The referenced instructions in SYSE.4:4.4 and SYSE.4:4.6 can be used without importing the separate assurance activities.
- A bounded usability assessment can inform SYSE.4 within its supported use and evidence window. Use SYSE.14 for release and
  evidence continuity under the authority assigned to those decisions.
- Operations, Maintenance, Platform Engineering, safety, security, law, governance, finance and other practices supply the specialist Methods. Establish who holds any decision on which the engineering result depends.

### SYSE.11:End
