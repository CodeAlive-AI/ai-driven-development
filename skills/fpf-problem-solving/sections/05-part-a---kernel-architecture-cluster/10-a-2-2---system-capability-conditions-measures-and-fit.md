## A.2.2 - System Capability: Conditions, Measures and Fit
> **Status:** Stable

Capability is a System's ability to perform a work family or produce a result class under stated conditions, to a stated criterion of performance. Give attained bounds when the criterion calls for a measure.

**Use this when** planning, promising or admitting work requires a justified answer to “can this holder do what is needed here?” The holder may be a person, team, machine, deployed software System, organization or composite cell. Identify that System independently under A.1, then state its qualified ability. The claim needs no separate capability individual.

**Primary EntityOfConcern.** The holder System whose ability is being asserted. A capability statement that needs an identified account is an episteme under C.2.1; its subject is the holder, and its claims state what that holder can do. Actual ability, the assertion, its support, current qualification and fit to a receiving demand remain distinguishable.

**Working reader.** A practitioner deciding whether a holder can meet a Work, Method-step, service-promise or architecture need.

**First useful move.** Follow the recipient’s intended use to the result it depends on. Include any separately promised work. Identify which decisions or operations fall to the holder being assessed. Compare what the holder has been shown able to do with the work and standard of performance needed in the proposed setting. Count on help only where it will be available and permitted. An existing assessment may already establish the holder’s ability in that setting. To assign several contributions, establish how they can be supplied together alongside work already promised. Section 2.1 distinguishes what the holder can do with help from what the helper supplies.

**What goes wrong if missed.** A practitioner may infer ability from an assignment, a MethodDescription, one successful run or a promise. An expired report can change reliance on the assessment while the holder retains its ability. Individually capable holders can depend on the same help at the same time.

**What this buys.** Planning can separate ability from its warrant and fit: change the demand without inventing a new capability, or reopen an actual ability claim when the holder's configuration changes. Independently required authority, assignment state, Method-side conditions and assurance remain separate receiving checks.

**Not this pattern when.**

- If the current claim is which admitted System is assigned to an exact local system-role kind, use `A.2.1`.
- If the current claim is whether that assignment is in an enactable state, use `A.2.5`.
- If the current claim is a local system-role kind, its classification, description, designation, exact assignment, relation structure, or bundle, use `A.2`, `A.2.1`, `F.4`, `F.18`, or `A.2.7` for that object.
- If the current claim is a way of doing, use `A.3.1`; if it is an episteme describing that way, use `A.3.2`.
- If the current claim is dated performed work or planned work, use `A.15`, `A.15.1`, or `A.15.2`.
- If the current claim is a promise to others, use the promise-content and commitment patterns.
- If the current claim is evidence, source, status, assurance, publication, or description use of an episteme, use the direct episteme-use pattern. Do not make the episteme a capability holder.
- If the current claim is one measured aspect with a declared scale, use `U.Characteristic` as defined in `A.17`, the Scale in `A.18` and the measurement in `C.16`. Use `C.16.P` for wording that still obscures these distinctions.
- If the current claim is a composite quality family such as availability, resilience, security, or maintainability, use `C.25` Q-Bundle.
- If the current claim is an architecture-characteristic starter head, project criteria row, architecture eval reading, or architecture-description concern, use `C.32.HCS`, `C.32.ACS`, `C.32.ACE`, or `C.30` as applicable.

### A.2.2:1 - Problem Frame

These ordinary sentences make different claims about welding:

- "The welding robot is the welder on this line."
- "The welding robot can weld seam type W at 12 seams per minute."
- "The welding procedure says how to weld seam type W."
- "The robot welded batch B at 10:20."
- "The supplier promises 12 seams per minute."

Only the second sentence asserts the robot's ability. Its holder, work family, conditions and measure bounds must be recoverable before the claim can be compared with a demand. The assertion still needs support for the receiving use. The others may state a local system-role assignment, MethodDescription, performed Work, or promise content. A planner who overlooks these distinctions can make the following mistakes.

1. **System-role assignment becomes fake ability.** “Assigned as verifier” is treated as “able to verify”.
2. **Method description becomes fake ability.** A recipe or algorithm is treated as sufficient evidence of the holder's ability.
3. **Past work becomes fake ability.** One successful work occurrence is treated as stable capacity.
4. **Promise content becomes fake ability.** A service promise hides the real system envelope and measured bounds.
5. **Description becomes fake holder.** A standard, report, model card, or dashboard is said to "have capability" because it is useful in a capability argument.
6. **Unbounded ability becomes unreviewable.** "Can machine titanium" does not name conditions, measures, version, calibration, or currentness.

### A.2.2:2 - Qualified Ability and Its Use Basis

The positive claim is that a named holder can perform the named work or produce the named result under the stated conditions and declared criterion of performance. If its truth depends on time, include that time in the claim. A reference to the holder identifies its subject; the other values qualify the proposition rather than identify another individual.

Use these values when the receiving comparison needs them:

| Value | Contribution |
|---|---|
| `capabilityHolderRef` | The independently admitted `U.System` whose ability is claimed. |
| `WorkFamilyOrResultClassRef` | What the holder can do or produce. A particular Method or independently admitted MethodDescription may constrain this claim when the use requires it. |
| `CapabilityEnvelope` | The inputs, environment, resources, configuration, version, calibration state, staffing and other conditions under which the ability is claimed. Its set-valued work-condition basis is `U.WorkScope` under A.2.6. |
| `CapabilityMeasureSet` | The claimed attainment on the criteria used for the holder. Give the success predicate or grade and, for a quantitative criterion, the bounds, units, scale and tolerances. Compare this with the performance the recipient requires. A Characteristic, Q-Bundle slot or architecture criterion can supply a measure. |
| Capability statement | An assertion of that proposition; use a C.2.1 episteme when the account itself needs identity. Recording it does not make it true. |
| Evidence and source-use relations | The tests, prior work, simulations, standards or other sources that warrant the assertion or constrain its use under their direct governors. |
| Qualification policy and currentness assessment | The rule for relying on that support now, and its dated assessment. A qualification window may expire while actual ability remains unchanged. |
| Capability-fit predicate | The comparison of the required conditions and performance criterion with the qualified claim about this holder. This is distinct from the ability proposition and its support. |

WorkScope describes work conditions, even when an episteme states them. That episteme's ClaimScope concerns its claims; the two scopes do not become interchangeable. Quantitative bounds and qualification policy remain separate from WorkScope membership. A time condition belongs in WorkScope only when it changes which work slices are covered; an evidence-age rule belongs in qualification.

These distinctions permit ordinary capability use without `U.Capability` as an additional kind. A separate kind question arises only if a concrete receiving use needs another individual's continuity or a useful stable classification beyond the holder and these claims; E.24.UK then requires that question's identity and membership facts.

#### A.2.2:2.1 - Method-relative capability: the structure the holder can use

Use this more detailed comparison when a person, machine or composite can produce part of a result, yet it is unclear which operation, distinction or connection of the Method it can use. A correct explanation, a supplied decision and successful execution with help can support different claims. Keep the ordinary ability-and-fit answer in :3 when it already settles the receiving question.

Work back from the result the recipient needs and any contribution specifically promised. At each choice, check whether a helper could have made it for the holder or the task itself could have removed the need to choose. Compare what the holder would have to do with and without that help. Select the Method organization that can change the decision: its consequential operations, distinctions, conditions and joins. Include recognizing when to select the Method, adapting it or composing it with another Method only when the contribution under assessment depends on it. Choose a grain at which a missing relation changes the next action. Separate success at individual operations from success at their coordination.

**Usable Method structure** is the aspect of which selected operations and relations a specified System can bring to bear in named work under stated conditions. As an A.17 relational characteristic it has the ordered bearers `(holder System, Method)`, arity two. The selected structure and granularity, work family, success criteria, relevant time/configuration, ordinary tools, supplied help, execution budget and observation horizon qualify that comparison. A MethodDescription can supply the account or evidence; it does not replace the Method in this pair.

A **Method-relative capability profile** expresses the qualified ability claims at that grain. It can be ordinary prose: identify the supported contribution, the help that supplied another contribution, and the unresolved or contradicted claim. It is an account about the holder, not another capability individual. Lack of an observation alone settles neither ability nor inability. Check the other grounds in §3, step 3. A successful trial grounds only the capability inference warranted by its conditions and evidence.

Compare profiles only on a compatible selection and conditions. If one covers another's supported organization and adds a consequential relation, it has greater supported structural coverage. Different strengths can remain incomparable. A count or fraction needs a fixed structural unit, denominator and inference rule; separately acquired actions do not add up to an acquired join. Use A.17/A.18 and C.16 for a declared scale or measurement. The resulting coverage is distinct from task value, a universal mastery rank or a bit estimate.

Make assistance part of the claim. If a specialist selects the right variant and the holder executes it, the occurrence does not yet support the holder's selection capability. Removing that specialist changes the tested conditions. Keep tools and references that the receiving work ordinarily provides. If the capable whole is an equipped System or ensemble, state the claim about that whole rather than distributing it to every participant.

**What else disappears when you remove the help?** A helper can both obtain the evidence and make the choice. First work out what the evidence available in time would allow without the helper’s conclusion (§3, step 3 and the comparison below). To assess the holder’s own choice, look for work with that evidence and without the conclusion. Use the same separation in any trial still needed. Check whether the way the evidence is selected or presented still gives away the choice. To find out whether the holder can also obtain the evidence, start earlier, when someone can still arrange to get it. If withdrawing help leaves the holder with identical observations in cases that demand different choices, no rule based on those observations can guarantee success. What the holder could do with adequate evidence remains open (A.15 §4, E.23.CAE §4.2).

**Would success require combining the inputs?** Try to find a way to choose correctly in every case without consulting one of the inputs. Consider one decision. Keep the work and available actions fixed. Group the allowed cases by everything the holder could tell in time from the remaining sources. Include clues from the selection and order of cases. If the holder can use earlier attempts, what can still happen next after the *same* history? In each group look for a response that would serve throughout. If every group has one and the choices can be made independently, choosing it on that evidence would suffice in principle. If one rule must link several choices, check that it can make all of them together. Check separately who can carry out that rule.

If a single group has no common response, the guarantee fails without the input. If an actual performance still needs testing, use that group to [design a trial](25-a-3-1-wt---design-and-interpret-a-method-work-trial.md#a31wt412---which-choice-did-the-trial-leave-to-the-performer). Any fixed rule ignoring the input must give the same response throughout that group and so fails somewhere. If each case has one right answer, two cases in the group with different answers suffice. With several acceptable responses, [a larger group may be necessary](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice). If several groups conflict only because the choices are linked, check the linked choices together and retain those links in any trial. For a small list, try each permitted combination of responses across the groups. To establish that the input is necessary, show why every rule ignoring it fails somewhere. Keep the conflicting cases possible until the input arrives. Group them again with the input restored. Try to assign a suitable response to each new group and check whether the choices fit together. If no permitted rule using those inputs can succeed throughout, the inputs still do not suffice for that guarantee. If a rule exists, the holder’s ability to follow it is a separate question. Repeat for each input whose use matters. A correct answer on one continuation can still be a guess. To establish how an actual performer succeeded, trace the work (A.15 §4).

**What has the trial covered?** Separate the cases needed to rule out a shortcut from those the job requires us to try. Keep a conflicting alternative possible whenever the performer could infer the answer from earlier trials. Repeating cases can preserve that uncertainty. To check coverage, compare the required combinations with those that actually reached the performer and received a check.

For a fixed deterministic response under unchanged conditions, an unchecked input can still conceal a mistake if the rule is free to differ there. A complete comparison must cover it or justify the answer from other grounds. If the response can depend on history, include the history that matters.

If stopping after a fixed number of trials would make the last case predictable, keep the stopping rule from giving that answer away, or run independent trials without access to earlier cases. State separately which cases were covered and what remained open to choice. See [the dispatch trial](10-a-2-2---system-capability-conditions-measures-and-fit.md#a2262---software-service-as-deployed-system).

Current usable structure says what the holder can do now. **Acquired structure** adds a history claim, requiring comparable before/after capability accounts; attribution to a particular intervention needs its own grounds. **Obtainable through learning** concerns a starting holder and a specified acquisition arrangement, including how later learning actions are chosen. Use E.23.CDI for that construction and E.23.CAE when access, expression or changed conditions remain plausible explanations of the observed difference. Those questions do not add an acquisition arrangement as a third bearer of the current characteristic.

### A.2.2:3 - Positive Solution

1. **Identify the required work and whose ability matters.** Start with the proposed or required result for each recipient. Include any work already promised. Which operations, decisions or performances are entrusted to a particular holder? Which may be supplied by someone else? An organized team or a configured machine can be the holder when the required result depends on its parts working together. A claim about what one participant can do needs grounds for that participant's own part.
2. **State the qualified ability.** Name the work family, the criterion the holder meets and the configuration, tools, assistance and other conditions on which this depends. A holder can carry out a decision supplied by a helper. To assess whether the holder can choose or adapt the Method, use §2.1. To establish who actually made that choice and how the holder used the help, follow the work (A.15 §4).
3. **Recover sufficient grounds for this use.** Comparable earlier work, an applicable qualification, or an argument from how the System is organized may already establish what the holder can do. Check its relevance to the required action and the help that will actually be available. A first assignment under permitted supervision can be justified on those terms. Check which evidence the applicable rule calls for and whether the support still covers the holder’s configuration, help and work at the time in question. Preserve uncertainty when it could change the result.
4. **Compare the claim with the demand.** Use A.2.6 to compare the WorkScope and performance with the proposed `JobSlice`, including units, bounds, translations and qualification policy. Return the supported fit, mismatch or open question. If the assessment of fit is all that was asked for, stop here. To find what would have to change, keep the terms of use fixed and work back from the criterion to the range of performance that would suffice.
5. **Establish what can be assigned together.** Recover the terms for the whole service. A result made once can serve several recipients if each can obtain it in time and the terms permit reuse. Separate performances, independent judgements or continuous coverage require their own provision. If the terms specify a minimum number or share, use the specified population, period and counting rule and preserve any promises to named recipients. A justified bound can settle the threshold.
6. **Test the whole promise.** Include existing commitments, shared support and every allowed coincidence of demands and outages. One feasible allocation can settle a choice entrusted to the planner. For a guarantee the plan must work across the permitted cases, including choices left to recipients. At each decision require one authorized action with a feasible continuation for all cases the participant cannot yet distinguish. Pairwise agreement can leave none. Check the participants’ rules together with the information each will have in time (C.27.RTA §4.4). Use C.32.MWA.PP §4.7 to construct the arrangement. For a risk allowance establish the risk over the specified population and horizon.
7. **What can we undertake now?** State what the authorised party can assign now and on what conditions it could make a later assignment. Where work can accumulate, [compare the load, including unfinished work, with service actually available](../../dpfs/management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1042---recover-usable-time-and-required-load). An allowed case can defeat one proposal. Ruling out every arrangement calls for a failure for each. A shortage in the joint service can leave each participant’s ability intact (§8). If recovery from a backlog is promised, follow the queue through the promised recovery period. If the evidence runs out first, find what would settle the choice. Apply §5 to admission and A.15.1 to work performed.

**What would let us take on the missing work?** Take the same result, conditions and acceptance criterion into design. For each permitted way of working identify which contributions would have to work together, which fall short and which remain in doubt. At a shortfall, compare changing the way of working with obtaining help or developing the missing capability. Check what each option would still require of the other contributors. Where a new arrangement is needed, [design it and establish how to provide and test it](07-a-1-stm---connect-project-reasoning.md#a1stm411---develop-a-creator-from-the-use-its-products-must-support). Before relying on it, repeat the comparison with what is now available, allowing for the work of making the change and sustaining the result (§§6.1, 6.3).

For a stable normal production process with positive standard deviation σ and limits L < U, a job may call for a minimum Cpk of k > 0 (§12). The nearer limit must be at least 3kσ from the mean μ on the inside. Thus `Cpk = min(μ − L, U − μ)/(3σ)` meets the target exactly for `L + 3kσ ≤ μ ≤ U − 3kσ`. At fixed spread this range exists exactly when `Cp = (U − L)/(6σ) ≥ k`. If it is empty, adjusting the mean alone cannot work. Otherwise check which means are attainable and whether the adjustment preserves the spread (§6.1). Allow for estimation uncertainty before relying on either bound.

One possible record of the comparison follows.

```text
CapabilityStatementRecord:
  capabilityHolderRef: U.System
  canDo: WorkFamilyOrResultClass
  workConditionBasis: U.WorkScope
  supportedPerformance: result criterion or grade met
  attainedMeasureBounds?:

  actualTimeOrConfiguration?:
  capabilityStatementRef?: C.2.1 episteme
  evidenceOrSourceUseRefs:
  qualificationPolicy:
  currentnessAssessmentRefs?:

CapabilityFitCheck:
  holderAbilityClaim: the qualified proposition above
  receivingJobSlice:
  requiredPerformance: receiving criterion
  requiredMeasureBounds?:

  evaluationTime:
  scopeCoverage:
  criterionSatisfied:
  measureComparison?:

  qualificationResult:
  result: fit, mismatch, or named unresolved premise
```

The record separates what is claimed about the System from the grounds for believing it and from what another use demands. The same supported ability may fit one demand and fail another.

### A.2.2:4 - Separation From Neighboring Values

| Source wording | Recovered FPF values |
|---|---|
| “Engineer role can approve the design.” | Treat bare *role* as an E.10.ROLE trigger. If it means classification, recover local kind `EngineerSystemRole` and a C.3.2 judgment for an admitted System. If assignment identity matters, name the assignment occurrence and its declared `U.SystemRoleAssignment` species. For permission, capability, action, responsibility or approval Work, check what the local criterion or appointment rule actually entails (A.2 §4.5) and find separate grounds for the rest. add a capability claim only for the ability of the holder System to meet the stated criterion under the qualified conditions, and use the permission and performed-Work relations when those claims are made. |
| “The robot is assigned as welder.” | Name an assignment occurrence with the robot as holder and its declared `U.SystemRoleAssignment` species, whose assigned-kind position has local domain `WelderSystemRoleKindDomain`; the occurrence supplies `WelderSystemRole` as the value admitted by that domain. Add a capability claim only if the claim also says that the robot can meet a welding envelope and measures. |
| "The solver has the scheduling algorithm." | First identify what the possession phrase claims: a deployed-software relation, a capability statement about the solver system, a reference to a `U.Method`, or a candidate claim-bearing episteme. Apply `A.3.2` only to the last candidate; it is `U.MethodDescription` only when its exact `EntityOfConcern` is one admitted Method and at least one substantive claim says how that Method is done. The phrase alone establishes none of these. |
| "The report has evidence capability." | Recover the report's evidence-use relation. A separate capability claim needs a system that can perform evidential work. |
| "The team did one successful run." | `U.Work` occurrence; a broader capability claim needs grounds for the required performance under the proposed conditions. |
| "We promise five-day close." | Promise content and commitment; the provider's qualified ability and its fit to the promised result need separate support. |
| "The architecture provides resilience capability." | Architecture-characteristic or Q-Bundle material under `C.30`, `C.32.HCS`, `C.32.ACS`, and `C.25`; add a capability claim only when it states a named holder System's ability to produce or maintain a result class within declared conditions and bounds. Resilience characteristics may constrain a capability-fit condition; they are not capability by name. |

### A.2.2:5 - Work-Admission Use

A Method step or a proposed performance can require an exact system-role assignment as well as a qualified ability. Decide which authority is needed to allocate work today and when each holder's assignment and state must obtain for performance. A.2.1 and A.2.5 govern those facts. When different local role kinds must be filled together, apply the holder rule in A.2.7:4.5. When the same kind is needed for several performances, use the required performances, times and allowed substitutions. A.15.2 can express that plan and its shared means. A personnel recommendation can finish an assessment commission. An appointment takes effect under the rule and authority that establish it.

```text
WorkAdmissionCheck:
  systemRoleAssignmentCurrent: A.2.1 direct species under U.SystemRoleAssignment
  systemRoleAssignmentStateAdmitsWork: A.2.5
  methodStepRequires: A.3.1 or A.3.2
  holderAbilityClaim: A.2.2 qualified claim about the assignment holder
  capabilityFitCondition: admission predicate on the required performance and any declared measure, characteristic, Q-Bundle or architecture criterion the decision uses
  performedWorkRef?: A.15.1, only for a separately asserted dated Work occurrence
```

The checks are separate:

- one `U.SystemRoleAssignment` species defines the holder and assigned-kind participant meanings, the local system-role-kind domain, and any other participant meaning that changes the assignment predicate or occurrence identity; an occurrence supplies the holder System and other values for the case, and any inference about capability or Work needs a premise connecting it to the assignment or independent support;
- `SystemRoleAssignmentStateRelation` says whether that assignment satisfies the selected state predicate over the required window;
- one exact `U.Method` supplies the method-side condition, while an independently admitted `U.MethodDescription` or work-admission episteme may state the capability threshold used by the check;
- the ability claim states the result the holder can achieve under the declared conditions and to what standard;
- the capability-fit condition compares that qualified claim with the work conditions and the criterion the recipient requires;
- after execution, A.13 first recovers the actual performer and A.15.1 independently admits the dated Work occurrence.

  F.6 `performedUnderAssignment(W, RA)` is added only when this capability account or its receiving use expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment, while actual `enactsMethod(W, M)` separately relates the Work to the exact Method.

Do not put the threshold into the local system-role-kind name.

### A.2.2:6 - Worked Cases

#### A.2.2:6.1 - Manufacturing Cell

Can the assigned robot make the seam this particular job needs? Find the conditions and tolerance of the job, then ask what the evidence establishes for that robot in those conditions. The shift assignment answers who is designated. It leaves the achievable tolerance open. This is the capability statement available in the constructed case:

```text
CapabilityStatement:
  holder: RobotArm_A
  canDo: Weld_MIG_v3 seam family
  envelope: steel grades S235-S355, ambient 18-30 C, argon mix 92-95 percent, torch T-MIG-07
  measures: bead width 6.0 mm plus or minus 0.2 mm, throughput up to 12 seams per minute, defect rate below 0.5 percent
  qualificationWindow: calibration valid through 2026-09-30
  qualificationPolicy: rely on the test and calibration support only within its declared validity
  actualCondition: the robot configuration and calibration state satisfy the claimed envelope
SupportAndUseBasis:
  evidenceOrSourceUse: latest welding test report and calibration source relation
```

`WeldingShiftAssignment` is a declared species under `U.SystemRoleAssignment`. Under A.2.1 its signature defines the holder and assigned-kind participant meanings and uses `WelderSystemRoleKindDomain` as the local assigned-kind domain; it adds another participant only if that participant changes the assignment predicate or occurrence identity. One occurrence has `RobotArm_A` as holder, `WelderSystemRole` as the assigned-kind value admitted by that domain, and an extent lasting while the predicate obtains without interruption for the same participants.

The assertion has exact claim content, EntityOfConcern, and effective ReferenceScheme; a ClaimScope, selected slice, interval, or qualification window is stated separately when it changes interpretation or validity. None of those values is another assignment participant. A separate Work or system-locus relation may place intended or performed welding at `AssemblyLine_2026` when that relation obtains.

If a Method step requires an obtaining `WeldingShiftAssignment` whose local kind is `WelderSystemRole` and bead-width tolerance below 0.2 mm, the assignment and capability are both checked. If the job also specifies a production rate, match the output and inspection records for the same runs. Check how long they support the required rate and quality together. An upper limit of 12 seams per minute alone leaves the sustainable rate open. The declared ±0.2 mm bound does not establish the stricter tolerance, so this capability statement alone cannot support admission of the step.

**Example of distinguishing possession from performance.** Here `InspectionReleaseAssignment` is a declared species under `U.SystemRoleAssignment`. Under A.2.1 its signature defines the holder and assigned-kind participant meanings and uses `InspectorSystemRoleKindDomain` as the local assigned-kind domain. Occurrence `TurbineAssignment-7` has `Robot-7` as holder and `InspectorSystemRole` as the assigned-kind value admitted by that domain. This simple species declares no taxonomy, reference-scheme, generic-context, or interval participant. An assertion about the occurrence may cite `MaintenanceRoles-2026`, `Maintenance-Scheme-A`, and the candidate inspection interval as interpretation and description content.

`Robot7-TurbineInspectionStatement-2026` is an assertion about `Robot-7`: that System can perform turbine-inspection Work within the stated sensor, calibration, input and measure bounds. Qualification governs current reliance on its support. A statement that Robot-7 “possesses inspection algorithm A” does not by itself identify that capability claim, Method `TurbineInspection@Maintenance-2026`, a deployed-software relation, or a MethodDescription episteme.

Dispatch the phrase by claim: use A.2.2 only for the bounded ability; A.3.1 for the Method; a deployed-software or possession relation when that is the claim; and A.3.2 for candidate episteme `TurbineInspectionProcedure-v3` only after its `EntityOfConcern` resolves to that Method and one substantive claim says how it is done.

Now suppose a dispatch assigns this inspection to `Robot-7` under `TurbineAssignment-7`. Could a substitute carry it out under the same dispatch number? If so, that number alone leaves the performer open. In this example, observations of the inspection identify Robot-7 as the unit that carried it out. Establish the A.13 performer basis, including the evidence that Robot-7 qualifies for the assigned agential role and holds the assignment. A.15.1 admits `TurbineInspectionRun-7` from that basis and the inspection history, including the Method followed, time and containing System.

The execution log links this run to the instruction that initiated it under `TurbineAssignment-7`. With the same holder and the assignment in force throughout the inspection, this establishes `performedUnderAssignment(TurbineInspectionRun-7, TurbineAssignment-7)` under F.6. Losing only the link to the instruction would leave the independently established Work intact. Its relation to the Method is `enactsMethod(TurbineInspectionRun-7, TurbineInspection@Maintenance-2026)`.

**Adjust the process or change its spread?** A stable normal drilling process has known mean 10.04 mm and standard deviation 0.02 mm. For limits 9.90 and 10.10 mm the width gives Cp ≈ 1.67, but the upper margin is only 0.06 mm and Cpk = 1.00. At the plant’s minimum of 1.33, §3 gives a mean between 9.9798 and 10.0202 mm. Reducing the mean by 0.0198 mm would just suffice at that spread. If the mean must stay at 10.04 mm, the standard deviation must fall to at most 0.06/3.99 mm. Check the adjusted process before assigning the work. A tighter tolerance alone can change fit with the plant unchanged. A calibration change can alter actual performance. Expiry of a qualification affects reliance on its evidence (§7).

```text
CapabilityStatement:
  holder: Cell_3
  canDo: place 12 PCB per minute
  envelope: feeder, vision, head, controller, and operator conditions
  measures: placement tolerance, throughput, fault rate
  actualCondition: the claimed component configuration and calibration state
  qualificationPolicy: rely on the supporting assessment only within its declared validity
  dependencyNotes: feeder and vision subsystem conditions
```

Check `Cell_3` with its feeder, vision system, head, controller and operator working together. See §8 for the test of the whole.

#### A.2.2:6.2 - Software Service as Deployed System

`PlannerService_v4` is a deployed System. In this constructed example, its claimed ability is to return feasible job-shop schedules for 50–500 jobs and 5–40 machines in less than 20 ms in `PlantScheduling_2026`, with makespan at most `1.05 × L_ref`. Makespan is the elapsed time from the common start to the last job completion; `L_ref > 0` is the makespan of the declared feasible reference schedule for the same instance. With `L_ref = 100 min`, 104 min passes this quality bound and 106 min fails. The reference is a comparison baseline, not a proved optimum.

The deployed System is the holder; the algorithm paper and MethodDescription are descriptions. Version, dependencies and input range qualify the ability claim. Measurements can support that claim, and their age can limit current reliance without itself changing the System's ability.

**Did the agent combine the inputs (§2.1)?** A dispatch agent sent two commands. Either may be acknowledged first (A.1.1 §5.1). Can the agent match a reply by identifier? A helper announcing “second command acknowledged” supplies the match. Disconnecting the helper leaves only a count of replies. Neither arrangement tests matching.

Suppose the protocol admits assignments AB and BA of identifiers to the first and second commands. Either identifier may return first. Show the outgoing commands with their identifiers and the echoed identifier. Withhold the match. On AB, changing reply A to B reverses the answer. Keeping A and switching to BA reverses it too. No fixed rule using only one record can pass those three cases. A program that answers “second” on either reply to BA and uses the echoed identifier correctly on AB could still pass all three and fail on BA with reply B.

For a fixed rule on these records, derive or check the answer for all four combinations. BA with reply B must give “first”. If the agent’s actual responses still need testing, keep the order unpredictable, allow repeats and check the first answer before any correction. If the protocol encodes position in the identifier, the swap is inadmissible and the reply alone identifies the command. Failure on the swap says nothing about that job. To test who arranges for identifiers to be sent and echoed, start before the first command leaves (A.1.1 §5.1).

#### A.2.2:6.3 - Organization or Team

`FinanceDept` can close books for eight legal entities under IFRS with ERP v12, staffing at or above six qualified people, and close duration below five business days. That is a capability of the organizational system.

The monthly-close service promise is a promise-content claim. The actual close for March 2026 is performed Work. Staff assignments and their `SystemRoleAssignmentStateRelation` occurrences are neighboring claims. The capability statement keeps the department's ability measurable; a management report asserting it is an episteme about the department.

Suppose two divisions ask the department to close eight separate entities each in the same five-day period. Its established ability covers eight. If both requests are allowed to fall due together, accepting each on that basis leaves the promise of sixteen open. If the documented ability covers any permitted mix of up to eight, a binding common limit of eight can make a joint promise possible. The allocation must follow an authorized rule and reach the department in time to act. Its staff must be available under the conditions of the assessment. If the evidence covers only the original eight entities, coverage of a different mix remains open. If the divisions instead need copies of the same close for the same eight entities, one close can serve both once the terms permit reuse and each can receive its copy by its deadline.

To cover two simultaneous requests for eight distinct closes each, test the proposed change on that overlap. A second team could still depend on the same approver. If closing once suffices, test delivery to both divisions. These two service designs put different demands on the department (§3).

**What changed (§7)?**

| Change | Result |
|---|---|
| A new test supports the same measured performance under the same conditions. | Support changes; no changed ability is inferred. |
| A holder has supported throughput 10 units/min; demand rises from 8 to 12 under the same conditions. | The earlier demand fits that bound and the later demand does not. The holder's ability claim is unchanged. |
| Recalibration or configuration changes what precision the holder can attain while its old report remains. | Actual ability may change; reassess the predicate and the report's applicability. Unchanged paperwork does not fix the truth. |
| A fault makes the named ability predicate false at t1; repair restores it at t2. | State loss and recovery for the same holder under those times and conditions. No capability-individual continuity decision is needed. |
| RobotArm_A is replaced by RobotArm_B. | The assertion has a different subject; support for A does not automatically establish B's ability. |

#### A.2.2:6.4 - Episteme Anti-Case

"ISO 26262 has safety capability" is not an ability claim about a holder System. The standard is an episteme that can supply technical guidance, a clause to apply or grounds for assurance. A safety engineering team or toolchain may have a capability to perform safety-case work using that standard within a declared envelope.

#### A.2.2:6.5 - A recovered rule and a usable transition

Consider a constructed rhythmic case with eight pulses and audible attacks at pulses 0, 3 and 6. One Method alternates left and right on audible attacks; another alternates on every pulse, including silent ones. Both yield L,R,L in the first cycle. In the next cycle, attack-wise alternation yields R,L,R, while pulse-wise alternation yields L,R,L again. The first cycle therefore cannot distinguish control of these two state-update rules.

Suppose a performer draws both traces correctly and performs the second rule while following a teacher, but reverts to attack-wise alternation without that demonstration. The comparison preserves the correct explanation as a recovery result. Its capability conclusion concerns execution with the demonstration; independent control of the silent-pulse transition remains unsupported. A pulse reference may remain if the receiving performance normally provides it.

If the receiving work still needs a way to obtain correct execution of the pulse-wise rule, use E.23.CDI to decide how to develop the holder's ability, supply the missing contribution through another arrangement, or combine the two.

A digital controller can be compared on the same selected relation using its input/output traces, but that comparison supplies neither a human learning mechanism nor evidence that either holder acquired the rule through training.

### A.2.2:7 - Reconsider the Claim, Its Support or Its Fit

Reopen the value whose governing conditions changed. A different holder changes the subject. Configuration, calibration, wear, staffing, training or environment may change actual ability; evidence and qualification affect warranted reliance; the receiving demand affects fit. Assignment state and authority can separately defeat Work admission while ability remains.

Where possible, vary one condition at a time to find what could account for a change in the result. For a guarantee, check all combinations the claim covers, including changes that can be chosen independently and take effect together. See the [process comparison](10-a-2-2---system-capability-conditions-measures-and-fit.md#a2261---manufacturing-cell) and the [changes in §6.3](10-a-2-2---system-capability-conditions-measures-and-fit.md#a2263---organization-or-team).

A qualification window expiring may require new support or narrower reliance. An input outside the declared WorkScope defeats this fit basis. A changed Method can change the required bounds without changing the holder. A development intervention may be performed while its target remains unmet; a later successful comparison alone does not establish which intervention caused improvement. Use E.23.CDI and E.23.CAE for those development and attribution questions.

### A.2.2:8 - Composite Capability

Treat the composite system as the holder when the claim concerns what it can do as a whole. Work back from its result to the contributions, their timing and the conditions of their coordination (§3). A composite can have an ability that no part has alone.

**Where could the claim fail even if every part meets its terms?**

Trace what each part supplies through the next use. Find any permitted combination that defeats the whole, or show why the contributions suffice together. A changed dependency can reopen that conclusion even when every component retains its qualified ability (§6.1).

### A.2.2:9 - Checklist

| Check | Question |
|---|---|
| `CC-A2.2-01` | Is the holder an admitted `U.System` under A.1 for this claim? |
| `CC-A2.2-02` | Does the capability claim name the work family or result class? |
| `CC-A2.2-03` | Does the capability claim name the envelope: inputs, environment, configuration, resources, constraints, or conditions? |
| `CC-A2.2-04` | Does the comparison apply the required performance criterion? Where the criterion is quantitative, are attained bounds, units and scale recoverable from the appropriate measure or characteristic? |
| `CC-A2.2-05` | Are the claim's actual time and conditions distinguished from its qualification policy, support window and dated currentness assessment? |
| `CC-A2.2-06` | Are statements, evidence, source-use relations, certifications, reports, dashboards, and currentness assessments expressed as neighboring support records or relations, without treating the records as holders or their existence as proof of ability? |
| `CC-A2.2-07` | Are the exact system-role assignment, `SystemRoleAssignmentStateRelation`, Method-side admission or fit condition, performed Work, and promise content kept separate? |
| `CC-A2.2-08` | For Work admission, are the exact system-role assignment, capability claim, and capability-fit predicate all visible when all are current? |
| `CC-A2.2-09` | For composite holders, is the capability stated at the whole whose ability is being claimed? |
| `CC-A2.2-10` | When conditions change, is it clear which ability proposition, assertion, evidence relation, currentness assessment or fit predicate needs reconsideration? |
| `CC-A2.2-11` | When wording says that a holder possesses an algorithm, did the use dispatch separately to capability, exact Method, deployed-software or possession relation, or candidate episteme, and apply A.3.2's exact-Method `EntityOfConcern` plus substantive-claim threshold before admitting `U.MethodDescription`? For a dated Work claim, are the actual performer and Work independently established through A.13 and A.15.1, with F.6 added only when precise assignment-bound attribution is needed and Method enactment kept separate? |
| `CC-A2.2-12` | When a Method-relative profile is used, are the selected Method relations, holder, help, comparison conditions and supported claims explicit, with unresolved evidence and acquisition history kept distinct from current ability? When help changed, what could the holder still observe and decide? |
| `CC-A2.2-13` | When work is entrusted to one or several holders, what do the grounds for each one's capability establish about the result due to the recipients under the permitted choices, help and obligations? |

### A.2.2:10 - Anti-Patterns and Repairs

| Anti-pattern | Symptom | Repair |
|---|---|---|
| System-role-kind-as-capability | “The inspector role can detect this defect.” | Treat bare *role* through E.10.ROLE; retain the exact local system-role kind and any independently obtaining assignment, then state capability for the holder System only when the bounded capability claim and current support justify it. |
| Assignment-as-capability | "Assigned, therefore able." | Use A.2.1 for assignment and A.2.2 for the qualified holder ability. |
| Capability attributed to a procedure | "The procedure has capability" | Keep capability with the holder system. |
| Unjustified `U.MethodDescription` admission | Treating "the solver has the algorithm" as sufficient for `U.MethodDescription` admission. | Treat procedure or algorithm wording as a cue to one candidate episteme only when that is the object; admit it as `U.MethodDescription` through A.3.2 only after its exact `EntityOfConcern` is an admitted Method and a substantive claim says how that Method is done. |
| Work-as-capability | "We did it once, so we can." | Record the work occurrence. For a capability claim, establish what the holder can deliver, with which help and under which conditions, using grounds applicable to this work. |
| Promise-as-capability | "The SLA is our capability." | Recover what was promised. Establish the holder’s ability separately, then check how the proposed arrangement can supply the promised work. |
| Episteme-as-holder | "The report has assessment capability." | Use evidence, source, status, or assessment relation for the episteme; capability holder remains a system. |
| Unbounded capability | "The tool can machine titanium." | State the material grade and performance bounds needed by the receiving use, with the operating conditions and qualification basis that support them. |
| Capability threshold in system-role-kind name | `HighPrecisionWelderSystemRole` hides a measured threshold. | Keep the system-role-kind name free of the threshold; put precision in the Method-side admission or fit condition and the holder capability claim. |
| Characteristic-as-capability | "Low latency is a capability." | Use `U.Characteristic` with declared scale for latency; add a capability claim only when a named holder can produce a result class within an envelope that includes the latency measure. |
| Q-Bundle-as-capability | "Resilience is our capability." | Use `C.25` for the quality family. If a capability is claimed, state what the holder can maintain or produce under specified conditions and bounds; use a relevant bundle slot in the fit comparison when the receiving demand calls for it. |
| Architecture-row-as-capability | "Maintainability row gives capability." | Use `C.32.ACS` for the architecture-characteristic criteria row; it may constrain a capability-fit condition but does not establish the holder's ability. |

### A.2.2:11 - Consequences

**Benefits.**

- Planning separates "can do" from "is assigned now".
- Method steps can name capability thresholds without putting extra meaning into system-role-kind names.
- Work records can be judged against the capability claim and fit predicate current at the time of work.
- The holder, operating conditions and grounds for each contribution to the promise are explicit.
- Composite-system ability can be stated at the right holder instead of scattered across parts.

**Costs.**

- A relied-on ability claim must make its operating conditions, supported performance and qualification basis recoverable, including attained bounds for a quantitative criterion.
- Teams need to stop using system-role labels or assignments as shortcuts for ability.
- Some old "function", "service", "process", and "algorithm" sentences need kind recovery before they can be used in FPF.

These distinctions let practitioners check authorization, ability, method, and performance separately.

### A.2.2:12 - SoTA-Echoing

**Practice question.** When can measured performance support a new job, and which change calls for reconsidering the holder's ability, the qualification of its assertion, or its fit to that job?

For repeatable production, use the NIST/SEMATECH *e-Handbook of Statistical Methods*, [§3.4.5](https://www.itl.nist.gov/div898/handbook/ppc/section4/ppc45.htm) on stability and [§6.1.6](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) on capability indices, estimation and non-normal data. [Texas Instruments, *Zener Diodes Introduction*, §3.1.2](https://www.ti.com/lit/an/slvag00/slvag00.pdf#page=7) describes monitoring centering and variation and checking Cpk at qualification.

Adopt the distinction between potential after centering and fit at the actual mean. The width test alone can pass while one margin is too small. With the same measurements, §3 works back to the adjustments that could suffice. Recheck stability and spread after making one (§6.1).

The operating question can concern a joint service. [Waymo’s outage account](https://waymo.com/blog/2025/12/autonomously-navigating-the-real-world/) reports a surge of confirmation requests and response delays. [Amazon’s analysis of queue recovery](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/) includes work left waiting when service resumes. Adapt both in §3. Compare the work due together and the backlog with the service available through recovery (§3). If actual performance remains in doubt, check the records before commissioning a joint trial. Such a trial alone does not establish how often the disturbance will occur.

Separate attained performance, the grounds for relying on it and fit to the job (§7). Keep the production indices for processes meeting their assumptions. A change in demand can instead require a [new service analysis](../../dpfs/management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10143---build-the-finite-or-changing-regime-account).

Reopen this selection when instability or a changed distribution defeats the retained measurement model, when the decision needs a different loss or uncertainty criterion, or when a rival method distinguishes the same relevant failures with less required evidence. A changed job specification alone calls for a new fit comparison, not a new ability claim or a new method survey.

### A.2.2:13 - Relations

| Pattern | Relation |
|---|---|
| `A.1` | Supplies holon and system grounding. |
| `A.2` | Use for exact local system-role kinds and C.3.2 classification judgments; neither carries capability by label. |
| `A.2.1` | Use for directly declared species under `U.SystemRoleAssignment`; an assignment's holder System may separately have capability. |
| `A.2.5` | Use for `SystemRoleAssignmentStateRelation` and Work-admitting state conditions; assignment state is not capability. |
| `A.2.7` | Use for `SystemRoleKindRelationStructure`; admission substitution or incompatibility among system-role kinds does not create capability. |
| `A.3.1` | Governs `U.Method`; method may require capability thresholds. |
| `A.3.2` | Governs membership of one already identified claim-bearing episteme in `U.MethodDescription`; algorithm, procedure, or possession wording is only a cue until the exact admitted Method `EntityOfConcern` and substantive way-of-doing claim are recovered. An admitted method description may separately state required capability. |
| `A.3.3` | Governs `U.Dynamics`, the state-space and transition-law episteme; dynamics may explain or predict capability but is not the qualified holder ability. |
| `A.15`, `A.15.1`, `A.15.2` | Govern method, plan, and performed work alignment; capability is one input to work admission, not work itself. |
| `A.6.5` | Governs SlotSpecs when an independently needed relation declaration is current; the capability statement can remain ordinary prose. |
| `A.6.F` | Repairs function and functionality wording that may hide capability, method, work, math function, or functional-architecture claims. |
| `A.6.RSIR` | Use it to recover relation, signature, interface, system-role, participation, declaration-position, and slot wording before capability repair when the source sentence is mixed; use E.10.ROLE to select the branch for bare *role*. |
| `C.27.TA`, `C.27` | Use C.27.TA when a positive temporal aspect of capability—currentness, window, rhythm, or drift—is itself relied on; use C.27 for temporal-claim adequacy. |
| `C.2.1`, `A.10`, `B.3`, `C.28`, `F.10`, `E.17` | Govern episteme, evidence, assurance, counterfactual, status, and publication-use relations that may justify or qualify a statement or reliance use about a capability claim. |
| `A.17`, `A.18`, `C.16`, `C.16.P`, `A.19` | For a capability measure recover the Characteristic, Scale and measurement. Use C.16.P for unresolved wording and A.19 for a characteristic space. |
| `A.17`, `A.18`, `C.16` | Govern the relational characteristic, a declared coverage scale and an actual measurement of usable Method structure in :2.1. |
| `C.2.8` | Use C.2.8 for what the reader can reconstruct from an account, such as the rule for updating the state through a silent pulse (§6.5). In the holder’s profile, distinguish what the holder can reconstruct unaided from what they can reconstruct with help. Attribute each ability only as far as the evidence warrants. Establish separately whether the holder can perform the operation under the conditions the job requires. |
| `E.23.CDI`, `E.23.CAE` | E.23.CDI develops the acquisition or provision choice; E.23.CAE distinguishes apparent loss or failed use from a supported capability change. |
| `C.25` | Governs composite quality families and Q-Bundles that may supply slots for capability-fit checks. |
| `C.30`, `C.32.HCS`, `C.32.ACS`, `C.32.ACE` | Govern architecture-characteristic material, project criteria rows, and eval readings that may constrain capability use without thereby establishing the holder's ability. |
| Promise-content and commitment patterns | Govern outward promise and commitment relations; a promise or commitment claim may cite a qualified capability claim, but capability does not become promise or commitment. |

### A.2.2:14 - Neighboring Claims

Use the direct pattern for any additional claim that the ability or fit decision consumes. Section 4 distinguishes common ambiguous wordings, and section 13 identifies their governors. Keep the neighboring value's own identity and the contribution it makes to the ability claim, its support or the receiving comparison.

### A.2.2:End
