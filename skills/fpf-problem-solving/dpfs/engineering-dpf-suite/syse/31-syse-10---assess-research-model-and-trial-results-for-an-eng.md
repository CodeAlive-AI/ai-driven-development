## SYSE.10 - Assess Research, Model, and Trial Results for an Engineering Decision

> **Status:** Stable

### SYSE.10:0 - Use This When

Use this pattern when an engineering decision relies on a knowledge or evidence input such as a theory,
heuristic, model, simulation result, benchmark result, experiment, prototype trial, test result, operating
observation, or research paper, but the project has not said what engineering claim the input supports, where
that support stops, or what the input means for the decision.

Trace a proposed action to the conditions it needs. Try allowing one to fail. If that would change what the team could do or justify, state the claim to check about the System, configuration, use and interval. Compare it with what the source established. Which part of the claim does the result support, contradict or leave open? The first useful result is a **bounded engineering claim assessment**. It tells the decision maker how far the project can rely on the result and where a different finding could still affect the choice.

A small reversible choice may need only a sentence linking a claim to its source. A fuller assessment is useful, for example,
when several evidence bases disagree, the result must survive handoff or delay, automation obscures provenance,
or an error would be costly. The assessment is an episteme about evidence use and its decision effect. It cites
the separately identified sources, subjects, Work, results, and any assurance or acceptance decision on which it
relies.

Use `A.10` directly when ordinary evidence reliance needs no Systems Engineering specialization. Use `C.28` for
causal, interventional, or counterfactual support; `C.11` when deciding whether one further probe is worth its
cost before a local choice; and a specialist experimental-design Method for a set or sequence of experiments.
For an ordinary assessment that must explain an extension or combination, use the inference construction in
[SYSE.4:4.4](42-syse-4---decide-whether-and-how-to-challenge-an-engineering.md#syse444---recover-performed-work-direct-results-and-evidence-use) and the combination rules in
[SYSE.4:4.6](42-syse-4---decide-whether-and-how-to-challenge-an-engineering.md#syse446---combine-evidence-only-for-the-decision-question), as applied in :4.1.1 below. Their use
here needs no assurance conclusion. Use the wider `SYSE.4` Method when assurance or a release-facing consequence
is the question. Scientific and specialist practices retain their own research Methods.

#### SYSE.10:0.1 - Terms and Distinctions

The same research word can name a Method, dated Work, a result, or a publication. Restore the object and
relation needed by the engineering claim:

| Name in this pattern | What it denotes |
| --- | --- |
| research result | An episteme produced or revised by inquiry Work. A paper or another publication carries claims; identify the Agent and inquiry Work separately when their performance matters. |
| theory, hypothesis, or heuristic | A theory or hypothesis is a claim-bearing episteme proposed for explanation, prediction, or criticism. A heuristic may supply a context-dependent Method or a claim about such a Method for search, diagnosis, or choice. Use either as evidence only through a bounded evidence relation. |
| model or mathematical lens | A model is a description used for a stated subject, purpose, assumptions, omissions, and validity boundary. For a mathematical lens (`C.29`), show how a relation in the work is represented and what this lets you derive. Translate the result back to the system. Identify what could differ there without changing the calculation and which inference that leaves open. |
| simulation | Plain wording that may denote a simulation Method, one dated simulation Work occurrence, or its result. For a relied-on result, identify the Agent, Method, model, Work, inputs, and produced result separately. A simulation result concerns model behavior unless a separate evidence relation supports a physical claim. |
| experiment, trial, or test | Plain words that may denote reusable Methods or dated evidence-producing Work. An experiment varies selected conditions to distinguish claims; a trial exposes an actual configuration to selected conditions; a test applies a Method and criterion to a named claim. State the Method, Work, and result separately. |
| verification, validation, or calibration | Plain words that may name a Method, dated Work, comparison, or result claim about a named subject. State that subject, the applied criterion or comparison, and the result. Calibration can improve fit while transfer and future adequacy remain separate questions. |
| observation or measurement result | An observation is an episteme about an occurrence or state. A measurement result attributes a value to a measurand with its Method, model, calibration, uncertainty, and time. The observed occurrence or measured state remains separately identified. |
| evidence | Use of an episteme for a named claim with provenance, polarity, scope, relevance window, and reliance limit under `A.10`. Citation or availability alone does not establish this use. |
| acceptance or assurance | An acceptance result records application of a governed rule to a named subject and input. An assurance result addresses a named assurance claim and reliance threshold. Each has its own Method, Work, authority, and evidence when those facts matter. |
| engineering claim assessment | The episteme produced here: which claims the named evidence supports, contradicts, narrows, or leaves unresolved for one engineering decision. |

A dashboard or report may display several of these objects together. Identify each object and relied-on relation
before using the display in an engineering decision.

### SYSE.10:1 - Problem Frame

Engineering decisions often precede complete knowledge. Models make alternatives cheap to explore; experiments
and trials expose selected parts of reality; operating observations arrive only after use. Each can be valuable
without supporting the whole decision.

Which uncertainties does each approach leave open? For a decision about a real installation, check how far a formal result applies to the implementation, a simulation represents the installation or a bench test exercises the interactions that matter in service. For field observations, ask which configurations and conditions occurred. Which failures could occur there, and which of them could you detect?

Projects fail in both directions. Scientific or mathematical prestige is promoted to a universal engineering
law, so “the model says” or “research proves” dictates the design. Or useful partial knowledge is rejected
because it cannot settle the whole outcome. The engineering move is to use the claims supported by the
current basis, state the material limits on reliance, and show what changes in the decision.

### SYSE.10:2 - Problem

Follow one claim back to the work that produced its evidence (§4.1). Then trace what that evidence would let the team conclude (§4.1.1). Use these questions to check what the receiving decision still needs.

1. Which decision and alternatives does the assessment inform, and what could its result change or confirm?
2. What claim about which subject, configuration, environment, use, interval, scale, and criterion is at issue?
3. What theory, model, observation, prior result, or other source is current, and what are its transfer limits?
4. Which Agent performed the dated Work that produced each result, which Method did that Work apply, and which inputs, tools, and physical or simulated subject did it use?
5. What does the result establish about this claim, on what grounds, and does the inference require an extension or a joint premise?
6. What could overturn the reliance—for example, a rival explanation, shared assumption, configuration mismatch,
   failed trial, or affected-System consequence?
7. What decision effect follows—for example, a changed choice or constraint, another probe, postponement, redesign,
   or stop—and what later change reopens the assessment?

Without these answers, *validated*, *verified*, *passed*, *peer reviewed*, and *AI confidence* become authority
labels. Conversely, *not proved* becomes an excuse to ignore a well-scoped result that should change a reversible
choice.

### SYSE.10:3 - Forces

- Waiting for exhaustive evidence can destroy opportunity; relying on an unbounded claim can create avoidable
  harm and rework.
- Useful models omit detail deliberately. Missing structure matters here when it can change the choice or the conditions under which the evidence supports it.
- Simulations and formal analyses can run quickly; later physical conditions such as manufacture, installation,
  wear, environment, and use may dominate the eventual result.
- Different practices use *verification* and *validation* for different subjects and relations. One universal
  ladder hides the current engineering question.
- More evidence costs time and can repeat one shared assumption. `C.11` governs one next local probe; specialist
  experimental design governs a non-myopic set or sequence.
- Independent criticism can expose common-mode error; collaboration can repair subject and interpretation
  mismatch. Neither arrangement is always superior.
- AI Agents can generate artifacts such as models, tests, scenarios, and summaries at scale. The same scale can
  amplify source opacity, benchmark leakage, hidden tool changes, and integration errors.
- Counterevidence—including failed trials, abstentions, contradictions, and out-of-envelope results—can matter
  more than the positive cases favored by publication and project reporting.

### SYSE.10:4 - Solution

Work from the pending decision to the claim that could change it or its justification. Then work from the measurements, observations and predictions to the claims they actually support. Where these differ, identify what would connect them. A project can have good grounds for choosing a design while still needing a test on the installed System before it enters service.

When considering a further observation, identify what it could settle for that decision or its justification. Honour any test already required. Where a choice remains, the authorized Agent uses `C.11` to compare available options, including a further probe. Use a specialist experimental-design Method to plan a set or sequence of experiments. Assess the findings when they become available.

#### SYSE.10:4.0.1 - Keep Different Decision Inputs Distinct

Keep each decision input's kind explicit. For an evidence-bearing result, state how it bears on a
named claim under `A.10`. An objective, reward, loss, or heuristic enters `C.11` as the evaluative or choice-rule
input it supplies; a number does not make it evidence. A novelty or surprise characterization remains a
characteristic claim. Use `SYSE.10` to assess the engineering claim and its evidence use. When the decision calls for choosing a current option or a further local probe, the deciding Agent
separately applies `C.11` and records the choice.

#### SYSE.10:4.1 - Perform the Move

1. **Name the decision and claim.** State the alternatives, deciding Agent, consequence, needed interval, and
   claim whose support can change the choice or its justification. Bind the claim to a subject, configuration, environment, use,
   interval, scale, and criterion.
2. **Recover the current knowledge basis.** Identify the relevant source epistemes and editions, including
   explanations, hypotheses, heuristics, models, mathematical lenses, observations, accounts of prior Work, and contradictory
   results. State their currentness and transfer limits. Identify the receiving claim separately from the sources' own claims.
3. **State what each result can distinguish.** Name the rival claims or alternatives, applicable conditions,
   inputs and controls, measurements, sensitivity, uncertainty, and how each possible finding would affect the decision
   or its grounds. If the live problem is choosing one further probe, use `C.11`; for an experiment set or sequence,
   use a specialist experimental-design Method.
4. **Qualify model and representation use.** State the modeled subject, purpose, assumptions, omissions,
   parameters, boundary conditions, solver or inference Method, verification, calibration, validation,
   uncertainty, sensitivity, and extrapolation boundary needed by this claim. Use `C.29` for a mathematical
   correspondence and loss account.
5. **Identify Work, observations, and measurements.** Keep planned Work separate from dated Work. Name the
   performing Agent, enacted Method, tools, resources, subject configuration, inputs, controls, disturbances,
   result production, calibration, measurement interval, uncertainty, and missing data to the degree the claim
   needs.
6. **Explain the inference and construct the evidence use.** Start with the result's own claim and show why it
   bears on the receiving engineering claim. Reuse a sufficient direct result or specialist argument with its
   conditions. Where the receiving claim extends or combines results, construct the missing connection through
   :4.1.1. Retain the target, polarity, actual grounding subject when relevant, source scheme, scope, relevance
   window, provenance and unsupported use. Use `C.28` for a causal or counterfactual step.
7. **Compare and criticize.** Try to make the relied-on results hold while the receiving claim fails. Examine
   the consequential extension or joint premise, including shared assumptions, implementation-to-model gaps,
   configuration mismatch, rival explanations, contradictory results, selection effects, extrapolation and
   affected-System evidence omitted by the original study. Keep an unsupported inference distinct from
   evidence that contradicts the claim.
8. **Record the assessment and decision effect.** State which claim is supported, contradicted, narrowed or unresolved, how far the project can rely on it and what uncertainty matters. Explain which options this finding rules out, leaves open or makes worth investigating. The deciding Agent uses this assessment with the other grounds for action.
9. **Decide when to stop or reopen.** State what the current basis settles for this decision and what, if anything, remains unresolved. For a prescribed check identify what is required. Where a choice or design is needed, record a compatible
   `C.11` result or specialist experimental-design result when further evidence is chosen. Name the later change
   that would matter, such as a change to a relied-on source, configuration, environment, use, Method, capability,
   observation, or claim.

Evidence-producing Work may overlap, iterate, or occur in another order. A physical trial can precede simulation
during reverse engineering; operating evidence can reopen theory and architecture; a formal check and bench trial
can address different claims concurrently.

##### SYSE.10:4.1.1 - Explain What Makes the Results Sufficient

Use the developed inference and combination instructions in `SYSE.4:4.4` and `SYSE.4:4.6` for the part of this
assessment that is missing. The receiving result remains an engineering claim assessment. These instructions
do not require the other assurance activities when no assurance claim is being made.

**Work backward from the needed claim.** Which conclusion about use does the decision depend on? When a measurement of one part stands for the performance of the whole, ask what could still go wrong for the recipient even if the measured value were ideal. Trace how that property of the part contributes to the result in use. Look for an interaction or operating circumstance that could break it. When an agreement uses the measurement itself for acceptance, apply the agreed rule. A claim about the wider benefit still needs the connection.

Set one source aside together with the conclusions that depend on it. Can any of them be obtained another way? Try to reach the needed claim from what remains. If the same assumption or observation supports several sources, also remove that common support from all of them together. Repeat for each proposed argument, tracing its premises back to any shared observations (§4.6 of SYSE.4). A source may instead suggest a design or explain a phenomenon. Use it for that contribution.

**Follow each contribution forward.** State what its Method and performed Work directly establish under their
own conditions. Then explain the consequential step to the receiving claim. For a qualified measurement of the
required quantity under that claim's conditions, comparison with the criterion may finish the assessment.
A sufficient specialist argument can be cited with its applicability and limits; neither a second diagram nor
a new trial is required.

**What has to carry over?** For a prediction, compare the inputs, operating conditions and outputs checked against observations with those needed on the installation. What combinations have not been covered? Is the output you rely on the one that was measured? Trace how the remaining differences could affect it. Bound the error they could add, allowing for dependence and counting each source once. Could it put the installation on the other side of the decision limit? If so, seek evidence there, change the model or restrict the claim. For a test with a substitute see [SYSE.11 §4.1.1](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression).

When using a component limit, establish what preserves it under the interactions of the whole. Use [A.1.1](../../../sections/05-part-a---kernel-architecture-cluster/04-a-1-1---bounded-model-use-structure-applicability-use-and-ex.md) for model applicability and [C.28](../../../sections/09-part-c---kernel-extension-specifications/56-c-28---causaluse-cal-causal-use-questions-identification-and.md) for causal support. Identify each assumption, why it is admissible here and which inference would fail without it. If acceptance requires evidence of units, timing or configuration, obtain it before relying on the result.

**Explain the join.** Check that the necessary results apply together: the same configuration and operating
cases, compatible definitions and units, and no omitted interaction on which the conclusion depends. Use the
domain's combination rule and its qualifications. Bounds on consecutive parts of one path can bound its total
only when they cover that whole path under compatible conditions; component averages or confidence ratings do
not supply those bounds. Do not add uncertain quantities or multiply confidence values without the appropriate
measurement or probability relation. Two accounts copied from one trace do not add an independent observation.
Preserve shared premises so that a correction can reach every dependent use.

**Challenge the claim at its stated reach.** Start with the way the System could approach a limit in use. Can the adverse influences occur together, in the stated configuration under an allowed way of operating it? If a conservative range covers all such cases and stays within the limit, it can settle the guarantee. If the range extends beyond the limit, check whether the System could actually reach that region. One attainable failure refutes a prediction of success in every case. To rule out every permitted design or response, establish a failure for each or find a constraint that excludes them all. The load that defeats one design need not defeat another. If the design can adapt, check what the operator could know and still change before the failure (§4.1 of SYSE.17).

**Find the observation that would matter.** Ask which decision you could take on the present evidence. Where one uncertain contribution prevents a conclusion, work back from the limit to the precision, coverage or timing the missing evidence would need. Could a proposed test supply that result? A trial can establish what happened on one occasion. A failure can refute a claim about every occasion if this one falls within the stated range. To support that wider claim, explain how the findings cover the other uses and configurations. If both favourable and adverse findings would leave the same choice open for the same reason, identify that obstacle. Would the finding help together with another result obtainable in time (`SYSE.9:4.1`)? Honour any agreed test or delivery independently.

**Can the project use a narrower result?** A record of past operation can settle what happened then. For future use, identify what the intended installation and operating range have in common with those examined. Which differences could change the outcome? Establish why the result carries over, or limit the conclusion to the cases it covers. If the proposal relies on staying inside a narrower range, how will the participants keep the System there? Where that depends on intervention, check what they could detect in time and whether the System could complete the change before leaving the range (`SYSE.17:4.1`). Check that the recipient can still obtain the intended benefit under the restriction.

Apply the acceptance rule to what it actually covers. Failure to supply the agreed evidence can settle an acceptance decision while performance remains unknown (§5.3).

#### SYSE.10:4.2 - Record the Result

Use one claim-and-decision sentence for a small reversible choice. For several evidence bases or consequential
reliance, record:

| Field | Required content |
| --- | --- |
| decision and claim | Alternatives, deciding Agent, relying Work, consequence, claim, subject, configuration, environment, use, interval, scale, criterion, and material unsupported uses. |
| source basis | Source epistemes and editions, currentness, hypotheses, explanations, heuristics, prior observations, rival accounts, and transfer limits. |
| Method and Work | Evidence-producing Method, discrimination question, planned or dated Work, performer, tools and resources, inputs, controls, disturbances, subject configuration, and result production. |
| model or representation use | Modeled subject, purpose, assumptions, omissions, parameters, boundary conditions, computation or inference, verification, calibration, validation, uncertainty, sensitivity, extrapolation, and `C.29` correspondence when relevant. |
| observations and evidence | Observed occurrence or state, measurement Method and result, uncertainty and interval; the reason it bears on the target claim, consequential extension or joint premises and their grounds; polarity, grounding subject, scope, provenance, relevance window, supported and unsupported use. |
| criticism | Rival explanations, common assumptions, contradictions, negative results, configuration or implementation mismatch, selection effects, transfer limits, and omitted affected-System evidence. |
| assessment and decision effect | Supported, contradicted, narrowed, and unresolved claims; reliance limit; any residual uncertainty or material unsupported claims; and what the assessment warrants for the decision, including retaining a sufficient choice. |
| further evidence and reopen | Stopping reason and later change that reopens the assessment. For further evidence, any required check and, where needed, the result of choosing among options (`C.11`) or designing the experiment; if that required result is unavailable, name it and the dependent use on hold. |

The assessment may cite supporting records—for example, model cards, trial reports, measurement records, or
evidence graphs—instead of copying them. Keep the assessment tied to the receiving decision.

#### SYSE.10:4.3 - What Changes in Practice

Engineers stop asking whether a model is *validated* or a test *passed* in the abstract. They ask which claim
about which configuration is supported for which use, what limits that reliance, and how the
assessment affects the decision. A usable assessment explains the step from each relied-on result to the claim and why the
necessary contributions hold together. It can therefore retain a valid result while withdrawing a conclusion
that depended on a failed transfer or shared premise.

Different inputs change different parts of the decision. For example, a theory can generate an alternative, a
heuristic can guide search. One failure can refute a guarantee that the design works throughout the modelled range. Establish that the situation and response belong to the model and that numerical error cannot account for the failure. To exclude a region of designs, explain why each fails (§4.1.1). A failed trial can expose an
interface assumption, and an operating observation can reopen a model-use claim. Each input keeps its governed
kind and epistemic status. A routine observation or a result from another investigation can supply additional evidence. Establish what produced it, which configuration it concerns and what claim it can support. When the question calls for a new probe, choose a suitable design and obtain the authorization its execution requires. An assignment to perform a new trial also requires that trial to take place.

### SYSE.10:5 - Worked Case: Evidence for a Heat-Pump Controller Increment

This example shows how to tell which decision a measurement can support and what another test would have to establish. A heat-pump project is considering a controller increment that coordinates compressor modulation with thermal storage. The engineers want to keep the rooms comfortable and prevent damage from frequent cycling. They select two intermediate criteria for a decision on integration.

> For the specified controller and plant, will the supply water stay within 40–45 °C and actual compressor restarts remain at least ten minutes apart throughout the selected low-ambient and tariff-response situations?

The project stipulates those criteria for the selected region of the compressor map. To predict room comfort from water temperature the engineers would also need to know how much heat reaches the rooms and how that compares with heat loss ([SYSE.5 §5](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse55---worked-case-heat-pump-plant-control-and-protection)). The same water temperature can accompany very different circulation rates. To infer protection from damage they would need evidence that the restart interval is adequate for this compressor and duty. Keep both questions available for the decisions that depend on them.

The project uses several unlike results:

| Method and Work | Result used | Supported and unsupported use |
| --- | --- | --- |
| analytic control reasoning | Stability and sampling claims for a linearized plant region. | Supports local stability under the stated approximation; does not cover nonlinear storage behavior, sensor faults, or installed performance. |
| Modelica simulation | Plant and controller traces over selected weather, load, and tariff situations. | Reject several storage dispatch rules. For each, establish a violation in an attainable case in the model after allowing for numerical error. The timing range covers the runs examined. Use §4.1.1 to extend the claim to other situations or to the installation. |
| software-in-the-loop checks | Repeatable results for controller logic, state transitions, and selected properties. | Supports correspondence for the tested software edition; does not establish hardware timing, sensor behavior, actuator response, or building benefit. |
| controller-in-the-loop trial | Measurements from controller hardware, sensor emulation, inverter interface, and selected fault injections. | Supports timing, I/O, fallback, and selected cycling claims for the bench configuration; does not establish installed hydraulic, acoustic, or occupant effects. |
| installed-plant trial | Calibrated temperature, power, state, and fault observations during a bounded low-ambient interval. | Supplies observations and configuration grounds for the first increment's assessment; the receiving claim needs the inference and joint conditions below. It does not establish seasonal reliability, another compressor variant, or every tariff policy. |
| independent criticism | Compressor-map and maintenance-access checks by relevant specialists. | Exposes an out-of-envelope map region and an inaccessible recovery action; neither result alone decides release. |

#### SYSE.10:5.1 - Finish with a Sufficient Direct Result

Suppose the immediate question is whether a completed one-hour trial met its supply-water criterion. The qualified temperature record ranges from 41.0 to 44.0 °C. Assume the 0.2 °C uncertainty bound covers the entire hour, including any variation between samples. The resulting 40.8–44.2 °C range lies inside 40–45 °C. This settles the temperature question for the hour. Use that result directly. For a claim covering further conditions or restart spacing, continue with the appropriate evidence.

#### SYSE.10:5.2 - Construct the Missing Join for the Increment

The integration team needs both criteria across the selected use. The following specialist results and limits are assumptions for the example.

Assume the specialist establishes that the map issue lies outside the operating region used by M17 for the following common envelope E. It covers the named plant, compressor, controller binary and interfaces;
the selected low-ambient loads and tariff transitions; storage charge from 20% to 60%; and the specified
continuous operating interval without power reset or override of the restart limiter. The engineer receives:

- **M17, a qualified model-based prediction:** supply water remains within 40.6–43.6 °C throughout E provided
  the sensed-state age at physical actuation is at most 1.0 s. The prediction treatment already includes the
  relevant numerical, input, parameter, model-discrepancy and transfer uncertainties. Its evidence and
  applicability argument are available; a numerically verified solver alone would not supply this result.
- **S6, B12 and P5, qualified timing and installation results:** sensor acquisition and filtering contribute
  at most 0.5 s of state age; execution and command delivery add at most 0.2 s; command-to-physical-actuation
  adds at most 0.2 s. The reports use consecutive endpoints on the same event path, include the relevant
  waiting and integration effects, and bound those intervals for the same E. Installation checks connect the
  actual binary, sensor, interface and plant configuration to those named in M17. These are conservative
  bounds, not averages or percentiles from incompatible runs.
- **L4, a separately qualified limiter result:** consecutive actual compressor restarts remain at least ten
  minutes apart throughout E. Its clock, logic, interface and override conditions are established separately;
  its conclusion does not depend on M17's temperature prediction or the sensor update rate.

The three timing bounds cover successive intervals from sampling to physical response. They apply together throughout E. Together they limit the age of the state information to **0.9 s** (0.5 + 0.2 + 0.2). This calculation needs no assumption of statistical independence. It meets M17's limit of 1.0 s. With the installation correspondence established, the engineer can use M17's prediction of 40.6–43.6 °C within the 40–45 °C criterion. L4 establishes the ten-minute restart spacing for the same use. The engineer now has grounds for both criteria throughout E.

For a proposed extension of E, suppose the same bounds hold apart from an additional transfer error. There is room for a further fall of 0.6 °C or rise of 1.4 °C, including equality. A bound of ±0.8 °C would settle the upper limit but leave the lower one open. Can a large enough fall coincide with a low enough prediction? Check the joint range before requiring a more accurate model.

For the original envelope E the engineer can recommend proceeding on these two criteria. The proposed extension still needs support. If the disputed map region could enter this prediction, resolve the discrepancy or qualify a narrower use before relying on M17. In deciding whether to integrate, the team still has to address the inaccessible recovery action identified by the specialists. If that action is needed in the proposed use, change the access arrangement or show how the plant can recover another way. Keep seasonal reliability, higher storage charge, a different compressor and other installation or maintenance effects open where the decision depends on them. The recommendation relies on the specialist qualifications above. The timing sum answers only the question of state age.

If an available specialist assessment already supplies this complete inference for the same configuration,
criteria and E, use that assessment and its limits. Use :4.1.1 for any missing
connection.

#### SYSE.10:5.3 - Change the Premise and Keep the Independent Result

Now replace the sensor. The original supplied two updates per second. The replacement supplies one filtered update every two seconds. The update interval tells us how often data arrive. How old is the measurement when the actuator responds? Check the time of sampling, any waiting and filtering, command delivery and physical response.

For this example, assume the engineers have rechecked the changed installation. The two downstream bounds and the restart limiter result L4 still apply. Suppose the specialist's analysis establishes that the new sampling schedule and measurement accuracy are compatible with the model, provided the state-age limit still holds. The replacement sensor's contribution, including acquisition, filtering and waiting, is bounded by 2.0 s. The whole-path bound rises to **2.4 s**. This estimate leaves open whether the actual age can exceed M17’s 1.0 s limit. The engineer can still support the restart spacing but withholds the recommendation that depends on both criteria.

Which observation could restore the recommendation? With separate upper bounds of 0.2 s for execution and command delivery together and 0.2 s for actuation, a supported sensor contribution of at most **0.6 s** throughout the selected use would suffice. A trace of a fast update settles only that occurrence. Check which samples can actually trigger commands and how long a sample can wait. If every command uses a sample as soon as it arrives, check how old the sample already is on arrival. If commands can use an older sample, include that wait. A bound on total age for the actual combinations can also suffice if the three worst delays cannot coincide.

Suppose the trial establishes that the actuator responded to a sample more than 1.0 s old in an operating situation covered by the claim. That finding rules out relying on M17 throughout this use. The water temperature at that actuation is a separate question. Temperature evidence covering the intended use or a qualified model covering the new timing could support the temperature assessment by another route. The team can also consider changing the estimator or narrowing the use. Evaluate a proposed controller-in-the-loop trial by which of these questions its observations could answer in time to affect integration. Use `C.11` for the local choice or the relevant specialist Method for a sequence of tests. Keep any standing trial commitment.

For a different outcome, suppose a calibrated measurement puts the supply-water temperature on the changed installation at 45.3 °C or higher. The operating record shows that the installation met every condition of the guarantee at the time, including the specified load and storage charge. This refutes the temperature guarantee for the changed installation. Restart spacing still has its own grounds.

Now suppose instead that the board has only the 2.4 s bound and the deadline passes without the agreed temperature certificate. If the terms allow return in that event, the board may return the offer.

For a separate decision, could a certificate covering the trial hour in §5.1 support a limited release? Measured temperatures settle the past question for that hour if the bound includes the gaps between readings. For the replacement sensor, the team would need grounds for predicting temperatures in the proposed operation. If the board considers limiting the range of storage charge, check whether the plant can stay within that range while still delivering the agreed heat. Establish both integration criteria over the proposed range. A certificate can support that release when it covers the proposed configuration, use and applicable criteria. Check that the terms allow this restriction and the board has authority and permission to approve it.

An AI Agent also proposes fault scenarios and a trace summary. One proposed scenario invents an interface
state absent from the configuration. Reject that proposal for this use. The summary can help locate traces,
but the assessment relies on their actual results and justified connections. A generated confidence score
neither supplies the missing state-age premise nor decides assurance, acceptance or release.

### SYSE.10:6 - Bias Annotation

Sources such as official verification procedures, software test automation, peer-reviewed papers,
sophisticated models, and AI benchmarks can contribute useful Methods or results. Their prestige, publication,
conformance label, mathematical form, or benchmark score does not establish a universal evidence order or the
project's effectiveness.

Across physical, cyber-physical, biological, and social-system cases, the relied-on evidence may depend on
configuration, calibration, integration, environment, use, or affected-System consequences that a software test
or simulation does not cover. Failed trials and actual project practice can matter more than published positive
cases.

When further study cannot settle the choice at justified cost, ask what the receiving decision permits on
current evidence. Where it permits a provisional choice, give the grounds and limitations. Keep it reversible where possible and name
the observations that would reopen it.

### SYSE.10:7 - Conformance Checklist

- [ ] The receiving decision, alternatives, deciding Agent, consequence, and claim are named.
- [ ] The claim has a subject, configuration, environment, use, interval, scale and criterion;
      material limits on supported reliance are explicit.
- [ ] Theory, model, simulation, experiment, trial, observation, evidence use, assurance, and decision remain
      different objects or relations.
- [ ] Source editions, Work, performer, Method, model assumptions, physical grounding, observations, measurement
      uncertainty, and transfer limits are recoverable to the degree the reliance needs.
- [ ] Each evidence use explains why the result bears on the target claim and retains polarity, scope, provenance,
      relevance window and unsupported use; causal reliance uses `C.28`.
- [ ] A combined claim has its consequential premises, joining rule and applicability grounds. A claimed violation of a guarantee has a reachable contrary case or an equivalent proof. When the result is an outer bound, a narrower finding, or a disposition under an evidence rule, the assessment states what that result establishes. For a restricted use, explain why the results apply to the proposed operation and how the work can stay within the restriction. Can the recipient still obtain the intended result within those limits?
- [ ] Rival explanations, common assumptions, contradictions, negative results, configuration mismatch, and
      affected-System evidence have been sought in proportion to the decision consequence.
- [ ] The assessment states what is supported, contradicted, narrowed, or unresolved and what that means for the decision;
      it is not treated as authority or acceptance.
- [ ] The stopping and reopening conditions are stated. Keep required tests. Where inquiry is optional, the authorized Agent uses `C.11` to compare a further local probe with acting on the present evidence or other available options. Use a specialist Method to design a set or sequence of experiments.

### SYSE.10:8 - Common Failures and Repairs

| Failure | Repair |
| --- | --- |
| “Research proves the architecture” | Connect the source claim to the project claim, transfer limits, evidence use, and decision effect; keep the architecture decision separate. |
| “The model is validated” | Compare the intended use and configuration with those checked against observations (§4.1.1). Trace a difference to the quantity the decision needs. Include uncertainty and any change since the check, and state what use remains unsupported. |
| Treat simulation as physical evidence | Keep model behavior separate from observations of the actual configuration; seek physical evidence only for claims that need it. |
| Treat test pass as acceptance or release | Separate test Work, criterion result, evidence use, acceptance rule, assurance, permission, and release decision. |
| Count reports or climb one universal test ladder | Distinguish complementary premises from alternative arguments and copied sources. Explain the joint conditions and domain combination rule; use `C.11` or specialist experimental design only for selected further Work. |
| Hide a failed or negative trial | Record the result, validity limits, and alternatives it changes. |
| Accept a benchmark or AI confidence as general capability | State the task, population, configuration, Method, measure, result, checking Work, and transfer boundary. |
| Demand certainty before a reversible action | Use a stated reliance limit, accepted uncertainty, reversible choice, observation, and reopen condition. |

### SYSE.10:9 - Consequences

Research and model results guide decisions within their stated limits. Tests and trials address specific
claims; negative and partial results can change concepts, architecture, and realization Work early.

The cost is preserving configuration identity, assumptions, measurement provenance, uncertainty, evidence
polarity, and unsupported uses. Some decisions remain unresolved or receive a narrower operating envelope. Too
little evidence can shift harm to other Systems; too much low-value testing can delay the project. The Agents
performing Work guided by `SYSE.17`, `SYSE.4`, specialist Methods, or Methods for choosing further probes retain
their respective decision authority.

### SYSE.10:10 - Rationale

Engineering claim assessment connects heterogeneous knowledge and evidence results, actual configurations, and
decisions. It uses the FPF patterns for evidence, measurement, causal use, mathematical lenses, dynamics,
assurance, decisions, and currentness.

An authorized Agent chooses further probes using `C.11` or a specialist Method and records a choice or
experiment-design result. Assessment Work keeps descriptions, simulation results, and observations of actual
Systems separate, preserves configuration and extrapolation boundaries, and returns a claim-specific result to
the receiving engineering Work.

Inquiry Work can produce, for example, explanations, observations, models and Method candidates. Engineering
Work uses those results while choosing and realizing changes in Systems; later trials and operation can in
turn revise the inquiry's claims or Methods. Distinguish these contributions when they occur within the same
project, without imposing a temporal sequence.

### SYSE.10:11 - SoTA and Source Use

**When does a model prediction suffice?** [Riedmaier, Danquah, Schick and Diermeyer, §§2.5.7–8, 3.3 and 8.1–8.4](https://link.springer.com/article/10.1007/s11831-020-09473-7) distinguish the conditions under which a model was checked from the conditions of application. Use their treatment of interpolation, extrapolation and interacting uncertainties when judging a prediction (§4.1.1).

A specialist assessment may already cover every criterion in the proposed use, including their joint conditions. Use it directly. Otherwise establish which further results the prediction depends on and which claims have independent grounds. A change can invalidate the application of one prediction while leaving the other claim settled (§§5.2–3). This can avoid rebuilding an entire model, but still requires qualified results and a justified way of combining them.

When direct comparative evidence is unavailable and obtaining it would cost more than its value to the decision,
use qualified expert judgement within the receiving rule. Give its assumptions, status and limits. Name any claim that still lacks support and limit reliance accordingly. Check the applicable rule or agreement separately for evidence or work still due, even if the judgement settles the choice.

Include the costs of obtaining and maintaining the specialist results and of checking the connections. Section 5 assumes qualified prediction, timing and limiter results. It demonstrates the inference, not their qualification or a measured saving in project effort.

Two further source contributions change the stop or the permitted inference:

- Schwarzburg et al., [*On the factors influencing confidence in models and simulations for decision-making:
  a survey*](https://www.cambridge.org/core/journals/design-science/article/on-the-factors-influencing-confidence-in-models-and-simulations-for-decisionmaking-a-survey/2ABC108661F76142864AC7C54443C06D)
  (2024), §§5.2–5.3: **retain the distinction** between reported confidence and qualified support. Its forty-response
  convenience sample and exploratory constructs concern confidence in use. They do not turn confidence into a
  physical temperature bound. This limits the confidence-score shortcut in :5.3; it is not a calibrated rule
  for combining the case's results.
- Huan, Jagalur and Marzouk, [*Optimal experimental design: Formulations and computations*, v2](https://arxiv.org/abs/2407.16212v2)
  (2024 article; 2026 corrected version), abstract: **adapt the scope distinction** among design criteria,
  computation and non-myopic sequential design policies. Use current `C.11:4.2`, step 5, for a worthwhile next
  local inquiry; return a coupled experiment programme to a specialist Method. This changes :4.1 step 9 and
  the continuation in :5.3. The abstract supplies this boundary, not the full numerical design procedure.

Reopen the selected assessment arrangement when the receiving claim exceeds an available result's qualified
domain, a necessary contribution or joining rule changes, or a sufficient specialist answer becomes available
with less total reconstruction. Reopen the technical VV&UQ choice when a changed application or uncertainty
question defeats its assumptions; the bounded assessment cannot repair that defect by changing labels. A new
publication matters when it changes one of these contributions or limits, not merely because it is newer.

### SYSE.10:12 - Relations

- `C.2.1`, `A.3.1`, `A.3.2`, `A.3.3`, and `C.29` distinguish source and result epistemes, Methods,
  MethodDescriptions, dynamics, and mathematical-lens use without making them physical results.
- `C.11` governs the choice of one next local probe among available options. A specialist experimental-design
  Method governs a set or sequence of experiments. An authorized Agent applies the relevant Method in decision
  or experimental-design Work. The Agent assessing available results applies `SYSE.10`. Keep the choice or
  experiment-plan result distinct from the later engineering claim assessment.
- `A.15.2`, `A.13`, `A.15.1`, `F.6` and `A.15.PROD` distinguish planned Work, the actual performer, dated Work, attribution to a particular assignment and
  result production. A procedure, model or status label alone does not establish that Work occurred; use a report only within its supported claims about that occurrence.
- Use `C.16.P` for unclear measurement wording. `A.17`, `A.18` and `C.16` govern characteristics, scales, measurement, units, uncertainty and admissible
  operations. `A.10` covers evidence use, reliance and provenance, `G.6` citable evidence paths, `B.3.4` currentness and `G.11` refresh. `C.28` governs causal
  and counterfactual support.
- `SYSE.4:4.4` supplies the explanation of a consequential inference and `SYSE.4:4.6` the distinction among
  joint premises, alternative arguments and shared evidence. This assessment can use those instructions
  without making an assurance claim. `B.3`, `A.21`, `G.4`, and the applicable acceptance and permission
  patterns govern the separate assurance, gate and consequence-bearing results.
- Assessment Work can supply evidence to `SYSE.6`, `SYSE.4` or `SYSE.19` when its claim applies directly or the transfer to the receiving subject, configuration and horizon is justified. The receiving Agent exercises its own authority.
- Results from engineering Work—for example realization, integration, operation, configuration change, specialist
  Work, or affected-System inquiry—become evidence only through their source and evidence-use relations. Adjacency
  between pattern names creates no such relation or temporal order.
- Applied engineering profiles may require different Methods for modeling, simulation, experiments, tests,
  trials or evidence use when a domain-specific fact—such as the engineered-System kind, physical mechanism,
  regulation, characteristic, scale or consequence—changes the working move.

### SYSE.10:End
