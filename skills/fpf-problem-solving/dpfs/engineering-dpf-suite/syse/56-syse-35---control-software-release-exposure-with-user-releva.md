## SYSE.35 - Control Software Release Exposure with User-Relevant Signals

> **Status:** Stable

> **Normativity:** Guidance within the stated software-release use; examples are illustrative.

### SYSE.35:1 - Problem frame

Use this pattern to design or evaluate bounded exposure of a software change. Start with the user task, the effects the exposure must limit and the evidence needed for the next decision. For a proposed design, identify the candidate and the deployment conditions it will require. Establish which deployment conditions and tests must hold before first use (SYSE.41), including live work taken up at startup.

The first result is a design for limited exposure. Identify the affected task, comparison, users, observations, decision rules and recovery action. During exposure ask whether to stop now and what, if anything, the comparison establishes about widening use. A stop can be justified while the comparison is inconclusive. The release holder authorizes exposure and decides whether the evidence supports the proposed next step.

Do not require a canary for every change. A useful evaluation may be impossible when the relevant event is indivisible, too rare within the allowed interval, or has an irreversible consequence that cannot be bounded. Use a different qualified risk-reduction Method in those cases. A deployment whose actual state is still unknown returns to SYSE.41.

### SYSE.35:2 - Problem

A small deployment can still produce a large consequence through shared state or dependencies. A quiet dashboard can also reflect the wrong user task, absent instrumentation or too few relevant observations rather than a good change.

A comparison is misleading when candidate and control differ in workload, configuration or observation. Successful platform delivery does not demonstrate successful use of the delivered application. Exposure control must therefore connect the runtime identity to the user task being assessed and the action available on each outcome.

### SYSE.35:3 - Forces

| Force | Practical tension |
| --- | --- |
| Limited impact and informative observation | A tiny population reduces exposure but may never exercise the changed behavior. |
| Comparability and ordinary use | Controlled comparisons improve attribution while users, workloads and shared dependencies continue changing. |
| Prompt response and causal certainty | A credible harmful effect may justify reducing exposure before the full cause is known. |
| Technical reversibility and retained effects | Routing can change quickly while data writes, messages or other consequences persist. |

### SYSE.35:4 - Solution

#### SYSE.35:4.1 - Recover the candidate, task and permission

For the exposure design, specify how to establish the deployed artifact, effective configuration, data state and dependencies needed for the intended use. If the first run will already take live work, isolate it where prior testing on the running installation is required. Without that isolation, such a start is inadmissible. Where the terms allow, qualify and authorize a limited initial exposure on available grounds, with immediate verification and a protected stop. Establish the actual configuration and the interval the evidence covers. For a claim about a user task, use a deployment test or other evidence that covers the task itself.

Name the service and users whose experience is at issue. Apply SYSE.36 to that subject and task population. A platform deployment-path objective and an application-use objective are separate even if the same dashboard displays both.

Which task could the change improve, and what could go wrong before the team could intervene? Obtain the agreed behavior for that task, its reliability objective where applicable and the limit on exposure. Identify who can authorize each step and which actions have been delegated. If the holder permits only an isolated exercise, use it to develop the wider plan. Obtain the corresponding authorization before exposing users.

#### SYSE.35:4.2 - Choose the comparison and exposure unit

Choose an exposure unit that preserves the task and the effects at issue, such as a whole session or a batch. For an absolute stop condition, establish whether the condition holds in the exposed population. For a claim about the candidate’s effect, establish a suitable comparison, including the control population when using a concurrent control. State which decision each observation can support.

Account for task mix, resource conditions, data, time variation and other changes. Where requests from one task can cross candidate and control, preserve enough attribution to understand the result. A shared database or dependency can transmit the candidate's effects to the control; check whether the separation needed for this comparison holds.

Compare bounded exposure with alternatives such as a controlled representative exercise, independent feature activation through a qualified feature-flag or experiment configuration, or a planned cutover. Choose an arrangement that can both limit consequence and supply useful evidence. Increase exposure only when the additional information justifies the consequence within the authorized limit.

#### SYSE.35:4.3 - Decide when to stop and whether to widen use

Select observations that can reveal the consequential failures of the changed user task. Include correctness, delay and missing results as the task requires. Infrastructure indicators can help explain effects but do not automatically define user success.

Set the interval, observation delay, comparison and standards of evidence before exposure. Decide which events call for immediate protection and whether losing observation itself makes continued exposure unacceptable. Check the time from the first possible harmful effect through detection and restriction to a verified stop. Include effects on work already in progress. If that delay would let the change exceed its permitted impact, limit the exposure further or arrange an isolated exercise. Use an appropriate statistical or domain Method for quantitative inference. A few successful attempts can still leave the probability of a rare failure open.

Check the stop rule first. If it applies, act under the current authorization and withhold expansion. Keep any warranted comparison, including a favourable one. State what remains open about performance or cause.

| Outcome | Meaning and dependent action |
| --- | --- |
| Proceed basis | The evidence and comparison meet the agreed criteria for this population and interval, with no applicable stop. Submit the next step for a decision or carry it out if the release holder has already authorized it on these grounds. |
| Criterion for widening failed | Withhold the proposed expansion. Apply the stop rule to current use. A limited trial may still serve another permitted purpose. |
| Inconclusive | The comparison is still open. Keep wider use on hold. Continued observation is possible only within the permitted scope and duration and while protections hold. |

When the comparison is inconclusive, ask what another interval could reveal. Extend observation within the grant if the missing tasks can occur and their results will arrive in time. Otherwise repair the measurement, select a representative exercise or abandon this exposure strategy. If exposure must end by a fixed time, work back from it. Allow time to restrict use and verify the stop unless an extension is already in force.

#### SYSE.35:4.4 - Qualify the stopping action

Determine what reducing exposure does. It may stop new task assignments, drain current tasks, change routing or disable a qualified feature. Observe the resulting state; a sent command is not proof that the candidate is no longer affecting users.

Use SYSE.34 for retained data and interface conditions. Returning traffic to an old executable is allowed only while that executable remains compatible with the actual state. Identify effects that persist after routing changes and who can resolve them.

Make the response available to the person or mechanism authorized to stop exposure. If the proposed stop requires unavailable access, an unsupported old runtime or a data restoration that has not been qualified, repair that premise before relying on bounded recovery.

#### SYSE.35:4.5 - Observe, act and retain the limits

During the permitted exposure, check that observations concern the named candidate and task and the comparison basis in use. Respond to credible harm without waiting for a complete causal account when the qualified stop is justified. Continue diagnosis through SYSE.38 as needed.

After reducing exposure, verify the user result and residual effects. After an adequate favorable result, return only the scope the evidence supports. Wider use, a different workload or changed state may need another decision.

Retain the useful observations and any unresolved question in the working release account.

#### SYSE.35:4.6 - Construct an exposure sequence that can answer the release question

Start with the consequential difference introduced by the candidate. A changed form needs attempts using that form and its meaningful data variants; a changed scheduler needs enough whole jobs to expose assignment and completion behavior. Choose a unit over which the difference and its effects remain interpretable. For a stateless read it may be a request. For a multistep edit it may be a session or user cohort. For a job that runs for hours it may be a complete job and its output. Randomly distributing individual requests can spoil a comparison when one task then crosses incompatible versions or shares mutable intermediate state.

Choose the comparison for the available system. Concurrent candidate and control populations can reduce time-related differences, but only if task assignment, workload and dependencies make their results comparable. Before/after observation can be useful when concurrent operation is impossible; account for intervening demand and environmental changes and retain its weaker attribution where those cannot be controlled. An isolated replay can exercise a rare harmful case without live exposure, provided recorded inputs and simulated dependencies represent the behavior being judged.

Separate absolute protection from relative comparison. If candidate and control both fail because a shared database is saturated, their similar error rates are not a healthy result. Keep an absolute task or service limit that can stop the exposure even when relative comparison is neutral. Conversely, a control's unrelated failure should not automatically condemn the candidate: investigate whether the compared populations and conditions still answer the chosen question. A release observation can justify protecting users before it establishes which component caused the harm.

Choose successive exposure bounds from the information and consequence at each step. A first step can establish installation and basic behavior; another can cover ordinary task variants; another can reveal sustained resource or dependency effects. Reuse applicable observations rather than replaying every earlier exercise, but obtain the evidence introduced by the wider scope. The fraction of traffic alone is insufficient: ten percent of an infrequent task can yield no useful observation, while one percent of a high-impact write stream can already create extensive persistent effects.

Select the duration from task completion, observation delay and the failure mechanism. A latency comparison can stabilize sooner than a memory leak, cache invalidation, scheduled job or end-of-day reconciliation. Exclude or model warm-up behavior deliberately instead of letting it silently decide the result. Make sure the metric window contains candidate observations from the intended interval; a long aggregate dominated by the previous version can hide a new failure. For a rare-failure probability, obtain a suitable statistical design rather than choosing a convenient count of successes. For a known unacceptable semantic defect, one demonstrated occurrence may already be decisive under the acceptance rule.

At each step, decide what a favorable result permits next and which condition requires a pause, stop or return. Make widening an explicit operation with the required authority. A qualified controller can carry out the steps delegated to it. If interpreting a signal or authorizing wider exposure requires a further decision, give the evidence and alternatives to the party equipped and authorized to decide. Obtain a named decision maker’s approval whenever the release terms require it. If stopping cannot bound the relevant harm, replace the exposure strategy before running it.

For example, in ParcelWorks, a session-bound cohort keeps a complete edit on one form version. For a directed exercise select absent, empty and non-empty address tails, because those distinguish the changed behavior; general browsing cannot substitute for them. After those cases pass, a later step can study ordinary edit load and response time. For an asynchronous importer, use whole import batches and compare validated output after completion instead. In that case a five-minute window containing only job starts cannot establish successful import, even if every start request returned promptly. The same construction changes its unit and duration while retaining the result question.

### SYSE.35:5 - Archetypal Grounding

This example distinguishes evidence for a stop from evidence for a wider release. In this constructed ParcelWorks case, SYSE.41 has established a candidate application h2/c2 on two isolated instances, with a successful bounded deployment test. The old h1/c1 pool serves ordinary traffic. The data construction from SYSE.34 retains the old address contract, so a qualified return remains possible. The release holder permits a limited session cohort and delegates stopping to the duty engineer. Under the agreed stop rule a single hidden non-empty address line stops further use of the new form. The holder has also approved returning interrupted edits to the old form for confirmation.

The changed task is viewing, editing and saving an address. The application owner specifies that the form must display both parts correctly and save the edit the operator chose. A change to the street number alone should preserve the presence or absence of the line break after the first line. SYSE.34 §5.1 shows how the operator can also change that choice. Compare correct address use under each form’s own contract. The layouts can differ.

The team records which version served each attempt. It checks the display and compares the intended edit with the submission, then the submission with the acknowledged version. Use a controlled edit or other authorized observation of the choice and a snapshot or a controlled read to distinguish later edits from corruption. If the team can observe only what reached storage, the form comparison remains open. For the next step the holder wants a successful edit for each case, with no tail, an empty tail and a non-empty tail, under the agreed comparison and response limits. General visits and reply codes leave those questions open.

In the first constructed interval, nine general application requests reach h2/c2, but none uses the changed address form. The relevant task has no observations. At the same time, the platform has completed ten supported deployment requests successfully within its own agreed response bound. Those are good platform observations, not evidence about the application form.

| Observation | Exposure conclusion |
| --- | --- |
| Nine candidate requests, none exercising the changed form. | Inconclusive for the form change; relevant evidence is missing. |
| Ten successful platform deployment tasks. | No change to the application conclusion; this is another measured subject. |
| One h2/c2 form attempt hides a non-empty tail, although storage is correct. The empty-tail case is still missing. | The engineer stops use of the new form immediately. The comparison across all three cases remains incomplete. |
| An attempt lacks the version identifier needed for comparison. | The comparison remains open. Apply any independent stop that covers the observed effect, and check whether continued exposure is still permitted. |
| In a separate exercise all three cases pass with the agreed observations and comparison. | The holder can consider the next step, a trial under ordinary edit load. Starting it needs the corresponding authority. |

In the adverse example the deployment succeeded, but the form hid a line. The duty engineer keeps or restores ordinary routing to the qualified old pool, halts use of the faulty form for unfinished edits, checks which saves took effect, and verifies that the old form still reads and preserves the current data. Return any recovered unsaved edits to the user on the old form for confirmation. Ask the user to re-enter missing text. Resolve any uncertainty about the saved version before overwriting it. Diagnosis of the hidden tail can then proceed without continuing unnecessary exposure.

If the state had crossed SYSE.34's incompatible boundary, that routing return would no longer be a sufficient recovery. The release holder would need the qualified forward repair or restoration result rather than a misleading “rollback complete” message.

The [Argo Rollouts analysis model](https://argoproj.github.io/argo-rollouts/features/analysis/#inconclusive-runs) provides a concrete implementation comparison: an inconclusive analysis can pause progression for a decision. Its status does not choose the right metric or guarantee that missing observations were configured correctly.

While the comparison stays open, keep wider use on hold. Allow for the time to stop within the grant (§4.3).

### SYSE.35:6 - Bias-Annotation

Release pressure can turn every neutral signal into permission to proceed. A convenient cohort can also avoid the very behavior being changed. Inspect relevance, missing observations and shared effects, and preserve a legitimate inconclusive outcome even when the planned release interval is ending.

### SYSE.35:7 - Conformance Checklist

- Both the first effect on live work and any expansion have the required qualification and permission (§4.1).
- Subject, users, task and acceptance meaning are distinct from platform-delivery success.
- Evaluate any immediate stop on its own evidence. Does the evidence support expansion, rule it out or leave it open? What is missing?
- A stop takes effect even while a comparison is open. A favorable comparison supports only the next decision covered by its evidence. The exposure stays within its grant.
- The stop/recovery action is authorized and compatible with actual retained state.
- Wider exposure is not inferred from a quiet dashboard or a controller's success label.
- Residual effects and restored user behavior are observed after stopping.

### SYSE.35:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Count all application traffic as evidence for a rare changed task. | Observe the relevant eligible attempts or return insufficient evidence. |
| Treat platform deployment success as application acceptance. | Measure the application task under its own meaning and configuration. |
| Stop routing and assume every effect vanished. | Account for in-flight work, retained data and shared dependencies. |
| Automatically accept missing or empty metric results. | Configure and exercise the intended missing-evidence disposition. |

### SYSE.35:9 - Consequences

Bounded exposure can reveal defects while limiting affected use. It costs comparison design, observation and recovery capability, and it can delay a decision when relevant traffic is sparse. When the result is inconclusive, identify the missing evidence and decide whether to obtain it through another observation, use a different exercise or stop pursuing this exposure.

### SYSE.35:10 - Rationale

Exposure is useful as an engineering move only when it produces relevant discrimination and supports a qualified response. Runtime identity, task meaning and recovery conditions connect the experiment to actual consequences. A comparison alone does not create permission to impose those consequences.

### SYSE.35:11 - SoTA-Echoing

For bounded release evaluation, **adopt and adapt** the 2018 [SRE Canarying Releases](https://sre.google/workbook/canarying-releases/) treatment. It explains candidate/control selection, contamination, timing, absolute protection and long-running work. Section 4.6 applies those considerations to choosing a task unit and a sequence whose observations can decide the next exposure.

**Adopt** an explicit inconclusive outcome, concretely supported by [Argo Rollouts analysis](https://argoproj.github.io/argo-rollouts/features/analysis/#inconclusive-runs). The tool can enact a pause but cannot establish task meaning or adequate evidence. Compare concurrent canarying with replay, before/after observation and planned cutover according to representativeness, shared effects, consequence and available stopping action.

Reopen the arrangement when the changed behavior, workload, telemetry, data compatibility or recovery permission changes. A favorable smaller exposure supports the comparison for the observed population and interval. Wider use depends on its own conditions and permission.

### SYSE.35:12 - Relations

SYSE.41 supplies the observed deployment; SYSE.36 supplies matching task measurement and objectives. SYSE.34 bounds stateful return, SYSE.38 supports diagnosis/restoration, and SYSE.40 addresses overload that can contaminate exposure. SYSE.4 governs evidence reliance and SYSE.14 the release decision.

### SYSE.35:End
