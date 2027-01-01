## SYSE.15 - Choose and Refresh the Engineering Methods Needed by a Project

> **Status:** Stable

### SYSE.15:0 - Use This When

Use this pattern to choose or reconsider the reusable Methods a project's Agents will apply
to obtain the engineering results its decisions need. A lifecycle,
standard, model-based framework, toolchain or AI workflow may leave that choice unresolved. A local automation may also speed one
task without improving integration, assurance, rework or the engineered System.

Start with a result engineers need repeatedly. What judgement or action depends on it? What do the engineers know when they have to choose how to obtain it? Identify the actual or intended System, its use and the configurations that matter. For a creator, follow its contribution through to the products and their uses. Keep a choice that still works. Reconsider it if the result is missing, unreliable or too costly, or if the project now needs something different.

The first useful result is a **decision account for the project's engineering Method repertoire**. It states
which Methods are retained for the named results, which alternatives or gaps remain, where each Method applies,
which relations among Methods are supported, what evidence informed the choice, and what change reopens it. The
account is an episteme about the choice. MethodDescriptions, capability and provider claims, Work plans, and
performed Work retain their own identities and grounds.

Use direct FPF patterns for a question about one identified Method or MethodDescription. To decide which operations the team should repeat, use this pattern. To decide which to perform in the project and which contributions to obtain elsewhere, use `SYSE.24`. A supplier may provide a needed capability or leave some operations to the project. If that affects which Methods the team can use, compare those arrangements with the Methods they support. `SYSE.12` addresses platform capability, `SYSE.20` the arrangement of the Work and `SYSE.21` the practice across a population.

#### SYSE.15:0.1 - Precision Restoration

| Name in this pattern | What it denotes |
| --- | --- |
| engineering Method | A reusable way of obtaining or preserving a named engineering result under stated participant meanings, conditions, applicability, and limits. |
| MethodDescription | An episteme about one identified Method that states a substantive way-of-doing claim. A standard, handbook, program, diagram, or workflow qualifies only when `A.3.2` admits it. |
| recurring engineering result | A result needed in more than one relevant Work situation—for example, an operating-situation account, prediction, design choice, changed System, integration observation, configuration basis, assurance result, or release decision. Name the kind of result and its intended use. |
| project conditions affecting Method choice | The actual System kind and use, or the intended System kind and use stated in the project-system choice account, operating environment, physical phenomena, configuration, evidence and authority needs, provider conditions, decision horizon, and losses that must be protected. These conditions form the comparison boundary. |
| Method-repertoire account | The episteme returned here: current Method choices, alternatives, exclusions, evidence, limits, supported relations, gaps, and reopen conditions for named project conditions. Use `G.5` separately when a recipient needs an explicit shortlist or joint-use set. |
| unresolved Method cue | A source phrase such as *model-based process*, *AI workflow*, *agile*, or *systems approach* whose reusable action, participant meanings, intended result, or boundary has not yet been recovered. |
| Method classification and specialization | A Method can meet several kind criteria and therefore have several broader Method kinds. This does not make the broader kinds parts, stages, or providers. |
| Method participation in whole Methods | One Method can contribute to several whole Methods. State each whole–part relation separately; shared participation does not identify the wholes with one another. |
| result use and dependency | A result from one Method can inform a decision involving another. That relation neither makes one Method part of the other nor proves a first–then Work order. |
| Work order and concurrency | Dated Work can overlap, recur, or follow a case-specific order while enacting the same or different Methods. A lifecycle diagram or table order does not establish that timing. |
| capability, assignment, provider, and platform | Different claims about which Agents can perform Work, who is assigned, how a result is obtained, and which supporting Systems are available. None follows from selecting a Method. |
| cultural prevalence | Claims about generation, transmission, recognition, selection, retention, or loss of Method variants in a population. One project choice establishes none of them. |

During this choice, each candidate Method is a project Method-of-interest because its identity, applicability,
comparison, and retention are current project questions. That designation is project-relative, not a Method kind.
After the choice, the Method's enactment in engineering Work, any later Method-development Work, the
Method-development Method, and the Agents and Systems involved retain separate relations.

Identify who chooses the repertoire and who performs Work with its Methods.

### SYSE.15:1 - Problem Frame

Which engineering Methods can you carry over to another product? Work back from the phenomena and consequences you must account for. Check what you can model, what you must observe on the actual system and what would justify release. A shared Method may require different physical models, test facilities, specialist evidence or permissions.

An Agent that is also the actual System designated as project system-of-interest may enact an operating Method.
For a System that does not yet exist, state the expected operating Method against its intended-system designator.
The project also uses engineering Methods to obtain results such as an account of intended use, a design, a created or changed System, an integration
observation, an assurance result, or a release decision. An operating Method enacted by the System and an
engineering Method used to create or change that System answer different questions, even when one project must
understand both. A non-agentic System has behaviour and functions but performs no Method.

Methods can stand in several relations at once. A trial Method can belong to several Method kinds, participate in
several whole Methods, supply results to several decisions, and be enacted concurrently with modeling or
implementation Work. Distinguish these relations when selecting or combining Methods.

### SYSE.15:2 - Problem

A named framework makes Method choice look easier than it is. An applicable agreement or regulation can make particular provisions of a standard binding. The standard may also offer
descriptions without showing which Methods work together or whether they fit this project. A lifecycle can show
contributions while falsely suggesting one pass. A connected model can improve some decisions while hiding
missing physical evidence for others. An AI Agent can shorten generation Work while review, integration, and
assurance become the limiting contributions.

The opposite error is to invent every Method afresh. Standards, handbooks, specialist engineering practice, tool-supported
practice and observed successful or failed Work can supply Method candidates. Retain useful distinctions.
Check source-specific features such as authority, vocabulary, stages, roles and artifacts against the relevant
kinds in the current FPF edition and the conditions of this project.

### SYSE.15:3 - Forces

Recurring tensions include:

- Reusing familiar Methods saves search and learning effort. Source authority and internal coherence do not establish
  fit for the current result.
- A bounded Method comparison can be feasible within the project's resources. Dividing a Method incorrectly can break a working whole or
  suggest parts the Method does not have.
- Shared engineering Methods reduce coordination cost; specialist physics, evidence, permissions, and failure
  modes still change the move in some domains.
- Representative trials cost time and equipment; document completion, declared conformance, and local task speed
  are weak substitutes for System and decision consequences.
- Method choices need a current answer while tools, sources, Agent capabilities, provider conditions, and project
  constraints continue to change.
- A project can justify a local Method choice without proving wider cultural prevalence or universal superiority.

### SYSE.15:4 - Solution

Choose and refresh engineering Methods from the results the project needs and from evidence that can settle the choice. This can include representative Work or a qualified argument about the required operations and resources.
Identify Methods before comparing them, preserve every relation that matters, and return capability, provider,
platform, or cultural questions to their own decisions.

Reuse an existing Method choice when its reasoning and qualified evidence remain sufficient for the same
required result and conditions. Add only what an unresolved choice, interaction or realization gap needs. If the reusable way
itself must be created or changed, obtain the relevant Method Engineering contribution before relying on it
as an available Method.

**Local mantra.** Start from the work or decision that needs the recurring result. Try omitting that contribution. What could the team no longer do, sustain or establish (§4.1)? Trace how a practitioner could obtain it from what is available at the time. Find such Methods in sources and Work. Compare them for the same job, including the cost of telling when to use each. If the choice changes which work you attempt, compare what you could accomplish in the same time. Separate the kinds of Method, their parts, the results one operation takes from another and the timing of actual Work. Establish what the Methods achieve together. Choose a joint trial when the remaining uncertainty warrants it. Retain, replace or develop a Method, or state the gap. What change would make the choice worth revisiting?

#### SYSE.15:4.1 - Perform the Move

1. **Identify what the project needs repeatedly.** Name the actual or intended System selected for engineering, use, configuration, time horizon and participants who will rely on the result. For a creator, connect its own acceptance to the intended use of its products. Take one use, including the first one planned. Follow the work to the point where a missing, late or interrupted contribution would matter. Establish what has to change by when, what must continue over which interval and any test owed in its own right. For an inquiry, start from the claim to establish. When you need to distinguish cases, vary a condition of the work while keeping the available evidence fixed. Compare the answers, actions or grounds each case calls for. Trace the difference back to something the engineer could observe, calculate or try. Use that operation to locate candidate Methods.
2. **Recover candidate Methods from available practice.** From an engineer’s account or a performance, trace the result back to the operation that produced it. Try changing or omitting that operation and look for another source of the same outcome. Check the intended result against the task. Use observations to establish what actually occurred and what they could have missed. A failure can expose a dependency missing from an otherwise successful account. Use the cases needed for the reliance claimed. For a proposed way with no previous performance, recover its construction, required capabilities and application conditions from the design. For a claim about an actual occurrence, establish who performed the work and what their assignment or authority covered where these affect reliance.
3. **Recover candidates from sources without importing the source whole.** Inspect relevant sources—for example,
   standards, handbooks, lifecycles, model-based frameworks, AI workflows, or local traditions. Apply `A.3.1`
   before identifying a Method and `A.3.2` before relying on a MethodDescription. Keep an unresolved cue when the
   reusable way cannot yet be stated. If a needed operation is missing, take the first judgement or action it would enable. Compare what a candidate actually supplies with what that step needs. Where could an engineer already obtain the missing input, perhaps for a different job? Try using it here or changing how the next operation uses what is available. Carry the proposed sequence through a change of configuration. Where it breaks, you now have a specific question for [Method Engineering](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/65-e-23---quality-improvement-loop-method.md).
4. **Compare the same result under the same conditions.** Establish which operations a rule or agreement prescribes and which the team can choose. Hold the result, System kind, use, configuration, evidence needs and
   protected losses stable while varying the Method. A new tool, description, assignment or parameter need
   not change the Method. State the criterion the decision maker will use to choose among feasible options,
   including continuing with an adequate existing Method. Compare the work needed through the receiving
   result, including material preparation, adaptation, review and integration costs.

   **Would you still do the same engineering work?** Compare the time each way would take on the old selection of tasks, then on the selection you would make with the new means available. Where one way cannot do the work, say what becomes possible or is lost. To decide whether to switch, allow the choice of work to vary on each side. In the same time with comparable resources, what useful result could you obtain, to what standard and with what risk? Count work displaced and checks newly worth making. Identify which estimates come from [observed attempts](30-syse-9---use-or-request-specialist-engineering-results.md#syse941---perform-the-move) and which from participants’ judgements.
5. **Test whether specialization changes the work.** To decide what to describe separately, compare a narrower engineering Method with the broader FPF
   or DPF move at comparable effort. Retain the specialization only when it changes what practitioners notice,
   decide, do, obtain, check, or use as a stop or return, and that difference is useful and warranted for this
   domain. For the project, compare feasibility and burden at the required performance. A costly test may be the only adequate one.
6. **State how the Methods are related.** For a classification, identify what makes each Method a member of the kind. For a part, identify the operation the larger Method includes. For a dependency, identify the result another operation uses. The timing of actual Work is a further question. Establish alternatives, refinements, replacements and compatibility on their respective grounds.
7. **Examine the interaction that matters.** What does each Method leave available for the next use? Check the engineering result, integration losses, time, costs, protected characteristics and means. Use observed Work, a qualified calculation or another sufficient argument. If two checks use up the same means, can any order of work still meet both commitments? If none can, secure other means or agree a change. Account for any trial already commissioned. Choose additional trials for what they could settle at a worthwhile cost.
8. **Check that the team can choose in time.** Can the team use one Method throughout the intended range? If the choice depends on the configuration, find a suitable Method for each. Go back to the first point where the work would differ, including preparation. Who has to act there? What will that participant know by then? Take one possible observation, whether made directly or reported. Given that observation and what the participant already knows, which configurations remain possible? To cover them all, find an action that participant can take now that lets the team finish the work in every one of those configurations. Derive instructions for each participant on their own observations. For each possible course of events, check that the instructions work together (`SYSE.53:4.5`). If a needed observation might be missing or late, check what the participant can do without it.

   **How much does the team need to learn?** Start with a Method the team could prepare. Which of the remaining configurations would rule it out? Can the team recognize those exceptions in time and cover them another way? If the answer leaves doubt, keep every configuration that could still apply in the comparison. A common operation may suffice to finish the job or take the team to a later choice. If the operation changes what the team can observe, use the information it will actually have at the next choice. Check again there (`C.39:4.3.4`). If the team needs separate preparations, use `SYSE.20` to check what it can keep available together. If it cannot cover the intended range, try obtaining information earlier, qualifying another Method or narrowing the claim of coverage. For free substitution, establish that each permitted replacement works in that use. When more than one operation may be replaced, include combinations of replacements and what the first change leaves for the next one.
9. **Make the repertoire decision.** The authorized Agent records which Methods to use now, keep as alternatives, replace, exclude for this use or develop, and what remains unresolved. Give the grounds, accepted burden or loss, and the configurations covered or still open. Name any missing performer capability, assignment, provider or platform and return that question to the responsible participant.
10. **State evidence, currentness, and return conditions.** Give each relied-on claim its epistemic status—
    for example, project observation, qualified expert estimate, institutional description, academic or press
    visibility, declared conformance, or evidence of enacted practice. Reopen only when a changed result, source,
    Method, project condition, capability, provider, or platform can change the decision, its grounds or what the team is required to check.

The numbered steps explain the Method. Source inquiry, modeling, realization, integration, assurance,
platform development, and Method development can overlap and recur; choose Work order from the dependencies among those activities.

#### SYSE.15:4.2 - Record the Result

| Field | What to record |
| --- | --- |
| use boundary | Actual System or intended System referent selected for engineering, use, configuration, conditions, horizon, account users, recurring results and protected losses; product-use grounds and bounded acceptance when it is a creator. |
| Method choices and open cues | Methods retained now, alternatives, replacements, exclusions, proposed developments, unresolved cues, and relied-on MethodDescriptions or direct sources. When the choice depends on what the team learns, state what it can tell at the time of choice and which operations that lets it select. |
| Method identity | For each Method, use §4.1, steps 1–3. Give the reusable action, the kinds of participants and their roles, the conditions and limits of use, and what it should produce, maintain or establish. Include the deadline or interval when it matters. Record what actually happened under Work evidence below. |
| Method relations | Supported classifications, whole–part participation, alternatives, refinements or replacements, result uses, and compatibility claims. |
| representative Work evidence | For the representative Work relied on, identify the situation, performing Agents, assignments, enacted Methods, relevant Systems, results and evidence limits. Include the System consequences, integration loss, cost, time, capability and platform observations relevant to the choice. Identify any claims based on an estimate and state its limits. |
| separate realization gaps | Missing capable Agent, assignment, provider result, platform capability, permission, evidence, or authority; receiving decision for each gap. |
| decision and currentness | Authorized choosing Agent, retained and excluded Methods, reasons, accepted losses, source status, currentness window, and material reconsideration conditions. |

Use `G.5` when a recipient needs an explicit declaration of the alternatives retained for later choice or of the Methods included together for one use.

#### SYSE.15:4.3 - What Changes in Practice

Practitioners can explain which reusable Methods the project's Agents should apply in Work to obtain each
needed engineering result, what representative Work has produced, why the Methods fit this System and use, how
they relate, and whether any further evidence, capability or provider result is needed. Use standards as scoped sources
and use tools in the Work. Compare local speed with integration and System consequences. The account can change while
the Method remains the same: a changed assignment, tool or publication does not by itself change the reusable
way of doing.

### SYSE.15:5 - Worked Case: Methods for a Heat-Pump Controller Change

This example illustrates how to find a missing operation before comparing ways of implementing a change. An engineering team is changing the controller of a heat-pump plant in an occupied building. Which Methods will let the team predict and check the response of the plant to a new controller version?

The process description lists a V diagram, a handbook, a release checklist, a simulation repository, an issue tracker, a hardware-in-the-loop bench and an AI coding service. The first three describe work. The repository and tracker hold records. The bench is a platform System. For the coding service, the lead asks two questions. Which system generated the proposed change, under what assignment and by what Method? Which part of the proposal, if any, did the controls engineer use in the implementation? The same system can perform generation Work and serve as a means in the engineer’s work (A.15 §4). To recover the engineering Methods behind the label *model-based process*, the lead follows the decisions and the work supplying their results.

The engineering lead acts as the Agent authorized to choose Methods for this controller project. Release
authority remains with another Agent. The team starts from recurring results rather than the list of assets:

| Needed result | Candidate or retained Method | Evidence and current gap |
| --- | --- | --- |
| Operating situations and protected room-temperature and equipment conditions | Recover operating situations, affected Systems, and required effects before choosing a controller concept. | Existing operating records cover normal weather; rare grid events remain an explicit gap. |
| Plant-response prediction | Identify physical parameters and simulate the heat-pump, building, sensor, and controller interaction. | Steady readings match. Does the model predict how the installed plant will respond to a change? |
| Controller implementation candidate | Implement the controller change from an existing template, or generate a bounded implementation candidate with AI. Independent implementation review remains a separate Method. | *Use AI* is not a Method. Recover the reusable implementation ways before comparing them; review supplies its own result. |
| Integration observation | Exercise the actual controller interface and plant model on the hardware-in-the-loop bench. | Bench time is scarce; occupied-building trials require separate safety and release conditions. |
| Configuration, assurance, and release decisions | Use the corresponding configuration, assurance, and release Methods for the identified controller and plant conditions. | None of these decisions follows from the V diagram or a green code check. |

The engineer has to decide whether the controller will respond adequately with the sensors actually fitted. Compare two otherwise identical installations that give the same steady reading but deliver a change in that reading after different delays. Could a controller react too late in one? The earlier model delivers both readings immediately. It predicts the same response for both installations. To check the difference, measure the delay from a change at the sensor to receipt by the controller. For this comparison, assume the observed range covers the installations under consideration. Use the observed range when predicting the response and choosing cases for the bench.

For the bench experiment the team varies the delay with the other inputs fixed and observes the physical controller's response to a simulated plant. Varying one delay under controlled conditions is an experimental Method. Its place in the project depends on what the larger Methods include. Integration includes exercising the interface and correcting mismatches. Developing release evidence includes running a trial under recorded conditions and interpreting its results against the criteria. Here both Methods include this kind of experiment. A team that receives an existing trial result can use it in a review without conducting the experiment.

In the three days examined, the team establishes that an AI coding Agent carried out the assigned generation Work. The controls engineer reviewed the proposed change and used the revised response logic in the controller. A test engineer then ran the bench trial.

Consider what the service log alone would establish. Even if it showed the complete generation run, the engineer might have discarded the reply and adapted an existing template. Conversely, the engineer could have used a saved proposal without a fresh run. If the grounds for attributing Work to the service fail, the question of use still needs its own answer. Here the implementation history connects the returned change to the controller tested.

In this trial, at the longer measured delay the bench response oscillates outside the operating limit. When the test engineer varies only the delay, reducing it to the value used by the original model, the response settles within the limit. The engineer revises the model to cover the observed delay range. The release Agent withholds the candidate. Any saving in code generation still leaves correction, integration and assurance to complete.

The next choice is how to produce a corrected implementation for the revised latency model. In the established Method the engineer adapts the response logic in a controller template and binds it to the existing interfaces. In the alternative, the team supplies the revised response and interface descriptions to the AI Agent, asks it to generate only the affected logic, and adapts the returned code to the controller. The project's release procedure calls for stable control over the measured delay range, independent review and hardware-in-the-loop qualification. Both alternatives need bench time.

For this illustrative comparison, assume a qualified controls engineer is available and the template's
applicability to this correction is supported. The team already knows how to use it. The AI alternative is also
available, but requires preparing its context, examining unfamiliar generated constructs and adapting them
to the controller interfaces. The lead's qualitative estimate is that this additional preparation, review
and integration work exceeds the generation effort saved for this correction.

The lead's rule protects the required candidate quality and physical-evidence conditions, then prefers the
option with lower total engineering effort for this correction. On the stated basis, the lead retains
implementation from the existing template and defers AI generation. The accepted loss is slower initial
code production in exchange for less preparation and checking of unfamiliar implementation choices.
Independent review and latency-sensitive integration checks remain necessary for either option. A changed
template, loss of the qualified engineer, or a better-supported AI alternative with lower full continuation
cost reopens this choice. The corrected implementation still has to be produced and qualified.

Now consider the next series of changes. Generating tests may make it worthwhile to try additional patterns of sensor delay. Would either approach have revealed a failure the other missed? With the same engineering time, compare the corrections checked and ready for use, including the cost of deciding what the new tests should show. Faster generation on the extra cases alone leaves that comparison open.

The repertoire account keeps operating-situation recovery and linked concept development for their named
results, carrying forward the rare-grid-event gap. Physical modeling and hardware-in-the-loop trial remain
needed to address the exposed latency interaction. Configuration, assurance and release still supply their
separate decisions. The account retains an occupied-building trial only under the stated safety, plant-state,
weather and release conditions. The V diagram remains an overview. The phrase *AI workflow Method* remains
unresolved; the identified bounded generation Method is a deferred alternative.

**Example of a choice that depends on when the team learns the configuration.** Suppose the team wants to save bench time on later changes. A short test is qualified for one range of sensor delays. A longer test also covers a second range. When can the engineer identify which range applies? If installation records establish it before booking, the team can book the short test where it suffices. If only the bench measurement will tell, reserving a short slot for every unit could leave some trials unfinished. Reserve enough time for either outcome if feasible, arrange an earlier measurement or limit the short test to identified units. A trial that misses the latency failure loses the very evidence the project needs.

**Example of how much the team needs to know.** In another project the team must measure the interval from a change at the sensor input to receipt of the corresponding reading at the controller. It has three ways to do so. Comparing event logs on synchronized clocks is qualified for variants A and B. Recording both signals on one instrument works for B and C. Applying a timed input and measuring the interval until the controller receives the reading works for A and C. Suppose only these pairings of measurement Method and variant meet the accuracy criterion for this interval. The team can prepare only one of these setups for a visit and cannot change it on site. The choice has to cover every installation the team could encounter.

For any two variants the engineer can choose a measurement that covers both. If all three remain possible when preparation starts, every choice misses one. Start with the event logs. Only C would rule them out. Can the installer tell the team whether the installation is C? Suppose the answer reliably reaches the engineer before preparation. Take the signal recorder for C and prepare to compare logs for A or B. The installer can leave A and B unresolved. If instead the answer can be late in any variant and there is no other information, all three variants remain possible when the engineer has to prepare. None of the setups then guarantees the measurement in one visit. What the engineer needs to learn depends on which measurements can serve the remaining variants together.

For the bench tests, the method choice determines which reservations are useful. Check allocation and displaced work under `OPS.11.1`. Investigate additional bench capacity under `SYSE.12` or a different division of work with a provider under `SYSE.24` if the necessary trials cannot be supported.

Use `SYSE.20` for conflicts between modeling, implementation, review, trial and assurance Work. Use `SYSE.21` to establish what other teams subsequently chose and used. In another project the important distinction may concern a different physical interaction. Find it from the result that could fail, then check what the team can already tell when its Methods call for different work.

**When the full pattern is unnecessary.** If one identified Method already supplies a well-understood result for
the same System and conditions, and no interaction, specialization, capability, provider, or currentness question
can affect the choice, its grounds or a required check, use that Method and its direct evidence patterns.

### SYSE.15:6 - Bias Annotation

Official standards, handbooks, maturity schemes, curricula, publications and project declarations can supply
evidence about descriptions or institutional activity. Claims about enacted Work and practical worth need observations
of the relevant practice and consequences. If the decision needs an estimate beyond the observations available,
give a bounded expert estimate and state its population, period, basis, uncertainty and application limit.

Check software and AI evidence against the receiving engineering application. Fast feedback can transfer without
identical cadence, physical evidence, release authority, or assurance. Specialist Methods—for example, safety,
security, legal, manufacturing, maintenance, clinical, maritime, electrical, or building Methods—remain where
their domain changes the Work.

### SYSE.15:7 - Conformance Checklist

- [ ] The System to be created, changed, maintained or withdrawn from use, recurring engineering result, receiving decision, conditions, and
      protected losses are stated.
- [ ] Every Method remains distinct from descriptions, tools, Work, performing Agents, assignments, capabilities,
      evidence, provider arrangements, and cultural relations.
- [ ] For each Method the account identifies the reusable action, participants’ roles, applicability and limits. A practitioner can tell what it should achieve, maintain or establish and when (§4.2).
- [ ] A separate account of a specialization changes useful and warranted action at comparable effort.
      Project selection considers what each feasible Method can deliver and at what cost.
- [ ] The account distinguishes the supported classifications, whole–part relations, alternatives, replacements, result uses, compatibility claims and
      Work timing relevant to this choice.
- [ ] When a choice is due, the team can act on the information it will have. For a promise to cover every case, the chosen operation lets the team finish the work in all cases it still cannot distinguish. The interaction between Methods has support from engineering Work or a qualified argument for this use. Account for commissioned work and weigh additional trials by what they could change.
- [ ] Missing capability, assignment, provider, platform, permission, evidence, or authority is returned to its
      own decision rather than hidden as a Method defect.
- [ ] Project evidence and expert estimates remain distinct from visibility, declared conformance, and cultural
      prevalence.
- [ ] The account gives each candidate's disposition—retained now or as an alternative, replaced, excluded, proposed for development or unresolved—and the material conditions that would
      reopen the choice.

### SYSE.15:8 - Common Failures and Repairs

These recurring substitutions hide a Method choice or send the project to the wrong next decision:

| Failure | Repair |
| --- | --- |
| Framework status stands for practical worth | Trace how practitioners obtain the recurring result or how the proposed Method would produce it (§4.1). Assess fit and consequences from available evidence. Keep any trial already commissioned. For an optional trial, work back from what the engineer must do or justify to the step in doubt. Would it be worth testing that step on the case at hand, comparing Methods under the same conditions or varying a condition to find a limit? |
| Tool or notation stands for Method | Trace one output to the input, rule and choices used to obtain it. Reconstruct those operations under a change of tool or notation. Which inputs, choices and grounds for the result would remain available? Identify the way of working and its result separately from their representation, the mechanism, the tool and a particular run (§4.1). |
| A stage, role, artifact, or meeting is called a submethod | Apply the Method identity and whole–part tests. If the Method claim fails, keep the item under its own kind. |
| Lifecycle order stands for Method architecture | State classifications, whole–part relations, result uses, compatibility, and actual Work timing independently. |
| Every result is expected from one connected model | Name the decisions each model supports and the physical, specialist, or operating evidence it does not supply. |
| AI speed stands for engineering improvement | For the same tasks, trace the saving through preparation, review, integration, assurance, maintenance and results in use. Then let each approach change the work selected. What can each deliver to the required standard, at what risk, in the same time with comparable resources (§4.1, step 4)? |
| Missing capable Agent or platform is called a bad Method | Identify the missing capability, provider, assignment or platform. Can the project secure it in time? If this changes which Methods are feasible, reopen the choice on those grounds (§4.1, steps 8–10). |
| Visibility stands for prevalence | Identify the population, period and observations of use. Give the grounds and uncertainty of any further estimate. Where the evidence covers only publication or teaching, keep the claim to that activity. |
| Generalize one application profile to all engineering | Trace the step to its effect in the original use. Try it with the product, equipment and conditions of the new field. Check which result survives and obtain specialist grounds for any transfer you need (§1). |

### SYSE.15:9 - Consequences

The project gains an inspectable repertoire without repeatedly importing or rejecting whole frameworks. Useful
combinations become visible, representative Work exposes limiting contributions, and a changed source or
condition reopens only the affected choice. Capability, provider, platform, and culture decisions receive named
gaps instead of Method-shaped ambiguity.

Allow for the cost of comparing Methods and of any new trials needed. Some source cues remain unresolved, some Methods cannot be safely
decomposed, and evidence from one project may not transfer. Recording those limits is more useful than hiding
them behind a universal process name.

### SYSE.15:10 - Rationale

FPF supplies general Method identity, descriptions, specialization, whole–part relations, Work, cultural change
and source-use discipline. Systems Engineering asks which reusable Methods the project's Agents should apply
under the physical and organizational conditions of the actual or intended System to obtain connected results,
such as a concept, a model, realization, integration, configuration, assurance, release or continuing change.
What does representative Work show about those Methods and, where they interact, their combined effects?

Starting from the needed results preserves valuable engineering specializations. Evidence
of interactions matters because speeding one activity can move costs or failures to integration,
assurance, operation or maintenance. The choice applies within the project conditions.
Claims about a universal methodology or cultural prevalence need wider grounds.

### SYSE.15:11 - SoTA and Source Use

**Working question:** How should an engineering lead choose and refresh a sufficient repertoire
for the project's recurring results, while preserving interactions and the conditions for performing the Work?

Use an adequate existing choice when available. Add only the comparison or connection still needed.
Situational Method Engineering can also help practitioners select, adapt and connect
reusable ways for the same project purpose. Use its result directly when it already answers the choice and
realization questions. When the reusable way is missing, use the qualified Method Engineering contribution
named in :12 to construct or improve it.

This contribution is useful when known Methods are hidden inside a heterogeneous framework or tool bundle. Steps
2–6 identify the Methods and their distinct relations. Steps 7–9 use evidence of any interactions that bear on the choice and identify
any separate realization gap. The team can make that comparison without constructing a new composite
Method or adopting an entire source framework. Use existing grounds for the relations on which the choice depends
and establish any that are missing.

In :5 the same implementation result, control limits, review procedure and physical-evidence conditions govern both alternatives.
The lead accepts slower initial code production to avoid greater estimated preparation, review and integration effort.
The comparison supports retaining the template and deferring AI generation. It also identifies a separate question about bench availability. Whether the comparison paid for itself remains open. Use any prior commitment or decision rule and the information available then to work out what the lead would otherwise have done. Compare the resulting difference in work and outcome with the cost of making the comparison. If several choices remain possible, check whether the comparison pays across them or only on further assumptions. Use an adequate existing choice and its evidence directly under :4.

| Source answer considered | Disposition and operative use | Scope and limit |
| --- | --- | --- |
| [Henderson-Sellers and Ralyté 2010](https://opus.lib.uts.edu.au/handle/10453/13456), §7.1–7.3; [Tsai, Zdravkovic and Söder 2023](https://doi.org/10.1007/s10270-022-01068-z), §§2.3–4.3, §5.2 and §6; [Bender 2024](https://doi.org/10.1007/s10257-024-00675-1), §§3.2–4.3 and §6 | **Adapt** how the authors select methods for a particular situation in steps 1, 3, 4 and 6. Trace the result the project needs back to the operations that could supply it. Compare alternatives for that situation and check what each depends on. The developed treatments can supply the construction returned by :12. | The 2010 survey is a historical anchor. The later DBE and business-process treatments demonstrate domain-specific choices; their modules, indicators and role meanings do not establish an engineering-wide repertoire or transfer automatically to physical Systems. |
| [Ralyté, Koutsopoulos and Stirna 2025](https://doi.org/10.1007/s10270-025-01304-2), §§2.2–4.1 | **Adopt** the distinction among internal correctness, contextual fit and worthwhile use; **adapt** proportionate assessment in steps 4/7/9. Even with a correct description, the project needs grounds for choosing the Method, including the effort to learn and use it. | These are modeling-method recommendations. Their allowance for simpler early validation supports proportionate work; it does not qualify a physical controller or prove the benefit of this repertoire. |
| [DORA continuous integration](https://dora.dev/capabilities/continuous-integration/), [change approval](https://dora.dev/capabilities/streamlining-change-approval/) and [platform engineering](https://dora.dev/capabilities/platform-engineering/); [Zampetti et al. 2022](https://doi.org/10.1145/3571854) | **Adapt** timely feedback and enabling capability while preserving different physical and software contributions in steps 6/7 and :5. The latency failure makes that connection consequential even when generation is faster. | The software guidance and heterogeneous cyber-physical cases support qualified contributions. They do not select one cadence, approval arrangement or automation level for every System. |
| [Becker et al. 2025, v2 abstract](https://arxiv.org/abs/2507.09089v2); [METR self-report study, May 2026](https://metr.org/blog/2026-05-11-ai-usage-survey/) | **Adopt** the distinction between observed completion time and perceived or reported gain in steps 7/10. The early-2025 coding experiment reported a slowdown despite perceived speedup; the later survey measures reported gains. | The experiment's population and tools bound that observation; the 2026 convenience sample and counterfactual self-reports do not establish realized project productivity. Neither result selects the controller Method without its own comparison. |
| [METR task-substitution note, May 2026](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/); [Pradas Gomez et al. 2025](https://doi.org/10.1017/pds.2025.10045); [Luke et al. 2026](https://doi.org/10.1017/pds.2026.10600) | **Adapt** the distinction between task speed, changed task mix and useful value, and consider proposed human/tool/AI allocations against capability and workflow fit in steps 4/7/9. Section :5 compares the full continuation and retains its separate performers and authority. | The task-substitution argument is theoretical under simplifying assumptions. Conceptual allocation proposals, survey findings and one automotive organization's interview-based recommendations are different evidence kinds; they are not controlled measurements of the proposed arrangements' effectiveness. |

Reopen the affected comparison when qualification no longer covers the required result, an interaction changes
the protected outcome, realization conditions change, or a better applicable Method or different preparation
and transition burden can reverse the choice. Use available qualified evidence; commission further discretionary inquiry only
when an attainable answer can affect the choice, its grounds or what the team can justifiably do. A new source or tool matters through that
changed comparison.

### SYSE.15:12 - Relations

- `A.3.1` identifies each Method; `A.3.2` identifies a MethodDescription; `A.15.1` governs dated Work. A source,
  description, assignment, capability, tool, or run does not occupy the Method position. `A.15.6` governs the
  project-relative Method-of-interest designation. It distinguishes a Method enacted in the subject's operational
  Work, a Method used to create or change a System, a solution Method, a Method-of-interest, and a Method used to
  develop that Method-of-interest.
- `A.3.1` distinguishes several broader Method kinds from participation in several whole Methods. `A.22`,
  `B.1.5`, and direct relation patterns govern selected structures and whole–part claims.
- `C.32.MWA` keeps Method classification, Method holarchy, result dependencies, Work order, provider or enabling
  Work, capability development, and cultural change as different structures that may all be needed in one case.
- `E.8:4.1.3` tests whether a narrower engineering contribution changes useful and warranted action at comparable
  effort. It neither selects the Method nor proves practical worth.
- Apply `E.23` when a named Method itself must be improved. In this pattern, the Agent choosing a bounded
  engineering Method repertoire performs the decision Work described here. When a Method must be created or
  changed, use the applicable Method Engineering result or a qualified direct source.
- `G.5` supplies a shortlist or joint-use set only when a recipient needs that result. It establishes
  neither Method identity nor capability, compatibility, enactment, or uptake.
- Route platform, simultaneous-Work, cultural-continuation, and obtaining-arrangement questions to the Agents
  applying `SYSE.12`, `SYSE.20`, `SYSE.21`, and `SYSE.24`, respectively. Their co-use creates no automatic
  temporal order.
- Application Methods—for example, organization-change, operations-management, software, electrical, medical,
  maritime, or building Methods—retain the Systems they create or change, their evidence, authority, and
  applicability. Shared
  vocabulary does not make them parts of one universal process.

### SYSE.15:End
