## SYSE.4 - Decide Whether and How to Challenge an Engineering Claim

> **Status:** Stable


### SYSE.4:1 - Problem frame

What gave you reason to expect the design would work? Does that argument still hold for the system as built, installed and used? Use this pattern to construct or challenge the grounds for an engineering decision, including one still under consideration. Check especially where a result is being used outside the conditions it covers.

Start with what the engineer needs to decide and the evidence already available. If someone proposes a check, could the design pass it and still fail in use? Trace how that failure could come about. Where would you notice it? Could the check itself prevent the failure or bring it about? Look for evidence at that point or an argument that rules the failure out. Reuse sufficient evidence and its account. Limit reliance to what they support. Identify any check already due under an agreement or rule before deciding whether another inquiry is worthwhile.

When choosing or describing a challenge, keep five things clear.

1. **Claim:** the named claim episteme and the subject, conditions, configuration, and time for which it is used.
2. **Decision question:** the current question or contemplated decision for which the answer, its grounds or a check due under the applicable terms is at issue.
3. **Challenge:** the measurement, analysis, simulation, test, inspection or observation needed under those terms or capable of changing what the evidence warrants. If several contributions are needed, explain which premise each supplies and how the results will be used together.
4. **Validity boundary:** the configuration, conditions, scale, uncertainty, and currentness limits that matter
   to this use.
5. **Affected earlier answers:** identify the project-focus, concept, architecture, realization or specialist answers
   that may need reassessment if the result changes what the project can rely on.

The five entries describe the engineering-assurance plan. They organize the proposal without
prescribing Work order. When a selected future challenge needs a separately identified coordination plan,
use an `A.15.2` WorkPlan and cite it. Use the end of §4.2 to identify what the performer will need. Section 4.3 connects that WorkPlan to the claims the checks will bear on. Section 5.1 illustrates the two plans together.

When results already exist, reuse or update the engineering-assurance account: state the result, why it bears
on the claim, its limits and any earlier answers it affects (§§4.4–4.5). A supported answer or justified stop can
complete the current question without a new plan. Expand the account when several evidence lines or conditions
must be considered together (§4.6).

If this move is missed, checks are often chosen after an architecture or implementation is already treated as
settled. A passed component test can then stand in for System behaviour and outside benefit; a model confidence
score can stand in for validity; or acceptance, certification, permission, release, and assurance can collapse
into one pass/fail label. The earlier claim remains unchanged even when the evidence applies to another
configuration or contradicts its use conditions.

Engineers identify what the available evidence warrants for the current decision
and what further result could change that reliance. Recover an existing result and qualify its use through the pattern that governs it. Reassess
the earlier answers that depend on any change. Engineering assurance can therefore accompany other Systems Engineering Work
without a terminal stage or fixed test programme.

Use this pattern to establish what the available evidence warrants or to choose or interpret a challenge for an engineering decision. Use `A.10`
when the remaining question is only provenance for an already named bounded evidence use, `C.16` for measurement
validity, `C.32.ACE` for an architecture-characteristic eval programme, `A.1.1` for model applicability or use
under stated conditions, and `C.28` for a causal-use claim. Use `B.3` when a named assurance claim is
current, including one required by a direct domain rule. Consequence alone does not create that claim.
Neighboring specialist questions—for example, safety, security, ethics, legal compliance, finance,
certification, acceptance, permission, or release—retain their own criteria, Methods, Work, and decisions.

At the first consequential use of an assurance cue such as *verification*, *validation*, *test*,
*acceptance*, *certification*, or *assurance*, ask: **which claim is relied on, for which decision?** Name the claim, the challenge or obtained
result, its configuration and conditions, and the question the result bears on or the check it fulfils. Source terminology
remains a retrieval cue until those distinctions are recoverable.

### SYSE.4:2 - Problem

Systems Engineering decisions rely on different claims. A project-system choice relies on a use and boundary
account. A system concept relies on proposed participation and outside effects. Architecture relies on
functioning, selected structures, characteristics, and feasibility. A realization branch relies on transformer
Systems, capabilities, Methods, resources, interfaces, integration, and configuration. Each claim can fail for
a different reason and may need a different challenge.

Engineering sources offer checks such as observation, measurement, calculation, review, analysis, simulation, prototypes,
component and integration tests, Hardware-in-the-Loop, inspection, operational monitoring, audits
and assurance arguments. Identify the claim a result bears on and what it supports, challenges or leaves open.
A pump bench test can support component capability while leaving the station’s downstream effect open. A software
acceptance record can establish bounded acceptance without measuring production benefit. An empty-building
analysis can be inapplicable to an occupied retrofit configuration.

Determine what the present evidence warrants for the decision and whether a challenge is needed. Recover relevant Work and results,
arrange checks still due and undertake additional discretionary Work when its expected contribution warrants it. State the limits on reliance and reassess any affected
earlier answers. This can be done before realization, during change or integration, and after the System enters use.

### SYSE.4:3 - Forces

| Force | Tension |
| --- | --- |
| Early challenge and sufficient warrant | A cheap early check can expose a bad claim, while consequential reliance may require several independent evidence lines. |
| Models and physical evidence | Models and simulations can explore inaccessible conditions, while their applicability, error, uncertainty, and extrapolation limit what they warrant. |
| Automation and claim scope | Automated checks provide frequent feedback, while automation does not enlarge the claim, configuration, or decision they address. |
| Component result and outside effect | A component can meet its technical criterion while the containing System or affected environment fails the use claim. |
| Stable records and changing reality | Evidence can be replayed, while configuration, environment, source, calibration, policy, and time can make its use stale. |
| Common engineering move and specialist depth | Systems Engineering must connect challenges to engineering decisions, while specialist practices define their own criteria and Methods. |
| Local revision and terminal gate | Practitioners reassess the earlier answers on which changed reliance bears, while a late pass/fail ritual encourages a one-way lifecycle. |

### SYSE.4:4 - Solution


#### SYSE.4:4.1 - Derive the claims from the engineering decision

Start with the decision you face or the claim you need to examine. For an open choice, compare what the recipient could do with each option. Which outcome would rule one out or change the preference?

Work back from that outcome through the system and its surroundings. Where do the contributions of several parts have to coincide? What could change between the test and the intended use? Try to explain how the unwanted outcome could occur even if the facts already checked were true. What would have to hold in the design or its use to rule out that possibility? State that claim. If the decision covers a range of uses, ask where else the outcome could differ. A single claim may suffice. Where several have to hold together, establish why the combination would settle the question.

**From design rationale to assurance in use.** For a design already chosen, look in the decision and its supporting calculations for the prediction that justified it. If the grounds are missing, reconstruct a prediction from the design and intended use (§4.1). Check it without attributing it to the earlier decision maker. What did it assume about the parts, their interaction and the surroundings? Match each assumption to what was built, what is connected and how it operates. Which [acceptance test](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) or observation could expose a difference? Use appropriate results from making and testing the system. Following a prescribed procedure establishes a property of the product only if you can show how that procedure secures it under these conditions.

For each claim the decision relies on, identify:


- the claim's subject and predicate;
- its scope, conditions, configuration or version, and temporal stance;
- the source of a supplied claim, or how the engineer derived a new claim from the decision;
- any uncertainty or failure mode that could affect reliance; and
- the decision or intended Work that would change if reliance narrows, stops, or becomes stronger.

A claim is *load-bearing* when the decision depends on it. The same claim may be load-bearing for one decision
and incidental for another. Name the decision question
before selecting a challenge; a generic wish to increase confidence does not yet select assurance Work.

The decision may be contemplated. For a selected future challenge, record in the plan which result is meant to inform the decision. Establish
any later decision occurrence, choice, gate passage, permission, acceptance or release through its own relation
and evidence.

#### SYSE.4:4.2 - Reuse current evidence or choose a challenge that can change reliance

Check what a release procedure, agreement or other applicable rule calls for. Who is to perform which trial or demonstration, for which unit and by when? Identify work already completed on those terms. For checks that remain due, identify who undertook the work. Arrange their completion on the agreed terms or establish who can authorize a change. Account separately for any procedure that governs release. For the engineering judgement, look for results the project can already use.

- a `SYSE.10` engineering claim assessment may supply evidence-use relations;
- a `SYSE.11` bounded usable-increment result may supply integration and observed-use evidence;
- a `SYSE.14` change-and-release decision may cite evidence, a configuration/effectivity basis and unresolved
  conditions.

For each result, match the claim and decision question to the subject, configuration, intended use, conditions, effectivity,
interval and evidence window the decision needs. For a claim about an actual unit, check that unit’s identity. Explain
why any difference permits the intended evidence use; where it does not, exclude that part. Establish a changed evidence-use
relation through the pattern that governs it (§4.4). Reuse compatible claims and cited evidence while keeping
the neighbouring decision and authority separate.

If the evidence already exists, recover its direct result and the grounds needed for this use, then
reuse or update the account without another WorkPlan. Use `A.10` when the source-to-use account is implicit
or must remain replayable. If these neighbouring results supply no compatible basis, use a qualified direct
source or state the gap limiting the present answer.

For a remaining gap where inquiry is discretionary, ask: **what attainable result could change reliance or make a needed use
admissible?** Use `C.11.DUA` to compare obtaining it with proceeding on the present basis, narrowing the claim,
deferring, or stopping. Include cost, delay, displaced work, access and the evidence the decision rule accepts. If the
current basis already supports the bounded answer, give that answer. If no worthwhile attainable challenge is
available, keep the unsupported claim unresolved and identify any continuation whose premises are supplied.
Neither outcome requires a new WorkPlan.

**What should the system do?** Even if several designs pass every test, they can disagree on a case the [programme](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd) leaves open. Compare the designs under the same initial conditions and inputs. Where their responses differ, follow each response through the receiving operation. Compare what it permits with what that operation must achieve. If the applicable terms leave a choice to the recipient, obtain their judgement when needed. If a response is required, test for it. If you only learn that one response is unacceptable, other responses may still be possible. For a guarantee, even an occasional forbidden response defeats the design as it stands. Can you rule out that response by restricting a setting or changing the control logic? Check that the resulting [rule still works in all the situations it cannot distinguish](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). For a target fraction, [assess the frequency](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression) instead. Neither an input outside the intended use nor a missing judgement rules out a design on this test. Add what you have established to the programme. If no design fits, revisit the alternatives or the expectation. Otherwise repeat where a remaining difference matters.

Suppose each program returns a single predictable result and exactly one output is correct for each input. For a finite set of candidate programs, try an allowed input on which they might differ. For example, vary a condition that one program tests but another ignores, holding the remaining conditions fixed where possible. Group the programs by the answers they give to the same input. Select one particular output. Decide from the rules whether it is correct for that input, or obtain a reliable judgement if the rules leave it open. A yes rules out programs returning anything else. A no rules out programs returning that output. The two possible remaining groups are the programs giving the selected output and all the others. Their sizes sum to the number of candidates, so the most even attainable split minimises the larger group for this one question. Use this rule among equally affordable questions that can be answered reliably. A less even split may uncover the failure that matters most. When the question is which designs qualify, examine inputs on which they agree too. Can all the programs give the same wrong answer? Work back from a failure in use to an input that could produce it (§4.1). Even one remaining program needs grounds for the cases still open.

**Choose what to check before choosing a test.** If the decision turns on a possible failure, take the account of how it could occur from §4.1. Where would it first give a different observation or prediction from the engineer's account of satisfactory operation? Could the instruments or records available there distinguish the two in the time available? If the difference is too small, consider another place to observe it, a more informative operating case or an argument from the design and the limits on its use. Checking a part can settle the matter when its connection to the whole makes the result decisive.

For a claim of improvement, establish what the recipient could achieve by continuing as before. What else could change the outcome even if the design stayed the same? Choose a comparison in which you can account for those differences. To compare rates for the original population, identify who or what enters the comparison before either method can divert cases. Account for cases each method delays, refuses or drops (§5). If the costs of changing matter to the choice, estimate how much improvement would justify them. Can the proposed comparison distinguish a gain that large from a smaller one?

**What will the check itself change?** Compare how the system will operate during the check with how the recipient will use it. Trace any extra operation introduced to obtain a reading. Could that operation change the behaviour you are trying to assess? If so, try observing without that operation, show how to account for its effect or limit the conclusion to the arrangement you tested.

What will the team still be able to do once it has the result? Work back from the action the finding could change. When would preparation have to start? What equipment, material or access would the team still need? Check what the proposed trial uses up or commits even before anyone learns the outcome. If it would rule out an option, consider another way to obtain the evidence or arrange to keep that option available. Use `SYSE.15` for a choice of Methods to keep available and `SYSE.20` for what the team can prepare together and when.

Before ordering the work, consider what you could conclude from each finding that matters to the choice. Which would exclude the proposed use? Which would support it, for which units and period? What could you still decide if the check were inconclusive? If a favourable finding would settle only part of the question, check whether the remaining evidence can be obtained in time. An inquiry that can only rule out a proposal may still save substantial work. Compare its value with the alternatives above.

Choose the grounds the decision needs. For a reading, use [C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md#c164---forces). For a prediction, establish [where the model applies](31-syse-10---assess-research-model-and-trial-results-for-an-eng.md#syse104---solution). Compare [architecture characteristics](../../../sections/09-part-c---kernel-extension-specifications/84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) on that basis or on the observed configuration. Where the decision calls for inspection, a test at a particular scale, observation in use or a specialist judgement, obtain that result under its own conditions.

State the challenge's intended Method, subject, configuration, conditions, scale or criterion, uncertainty
treatment, any time window needed for the use, intended result form, and intended evidence use. When future
Work needs a separately identified coordination plan, put its performer, local system-role-kind condition,
Method, window, capability needs, resources, dependencies, and result target in an `A.15.2` WorkPlan.
The engineering-assurance plan cites that separate WorkPlan.

Apply any rule governing independence or authorization for this decision. Even if no such rule applies,
independent criticism can be useful when it exposes a consequential blind spot or conflict of interest; choose
it by its attainable contribution and burden. Establish the performer's needed competence, authority and any
required approval separately. A job title or organizational boundary alone establishes none of these.

#### SYSE.4:4.3 - Write the engineering-assurance plan

When a future challenge is selected, describe it using the five entries from the Problem frame. Reuse a sufficient
existing plan. The plan is usable when a practitioner can
recover:

1. the claim to be assessed, including its use conditions and any claims on which it depends;
2. the decision the evidence must inform;
3. the challenge or coordinated challenges the decision needs, what each result would establish, and a reference to an `A.15.2` WorkPlan when future Work needs a separately identified coordination plan;
4. the configuration, time, uncertainty and conditions under which the results can be used together; and
5. the earlier engineering answers to reconsider if reliance changes.

The engineering-assurance plan is a C.2.1 claim-bearing episteme. Its EntityOfConcern is the claim being assessed. A joint claim can serve as the target when the decision depends on several conditions holding together. The ClaimGraph connects each planned challenge to the premise it can support and to the decision that uses the resulting argument. Where separate plans already exist, explain how their conclusions can inform the same decision. One plan and one challenge suffice when their grounds settle the question. Use `C.2.1` to identify the claim
content, target claim, and effective reference scheme. Changed identity-bearing content
can identify another episteme. A later engineering-assurance account is not automatically an edition of the plan
merely because a file or identifier is reused; claim identity and any edition relation remain with `C.2.1`.

If the commission is to plan a challenge, a plan that identifies the evidence to obtain and which answer may change can complete it. Supply a test matrix, evidence graph or other fuller account where the receiving decision or the agreed deliverable calls for it.

#### SYSE.4:4.4 - Recover performed Work, direct results, and evidence use

A claim that particular challenge Work was performed requires its actual performer under `A.13` and independent grounds for the dated Work under `A.15.1`. Use `F.6` when the decision depends on attribution to a particular assignment. When the question concerns a result already available, establish the provenance and qualifications its intended use requires. A sufficient result may leave the identity of an upstream performer open. Apply the direct pattern that governs the result.

- `C.16` for a measurement result, its uncertainty, and comparability;
- `C.32.ACE` for an architecture-characteristic eval programme and its separately typed result;
- `A.1.1` for model applicability, actual model use in assigned Work, or fixed-content coherence;
- `C.28` when the conclusion is causal rather than merely observational;
- the applicable test, comparison, acceptance, safety, security, legal, certification, or other specialist
  result pattern when that is the claim being made.

Use `A.10` when the source-to-use account is implicit or a replayable description of the claim-bound evidence and provenance is required. Distinguish the source and
carrier, performed Work and result, the result episteme, provenance, currentness, evidence use, any assurance conclusion
and the decision question. The descriptive path represents the established relations. An actual transfer of
a result and its use as evidence require their own grounds. Use `G.11` and `C.27.TA` when source currentness, evidence age, calibration,
configuration time, the observation window or decay changes admissible use.

A planned challenge is not evidence. A performed test is not its result. A result becomes evidence for this
claim only through the named use and its conditions. Provenance, repetition, automation, or a familiar tool does
not widen that use.

**Explain the inference before changing reliance.** What did the test or analysis establish directly? Compare its conditions and uncertainty with those of the claim needed for the decision. If the claim is precisely the one tested and the method settles it, that brief reason suffices. Reuse a sufficient specialist argument with its limits. Use a diagram if the recipient needs one. For an unresolved claim, use §4.2 to decide what to investigate.

When the intended claim goes further, expose the engineering step that carries the extension. Identify the
consequential premises: for example, a model applies to the actual load and support arrangement; tested cases
cover the operating range; a component result also holds under the system's interactions; or an observed change
can be attributed to the proposed intervention. State which premise is established, which remains an assumption,
and why the assumption is acceptable for this use. An assumption cannot replace evidence required by an applicable
rule. Return a causal step to `C.28` and a model-applicability step to `A.1.1`.

Try to defeat the consequential step. Could the observation hold while the intended claim fails? Look for
a credible alternative explanation, omitted operating condition, common error source or interaction
that could change the conclusion. Address any such challenge with available results or specialist
reasoning. If it remains unresolved, narrow the claim to supported conditions or retain the uncertainty,
then use §4.2 to decide whether further inquiry is warranted. A flaw removes that support; concluding
that the claim is false requires counter-evidence and reasoning for that conclusion.

Keep the assumptions and challenges that can affect this use, its grounds or a separate check you owe. Section 5.3 demonstrates this construction
when an analysis and observations must jointly support a claim about a staged change.

#### SYSE.4:4.5 - Update the engineering-assurance account

After evidence is available, reuse a sufficient engineering-assurance account. Otherwise update or write the
account so that the practitioner can recover:

1. the named target claim and decision question;
2. the relevant direct results and, when the decision depends on how a result was obtained, the grounds about the challenge Work that produced it;
3. the provenance and currentness grounds needed for this use, with an `A.10` path when the source-to-use account is implicit or must remain replayable;
4. the result's configuration, condition, scale, uncertainty, and applicability limits;
5. the reason it supports, contradicts, or leaves unresolved the target claim, including the consequential
   assumptions, coverage and disposition of criticism developed in §4.4;
6. whether and how reliance changes for this decision; and
7. the earlier answers, specialist questions, or next challenges affected by that change.

The account is a `C.2.1` episteme about the named target claim. Its ClaimGraph states the relevant performed Work, direct results, how they
are used as evidence, what reliance is warranted for the decision and which earlier answers are affected, if any. The other named entities participate in those claims;
the target claim remains the EntityOfConcern.

State what reliance is warranted for this decision. For example, the claim may
remain usable within the stated limits, need narrowing, require replacement or
withdrawal for this use, or remain unresolved on the available evidence.

When the current question concerns an assurance claim—for example, that the stated argument adequately
supports a safety claim for a named release use—state that claim and use `B.3` for the bounded
assurance result or unsupported-assurance disposition. If the applicable domain rule calls for this claim, retain both the
claim and that rule. The engineering-assurance account cites the result. A consequential engineering result with no
separate assurance claim stays with its direct domain, evidence and decision rules; it needs no B.3 result merely
because the decision matters. The name *engineering-assurance account* does not itself assert such a claim.

If the receiving assurance use needs a structured specialist case, retain that case's construction and
scrutiny. Reuse an adequate existing case, including its unresolved criticism, and cite the result it supports
for this use. The compact account is a way to connect that result to the engineering decision; shortening the
account must not discard the argument on which reliance depends.

When the result is unresolved, identify the missing input that limits this answer—for example, a configuration,
comparator, observation window, calibration, causal link, specialist criterion, or independent challenge. Return
to the inquiry choice in §4.2 before planning further Work. A narrower supported answer or a justified stop can
complete the current question. Missing information establishes neither the target claim nor its negation.

#### SYSE.4:4.6 - Combine evidence only for the decision question

Some decisions depend on several evidence lines—for example, model predictions, physical tests, integration
results, operating observations, and specialist arguments. Start from what must hold together for the intended
claim. Map each necessary premise or operating case to the result that supports it and explain why those premises
are sufficient. A component test can support a claim about an interaction when the test conditions and the relation to the other parts establish that claim. For a claim about every eligible case, establish why untested cases preserve the conclusion. For an estimate of a rate or a decision about a risk limit, establish what the sampling or other evidence and its uncertainty warrant for the specified population.

Distinguish results that establish different necessary premises from alternative arguments for the same claim. Try an error that would reverse the result. Follow it through collection and interpretation. Find a check that could still expose it if every report used the same mistaken reading. Two reviewers can make independent judgements from the same record. If its measurement is biased, agreement between those judgements leaves the bias in both conclusions. Examine differing conditions, assumptions and direct results when resolving a conflict.

Keep each direct result and evidence use visible. Use the applicable domain composition rule for their
combination. When the current question is an assurance claim, `B.3` also requires the relevant dependency, scope
and congruence conditions. If a necessary premise or applicable combination rule is missing, keep the supported
parts and the unresolved whole separate. Do not create a confidence score to hide the gap.

Representations and automation, such as digital twins, evidence dashboards, traceability graphs, assurance cases, test-report collections
or continuous pipelines, can maintain these relations. Identify the model, observation, direct result or relation being used.
Establish model applicability or correspondence to the physical subject when the inference depends on it, and check coverage for the claim. Ground any downstream
acceptance, certification, permission, release or use of the target claim in its own criteria, evidence and applicable authority.

#### SYSE.4:4.7 - Apply the result to affected answers

If the product differs from the design, which predictions still apply? If the product matches the design but the prediction fails, look again at the argument and its premises. Both faults can occur together. [Follow the consequences](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation) to the decisions that relied on those grounds:

- reassess `SYSE.1` when evidence changes the selected project referent, project reason, or boundary;
- reassess `SYSE.2` when findings about participation, operating circumstances, effects, benefits, harm or what those affected value call into question the proposed use or
  system concept;
- reassess `C.30`, `C.32`, or the applicable architecture decision when criteria, bearers, structures, or
  trade-offs must change;
- reassess `SYSE.3` when evidence changes what is warranted about a realization branch, including its capability, integration, configuration, production
  or access;
- use the specialist practice when its safety, security, legal, ethical, financial, certification, acceptance,
  permission, or release question remains open.

Stop when the account identifies the warranted use of the evidence, its limits, whether reliance changes and any earlier
answers affected. If a broader answer depends on a changed ground or conclusion, reassess it. Evidence can
become available at any time; these dependencies prescribe neither a lifecycle stage nor an order of Work.

### SYSE.4:5 - Archetypal Grounding

These examples illustrate how the decision determines what would count as a successful challenge. A single observation can refute a claim about every operating case. A claim of improvement needs a comparison. Extending a judgement to a new configuration calls for checking which assumptions survive the change.


#### SYSE.4:5.1 - Pumping station under flood risk


The engineer is deciding whether to retain the discharge architecture of an existing pumping station. The project has identified the station, linked the intended use to a station concept, recorded `StationArchitectureCandidate-7` and opened the fixture-and-weld realization branch. The proposed use is to move water under the selected flood load without unacceptable harm downstream. A specialist has supplied a maximum downstream level for the whole load range. The project uses this limit as its downstream guardrail.

Could the pump deliver the target flow while the downstream level exceeds that limit? Other inflows reach the same stretch of river during a flood. The pump test can reveal inadequate flow. To check the combined effect, the engineer proposes observing the downstream level while recording the station configuration, load and operation over the same interval. A crossing within the range can defeat the claim. If the observed level stays below the limit, the engineer will still need grounds for extending the conclusion to other loads.

The team can arrange the component check now. To observe the station, the team needs the chosen assembly installed and identified, access to the station and downstream site, and a comparable event within the planning window. If no such event occurs in time, the team can still use the flow result and reconsider how to investigate the downstream effect. The engineer proposes the following plan.

| Plan part | Pump case value |
| --- | --- |
| Load-bearing claim | Claim episteme `StationFloodUseClaim-4` states that the station under `StationConfiguration-S7` and `FloodLoadProfile-3` moves the required water without crossing the declared downstream-exposure guardrail. |
| Decision question | `StationDischargeArchitectureQuestion-5` asks whether a later decision should retain, revise, or replace the selected discharge architecture. The question is current; the later decision occurrence is not. |
| Challenge and intended Work | Select a hydraulic component check and a station-and-downstream operating observation under the named configuration and comparable flood conditions. Cite the separately identified `StationFloodChallengeWorkPlan-2` shown below. The intended results remain separately typed measurement, test, and observation results. |
| Validity boundary | Pump configuration, station control state, discharge placement, flood-load range, downstream measurement locations, calibration, uncertainty, observation window, and the guardrail's specialist basis must remain recoverable. |
| Affected earlier answer | A failed component-capability claim requires reassessment of the realization branch and any architecture claim that relies on it. A downstream-guardrail breach requires reassessment of the `SYSE.2` use claim and discharge architecture. Reassess `SYSE.1` only if the project boundary or selected referent must change. |

The cited WorkPlan remains compact. `StationFloodChallengeWorkPlan-2` is one identified `A.15.2` WorkPlan episteme:

| `StationFloodChallengeWorkPlan-2` part | Planned claim content |
| --- | --- |
| Present EntityOfConcern, scheme, and horizon | The one present EntityOfConcern is claim episteme `StationFloodUseClaim-4`. The effective reference scheme is `StationFloodChallengePlanningScheme-E1`; it contains the interpretation rules for the local names, configuration, criteria, role condition, and time claims. The planning horizon is `[2026-09-21T00:00Z, 2026-10-16T00:00Z)`. |
| PlanItem and intended Method | `StationFloodChallengeInvestigation-2` designates possible future Work applying `StationFloodClaimChallengeMethod-v1`: conduct the bounded hydraulic component check and the station-and-downstream observation, then compare each direct result with the claim it can address. |
| Window, intended performer, and local role condition | The component check is planned for 2026-09-21 through 2026-09-25. Entry to the operating observation requires `StationConfiguration-S7` and conditions comparable with `FloodLoadProfile-3` within the horizon. The already identified System `StationRealizationEngineeringTeam-2` is the intended performer. Its planned local role condition is a positive classification under `StationFloodChallengeInvestigatorSystemRole`. `StationFloodChallengeCapabilityFitCondition-1` requires the team to be able to apply the named Method with the planned instruments, station access, and configuration within those windows; the PlanItem requires a positive fit result before Work entry. |
| Resources, dependencies, and result targets | Planned inputs include the pump test arrangement, calibrated flow and downstream-level instruments, station access, `StationConfiguration-S7`, the flood-load comparison, and the specialist guardrail basis. The result targets are one separately typed hydraulic-test result and one separately typed downstream-measurement result suitable for the evidence-use questions stated above. |

The WorkPlan describes intended coordination. Before relying on a role classification, assignment, capability fit, resource availability,
performed Work, result or evidence use, establish that claim through the pattern that governs it.

The direct result of later component-test Work is `PumpHydraulicTestResult-12`: the pump meets its declared flow
criterion. That result can support the pump capability claim at the tested head and configuration when measurement uncertainty allows the comparison. It does not support the
whole station-use claim by itself. Even when that component result matters to an expensive architecture choice,
its direct bounded use creates no separate B.3 assurance question.

Suppose the project resolves the fabrication question, installs the assembly and obtains the applicable authorization for operation. A comparable event occurs in the observation window. The team verifies that the operating station has the discharge arrangement under review in configuration `StationConfiguration-S7`. The synchronized load record places the event within `FloodLoadProfile-3`. The observed level, recorded in `DownstreamLevelMeasurementResult-9` under `C.16`, exceeds the limit at a covered location and time even after allowing for measurement uncertainty. A planned load or an observation without the station configuration would leave the connection to this claim open.

This event refutes the claim that the station stays within the limit throughout the stated load range in this configuration. The `A.10` path records how the result bears on `StationFloodUseClaim-4` in `StationDischargeArchitectureQuestion-5`. The engineer records the counterexample in the engineering-assurance account and reopens the `SYSE.2` use claim and discharge architecture. Choosing a remedy raises another question. Would changing station discharge have kept the level within the limit given the other inflows? Use `C.28` for that causal inquiry. Use the relevant specialist practice for a judgement of harm and the applicable authority for acceptance, permission or release.

If a release rule separately requires the assurance claim "the argument adequately supports
`StationFloodUseClaim-4` for this release", apply `B.3` to that exact target and use. The observed guardrail breach
prevents the present argument from supporting that assurance use; the account cites the resulting disposition
and the need to revise the affected claim or design. That conclusion supplies neither permission nor a release
decision. The direct rule determines what may proceed.


#### SYSE.4:5.2 - Manufacturer's ERP-enabled planning change


**Example of a check that changes the information available for a decision.** The manufacturer expects the deployed planning System to improve a scheduling decision. Should a planner release a job to a line today? A job can start only when the line and its materials are both available. The proposed change checks both before release. The investment question is whether to continue to wider rollout. Installation and user acceptance are established. Can users accept the change while released jobs still wait for material? Yes, if the stock records lag actual issues.

Should the planner be able to release a job if the last item in stock has been reserved for another line? Two programs agree on free and exhausted stocks but disagree here. If reservations bind and no substitute is available, the planner must withhold release. If the planner may seek a transfer, ruling out immediate release still leaves a choice between holding the job and requesting a transfer. Test the response under the applicable rule.

A job that starts late might have lacked material, a free line or both. Check what the planner could see at release against the actual stock and line state then, and trace the job to its start. For example, an issue of stock recorded only at shift end can leave the planner relying on material already consumed. An earlier record could help if the planner also receives the update before releasing the job. That finding would direct attention to the recording and delivery of stock changes.

Now suppose the warehouse records each issue immediately but sends updates to the planner in batches. An engineer proposes opening the stock reconciliation screen just before each release to check for a lag. Opening it sends all pending updates to the planner. An inspector could see current balances every time, even if the usual delivery schedule would have left planners relying on outdated balances. Instead, compare the warehouse issue log with a record of the balance and updates actually visible to the planner at each decision. Match the stock items, starting balances and timing of receipts and issues on a common clock. Verify that collecting those records leaves delivery unchanged. If the manufacturer adopts a refresh before every release, the engineer can assess that new way of working, including the time it takes. In either case, say which practice the comparison will cover.

For the investment decision, compare similar orders, stock conditions and line loads under the old and new methods. Use the same rule for setting start deadlines under both methods, independent of when the planner releases a job. For every hundred jobs due to start in the period, how many missed their deadline? Include jobs still awaiting release at that deadline. A change in order mix can affect even that rate. Compare rollout cost with the sum of delay costs avoided on the orders concerned, allowing also for delays introduced. With a common positive cost per delay, divide rollout cost by that amount and round up for the number of net delays to avoid to cover the cost. Use `C.28` if the decision depends on attributing the improvement to the new method. Here the team has only installation and user acceptance records. The effect on late starts is still unknown. The engineer can report the available results and compare the value of obtaining the missing observations with their cost and delay. If worthwhile, specify the comparison window, configuration, sources and which concept, architecture, realization or organizational decision may change. Use a separate WorkPlan where coordination needs it. Otherwise consider a smaller commitment, deferral or a stop on the available grounds.


#### SYSE.4:5.3 - Continuing building under occupied retrofit

The engineer must decide whether to retain a proposed staged retrofit arrangement. The load-bearing claim is
that the continuing building will retain the specified structural performance and occupied-use constraints
during stages A and B. An existing specialist analysis, installation inspection and displacement-monitoring
account are available, together with a separate assessment of occupied access and restrictions.

The specialist analysis supports the specified structural performance under the stated occupied loads while temporary support T is effective. In this example the installation inspection and stage-A records confirm that T was in place and remained effective under loads within that range. Monitoring records displacement within the stage-A criterion after allowing for uncertainty. The access assessment covers occupied passage by the specified route under stage-A restrictions.

To use the same argument in B, identify what carries the load during the change and what keeps the route usable. The analysis needs to cover the transfer of load and the arrangements before and after it. The access assessment needs to cover the corresponding routes and restrictions. An analysis for an empty building would leave the occupied load and access questions open.

To decide what needs checking in B, the engineer follows the load from one stage to the next. When is T removed? Which support carries the load at that point? A critic compares the stage-B access drawing with the assumptions of the analysis. The proposed sequence removes T before the replacement takes the load. If the replacement took the load before removal of T, the readings during A could be exactly the same. The sequences differ only after the measurements.

Retain the stage-A judgement within its established load, access and monitoring limits. The analysis cannot settle the proposed transition to B. Return the support and access question to `SYSE.3`. The project could consider retaining T, changing the sequence or stopping the proposed continuation. An existing specialist argument covering the transition could settle the technical question. Use §4.2 to decide whether obtaining a further analysis or inspection is worthwhile or already due. Use a separate `A.15.2` WorkPlan when the selected investigation needs that coordination. The account identifies
`OccupiedRetrofitSequenceQuestion-3`, the applicable results, the failed premise, the narrower conclusion and
the condition for reopening it. A changed load, support configuration or observation window also reopens use.

This example develops the evidence-to-claim connection; it supplies no structural design rule. Building
acceptance, a permit, contractor authorization and release of the next Work window remain separate decisions
under their own criteria.

### SYSE.4:6 - Biases to Watch

These biases recur when teams choose or interpret engineering checks. **Available-test bias** selects a claim that a familiar check can answer. Recover the decision the engineer must support and trace what that check could establish for it. If the check leaves the interaction between parts unresolved, use §4.2 to decide whether to investigate it or narrow the conclusion. **Pass-label inflation** lets one bounded result stand for assurance,
acceptance, permission, release, or outside benefit; state the evidence use and return the result to the
answers it can change.

### SYSE.4:7 - Conformance Checklist

| ID | What to check |
| --- | --- |
| `CC-SYSE4-1` | Identify the decision and the claims it depends on, including their subjects, conditions, configurations and relevant times. Explain how claims support the decision together under §4.6 where needed. Use a sufficient direct answer for a question about one claim. |
| `CC-SYSE4-2` | State what the present evidence supports and where it stops. Account for checks due under applicable rules and agreements. For a proposed challenge, identify the findings that could change the decision or its grounds, their range of applicability and the earlier answers affected. Check how the inquiry affects what the team can observe and what it can still do when it learns the result. Weigh optional inquiries against their full burden and plan only the work selected. |
| `CC-SYSE4-3` | Use an `A.15.2` WorkPlan with its applicable content when future challenge Work needs a separate coordination plan. Distinguish the engineering-assurance plan, the WorkPlan and performed Work. |
| `CC-SYSE4-4` | For performed challenge Work, identify the performer through `A.13` and the dated Work through `A.15.1`. For an existing result, establish the provenance and qualifications needed for this use. Use `F.6` for assignment-specific attribution. Assess each measurement, evaluation, model use, causal inference, test or specialist result by its own pattern. |
| `CC-SYSE4-5` | Connect the result to the claim, conditions and intended use with the relevant provenance and currentness grounds. When the connection is implicit or needs to be retraced, use `A.10`. Verify each relation represented in the path from source to use. |
| `CC-SYSE4-6` | Apply `B.3` when a named assurance claim is at issue, including when a domain rule calls for it. Otherwise apply the direct engineering criteria even for a consequential decision. Retain the relevant domain obligations and cite any `B.3` result in the engineering account. |
| `CC-SYSE4-7` | Keep model, simulation, test and digital-twin results within their applicability, error, uncertainty, extrapolation, configuration and evidence limits. |
| `CC-SYSE4-8` | Distinguish component behaviour, performance of the containing System, outside effect, causality, benefit and harm. Establish acceptance, permission, certification, release and the decision on their respective grounds. |
| `CC-SYSE4-9` | Explain the reliance judgement, its assumptions, unresolved criticism and consequences for project focus, concepts, architecture, realization or specialist answers. A direct result or existing argument can supply the reason without a new graph, test or assurance case. |
| `CC-SYSE4-10` | When the evidence leaves a claim open, report it as unresolved and identify what is missing. If a check would settle only one premise, state which others still matter. Use §4.2 to decide whether to investigate further. |
| `CC-SYSE4-11` | Use evidence from any relevant time to revise the affected engineering answers. The project can assess a claim as soon as it matters and return to it when its grounds change. |

### SYSE.4:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Working symptom | Repair |
| --- | --- | --- |
| Test chosen after commitment | The implementation is treated as settled before anyone asks what result could change the decision. | Compare what the recipient could do with each option (§4.1). Where could performance differ in use despite what is known? What could a test reveal that would change the choice or the use the team could justify? When must preparation start, and what would the test itself use up? Use existing evidence and compare the benefit of further discretionary inquiry with its full cost. |
| Component pass as outside benefit | A pump, deployed software System, or material passes a bounded test and the containing System's use claim is declared proven. | Keep component, containing-System, and outside-effect claims separate and obtain evidence for the claim the decision relies on. |
| Assurance plan as evidence | Planned checks, booked facilities, or named results are treated as if Work and results already exist. | Keep the DPF plan, `A.15.2` WorkPlan, actual Work, result, evidence use, and account separate. |
| Model confidence as validity | Familiarity, model history, or a confidence score replaces applicability, uncertainty, extrapolation, and physical evidence. | Recover the model-use claim and its limits; obtain another evidence line when the decision requires it. |
| Digital twin or pipeline as assurance | Automation and traceability are treated as a complete assurance Method. | Identify which models, checks, observations, direct results or evidence-use relations the arrangement supplies or maintains. Establish any specialist decision required for the intended use on its own grounds. |
| Evidence pile | Reports, dashboards, tests, and certificates are accumulated without an argument for the decision's claim. | Explain which result supports which premise and why those premises warrant the claim; retain the needed descriptive `A.10` paths and expose missing coverage or dependence. |
| Stale configuration reuse | A result from another version, calibration, environment, load or observation window is reused unchanged. | Check its applicability and currentness. Retain the uses it still supports or narrow them to the supported conditions. Identify checks still due for this configuration. Choose further checks by what their results could change and at what cost (§4.2). |
| Acceptance or release by test | A technical result is treated as acceptance, permission, certification, gate passage, or release. | Apply the result only to the decision and criteria that can use it; record only the engineering claim it supports here. |
| Terminal assurance stage | Evidence is collected once at the end and cannot revise project focus, concepts, architecture, or realization. | Use SYSE.4 whenever a claim becomes load-bearing, and reassess every earlier answer whose grounds or conclusion the result affects (§4.7). |

### SYSE.4:9 - Consequences

The project gains a way to expose unsupported reliance early, with inquiry effort chosen for the receiving decision. A single claim, challenge, decision
question, and affected earlier answer can guide useful Work before a large test programme or assurance case exists. Evidence from
models, integration, physical tests, and use can later accumulate without losing its subject, configuration,
currentness, or decision boundary.

The cost is explicit separation. Engineers must keep the DPF account, WorkPlan, performed Work, result,
descriptive evidence/provenance path, assurance result, specialist verdict, and decision question distinct. This
takes more care than one pass/fail status, but shows which answer should change. A claim about the project's
overall benefit needs a basis for that claim; obtaining further evidence remains a decision under §4.2.

### SYSE.4:10 - Rationale

Engineering assurance can justify continuing the current action, narrowing it or changing it. Starting from the relied-on claim prevents
the project from selecting familiar tests merely because tools, standards, or organizational routines make them
available. Naming the decision question makes sufficiency and effort decision-relative: the same evidence can
be enough for a reversible exploration and inadequate for safety, legal compliance, certification, or release.

The plan identifies a selected future challenge and its intended Work. When the present basis
suffices, the engineer can finish without a new challenge. The account identifies relevant
performed Work, direct results, their bounded evidence use, and what reliance is warranted.
If the result changes
reliance, reassess the engineering answers that depend on it. This lets assurance
contribute throughout the work.

### SYSE.4:11 - SoTA-Echoing

| Current practice line | What changes in this pattern | Source and use | Adoption status |
| --- | --- | --- | --- |
| Model-credibility research distinguishes validation, uncertainty and application conditions; practitioner confidence also depends on model history, competence, access and decision risk. | Section 4.4 keeps the model result's applicability and evidence-to-claim reasoning explicit. | The Riedmaier et al. (2021) and Schwarzburg, Trauer and Rebentisch (2024) publications are linked in [SYSE.7:11](28-syse-7---keep-engineering-descriptions-usable-together-for-d.md#syse711---sota-and-source-use). Use Riedmaier §§2.5 and 7 for application/validation and uncertainty limits; Schwarzburg §§5.2–5.3 for the 40-person convenience sample and exploratory confidence model. | **Adopt and bound.** Select verification, validation and uncertainty assessment for the model use in question. For a performed use, establish the conditions in which the model was applied. Neither a confidence proposal nor its small survey establishes physical validity. |
| Digital-twin research reports heterogeneous model transformation, code generation and interpretation across engineering activities. | Section 4.6 treats a twin as a possible supplier of a model, observation or maintained relation, with an independently established contribution. | [Lehner et al., *Model-driven engineering for digital twins: a systematic mapping study* (2025)](https://link.springer.com/article/10.1007/s10270-025-01264-7), abstract and §§4.2, 6–7: 66 peer-reviewed publications, 136 reported automation applications, uneven research maturity and limited industrial evaluation in the surveyed literature. | **Adapt.** Retain the application and subject boundary; manufacturing and transport dominate this corpus. |
| Software delivery guidance and CPS studies combine frequent feedback with technology-specific checks and review. | Sections 4.2 and 4.4 permit repeated challenges while retaining their claim, performer, validity and authorization conditions. | [SYSE.11:11](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse1111---sota-and-source-use) links DORA *Continuous integration*; [SYSE.14:11](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse1411---sota-and-source-use) links *Streamlining change approval* and Zampetti et al. Use DORA's “How to implement CI” and “How to implement a change approval process” for practice guidance; Zampetti et al., abstract and the survey's reported simulator/Hardware-in-the-Loop barriers, for the bounded CPS study; [Thurgood's *Example Error Budget Policy* (2018)](https://sre.google/workbook/error-budget-policy/), “SLO Miss Policy” and “Escalation Policy”, for an illustrative service policy. | **Adapt narrowly.** Frequent feedback can be useful; select cadence, automation and independence for the actual engineering use. The SRE example's numerical thresholds and authority structure are local policy, not cross-domain law. |
| Requirements and compliance studies expose continuing traceability, collaboration and specialist-interpretation needs. | Sections 4.4–4.6 keep maintained descriptions, direct evidence, legal interpretation and verdicts distinct. | The three separate publications are linked in [SYSE.19:11](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1911---sota-and-source-use): Hernández, Moros and Nicolás (2023), abstract's DevOps collaboration/traceability findings; Norheim et al. (2024), §§3–5 on LLM requirements tasks, challenges and limits; Kosenkov et al. (2025), abstract's regulatory-compliance mapping and limited joint legal/engineering participation. | **Adapt within scope.** These research findings support checking the contribution of maintained links. They establish no general legal interpretation, requirements Method or autonomous assurance capability. |
| BDD connects selected software scenarios with executable checks; fixed specification forms can also inhibit criticism. | Sections 4.2 and 4.4 use a scenario as a possible challenge and require a reason for the inference instead of accepting a completed form. | Binamungu and Maro, [*Behaviour driven development: A systematic mapping study*](https://doi.org/10.1016/j.jss.2023.111749) (2023), abstract's scenario, industrial-evidence and metrics findings. Mohanani et al., [*How Templated Requirements Specifications Inhibit Creativity in Software Engineering*](https://doi.org/10.1109/TSE.2021.3112503) (2022; [author manuscript](https://zenodo.org/records/5192379)), §§5–6: observed fixation in a 42-designer protocol study. | **Adapt the scenario contribution; retain the failure evidence.** Neither study makes template conformity proof of the engineering claim. The fixation finding concerns the templated design task studied. |
| Interactive test-driven code generation can clarify part of software intent, provided the person can judge the proposed tests. | §4.2 uses disagreement to elicit a test. §5.2 shows where rejecting one response still leaves a choice. | Lahiri et al., [*Interactive Code Generation via Test-Driven User-Intent Formalization*](https://arxiv.org/abs/2208.05950v1) (2022), abstract's explicitly simulated-user MBPP evaluation; Fakhoury et al., [*LLM-Based Test-Driven Interactive Code Generation: User Study and Empirical Evaluation*](https://doi.org/10.1109/TSE.2024.3428972) (2024; [public text](https://arxiv.org/html/2404.10100v2)), §§IV-A, IV-B.2–3, V–VII and IX. The latter separates a 15-programmer study from benchmark evaluation with idealized feedback. | **Use as a bounded branch.** Test-based clarification is a partial specification. Its reported code metrics establish neither general intent coverage nor outside benefit; larger tasks and reliable human test judgement remain material limits. |
| Requirements-driven test-generation research finds incomplete automation and dependence on input quality. | Sections 4.4 and 4.6 keep tested cases and their coverage argument visible. | Wang et al., [*Requirements-Driven Automated Software Testing: A Systematic Review*](https://doi.org/10.1145/3767739) (2025; [accepted preprint v3](https://arxiv.org/abs/2502.18694v3)), abstract's synthesis of 156 studies and automation/input-quality gaps. | **Adopt the limitation.** A generated test set needs a claim-specific coverage argument; it supplies no complete engineering assurance by itself. |
| Early model-based V&V and system-theoretic assurance offer specialized analysis and integration arrangements. | Sections 4.4–4.6 reuse the named analysis or argument without importing its entire lifecycle or safety Method. | Cederbladh, Cicchetti and Suryadevara, [*Early Validation and Verification of System Behaviour in Model-based Systems Engineering: A Systematic Literature Review*](https://doi.org/10.1145/3631976) (2024), abstract's review of 149 papers and industrial/academic scope. Ahlbrecht, Sprockhoff and Durak, [*A system-theoretic assurance framework for safety-driven systems engineering*](https://doi.org/10.1007/s10270-024-01209-6) (2024; [public text](https://elib.dlr.de/208415/1/s10270-024-01209-6.pdf)), §§4.2 and 5, proposed integration and aircraft proof of concept. | **Keep transfer provisional.** A specialized proposal or demonstration supplies only its established contribution; it does not select the common Method for every engineering use. |

These sources support particular challenge, model-use, automation, traceability and specialist-assurance
branches. Selecting their combination requires a separate comparison of the common engineering move.

#### SYSE.4:11.1 - Choosing a proportionate argument for an engineering decision

**What does the decision require?** R8, *Systems Engineering*, chapter 8 on engineering assurance, connects the design rationale with the evidence about the realised system. In §§4.1 and 4.7 we revisit the same argument as evidence becomes available. [Waymo’s deployment criteria](https://waymo.com/blog/2025/06/safe-to-deploy/) contribute to a wider safety case. The case also draws on process and performance evidence. Take the connection between the decisions, not a universal list of criteria.

Bloomfield, Netkachova and Rushby's [*Defeaters and Eliminative Argumentation in Assurance 2.0*](https://arxiv.org/html/2405.15800v1)
(2024), §§2.1–2.2, 5–6, distinguishes direct evidence from the useful claim inferred from it, scrutinizes the
intervening justification and tracks challenges without treating every defeated argument as proof of the
target's falsity. Its light-installation case exposes missing coverage of continued operation; §5 explicitly
simplifies the elaborate illustrative argument for normal practice. The later
[*Quantifying Confidence in Assurance 2.0 Arguments*](https://arxiv.org/html/2604.00034), §1, retains logical and
dialectical assessment while revising probabilistic treatment. Numerical confidence is a separate contribution,
not the basis for the choice made here.

In §5.3 the challenge concerns the change of supports. Both approaches retain the conclusion about stage A and expose the missing grounds for stage B. Reuse an adequate assurance case. If the question is how to go on with construction, §§4.2 and 4.7 lead back to analysis or redesign. If the adequacy of the argument itself has to be established, §4.5 leads to B.3 and the fuller case. The shorter account omits systematic checks of argument dependencies. Count any later work to construct, check and maintain that case before claiming a saving.

Reopen the choice when interacting claims, required assurance, disputed coverage, an unresolved credible
challenge or comparative use evidence makes the compact account insufficient or another Method more useful.


### SYSE.4:12 - Relations

- A practitioner can recover the target claim and decision question from results produced through `SYSE.1`, `SYSE.2`,
  `C.30`, `C.32`, `C.32.PAD`, `SYSE.3` or a specialist practice. The engineering-assurance account states what reliance
  is warranted and which earlier answers it affects. The practitioner decides whether to revise them.
- A `SYSE.10` engineering claim assessment may supply the compatible evidence-use relations identified under
  §4.2. The practitioner uses `SYSE.4` to select any further challenge, qualify the evidence use, and record an
  assurance or reliance judgement. If the assessment is unavailable, stale, outside scope, or incompatible, use
  qualified direct evidence sources or identify the specific missing evidence or assessment. Using the assessment as evidence does not choose an experiment or supply a
  technical decision, assurance conclusion, acceptance, permission or release authority for this use.
- A `SYSE.11` result may supply compatible integration or observed-use evidence (§4.2). Qualify its use under the rules for that result and record
  what reliance or assurance it supports. Use `A.10` when the source-to-use account is implicit or must
  remain replayable. If the result is missing or inapplicable, use a qualified direct source or identify the missing integration or use evidence. A modernization choice, permission or release decision
  requires its own grounds and authority; a separate assurance judgement has its own criteria.
- A `SYSE.14` release decision can supply compatible cited evidence, a configuration and effectivity basis,
  and any unresolved conditions (§4.2). Qualify that evidence for the present claim. It may support the intended reliance, justify
  a narrower use, or leave a specific question unresolved. If the release result is unavailable or inapplicable,
  use qualified direct evidence and configuration sources, or identify the missing basis that limits
  this judgement. The cited evidence supports the assurance account within its grounds; permission and release
  authority have their own basis.
- Use `A.15.2` when the intended challenge needs a separately identified WorkPlan. To attest that the challenge took place as Work, recover its performer through `A.13` and independently establish the dated Work through `A.15.1`. Use `F.6` for a required assignment-bound attribution. For an existing result follow §4.4 to the provenance, qualifications and applicability the decision needs.
- Use `C.16` for measurement, `C.32.ACE` for architecture-characteristic evaluation, `A.1.1` for model
  applicability and use, and `C.28` for causal use. Each result retains its subject, Method, configuration,
  uncertainty, applicability, and validity limits before it can be used as evidence.
- Use `A.10` to recover the descriptive claim-bound evidence/provenance path when the source-to-use account is implicit or must remain replayable. Use `G.11` and `C.27.TA` when currentness,
  decay, calibration, configuration time, or an observation window changes admissible use. Use `B.3` only for an
  actual named assurance claim, including one required by a direct domain rule. Direct evidence, safety, gate,
  permission and release questions retain their own rules; consequence alone opens no B.3 use.
- Use `C.11` for a local decision, `A.21` for a gate decision, and `A.2.8.PER` for permission when those claims are
  current. Acceptance, certification, release, obligation, responsibility, authority, safety, security, ethics,
  law, compliance, and finance remain with their direct patterns and specialist practices.
- The engineering-assurance plan and account are C.2.1 epistemes carrying the working claims and references used
  to plan a challenge or reassess reliance. Use the direct patterns for tests, evidence bundles, assurance
  results, decisions, gates, and lifecycle structures.

### SYSE.4:End
