## E.23.CAE - Capability Access and Expression Differential Probe

> **Tech-name:** `CapabilityAccessAndExpressionDifferentialProbeMethod`
> **Plain-name:** test whether a capability is unavailable, unrecognized, unexpressed, unadapted, unenacted, or changed
> **Type:** Method-description pattern for an observation-first differential probe; coordinated with `E.23` and `E.23.CDI`
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### E.23.CAE:1 - Problem frame

**Use this when** one identified holder previously produced a result, passed a qualified reference test, or has a current capability claim for a named Work family, but performance now fails, transfers poorly, or changes with conditions. Use it only when the next question depends on distinguishing at least two of these possibilities:

- the demand lies outside the claimed capability envelope;
- a performer, tool, record, interface, authority, state, or other support is unavailable;
- an available response is not selected as applicable;
- a response cannot be accessed or activated;
- context or interference changes expression;
- an available response cannot be adapted to the changed demand;
- the response cannot be enacted in the current performer arrangement; or
- the holder's capability has actually changed.

**First useful move.** State the case in ordinary language:

> This holder has a qualified capability claim or prior result for this Work family under these conditions. Describe what happened under the present demand and what, if anything, fell short. First compare what the demand requires with the qualified range and the available support (§4.1). For a question about changed performance, compare available observations under a qualified reference condition and under the present demand. Reuse them when the holder, relevant conditions, update state and evidence requirements match the receiving question. A separately commissioned fresh attempt or independent observation is due on its own terms. Derive what each remaining explanation predicts. Obtain a further safe contrast without development only where the difference can help settle the open question. Report which failure came first when the observations establish an order. If a needed reference cannot be obtained, return the missing basis or an unresolved disposition.

**First useful result.** Return the controlled observations, one or more qualified differential dispositions, the competing explanations still relevant to the inquiry, the limits of the result, and candidate routes to the patterns or domain Methods that could receive it. The disposition can inform a later choice. It does not choose or authorize the next Work or establish that the Work was performed. The probe result alone does not establish hidden memory or a causal mechanism. Either claim needs further grounds specific to this holder.

**What changes in practice.** One failed performance alone does not show that the capability or memory disappeared. If you have only a report of failure, compare what should have reached the holder with what you can establish actually arrived. Follow the response as far as the evidence allows. Trace separately how the observer obtained the report. Try explaining the report by a change to the work and by a change to its observation. Compare what each would predict where you can observe a difference safely (§4.2). Consider what a cue might reveal or a change in routing might affect. If an existing instruction selects development or redesign when the observed condition obtains, apply it within its terms. Where the choice remains open, obtain the authorized steering decision. Establish separately what was carried out.

**What this buys.** The probe can recover a still-available response, avoid unnecessary redevelopment, locate an observed failure in a contribution or in its coordination with others, and return a smaller next question to the applicable pattern or domain Method. It works across unlike holders because the common part is the contrast and disposition, not one theory of memory, organization, learning, or model internals.

**Not this pattern when.**

- Use `A.2.2` when only the holder, Work family, envelope, measures, evidence, or currentness of a qualified holder-ability claim must be stated.
- Use `A.15.8` when one Work or WorkPlan configuration and its recovery relation already bound the whole question.
- Use `E.23.CDI` when capability development has already been selected and the live question is the intervention and representative transfer check.
- Use `A.15.7` when ongoing Work merely needs one next action; use `C.11` only when a current chooser and `OptionSet` already exist and comparison can change the choice.
- Use the direct domain Method when a human memory mechanism, organization routine, continual-learning algorithm, robotic controller, medical condition, safety rule, threshold, or intervention is the live subject.
- Infer capability only within the scope and conditions warranted by the occurrence and its supporting evidence. Use replay, simulation, staged testing or another protected evidence route when a live probe would be unsafe.

### E.23.CAE:2 - Problem

Apparent capability loss compresses different failures into one sentence: “they knew it yesterday,” “the organization forgot the routine,” “the model catastrophically forgot,” or “the robot cannot do it anymore.” Each sentence can trigger expensive or harmful Work before anyone checks whether the old response still appears under a qualified condition.

The opposite error is to explain every recovery with one theory.

Human sensorimotor memories can be expressed according to contextual inference; conceptual knowledge can remain inert until relational retrieval. Organizational performance can depend on roles, rules, records, artefacts, and authority; an AI function can remain represented while its activation is biased; a robot can retain a policy while sensing, state estimation, actuation, or configuration prevents enactment. These structures are not one memory system.

The reusable problem-solving move is narrower: bind one capability claim, control further change long enough to compare conditions, recover a reference response where possible, separate observable positions, retain rivals, and return an evidence-bounded disposition. The method must admit both genuine capability change and an unresolved result.

### E.23.CAE:3 - Forces

| Force | Tension |
| --- | --- |
| Exact claim versus familiar story | “Forgot” is recognizable, while the probe needs one holder, Work family, envelope, prior basis, current demand, and window. |
| Recovery versus transfer | Reappearance under an old condition can reject simple global loss, while it does not establish capability in the changed condition. |
| Controlled contrast versus ecological realism | One changed factor helps discriminate rivals, while actual contexts can be coupled, sequential, and partly hidden. |
| Observation versus mechanism | A shared contrast can guide unlike holders, while human memory, organizational routine, AI routing, and robotic control need different explanations. |
| Probe versus intervention | A clean contrast should avoid new learning or updating, while repeated trials can themselves train, prime, fatigue, adapt, or reorganize the holder. |
| Useful disposition versus premature choice | The result should change the next question, while it must not become a `ChoiceResult`, authorization, or selected Work. |
| Information versus safety and cost | Another contrast can reduce uncertainty, while live probing can be unsafe, disruptive, slow, or too expensive. |

### E.23.CAE:4 - Solution

#### E.23.CAE:4.1 - Bind the claim before probing

Name only the values that can change the probe or its later use:

1. the holder System;
2. the named Work family or current demand;
3. the capability envelope, measures, evidence, and qualification window currently relied upon;
4. the prior qualified result or reference condition;
5. the present failure or unstable expression;
6. the relevant performer and support configuration;
7. any development, rehearsal, procedure change, parameter update, model update, calibration, or other change that must be held fixed where safe;
8. what the probe must preserve for the holder and others who depend on the work, and how far the available means, applicable rules and permissions let the investigator vary the work or its setting; and
9. the receiving question that a differential observation could change.

If the holder or Work family is unclear, return to `A.2.2`. If the current demand is outside the claimed envelope, return `outsideClaimedEnvelope` and stop the loss diagnosis. If a known configuration failure fully explains the case, use `A.15.8` and stop here.

Use this compact record only when another use needs it:

```text
CapabilityAccessExpressionProbe@Use:
  holderRef:
  workFamilyOrDemand:
  claimedEnvelopeAndWindow:
  priorReferenceCondition:
  presentObservation:
  controlledChangeCondition:
  protectedConditions:
  disposition:
  strongestSurvivingRival: <leading rival and grounds, unranked, or none within the tested scope>
  unsupportedUse?: <only a materially unsupported use at issue>
  candidateRoutes:
```

Use the optional form with the observations and the alternatives still open. In `strongestSurvivingRival` report a preference only when the evidence and comparison criterion warrant one. With several outstanding possibilities give them together or point to their comparison. The form introduces no new FPF kind.

#### E.23.CAE:4.2 - Run the differential probe

1. **Check the demand against the claim.** Confirm that the current task belongs to the Work family and capability envelope being relied upon. Compare measures and qualification windows before calling a difference loss or transfer failure.
2. **Recover the relevant configuration.** Name actual or intended performers, roles, tools, records, interfaces, authority, environmental conditions, state, and other supports only where their direct rules apply. Use `A.15.8` when the question concerns one Work or WorkPlan configuration.

   Select the scale of the observation from the demand that failed. If it concerns one performer's action, a record of that action may suffice. If it concerns a joint result, ask whether all the observed actions could succeed separately while their timing, handover or use defeats the result. Compare the arrangements that differ in the relevant relation. Keep the conditions in which each observation was made.
3. **Hold development and updating fixed.** During the contrast, avoid new teaching, rehearsal, procedure rewrite, fine-tuning, parameter update, recalibration, or other development where safe and feasible. If the probe necessarily changes the holder, mark the affected distinction unresolved or narrow the claim.
4. **Return to a qualified reference condition.** Use matching observations for the diagnosis. For a fresh attempt or independent observation specified in the commission, establish who carried it out and under what conditions. When a return would distinguish live explanations or establish availability under the reference condition, and the evidence is still insufficient, safely recreate a previously successful or separately qualified condition without further development. A return such as `A → B → A` can show whether the response reappears on return to the reference setting. If the receiving question concerns independent choice in B, the preceding A attempt may itself suggest the choice. Obtain an observation of B before that reminder, or use an earlier qualified observation under the intended conditions. Reappearance supports availability under the conditions actually tested.
5. **Construct a contrast from the different consequences.** What would you expect to observe under each explanation? What, if anything, would you change next? Take a contribution one explanation requires and another can do without. Trace where its presence would first change the observable response. Try to vary its availability while preserving the other conditions. For rival explanations that both require it, look for the conditions under which each predicts it will be used. Work out what the observer could obtain under each explanation, including what the intervention itself would reveal. Which results of the probe would leave the same decision open? If both explanations permit the same outcomes, check whether they predict different rates or sequences and whether the available evidence can resolve the difference. If there is no informative contrast or the first useful difference would come too late, seek an earlier trace or [change the probe](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable). A change of label need not change the effective context. When a proposed explanation uses earlier cues to select a response, compare it with a rule that uses only the present inputs you specify. Look for two possible histories ending with those same inputs for which the first explanation predicts different responses or response probabilities. The second has to predict the same response or distribution for both. Check what the performer can still observe, including any record of earlier cues. An established difference in the response laws would rule out that restriction. Two different outcomes alone need not imply different distributions. The mechanism of any dependence on the past still needs its own grounds.

   **What needs restoring?** Start from the work that has to become possible again. Trace each way of doing it to the contributions it requires together. Keep alternative ways separate. Where additional supports leave earlier ways available, find [which combinations would suffice](../08-part-b---trans-disciplinary-reasoning-cluster/31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion) under the established rules. A support can be omitted if a sufficient combination without it remains available in time. Two omissions can each spare a different combination and jointly destroy them all. To call a support indispensable, rule out every admissible way without it.

   If restoring a support changes what the holder will notice, attempt or learn, derive the alternatives again under those conditions. A successful return with all supports restored establishes what happened with that combination. It leaves open what would have happened with fewer. Seek a further contrast only for the question still open.

   Choose among contrasts permitted by the work. Cues, their reliability, the previous decision, records, tools, authority, feedback, task order and frequency of transitions can each change a response. Preserve the opportunity to observe a choice before any cue that would supply it.
6. **Observe applicability separately.** Ask whether the relevant Method, response, routine, policy, or prior case is selected as applicable before judging execution. For a person this may involve recognition or choice; for an organization it may involve routing, role, record, or authorization; for AI or robotics it may involve task/context identification, policy routing, or function activation. These are different mechanisms occupying one observational position.

   In particular, observe what was chosen before a cue. If the cue supplies the missing operation, a later success shows what was achieved with that help available. To establish use of the operation, find what the holder did with the cue. Could another route have produced the same result? If the cue merely makes an already available relation recognizable, the contrast can support a difficulty in recognizing applicability under the original conditions. A prior observation that distinguishes these explanations may suffice. Compare what could be inferred before and after the cue, given the holder’s established preparation. If both explanations still fit and the difference matters, vary what the cue supplies only where the resulting observations could distinguish them.
7. **Separate availability, adaptation, enactment, and result.** Where the case permits, observe whether the response can be accessed or activated, whether it can be transformed for the changed demand, whether the actual performer arrangement can enact it, and whether the required result obtains. A later failure does not by itself establish an earlier one.
8. **Compare live rivals.** Retain every explanation still compatible with the observations. Ordinary cue effects, interference, envelope mismatch, configuration loss, applicability failure, access or activation failure, adaptation failure, enactment failure, and actual holder change are not synonyms.
9. **Return a disposition and candidate routes.** State what the contrast distinguishes and under which conditions. Identify the earliest established failure when the evidence gives an order. When failure depends on how several contributions fit together, describe the relation the observations support. Give the evidence, the alternatives still compatible with it and what would differ between them, any materially unsupported use at issue, and patterns or domain Methods that could receive the result. If no rival remains among those tested, state that bounded result. Do not choose a route on the strength of the disposition alone.

These steps organize observations, not a universal cognitive pipeline. A holder may implement them through simultaneous, recurrent, distributed, or structurally different processes.

#### E.23.CAE:4.3 - Qualify the disposition

| Differential disposition | Minimum useful observation | Candidate route | What the observation does not establish |
| --- | --- | --- | --- |
| `outsideClaimedEnvelope` | The current demand differs on an envelope coordinate excluded from or unsupported by the current capability claim. | Reframe the claim through `A.2.2`. For development outside the old envelope, apply a governing instruction that covers the new demand or obtain a decision on the proposed change. | Loss or forgetting inside the old envelope. |
| `configurationOrSupportUnavailable` | A required support was missing or failed when needed. A controlled contrast alone shows sensitivity. | `A.15.8` and the direct owner of the failed relation. | Changed holder capability or a human-like memory in a collective. |
| `responseAvailableUnderReferenceCondition` | The prior response or result reappears in a qualified reference condition without new development or update. | Investigate the applicability, transfer, adaptation or enactment that the receiving question depends on. Follow the applicable instruction when it settles the next action. Use steering or choice for a decision still open. | Whole-envelope capability, a particular retrieval mechanism, or sufficient transfer. |
| `applicabilitySelectionFailureSupported` | The target demand fell within the envelope. Evidence distinguishes a response already available for that demand from an operation first supplied by a prompt, and shows that applicability was missed in the original condition. | Holder-specific HCD, organization, AI/robotics, or domain inquiry; `A.15.7` or `C.11` only under their own entry conditions. | A shared recognition mechanism, unassisted use after a cue that supplied the answer, or the intervention to choose. |
| `accessOrActivationFailureSupported` | The response was available and its applicability recognised. Establish that access or activation then failed and was restored without supplying the response or selecting it for the holder. | Holder-specific access, retrieval, activation, or routing inquiry. | Erased content, a universal latent context, or a sufficient repair. |
| `contextDependentExpressionOrInterferenceSupported` | Expression changes systematically with a qualified context, cue-reliability, or transition-statistics contrast and can reappear without development. | Holder-specific explanation and development Method when separately selected. | The hidden context representation or memory architecture that caused the observation. |
| `adaptationFailureSupported` | The response is selected and available, but cannot be transformed to the changed demand while enactment supports are adequate. | Direct adaptation or domain Method inquiry. | Loss of the original response or the correct adaptation Method. |
| `enactmentFailureSupported` | The response or adapted Method is selected and available, but performer assignment, coordination, authority, body, actuator, interface, tool, or another condition prevents actual Work or its result. | `A.15.8`, performer/authority owners, and the direct domain Method. | Capability change when the necessary performer arrangement did not obtain. |
| `capabilityClaimRevisionWarranted` | Comparable evidence supports changed ability within a previously qualified part of the envelope. Address configuration and support rivals. Other parts can retain their qualification. | Reassess the `A.2.2` capability claim. For development, apply a governing instruction that covers this finding or obtain a decision where the choice remains open. | A specific human, organizational, model, or controller memory mechanism. |
| `unresolvedDifferential` | Safety, missing reference evidence, concurrent updating, coupled changes, insufficient measures, or surviving rivals prevent a safe, adequately supported distinction among the remaining explanations. | Obtain the missing evidence, use a protected test, narrow the claim, or stop. | Permission to choose the most familiar explanation. |

One case may support several dispositions, ordered where the observations support that order. Keep each observation and its limits visible. No disposition is a `ChoiceResult`, authorization, selected next Work, or performed Work.

#### E.23.CAE:4.4 - Keep recognition and assurance separate

**Recognition.** Consider a quick return probe when the practitioner hears “it worked before,” “the model forgot,” “the team knows the routine,” “the dancer can do it only in class,” or another apparent-loss phrase and distinguishing at least two live explanations matters to the requested finding or the next Work. First compare the predictions with existing evidence. Check what a return could still settle and what it might suggest to the holder (§4.2, steps 3–5).

**Assurance.** Stronger reliance needs proportionate evidence:

- a qualified reference basis rather than a nostalgic recollection or one cherry-picked success;
- commensurable measures, envelopes, configurations, and windows;
- protection against probe-induced learning, fatigue, priming, adaptation, or update;
- enough order, cue-reliability, and transition variation to address the live rival;
- replay, simulation, staged testing, or specialist assurance when live probing would be unsafe; and
- holder-specific evidence before claiming a memory mechanism, causal explanation, or actual capability change.

A cheap reversible probe can support a narrow disposition. A high-stakes capability-loss, safety, medical, employment, deployment, or public-performance decision may require a direct domain evaluation and assurance account before anyone relies on the result.

#### E.23.CAE:4.5 - Route without choosing

Keep the first result compact; one useful shape is:

> **Claim tested:** [holder, Work family, envelope, window].
>
> **Controlled contrast:** [reference, changed condition, and what was held fixed].
>
> **Observation:** [what changed under which conditions, including any order or interaction the observations establish].
>
> **Disposition:** [qualified differential result].
>
> **Surviving rival and limit:** [what remains plausible and what is not established].
>
> **Candidate routes:** [patterns or domain Methods that could receive the result].

During ongoing Work, `A.15.7` can use the disposition as current information while recovering a next action. Use `C.11` only when a current chooser and `OptionSet` already exist and comparison or another probe can change the choice. `E.23.CAE` supplies neither pattern's result. Use `E.23.CDI` when a governing instruction already selects development for this finding or the empowered participant now chooses it.

### E.23.CAE:5 - Archetypal Grounding

#### E.23.CAE:5.1 - Human knowledge that remains inert

**Situation.** A practitioner can explain a structural decision principle when it is named but does not use it in a differently worded workplace case. The failure may concern retrieval, recognition of applicability, adaptation, enactment, or an envelope limit; “they forgot” decides none of these.

**Probe.** Check that the workplace case lies within the claimed capability envelope. What approach did the practitioner choose when deciding how to handle the case? Use the earlier attempt if its task, help and response are known. If a new uncued observation is needed, give a comparable workplace case while the practitioner still has to choose what to look for. Observing or asking how they begin can reveal the choice without naming the principle. A later question about that principle, a familiar reference case or a structural comparison may suggest it. Use those conditions to examine what the practitioner can do with that support. Return to the reference task when the question concerns recovery of the previously observed response.

Adapting the principle after a structural comparison shows what the practitioner can do with that help. Was the comparison itself a return to the qualified reference conditions without new learning? Otherwise establish reference availability separately. Attribute the uncued failure to missed applicability only if the principle was already available for the task and the practitioner failed to recognise when to use it. Keep new guidance as a rival explanation where it could account for success.

When an existing instruction selects the follow-up, use the result under the conditions of that instruction. If a consequential choice between changed support, further learning and another response remains open, take it to whoever holds that choice under the applicable terms.

The case keeps the first probe small while retaining the distinction between prompted use and the stronger applicability diagnosis.

#### E.23.CAE:5.2 - Organizational handover

**Situation.** An incident-handover arrangement previously obtained an accepted result, then fails after a shift, tool, role, record, or authority change. Calling this “organizational forgetting” hides the relation that changed.

**Probe.** Name the admitted organizational holder or performer arrangement and the handover Work. Compare the earlier roster, record, dispatch tool, authority, and interface configuration with the current one. If the comparison still needs a return to the earlier configuration, consider a protected `A → B → A` replay or simulation: established configuration, changed configuration, then restored configuration. If the first replay could suggest the choice, assess unaided selection in the changed configuration first. Observe which routine or Method is selected, whether it can be adapted to the new shift, whether authorized performers enact it, and whether the handover result obtains.

For `configurationOrSupportUnavailable`, establish which required record, access or authority was actually missing when needed. A successful replay with both access and authority restored establishes recovery in that combination. Restoring both together leaves open whether restoring either alone would also suffice. A request to identify which change the shift needs calls for evidence that distinguishes those alternatives. The combined result already answers whether the earlier configuration can recover the handover under the replay conditions. Routine theory, organization design, staffing, governance, and collective learning remain OCE or organizational questions; no human-like organization memory has been established.

#### E.23.CAE:5.3 - AI or robotic apparent forgetting

**Situation.** A continually updated model or robot previously expressed a task function or policy and later appears to forget it. A benchmark drop can reflect parameter change, task/context routing, function activation, interface state, sensing, actuation, support configuration, or a demand outside the tested envelope.

**Probe.** Hold parameters fixed during the probe where feasible. Choose a contrast that distinguishes the remaining explanations (§4.2, step 5). Depending on the alternatives, compare performance with and without a qualified task cue or routing intervention, or vary cue reliability, state feedback, blocked versus interleaved order or transition statistics. Return to the earlier condition without further update when needed. For unaided use take the uncued observation before any reminder. When the claim turns on how learners use context, specify which cues and histories each can use. Compare a rule that uses an inferred context with one that ignores the relevant distinction (§4.2, step 5). Derive what each should do under the proposed cue and transition rules. Could earlier work already settle the comparison? If the predictions are the same under those conditions, find out where they differ before arranging another trial. To assess transfer beyond those training conditions, reserve relevant contexts from training and selection. Keep performance on return, interference with an earlier policy and success in the reserved contexts separate. For a robot, keep sensing, controller state, actuation, calibration, tool, and environment conditions explicit.

If the earlier function or policy reappears under a qualified activation condition, availability under that condition is supported and simple global loss is weakened. Function vectors, context inference, routing, controller state, continual-learning algorithms, and parameter overwrite remain model-specific explanations.

Where comparable earlier and current results and direct evidence about the holder support revision under §4, return `capabilityClaimRevisionWarranted` for the affected conditions. Success on the reference task can coexist with loss on another previously mastered task.

### E.23.CAE:6 - Bias-Annotation

**Scope: limited.** This pattern supplies a conservative cross-holder probe and disposition. It supplies no universal memory substrate, latent context, capability pipeline, organization-learning theory, continual-learning algorithm, intervention catalogue, or choice rule.

| Lens | Declared bias and counter-check |
| --- | --- |
| **Gov** | Favors delaying redevelopment until a cheaper differential observation is available. Counter-risk: delay causes harm. Use the protected or specialist route and stop a probe that cannot be made safe. Omit an optional probe if it cannot affect the finding, its grounds or the decision. Account for any performance or observation still owed (§4.2, step 4). |
| **Arch** | Favors one identified holder and explicit configuration. Counter-risk: an organization, team, equipped person, AI service, or robot is admitted as one whole merely because the label is convenient. Reapply the System and capability boundaries. |
| **Onto-Epist** | Favors separating capability, response, observation, disposition, mechanism claim, choice, Work, and causal claim. Counter-risk: local field names appear to create new kinds. Keep the compact ordinary result and expose the card only for a named receiving use. |
| **Prag** | Favors an `A → B → A` or similarly discriminating contrast. Counter-risk: repeated probing changes the holder or exceeds its value. Record contamination, narrow the claim, or return `unresolvedDifferential`. |
| **Did** | Favors human, organizational, and AI/robot cases to block a human-only analogy. Counter-risk: readers copy case-specific interventions. Reuse only the common observation positions and return mechanisms and interventions to their owners. |

### E.23.CAE:7 - Conformance Checklist

| Check | Passing condition |
| --- | --- |
| `CC-E23CAE-1` | One holder, Work family or demand, claimed envelope, evidence basis, and qualification window are explicit. |
| `CC-E23CAE-2` | Use a prior qualified result or reference condition when the conclusion requires it. If it is unavailable, return the missing basis or an unresolved disposition. An anecdote or familiar label cannot replace it. |
| `CC-E23CAE-3` | The current demand is checked against the claimed envelope before loss, forgetting, or transfer failure is asserted. |
| `CC-E23CAE-4` | Relevant performer and support configuration is stated, with `A.15.8` used when the question concerns that configuration. |
| `CC-E23CAE-5` | Development, rehearsal, procedure change, parameter update, calibration, or another holder-changing operation is controlled where safe; contamination narrows or blocks the disposition. |
| `CC-E23CAE-6` | For a limit established by the declared envelope or known configuration, give the applicable rule and facts (§4.1). For a differential claim about performance, compare a qualified reference and at least one condition bearing on the requested finding or decision, using matching existing observations when sufficient for that question. A separately commissioned performance or observation has its own conditions. Include cue reliability, order, and transition history when they can change the observation. Leave surviving alternatives unresolved. |
| `CC-E23CAE-7` | Applicability selection, response access or activation, adaptation, enactment, and obtained result are not inferred from one undifferentiated success or failure. |
| `CC-E23CAE-8` | The disposition names its observation, conditions, claim limit, remaining explanations that could affect the conclusion or next work, grounds for any ranking and any materially unsupported use at issue. If none of the tested rivals remains, state that bounded result rather than inventing another explanation. |
| `CC-E23CAE-9` | Human, organizational, AI, robotic, collective, or hybrid explanations and interventions remain with their direct owners; no common hidden mechanism is asserted. |
| `CC-E23CAE-10` | The result remains a premise and candidate-route set, not a `ChoiceResult`, authorization, selected next Work, or performed Work. |
| `CC-E23CAE-11` | Unsafe, overly costly, coupled, or change-inducing probes return a protected alternative, narrower claim, or `unresolvedDifferential`. |
| `CC-E23CAE-12` | Reopen conditions include changed holder, Work family, envelope, configuration, source, cue structure, update state, measure, evidence, window, or direct-consumer contradiction. |

### E.23.CAE:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair |
| --- | --- | --- |
| “It failed, so the capability is gone.” | Envelope, support, applicability, access, adaptation, and enactment remain untested. | Bind the claim and compare sufficient matching observations; obtain the smallest safe differential contrast still needed. |
| “It returned, so nothing changed.” | Reference recovery is mistaken for transfer or whole-envelope capability. | State the tested condition and continue with the distinctions the requested finding or decision still needs. Keep a separately commissioned observation. |
| “The organization remembered.” | Roles, records, rules, tools, authority, and actual performance collapse into a human-memory metaphor. | Name the organizational relations and actual Work; retain organization-specific explanation. |
| “The model catastrophically forgot.” | Benchmark failure is treated as parameter overwrite without accounting for routing or activation. | Compare the claimed change with the model’s update history and known routing. Where activation remains a rival, use comparable evidence under fixed parameters or test a distinguishing condition (§5.3). |
| Cue theater | A visible label is varied while the decision-bearing state, uncertainty, order, or transition statistics remain unchanged. | Vary the condition that distinguishes the live rivals and state what was held fixed. |
| Probe that teaches | Repeated trials, prompts, correction, or fine-tuning alter the holder while being called measurement. | Record the intervention, narrow the claim, redesign the contrast, or return unresolved. |
| Disposition as decision | A candidate route is written as selected development, authorization, or performed Work. | Pass the result to `A.15.7`, `C.11`, or the direct owner under its own entry conditions. |
| Universal stage pipeline | The observation order becomes a cognitive or organizational architecture. | Keep the order methodological; allow simultaneous, recurrent, distributed, and holder-specific implementations. |

### E.23.CAE:9 - Consequences

The pattern can help prevent premature retraining, redesign, procedure rewrite, and parameter updating by making still-available responses observable before a capability claim is revised. It also returns smaller questions: configuration recovery, applicability selection, access or activation, adaptation, enactment, development, claim revision, or the uncertainty the available evidence leaves unresolved.

The cost is a qualified reference basis, controlled contrast, explicit claim boundary, and possible protected replay or simulation. Context dimensions can be coupled, reference evidence can be stale, and the probe can change the holder. A narrow unresolved result is therefore a successful outcome when the available evidence cannot support a stronger distinction.

The practitioner asks which observable contrast could change the conclusion before moving from failed expression to capability loss or development Work.



#### E.23.CAE:9.1 - Reopen condition


Revisit this pattern when a current FPF neighbor supplies the whole differential with less burden; actual human, organizational, and AI or robotic uses cannot share the observation-only action; a direct source correction removes a load-bearing contrast; a new direct consumer requires a different disposition; or repeated uses show that one observation position is an independent Method with its own result and boundary.

### E.23.CAE:10 - Rationale

A capability claim is bounded by holder, Work family, envelope, measures, evidence, and currentness. One failed occurrence does not rewrite that claim automatically. A return to the reference condition can establish availability there. Compare earlier and current performance in the affected part of the envelope. Separate applicability, access, adaptation and enactment so a later failure is not attributed to an earlier step.

The method stays transdisciplinary only by refusing a common hidden mechanism. The minimum result these different cases share is an account of the observations, the disposition, any surviving rival, the limits, and candidate routes.

### E.23.CAE:11 - SoTA-Echoing

**Practice question.** When prior performance, failed transfer, or unstable expression leaves several live explanations, what is the smallest current defensible move that distinguishes an envelope or configuration failure, applicability or access failure, context-dependent expression, adaptation or enactment failure, and actual capability change without yet choosing development or repair Work?

**Selected best-known line and serious alternatives.** **Adopt** an observation-first differential: bind the capability claim, hold development or updating fixed where safe, use observations under a qualified reference condition and vary the smallest condition that can affect the requested finding or decision, preserving the first uncued attempt where it matters, separate the observable failure positions, and retain genuine-change and unresolved exits. Two alternatives are to infer capability loss and begin development immediately, or to treat a latent-context or COIN-style account as the common explanation.

At comparable first-decision effort, the selected line can be as small as one safe reference return and one discriminating contrast. It supplies a discriminating observation that the immediate-loss default omits, while retaining genuine-change and unresolved outcomes. Its affordability depends on the qualified contrast and the alternative work it can avoid. The extra contrast needs a qualified basis, may contaminate or endanger the case, and may return `unresolvedDifferential`.

**What the comparison changes.** Immediate loss/development projects one failed expression backward into capability change; a universal latent-context account projects one useful human explanation across non-isomorphic holders. This comparison explains the separate observations in `E.23.CAE:4.2` steps 4–8 and the evidence required for each disposition in `4.3`. It also informs the three holder cases in `5`, the assurance stop in `4.4`, the anti-patterns in `8`, and the source-sensitive reopen condition in `9`. It leaves mechanisms and interventions with their direct owners.

| Comparison role and source | Material move and receiving locus | Retained limit |
| --- | --- | --- |
| Best-known human contextual-expression line: Heald, Lengyel, and Wolpert, [*Contextual inference underlies the learning of sensorimotor repertoires*](https://doi.org/10.1038/s41586-021-04129-3), 2021, and [*Contextual inference in learning and memory*](https://doi.org/10.1016/j.tics.2022.10.004), 2023; Ogasa et al., [*Decision uncertainty as a context for motor memory*](https://doi.org/10.1038/s41562-024-01911-x), 2024; Kumar et al., [*Contextual cues and transition statistics drive expression of competing motor memories*](https://doi.org/10.1016/j.isci.2026.116281), 2026. | **Adapt** recovery without relearning, preceding decision uncertainty, cue reliability, order, recency, and transition statistics into `4.2` steps 4–5, the human and AI/robot contrasts, and the assurance check. **Reject** latent-context inference as a required FPF object or universal explanation. | Human sensorimotor experiments and synthesis do not establish an organization, AI, or robotic memory mechanism, one mandatory schedule, or sufficient transfer. |
| Human recognition-and-application line: Gentner, Loewenstein, Thompson, and Forbus, [*Reviving inert knowledge: Analogical abstraction supports relational retrieval of past events*](https://doi.org/10.1111/j.1551-6709.2009.01070.x), 2009; Corral and Carpenter, [*Effects of retrieval practice on retention and application of complex educational concepts*](https://doi.org/10.1016/j.learninstruc.2025.102219), 2025. | **Adapt** the separation of stored or available knowledge, recognition of applicability, and later application into `4.2` steps 6–7 and the minimally viable human case in `5.1`. **Reject** analogical training or retrieval-practice dose and timing as the generic probe. | These human learning results do not define other holders' applicability mechanisms or select an instructional intervention. |
| Organizational-routine counterline: D'Adderio, [*The performativity of routines: Theorising the influence of artefacts and distributed agencies on routines dynamics*](https://doi.org/10.1016/j.respol.2007.12.012), 2008. | **Adapt** the separation of formal routine, actual performance, artefacts, roles, records, and distributed agency into the configuration and enactment observations in `4.2`, `4.3`, and `5.2`. **Reject** human-like organizational memory as the common explanation. | One longitudinal automotive case does not supply universal organization theory, staffing or governance Methods, or a capability-change decision. |
| AI activation counterline: Jiang et al., [*Unlocking the Power of Function Vectors for Characterizing and Mitigating Catastrophic Forgetting in Continual Instruction Tuning*](https://proceedings.iclr.cc/paper_files/paper/2025/hash/74fc5575632191d96881d8015f79dde3-Abstract-Conference.html), ICLR 2025. | **Adapt** the test of task/context routing or activation under fixed parameters before an overwrite claim into `4.2`, `4.3`, and `5.3`. **Reject** benchmark decline as sufficient proof of parameter loss and reject function vectors as the common cross-holder mechanism. | Function vectors, tested models, benchmarks, activation account, and mitigation remain model-specific; robotics also retains sensing, controller, actuation, calibration, and safety questions. |

Reopen this comparison when a direct-source correction removes a load-bearing contrast; a stronger current line supplies an equally safe, cheaper, or more discriminating first move; actual human, organizational, and AI or robotic uses cannot share the observation-only action without importing one holder's mechanism; or a direct consumer requires a different disposition or assurance boundary.

### E.23.CAE:12 - Relations

| Pattern or practice | Relation |
| --- | --- |
| `A.2.2` | Supplies the holder and its qualified ability claim, work conditions, attained bounds, evidence, qualification and fit. The differential probe does not create or update that capability claim automatically. |
| `A.13`, `A.15.1`, `A.2.1`, `F.6` | Govern actual performer recovery, dated Work admission, assignment, and precise assignment-bound attribution independently when those claims are current. A probe result establishes none of them by itself. |
| `A.15.8` | Governs the performance configuration of a Work or WorkPlan and its recovery. Its observation may support a configuration disposition here; this pattern does not absorb its relation tests. |
| `E.23.CDI` | Receives the result when a governing instruction or an authorized choice selects capability development under the observed conditions. It retains limiting-contribution diagnosis, intervention, protected conditions, and representative transfer. |
| `E.23` | Use the differential when the finding is requested in its own right or when rival explanations for changed performance would lead to different improvements. E.23 governs the repeated improvement of the chosen object. |
| `A.15.7` | The chooser can use the finding as current information for a simple next action in ongoing Work. Keep the chooser, authority, action, any allocation made or left open and the feedback needed distinct. |
| `C.11` | May use the disposition as a premise when a current chooser and `OptionSet` exist and comparison or another probe can change the choice. It alone emits the `ChoiceResult`. |
| `E.22`, `A.10`, `B.3` | Govern an explicit evaluation frame, evidence reliance, and assurance when a receiving use needs them. The probe record is not evidence or assurance by form. |
| `E.10.LRN` | Repairs ambiguous learning wording; it supplies no substantive differential probe or holder-specific learning Method. |
| `C.36` | Governs cultural generation, transmission, reconstruction, recognition, selection, retention, and loss across a population. Cultural continuation is not one holder's capability or response availability. |
| HCD, OCE, AI and robotics, MDPE, health, and exact domain practices | Retain holder-specific mechanisms, development Methods, interventions, thresholds, safety rules, and evidence. They consume only the observation and disposition their use requires. |

### E.23.CAE:End
