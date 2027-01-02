## A.3.1.WT - Design and Interpret a Method Work Trial

> **Type:** Method pattern
> **Status:** Stable

### A.3.1.WT:0 - Use This When

Use this pattern to design a trial, to carry it out and interpret its observations, or to answer a question using suitable observations from existing Work. Which of those results did the recipient commission? If the question is what the instructions or reporting rule let a suitably prepared recipient infer, derive the answers from the available information (§§4.1.1, 4.4). Reserve observations for what participants actually do or for premises still needing evidence. What do they need to distinguish, about which Method or candidate, in what conditions? Those answers determine what the trial design must make observable and whether a new performance is due.

For a design, deliver an executable arrangement of tasks, choices, conditions, observations and interpretation. Explain which possible findings would change the recipient’s decision and which would leave it open. An order to conduct a trial also requires the specified actual Work and its observations. For an evidence question, a suitable record of earlier Work can supply the answer if it covers the relevant conditions.

Here *trial* is Plain practice wording for intentionally selected Work and observation. It is not a new subtype of `U.Work`, a Method admission, an evaluation result, or a claim that the situation statistically represents a population.

The requested test, reading or trial account can be the complete delivery. If its observations are used to judge description coherence, fit, transfer, practical worth or a causal effect, the further conclusion needs the grounds for that question. A.3.1.CC governs coherence, A.3.1.FT governs fit or transfer, and C.11.MV governs practical worth.

#### A.3.1.WT:0.1 - Working Distinctions

| Item | Working meaning here | Boundary |
| --- | --- | --- |
| trial question | What the recipient needs to learn or receive from the trial under the specified conditions. | A request for the reading under load can be complete in its own right. |
| representative situation | A situation selected because stated characteristics match the named current-use question. | The word does not imply random sampling, population coverage, or transfer. |
| discriminating situation | A situation selected because a condition or combination of conditions can expose a claimed limit, burden, or failure. | State which claim the situation can test and identify what would distinguish the possible answers. |
| WorkPlan | Intended performers, tasks, Methods, situations, observations, and stops. | A plan, script, simulation description, or scheduled demonstration is not performed Work. |
| admitted Work | One dated Work occurrence admitted under `A.15.1` from its performers, action history, enacted Method, temporal extent, and required containing-System relation. | A report, trace, attendance record, or output can support the claim but does not create the occurrence. |
| candidate-account trial branch | Actual Work is admitted separately while claims in a candidate Method account are compared with observations. | The candidate whole is not said to have been enacted. Name each independently admitted Method followed and its grounded `enactsMethod` relation. |
| capability input | A claim about a holder System, Work family or result class, operating envelope, measures, qualification or currentness window, and evidence used for reliance. | Training, availability, assignment, permission, authority, or one success does not substitute for it. |
| trial evidence | Observations, reports and records about the occurrence, including results, burdens, adaptations and gaps qualified for named later uses. | What each source establishes depends on the claim for which it is used. |

### A.3.1.WT:1 - Problem Frame

Method trials are often easiest to describe after the fact: a team used some material, produced a result, and reported value. That compression hides what Method was admitted, which Work occurred, who performed it, which support conditions were present, what changed, and which conclusions the observations can support.

Selecting only convenient success cases can miss conditions that change the outcome. A Method may look usable in a familiar task and fail when feedback is closed-loop, information is incomplete, capability is stale, or a required relation is absent. Representative and discriminating situations therefore serve different purposes and must be selected for an explicit later question.

### A.3.1.WT:2 - Problem

A planned trial can be reported as performed Work. A candidate whole can be reported as enacted because some constituent activities occurred. Training completion can be reported as capability, tool logs as Work, immediate self-reports as lasting results, and one favourable occurrence as evidence of transfer or effectiveness.

These moves produce a positive story but weak evidence. Later reviewers cannot recover the actual occurrence, compare situations, separate Method claims from support conditions, or find the missing evidence that should stop a broader judgment.

### A.3.1.WT:3 - Forces

| Force | Tension |
| --- | --- |
| Real Work | Natural Work exposes practical burdens, while uncontrolled conditions complicate attribution. |
| Deliberate discrimination | Changed conditions can reveal a limit, while an artificial stress case may not answer the current-use question. |
| Status preservation | Candidate claims need testing, while useful Work must not be reported as enactment of an unidentified Method whole. |
| Observability | Later decisions need traceable observations, while instrumentation and reporting can burden or distort Work. |
| Capability | Performer ability can change the result, while training or one success invites premature capability claims. |
| Failure value | Failure can localize a correction, while a preference for a favourable narrative can hide it. |
| Evidence reach | Several occurrences can establish who used a technique and what resulted on those occasions. Transfer, practical worth or attribution of a change to the technique may require further grounds. |

### A.3.1.WT:4 - Solution

*What must the recipient learn or receive? → Which alternatives matter? → What could the performer try, and which choice must they make themselves? → What could each of us observe? → When must we stop? → What was actually done, with whose help? → What can we now establish?*

A.15.1 identifies performed Work and A.10 governs a claimed evidence use. For a measurement, establish what to measure, how precisely and under which conditions. Check what the request specifies. If someone will use the reading, trace it into their calculation, inference or choice. For each plausible reading, consider the range of values consistent with it under the proposed error bounds. Would the result still be precise enough, the conclusion justified or the choice sound? To compare alternatives, ask what difference could matter to the recipient. First work out what each alternative would predict for the same task. Locate a step where their actions, reasons or predictions may diverge (§4.1.1). Find conditions the participants can arrange and observations that could distinguish the alternatives. Choose what the performer needs to do and what would warrant stopping. A design can be complete before any trial takes place. Reuse an existing observation when its conditions and reach answer the evidence question. A separately commissioned new trial remains a performance to deliver.

For a design, return the arrangement and its limits after checking feasibility. For a performed trial, return what the commissioned test or observation establishes. Its result may also supply evidence when a later decision about coherence, fit, transfer or worth depends on it.

#### A.3.1.WT:4.1 - Pattern-Use Unfolding

1. **Name what the trial must establish.** A commission may ask for a test, a reading under specified conditions or an account of what happened. Identify the observation and how the recipient will use it. When a later decision concerns coherence (A.3.1.CC), fit or transfer (A.3.1.FT), or practical worth (C.11.MV), derive the trial question from that decision. Which Method is under study? Separate what the testers do to obtain a response from what the system or its users do. If different Methods could produce that response, what evidence of the work would tell them apart (step 7)?
2. **Preserve the subject branch.** Identify the admitted Method under `A.3.1`, or keep the proposed whole as a candidate account. In the candidate branch, state which candidate claims are being compared and which Methods, if any, are separately admitted and may be enacted. See how to interpret reported use (§5.1).
3. **Select a representative situation when the trial question needs one.** Name the intended-use characteristics that matter to the question: task purpose, development phase, technical or domain conditions, performer population, holder capabilities, participating Systems, direct relations, constraints, and qualification window. State why this situation covers the current question without claiming population representativeness.
4. **Select a discriminating situation when the decision needs one.** Identify an admissible change that could defeat the claim. Which conditions can vary together? Success under each change separately can leave failure under their combination open. A failure there can settle a guarantee. To attribute it to one condition or to their interaction, construct a comparison or use other grounds that distinguish those explanations (§§5.2, 5.4). Use an existing sufficient observation where it answers the question. To construct the task and decide what to observe together, use §4.1.1.
5. **Keep intention and performance distinct.** When designing a new trial, provide the WorkPlan with intended tasks, performers, admitted Methods, support conditions, observation points, protected conditions, burdens to record, stop rules, and the later use of each observation. When assessing a choice the performer must make, compare the instructions, materials and normal assistance with that choice. Leave the judgement to the performer and keep grounds for distinguishing their contribution from a supplied answer (§4.1.2). A commissioned design is complete when the assigned participants can carry out the work and the resulting observations can reach whoever will interpret them, in a usable form and with the necessary permissions. Show which conclusions that arrangement can support for the named question. For existing Work, recover any available plan and leave unsupported claims about prior intentions unresolved. Distinguish planned or described activity from what was performed. A performed simulation or demonstration may itself be admitted as Work under §4.1(7); distinguish what was actually performed from what was only represented or planned.
6. **Check capability and support inputs separately.** When reliance on capability changes interpretation, identify the holder System, Work family or result class, operating envelope, measures, qualification or currentness condition, and evidence. Recover only A.15.8.MS material, access, tool, provider, feedback, and decision conditions supported for the relevant task rows; preserve retained candidates, split boundaries, untested conditions, and gaps rather than treating them as configured inputs.
7. **Admit only Work that occurred.** Apply `A.15.1` to the dated occurrence. Establish its action history, an admitted Method followed, temporal extent and required containing-System relation. Establish the A.13 basis for each System whose performance the account claims. Evidence of a system’s performance can leave the division of work within it open. For a claim about one participant’s judgement or the joint performance of named contributors, establish [how their actions contributed](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew43---follow-constituent-and-encompassing-work). For precise assignment-bound attribution, use F.6 for the contribution and the obtaining A.13 assignment that covered its performer. Add System use, operation binding, affected referent, resource use, or result relations only when the claim needs them and their own predicates obtain.
8. **Record conditions and departures.** When counting trials, establish what counts as entry, one attempt and its end. Distinguish a stop before entry from an attempt that ended early. Apply the rules for the procedure, the trial outcome and any subsequent recovery separately. A required stop can be correct performance even if the trial fails ([§5.3](25-a-3-1-wt---design-and-interpret-a-method-work-trial.md#a31wt53---ec-417-early-stop)). For each occurrence, recover the Systems, relations, support, departures from plan, burdens and results the question needs. If participants and investigators changed the Method together, establish what each attempt started with, what each party contributed and what passed to the next attempt. Distinguish the Work, domain result, report, log and evidence use.
9. **Qualify the evidence for the next decision.** In a design, explain which possible observations would distinguish the answers that matter and what each would warrant. For performed Work, establish what the observations show and what remains open. Who chose the test and who ran it? Before entrusting either operation to a performer, establish what that performer can do with the support available next time (§5.4). For a report of value, which action or way of thinking did the participant mean? Separate that report from the investigator’s interpretation. What would establish a later effect? Use C.28 for causal attribution.
10. **Return what the recipient commissioned.** Deliver the executable design with its prospective interpretation, or the requested performance, reading or trial account with its conditions and evidential limits. Where a further question was commissioned, take description or relation evidence to A.3.1.CC, situation evidence to A.3.1.FT, and results, burdens, alternatives or side effects to C.11.MV as appropriate. Which premise is still missing for that result? Check the occurrence, admission of the method, grounds for reliance on capability and any direct relation the result requires (§§5.3–4).

##### A.3.1.WT:4.1.1 - Which trial could tell the explanations apart?

A trial can expose a failure while leaving its explanation open. If the failure alone settles the question, that finding can suffice. If the explanation matters in its own right or changes what to do next, trace how the result could have been produced and how someone learned of it. Look for a change in the work or in the observation that could explain what you saw. Try two accounts that differ on that point and fit what you know (A.3.1.MR:4.2).

**Find what each account says can vary without changing the response.** What does the performer act on according to each account? Where the two cues have always coincided, try keeping one fixed while changing the other. Work out what each account requires, allows or rules out in the changed situation. If the difference would show up in an intermediate action, check who could observe it then. A later report may preserve only the final decision.

**Design backwards from what the recipient can tell.** Try to give the recipient the same record under both accounts. Could different actions lead to that record? Could the same action satisfy both rules? In the first case, look for a task where the difference survives reporting, or preserve the observation that would be lost. In the second, vary a condition the rules use differently, seeking a task with no common action. If only the reasons differ, look for records of what the performer consulted or calculated before deciding. A difference in permission may have to be settled from the instructions in force. A performer can keep choosing the action both rules allow.

**Try the remaining explanations against the trial as a whole.** After each possible finding, keep the accounts that could still produce everything observed so far. If none remain, recheck the observations and the proposed accounts. If they still disagree on what the trial must establish, use the remaining time and access to design the next comparison. Could a stop end the trial while the same record still supports conflicting answers? If so, seek an earlier observation or change the trial where permitted. Allow for what the performer could learn or change between tasks. If the recipient gets only a summary, compare possible summaries of whole runs. For a total, look for differences that cancel. Can you vary the number of tasks of one kind while keeping the predicted responses to each task valid? For the choice between individual verdicts and a count, use §4.4. Choose a follow-up permitted and feasible in every situation the selecting agent still cannot distinguish in time. If none suffices, reconsider the earlier choices (C.39:4.3.4).

To guarantee a distinction, show that every possible record at the decision time settles the required question among the proposed accounts. One shared record defeats that guarantee if it leaves conflicting answers. Other records may still settle the question. When the aim is to weigh evidence, even a shared observation can favour one account if the accounts give it different likelihoods and the estimates have grounds (RMP.2:4.4). An account that fits all observed decisions may still give the wrong reason for them. A new trial tests the predictions under its own conditions. To explain an earlier choice, establish what guided that choice then.

##### A.3.1.WT:4.1.2 - Which choice did the trial leave to the performer?

A well-designed test can supply the very insight you want to observe. **What did you have to notice to set this task?** Look at the instructions, which cases you chose, how you grouped them and when you offered help. Can the performer succeed by using those choices without making the distinction you want to study? Try it. You may already have a good trial of applying the proposed method.

**To observe the choice itself, move the start of the trial back.** To find out who notices the need to revise a method, begin with the ordinary job and the changed conditions. Even an invitation to reconsider the method can suggest a change. Preserve access to the means normally available. Keep your proposed intermediate question and solution with the observer. If a prompt is also the only way to reach the evidence, arrange access without the suggestion where feasible (C.44:4.6). For a trial of the whole supported arrangement, keep its ordinary assistance.

**Decide what to observe before seeing the attempt.** When the performer is developing a method, compare accounts of how they might construct it. Under each account, what would they examine? Which candidates would they generate or rule out first, and on what grounds? Where the predictions differ, find a choice or reason you could observe before giving help. If the trial concerns when to revise, can the old method still suffice on some of the changed jobs? Where both kinds of job occur, compare the performer’s decisions on one that calls for revision and one that does not. If every job presented calls for revision, always choosing to revise would pass that part of the test. With only jobs where the method suffices, the performer could always keep it. Look for evidence of how the performer decided (§4.1.1). Use §4.4.1 to vary the information available to the performer separately from the decision it must support (§5.5).

**Return to the attempt.** Preserve the task as given. What reached the developer before the first attempt? Keep that attempt before offering a hint or correction whenever you can do so without putting the work at risk. Look for the first choice where the predictions differ. To establish who made that choice, trace any earlier question, example or automatic action that could have supplied it. An agent can devise a new operation to answer a question somebody else posed. When you work alone, your own earlier notes can supply the question.

On a different job, an unaided attempt after instruction can give evidence of transfer. To credit the developer with having devised that approach earlier, seek evidence from before the instruction. To test for a change of paradigm, compare how the developer frames problems, generates methods and justifies them across tasks (C.39:4.3.4). A new notation or faster execution of the same operations can leave those choices intact. Where the record fits several accounts, retain the alternatives (§4.1.1).

#### A.3.1.WT:4.2 - Record the Result

| Result position | Required content |
| --- | --- |
| trial use | The commissioned trial question, the result its recipient needs, applicable qualification window and stop. |
| subject status | Admitted Method, or candidate account plus each separately admitted Method whose enactment is claimed. |
| situations | Representative or discriminating situations selected for the question, selection criteria, any relevant matched or changed conditions, and the question or claim each addresses. |
| plan baseline | Available plan for existing Work, or intended Work for a new trial, with performers, Methods, support conditions, observations, burdens, protected conditions, stop rules and any missing plan basis relevant to the question. |
| performed Work | For a claim about a trial that occurred, identify each admitted Work occurrence, its performers at the scale claimed, enacted admitted Methods, temporal extent, containing System and relevant departures from any available plan. For a design, state what is to be performed and under which conditions. |
| relied-on conditions | Holder capabilities, Systems, Agent-performed Work, direct relations, access, assignments, permissions, authority, tools, providers, and support conditions that obtain or remain missing. |
| observations | Domain results, burdens, adaptations, failures, participant reports, direct observations, and their source or evidence-use relations. |
| reach and gaps | Claim the trial supports, source and conditions that support it, missing grounds for the intended receiving use, and conditions that would reopen the slice. |
| return | The design, test result, reading or account commissioned, with the conditions needed to interpret it, or the missing premise. Where a coherence, fit, transfer or worth decision also depends on that result, identify the contribution it makes. |

Keep these distinctions in the account and its referenced records. A table is useful when several occurrences need comparison; a single account need not use one row per position.

#### A.3.1.WT:4.3 - What Changes in Practice

The trial designer can deliver a feasible way to distinguish the alternatives before a trial date. A report about a performance identifies the actual Work, the admitted Methods it enacted, the conditions under which it took place, and the later question each observation can answer.

A failed or incomplete occurrence remains useful. It can expose a description defect, a representation difficulty, a missing support relation, a capability condition, or a situation boundary without being inflated into a universal verdict on the Method.

#### A.3.1.WT:4.4 - Design the trial around the record that will reach the recipient

What would the recipient learn if they could see each action? Now apply the reporting rule to each possible course of work. Keep the actions, stops and report together. For each report, could two courses that call for different conclusions still give it, even with everything else the recipient knows in time? If so, change the tasks, preserve a distinction that reporting removes or narrow the question with the recipient (§4.1.1). Before choosing, check whether the right to observe or the opportunity to act will expire (§5.4).

**How many tests would identify the rule?** Suppose one of *m* known rules governs the whole run, with *m* at least two. Each rule predicts a definite pass or failure on each test. Every test can pass under at most one of the rules. Check that last condition across all tests you may use. Fix the tests in advance. The recipient knows the design and receives only the agreed results. For the first two cases the performer completes every test.

* **A verdict for each test.** Two rules that never predict a pass would give the same list of failures. At least *m* − 1 rules must therefore each predict a pass, requiring at least *m* − 1 tests. If we can arrange a test for each of those rules on which only that rule predicts a pass, take one apiece. A pass identifies its rule and all failures identify the remaining one.
* **Only the number of passes.** We need *m* different nonnegative counts. In increasing order they must be at least 0, 1, …, *m* − 1. Add the predictions across rules. Each test contributes at most one to the sum, so we need at least `m(m − 1)/2` tests. Add the list of lower bounds to the same list in reverse. Each of the *m* sums is *m* − 1 and we have counted the list twice. Equality requires the counts 0 through *m* − 1 and exactly one predicted pass per test across the rules. We need not repeat a test if the available distinct tests already supply those counts. If we can choose and repeat the distinguishing tests for *m* − 1 rules freely with unchanged predictions, give one rule no test of its own and the others 1 through *m* − 1 apiece. The resulting counts identify the rule and attain the bound. If one recipient sees each verdict and another sees only the total for those same tests, a design that lets the second identify the rule also serves the first. The first can add up the passes.
* **The first failure ends the run.** Suppose only the verdicts up to that stop reach the recipient. With at least three rules, two or more predict failure on the first test. Nothing done later can separate them in that run. Which earlier action could the recipient observe, or could we start again with the same rule?

If more than one rule can predict a pass on the same test, the bounds based on one pass per test need fresh grounds. If the rule can change between tasks, compare whole accounts of those changes. If the recipient needs one prescribed decision, separate the cases requiring different decisions. If they can choose how to respond, group all cases giving the same report and the same other information in time. What response could they carry out in every case in that group? To guarantee a workable response, find one for each group and check that the recipient can make those choices together ([A.15.7 §4.2](../07-cluster-a-v---constitutional-principles-of-the-kernel/22-a-15-7---situation-responsive-work-steering-and-next-action.md#a15742---run-the-seven-step-steering-method)). Use §4.1.1 for these comparisons and §5.4 to see what survives a change in reporting.

##### A.3.1.WT:4.4.1 - Test the developer’s choice to keep or change the trial

What can the team distinguish from the present report? Hold its question fixed. If the report separates the rules, try hiding a difference it shows. If two rules could give the same report, try restoring something that would distinguish them (§4.1.1). Can the developer obtain the missing distinction elsewhere, change how the results are produced or establish that no permitted trial will do? Then keep the report fixed and change the decision. A distinction that has disappeared may no longer be needed.

Beforehand, work out which alternatives the developer might investigate first and what could reveal the order of those choices. Keep that analysis with the observer. Preserve what the developer actually received and tried before any hint (§4.1.2). If the assignment already named the loss, assess how the developer dealt with it. To credit them with noticing it independently, look for evidence before it was pointed out (§5.5).

### A.3.1.WT:5 - Archetypal Grounding

**SSFD workplace projects.** More than 300 engineers took part in the three-year automotive programme. Training led to supported workplace projects typically lasting four to six months. Of the first 100 project reports reviewed, 72 recorded SSFD use and 41 provided enough detail for further analysis. The investigators distinguished direct and indirect contributions to 95 reported instances of benefit across those 41 projects.

The published paper supplies report evidence. Apply §4.1(7) to establish an occurrence at the scale claimed. The project report, direct observation or other evidence can provide those grounds. Give the findings each source supports and identify any grounds still missing for admission or for crediting particular contributors. The slices below distinguish possible answers to the later questions without admitting Work by citation.

#### A.3.1.WT:5.1 - Preserve the Status Branch

Before using the replay, establish whether SSFD is an admitted Method for the current FPF use. If it is, each supported project occurrence may be tested for its own obtaining `enactsMethod` relation. If it is not, admit the workplace Work independently, retain the SSFD account as a candidate, and name the independently admitted Methods whose enactment relations obtain. The report statement “used SSFD” does not perform either admission automatically.

#### A.3.1.WT:5.2 - Representative and Discriminating Slices

| Slice | Reported project facts used | Evidence returned | Stop retained |
| --- | --- | --- | --- |
| Project 11 | The report concerns functional analysis of a new by-wire steering system and records 48 failure modes for four system functions, 44 new requirements and design rules, 44 test cases for individual systems, and 33 requirements and test cases for the overall system. | One bounded application account for checking whether description, representation, and support claims were usable in that project situation, plus the reported results and burdens available from the source. | A test case can be designed without having been run. These counts alone leave open steering performance, capability across the programme and the effect of SSFD alone. |
| Project 32 | The report exposes difficulty representing the relation between a closed-loop sensor and controller. | A discriminating representation difficulty for A.3.1.CC and an unlike-situation comparison for A.3.1.FT. A.3.1.CC uses the direct representation governor for the affected action and C.37 when a selection question remains; when a Method-specific cross-use profile is needed, it checks the affected action and cross-use dependency under C.37.MP:4.2. The report establishes neither selection result by itself. | Do not turn the difficulty into general Method failure or claim that Project 11 supplies the counterfactual. |
| 41-report evidence set | The investigators identified 95 instances of benefits in 41 project reports and examined how SSFD figured in those accounts, including uses of its outputs in subsequent work. | The documented outputs and the investigators' interpretation of the pathways can inform later comparison of domain results, burdens and evidence strength in C.11.MV. | An estimate of what would have happened without SSFD requires additional grounds. A claim about a participant's current capability requires evidence about that participant's work. |

**What would show that the model has lost feedback (§4.1.1)?** Some engineers modelled the main flow while leaving out control feedback. Suppose the next analyst must recover what the controller should do when the sensor reading changes. Find in the control specification what should make the controller switch commands. Choose two permitted cases that call for different commands and look at what the model shows before the controller acts. Keep the main flow the same if the installation allows that comparison. If the sensor measures the very flow you would have to hold fixed, check whether the flow alone already tells the analyst enough. To test timing, look for a change in the reading for which acting on the current and the preceding reading would give different commands. Compare what the analyst could tell when the command was due. An earlier and a later response may leave the same total (§5 of A.3.1.FT). If the same available information fits both cases but different commands are required, it cannot determine the command. To show sufficiency, derive the required command throughout the relevant range from the model and stated support. Identify any contribution from another source. Whether an analyst used that information is a separate observation question. The difficulty in Project 32 suggests this comparison but leaves its outcome open.

Use the reported workplace conditions, results, burdens and gaps separately for coherence, transfer and worth (§4.1).

#### A.3.1.WT:5.3 - EC-417 Early Stop

The [full EC-417 application](../04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference169---choose-the-method-development-result-needed-for-release-ec-417) supplies the receiving problem, alternatives, calculations and the distinct limits used below.

The team retrieved the candidate and distinguished alternatives, including five individual stops. The tailoring test caught a stale edition. The tailoring operation remained incompletely defined, and nobody tested its stop for missing permission or authority. These observations give a baseline for support. None establishes entry to B2. Find the entry under `AD-EC417-B2-Trial-1` and the dated work up to the stop (§4.1, steps 7–8).

A stop before entry leaves no B2 trial to count. Include each trial that began in the trial count. Count it once among the failures if the team enters R, has a capacity failure or has a supplier-pinout/integration-bundle mismatch failure, even if several occur. Record every reason. The team can follow the supplier Method correctly, fail the B2 trial and still save the release through recovery ([FPF.Reference §16.9.8](../04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference1698---8-return-a-proposed-whole-account-and-a-bounded-trial)).

#### A.3.1.WT:5.4 - What survives a change to the calibration report?

This constructed case illustrates how later checks can reuse the same Work while reaching their own conclusions.

`M-Unit-Review-1` requires reviewers to identify units, normalize readings and check the tolerance before release. In this trial accept a pair within 0.1 K and withhold release on an unresolved discrepancy. `WP-ME11-1` plans two temperature-sensor calibration reviews that week. `S-Rep-1` has two identical readings in degrees Celsius. In `S-Disc-1` change only one label to kelvins, keeping both numbers. Direct comparison would still pass. Correct conversion now puts the difference beyond tolerance. Will this reviewer detect it and stop release with the same support and description?

The interpretation relies on `CAP-R17-1`: holder `Reviewer-17`; calibration-report-review Work family; temperature-sensor-report envelope; measure “four of four seeded unit cases detected with description edition 4”; current through day D30; qualification record `QR-R17-1`. The qualification, assignment, permission to inspect the report, and release authority remain different facts. The trial also records description edition 4 and the manually retrieved conversion table as A.15.8.MS support inputs.

Both reviews are admitted as Work by `Reviewer-17` in `Calibration-Team-A` enacting `M-Unit-Review-1`. `W-Rep-1` (10:03–10:10) accepts the report in seven minutes. In `W-Disc-1` (11:14–11:26, one table lookup) the reviewer converts, detects the excessive difference, stops release and returns the report for correction. Check both decisions against the readings and tolerance before using them as evidence of fit. Keep the WorkPlan, Work, decisions, timing and observation account distinct.

| Later use | Evidence returned | Stop retained |
| --- | --- | --- |
| A.3.1.CC coherence | The two occurrences identify the description edition and the operations followed; neither exposed an internal contradiction in this slice. | A.3.1.WT does not conclude that the whole MethodDescription or Method construction is coherent. |
| A.3.1.FT fit or transfer | The matched pair records one changed situation condition and the resulting task observations for one current holder. | One discriminating occurrence establishes no transfer to another holder, domain, tool, or qualification window. |
| C.11.MV practical worth | The domain decisions, seven- and twelve-minute burdens, lookup, and stop are available for comparison with named alternatives. | A task pass establishes neither net worth nor causal contribution. |

If only the design was ordered, a report pair with the stated controls, available reviewer, observation points and interpretation can complete it before `W-Disc-1` takes place. If that trial was ordered and the reviewer has yet to perform it, return `missing-performed-work` for the outstanding performance. If only the evidence is requested, an adequate earlier report of comparable Work may already settle the relevant question. State which observation it supplies and which conclusion it supports.

If the method itself has yet to be established, report `missing-method-admission` for the claim that this work enacted it. A missing qualification record can leave `missing-capability-basis` for a claim about the reviewer. If the claim needs a direct relation the evidence does not establish, identify that gap as `missing-direct-relation` (§4.1).

Suppose instead that an expert chose the pair and a trainee ran the comparison. Observing both actions lets us attribute the comparison to the trainee. For the design assignment, look first for work in which the trainee chose the contrast with the support they will have. If the assignment still turns on that ability and the evidence is insufficient, give the trainee another report and observe which contrast they choose (§4.1). If we also withdraw the conversion table, a failure with the changed units and reduced support leaves open which change mattered. Compare the effects of changing each condition alone before attributing the failure.

**What can the verdicts alone tell us (§4.4)?** In `W-Disc-1` we already know the reviewer converted the values. Suppose instead that future reports will show only whether each pair of readings passed the comparison. Could we tell three proposed rules apart? Assume the reviewer applies one rule without error to every pair in the trial. A stop withholds approval of that pair. The reviewer still examines every other pair. The three possibilities are to compare temperatures in common units, compare just the displayed numbers, or stop whenever the units differ. For this exercise accept a difference up to 0.1 K under the first rule and a numerical difference up to 0.1 under the second. A pass settles only this comparison. Each pair uses Celsius and kelvin.

One pass or stop cannot distinguish three rules. Keep the temperature fixed and change its numerical expression, then keep the number fixed and change the temperature. For a temperature reading, add 273.15 to the Celsius value to obtain the kelvin value ([NIST, SI Units – Temperature](https://www.nist.gov/pml/owm/si-units-temperature)).

| Proposed rule | 20 °C and 293.15 K | 20 °C and 20 K | Number of passes |
| --- | --- | --- | --- |
| Compare temperatures | Pass | Stop | 1 |
| Compare displayed numbers | Stop | Pass | 1 |
| Stop on mixed units | Stop | Stop | 0 |

With a decision per pair the two tasks suffice. If the first pair passes, that one answer already distinguishes the first rule. If only the total survives, the first two rules tie. No two such mixed pairs can give three distinct totals. Each pair can pass at most one of the first two rules, since the conversion shifts the number by 273.15. For distinct totals alongside zero, one rule needs at least one pass and the other at least two. Give one kind of agreement more weight. Add a third pair at the same temperature in both units, for example 10 °C and 283.15 K. The totals are now 2, 1 and 0 respectively. A colleague who sees all three verdicts can recover that same total. The two recipients can share one trial (§4.4).

**What if the first stop ends the entire trial?** On any first mixed pair, at least two rules would stop. The recipient could get the same final record under both. No ordering or number of later pairs can guarantee identification in that trial. We would need a different observation, such as a record of how the reviewer reached the decision, or permission to run separate trials under the same rule.

If the reviewer can switch rules between pairs in the full trial, two stops could also come from comparing numbers on the first task and temperatures on the second. And if the question concerns a requirement to convert, even a series of correct conversions could come from a reviewer free to skip them. Check the applicable procedure separately (C.11.MV:4.4). Return to §4.4 when the alternatives, permitted variation between tasks or observations available to the recipient change.

#### A.3.1.WT:5.5 - Did the developer notice that the trial needed revision?

Now investigate how the developer revises the test in §5.4. The reviewer still applies one fixed rule. Give the developer the three possible rules and the two pairs used when a verdict came back for each. Keep the earlier analysis of totals with the investigator. A replacement instrument processes one batch of exactly two mixed pairs. The team has only the instrument’s report and knows the submitted pairs. The developer can change one or both pairs before submitting the batch. In this example the developer is responsible for giving the team a way to identify the rule from the report, or for explaining why this cannot be done.

Suppose the new instrument returns only the number of passes. Asking the developer to “find two rules with the same total” supplies a way to detect a failure. To observe who notices that the old test has become inadequate, let the developer encounter the new reporting specification in the ordinary job. Check what they did before anybody requested a revision. Did they look for another source of the lost distinction, try to change the readings or show that no change to the batch would do? If you have already asked for a new test, you can still observe how they construct it.

**Predictions for the observer.** One account predicts that after finding a tie the developer will propose different readings and work out their verdicts. Another predicts that the developer will first classify all possible mixed pairs by which rules would accept them. Each pair adds at most one pass across the three rules. Two pairs therefore supply at most two passes, whereas three distinct nonnegative totals require at least three passes in all (0 + 1 + 2). The developer who derives this bound can rule out every change of readings before trying any.

A developer could also try new readings, then discover that bound. The final proof alone leaves the order open. If a program supplied the classification, the developer could still have devised the proof without having thought of grouping the pairs (§4.1.2).

**When should the old test survive?** Keep the job and work out what would follow if the replacement reported the position of the first passing pair, or zero if none passes. With the old pairs in order, the rules in the table give 1, 2 and 0 respectively. Alternatively, keep the total alone and ask only whether the reviewer follows the rule of stopping on every mixed pair. For the old batch, zero identifies that rule. Either of the other two gives one pass.

**Back to method development (§4.4.1).** Vary separately what the next performer can observe and what they must decide. This lets you compare attempts to change the method with a justified decision to retain it. To learn which attempt the developer made, you still need the work itself or evidence of it.

### A.3.1.WT:6 - Bias-Annotation

| Bias | Likely drift | Repair |
| --- | --- | --- |
| plan-completion bias | Planned or represented activity is reported as performed trial Work. | Admit each actual Work occurrence separately; otherwise return `missing-performed-work`. |
| candidate-laundering bias | Constituent activity is reported as enactment of the candidate whole. | Preserve the candidate account and name only separately admitted enacted Methods. |
| success-selection bias | Convenient positive occurrences stand in for the intended situation family. | State the situation-selection criteria and select a discriminating situation when the later question needs one. |
| instrument bias | Logs, reports, or telemetry are treated as the Work or result. | Keep the occurrence, result, record, and evidence-use relation separate. |
| capability inflation | Training or one success becomes a holder capability claim. | Require the A.2.2 holder, Work family, envelope, measures, window, and evidence. |
| causal inflation | Reported benefit or association becomes Method-caused effect. | State the observation level and missing comparison or causal basis. |
| trial-judgment collapse | One trial record decides coherence, fit, transfer, and worth at once. | Route evidence to A.3.1.CC, A.3.1.FT, and C.11.MV according to the selected receiving questions. |

### A.3.1.WT:7 - Conformance Checklist

- [ ] The commission identifies the design, new performance or assessment of existing observations that is owed, and the question the recipient needs answered.
- [ ] The Method is admitted, or the proposed whole remains a candidate account throughout.
- [ ] Every claimed enacted Method is independently admitted; no candidate whole is said to be enacted.
- [ ] Situation-selection criteria are named, and every discriminating situation states the claim it can distinguish. If the performer must supply a selection, the instructions, material and ordinary assistance leave that selection open. If the question is how a developer devised a test, what choices did the investigator already make in setting the task?
- [ ] When comparing explanations, the design identifies which records the recipient could still get under conflicting answers and which findings would settle the question (§4.1.1).
- [ ] For a design commission, the assigned participants can carry out their tasks and obtain the planned observations under the proposed conditions. For an order to conduct the trial, establish the specified performance and observations. For a simulation or demonstration, identify what was actually performed.
- [ ] Each claimed Work occurrence independently satisfies the admission basis in §4.1(7).
- [ ] Capability, System use, assignment, permission, authority, support, operation binding, and result relations are asserted only from their own bases.
- [ ] For an occurrence being assessed, the record identifies the conditions, deviations, adaptations, burdens, observations and domain results relevant to the trial question, with any material gaps.
- [ ] For each report the intended recipient could obtain in time and is entitled to see, derive which answers remain possible with their stated information (§4.4). For performed Work, show what follows about the occurrence from the accessible sources and where the evidence runs out. Each use that depends on a causal explanation has grounds for that inference.
- [ ] The result separates any selected A.3.1.CC, A.3.1.FT and C.11.MV uses and supplies evidence or gaps without claiming their judgments.

### A.3.1.WT:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “The rehearsal ran, so the Method was trialled.” | Recover actual Work and its enacted admitted Method; otherwise keep the rehearsal at its supported status. |
| “The team enacted the candidate Method.” | Admit the Work, preserve the candidate account, and name only independently admitted Methods whose enactment relations obtain. |
| “Everyone was trained, so capability was controlled.” | Record training separately and recover the holder capability input used in interpretation. |
| “The log proves the task occurred and succeeded.” | Use the log as evidence for independently admitted Work and a separately established task result. |
| “Most reports were favourable, so the Method transfers.” | Send the occurrence evidence and situation differences to A.3.1.FT; do not make the transfer judgment here. |
| “Reported benefit proves the Method caused the outcome.” | Preserve what participants reported and how the study classified those reports. Establish the additional basis needed before using them to attribute the outcome to the Method. |

### A.3.1.WT:9 - Consequences

A design shows which conclusions the recipient could draw from the observations that would reach them, including after an early stop (§§4.1.1, 4.4). A suitable earlier record can answer an evidence question. If a new trial is due, deliver its observations and limits. Failures can supply evidence even when their causes remain open. Several inquiries can use the same occurrence on their own grounds.

Designers must check feasibility and the reach of the proposed observations. For a claim of performed trial Work, establish the performer, enacted Method and situation, together with the capability, support, direct relations, burdens and source limits that affect the receiving question. A costly trial may still leave the question open.

### A.3.1.WT:10 - Rationale

Actual Work gives these inquiries a common empirical base. A record can establish which operations took place and whose work they were. Its bearing on coherence, fit, transfer, worth, capability or the cause of a result depends on what each inquiry asks. The same occurrence can inform several decisions within those limits.

Representative situations answer typical-use questions; discriminating situations test a stated difference or boundary. Select either or both according to the receiving question. Their selection does not create statistical representativeness or a universal situation taxonomy.

### A.3.1.WT:11 - SoTA-Echoing

| Source | Contribution | Boundary and practitioner implication |
| --- | --- | --- |
| Yildirim, Campean, and Uddin, [function-modeling evaluation in industry practice](https://doi.org/10.1017/dsj.2026.10056) | The investigators traced how engineers used SSFD across different projects and interpreted the documented links between its use and reported benefits. **Adapt** the feedback difficulty to compare the commands the controller should issue, keeping the main flow fixed where feasible (§5.2). | The reports concern one automotive OEM and a larger methodology. A claim about the effect of changing SSFD alone, or about another workplace, requires grounds specific to that question. |
| Tsai, Zdravkovic, and Söder, [DBE-design Method action research](https://doi.org/10.1007/s10270-022-01068-z) | In §3.3 the cycles of action research inform a design for a health-services ecosystem. **Adapt** by recovering the starting arrangement and changes at each cycle (§4.1, step 8). | The evaluation is ex ante and case-specific; it establishes neither long-term effect nor transfer to the other elicited domains. |
| Faludi, Yiu, and Agogino, [empirical tests of sustainable-design Methods](https://doi.org/10.1017/dsj.2020.17) | **Adapt** the comparison of individual activities and ways of thinking. Reopen a participant’s overall rating when the next trial changes one activity (§4.1, step 9). | Immediate self-report establishes neither long-term product results, causal superiority, nor the effectiveness of recombined variants. |
| Türker, Hierons, Barlas et al., [Incomplete Adaptive Distinguishing Sequences for Non-deterministic FSMs](https://eprints.whiterose.ac.uk/id/eprint/200869/1/Adaptive_Distinguishing_Set_of_NFSMs_accepted.pdf), 2023, Definition 3.4 | An adaptive test defined at both states separates them when the two sets of possible complete input and output traces have no trace in common. | **Adapt** in §4.1.1. Require a common feasible next test while the chooser cannot tell the situations apart. Compare what can actually reach the recipient. A summary can erase the separation. |
| Petrenko and Yevtushenko, [Adaptive Testing of Deterministic Implementations Specified by Nondeterministic FSMs](https://dl.ifip.org/db/conf/pts/ictss2011/PetrenkoY11.pdf), 2011, §2 | A deterministic implementation may conform by exhibiting only a subset of the traces its specification permits. | **Adapt** in §4.1.1. To establish which rule applied in a workplace, check the authority and scope of the instruction. The observed conduct can comply with both a permissive and a stricter rule. |

### A.3.1.WT:12 - Relations

- B.1.5.CM supplies an admitted Method or a status-preserved candidate account and may supply a realization or trial plan; it does not supply performed Work.
- A.3.2.DE supplies MethodDescription content or candidate-account content for the trial question. A.15.8.MS supplies supported material and task conditions or a retained configuration set, split boundary, or gap; A.3.1.WT consumes only the obtaining support inputs and preserves every unresolved status. Neither pattern establishes trial Work or its result.
- RMP.10 may supply a reconstructed candidate account and a trial question while preserving the candidate branch.
- `A.3.1` governs Method admission; `A.15.2` keeps the WorkPlan separate; `A.15.1` governs each Work occurrence; `A.2.2` governs capability inputs; `A.10` governs relied-on evidence paths.
- A.3.1.CC consumes evidence for construction and description coherence, A.3.1.FT consumes situation evidence and any comparisons needed for the selected fit or transfer question, and C.11.MV consumes results, burdens, alternatives, and evidence strength for practical worth. None of those conclusions is returned by A.3.1.WT.

### A.3.1.WT:End
