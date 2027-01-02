# Mathematical Modeling DPF

**DocID:** `MMP` within **FPF Library**.

> Methods for constructing mathematical representations of a question, connecting unknown relations, observations and available actions, and revising the resulting models.

- **Author:** Anatoly Levenchuk, with AI-assisted development and review
- **Version:** 22 November 2026
- **Status:** Eternal alpha: a growing language of general modeling methods.
- **License:** © 2026 Anatoly Levenchuk. Original framework text: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Cited sources retain their own terms.
- **Publication:** [FPF Library repository](https://github.com/ailev/FPF)

Find the question your model must answer in the Table of Contents. Check the Problem frame for fit and use the Solution. Consult a worked case for a difficult modeling choice or the checklist to test your result. The Readme connects methods through their results. The Architectural Reference explains their rationale and limits.

The code **MMP** names this DPF. Its numbers are stable pattern addresses; § shows position in this edition. References beginning MATH name patterns in [Mathematical Thinking (MATH)](../math/_index.md). References such as C.29 name patterns in [FPF](../../../sections/03-first-principles-framework-readme/_index.md). Core also supplies the Method-development constructions cited by their PatternIDs, including C.39.RQ for criteria, C.32.MWA.PP for performance and provision, and B.1.5.CM for a Method whole. Open the cited publication when that contribution is needed. When using another version, revisit a conclusion if its cited operation or condition has changed.

To cite this edition: Anatoly Levenchuk, *Mathematical Modeling DPF*, [FPF Library repository](https://github.com/ailev/FPF). Include the version date shown above.

# Table of Contents

## Public units

| Unit | Title | Use |
| --- | --- | --- |
| Readme | [Mathematical Modeling - Readme](_index.md#mathematical-modeling---readme) | Start with the question, even before choosing variables. Follow how one modeling result supplies the next operation. |
| Architectural Reference | [Mathematical Modeling DPF Architectural Reference](_index.md#mathematical-modeling-dpf-architectural-reference) | Understand the connected methods, their rationale, sources and limits. |
| MMP.Reference:1 | [Problem frame - Make a mathematical question useful](01-mmp-reference-1---problem-frame---make-a-mathematical-questi.md) |  |
| MMP.Reference:2 | [Problem and forces - Choose what the model must retain](02-mmp-reference-2---problem-and-forces---choose-what-the-model.md) |  |
| MMP.Reference:3 | [Solution - Connect the contributions the question needs](03-mmp-reference-3---solution---connect-the-contributions-the-q.md) |  |
| MMP.Reference:3.1 | [Form the first account and recover its interpretation](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference31---form-the-first-account-and-recover-its-interpretation) |  |
| MMP.Reference:3.2 | [Represent admissible objects and construct missing relations](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference32---represent-admissible-objects-and-construct-missing-relations) |  |
| MMP.Reference:3.3 | [Construct change and observation together when they interact](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference33---construct-change-and-observation-together-when-they-interact) |  |
| MMP.Reference:3.4 | [Turn uncertainty into a question about available action](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference34---turn-uncertainty-into-a-question-about-available-action) |  |
| MMP.Reference:3.5 | [Simplify, diagnose and revise for the required consequence](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference35---simplify-diagnose-and-revise-for-the-required-consequence) |  |
| MMP.Reference:3.6 | [Use the model-forming result across the Suite](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference36---use-the-model-forming-result-across-the-suite) |  |
| MMP.Reference:3.7 | [Constituent actions in ongoing work](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference37---constituent-actions-in-ongoing-work) |  |
| MMP.Reference:3.8 | [Compare or construct the way work is performed](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference38---compare-or-construct-the-way-work-is-performed) |  |
| MMP.Reference:4 | [Archetypal Grounding - A report, an instruction and a changed question](04-mmp-reference-4---archetypal-grounding---a-report-an-instruc.md) |  |
| MMP.Reference:4.1 | [A total is sufficient until the question changes](04-mmp-reference-4---archetypal-grounding---a-report-an-instruc.md#mmpreference41---a-total-is-sufficient-until-the-question-changes) |  |
| MMP.Reference:5 | [Conformance Checklist - Can the result do its intended work?](05-mmp-reference-5---conformance-checklist---can-the-result-do.md) |  |
| MMP.Reference:6 | [Common Anti-Patterns and How to Avoid Them](06-mmp-reference-6---common-anti-patterns-and-how-to-avoid-them.md) |  |
| MMP.Reference:7 | [Consequences, biases and limits](07-mmp-reference-7---consequences-biases-and-limits.md) |  |
| MMP.Reference:8 | [Architectural Rationale - Organize by model-forming operations](08-mmp-reference-8---architectural-rationale---organize-by-mode.md) |  |
| MMP.Reference:9 | [Source use and currentness](09-mmp-reference-9---source-use-and-currentness.md) |  |
| MMP.Reference:10 | [Relations to continued inquiry and work](10-mmp-reference-10---relations-to-continued-inquiry-and-work.md) |  |

## A. Formulate the subject question

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [MMP.10 - Construct and Revise a Mathematical Constraint Formulation](12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md) | Stable | objects; representation; domains; constraints; recovery; multiplicity; optimization. How can the objects and conditions of a working question be expressed so that mathematical answers still refer to the intended possibilities? | B.5.FM for initial formulation; MATH.1 and MATH.5 for construction and representation; C.29.1 for transferring results; MMP.11 for unknown relations. |
| 2 | [MMP.11 - Construct a Mathematical Model Family from Known Relations](13-mmp-11---construct-a-mathematical-model-family-from-known-re.md) | Stable | unknown relation; family; grounded structure; parameterization; completeness; identifiability. How can an unknown contribution vary without losing known relations, and which remaining ambiguity changes the requested consequence? | MMP.10 for admissible representation; A.3.3.TR for state; C.16.IR for observation-based inference; C.28.MR for intervention; MMP.9 for reduction. |
| 3 | [MMP.8 - Formulate Information-Dependent Choices Mathematically](14-mmp-8---formulate-information-dependent-choices-mathematical.md) | Stable | available information; action; policy; decision timing; objective; conditional requirement; average performance. What can be chosen with information available in time, and which conditions must that choice satisfy? | MMP.7 for reports; A.3.3.TR for change; MMP.10 for constraints; MMP.22 for a mathematically constructed change and Core Method development for its wider working conditions. |
| 4 | [MMP.8.SD - Construct a Sequential Decision Model from Information and Consequences](15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) | Stable | sequential decision; sufficient state; belief; policy; transition; accumulated consequence; continuation. What information must a continuing instruction retain, and how do present choices affect later possibilities and results? | MMP.8 for available choices; A.3.3.PI for predictive state and belief; MMP.7 for records; CMP.3, CMP.5 and CMP.9 for policy computation. |

## B. Infer, distinguish and revise

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [MMP.7 - Construct a Probability Model of the Recorded Data](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md) | Stable | observation; recorded data; selection; missing records; censoring; noise; probability law. What distribution does the recording procedure produce from the modeled possibilities? | C.16.IR for what an indication resolves. MMP.11 for unknown relations. MMP.13 for statistical inference and prediction. MMP.8 when the record informs a choice. |
| 2 | [MMP.12 - Formulate an Inverse Problem and Choose Whether and How to Use Regularization](17-mmp-12---formulate-an-inverse-problem-and-choose-whether-and.md) | Stable | inverse problem; identifiability; conditioning; regularization; restriction; penalty; target. Which unknowns can the records resolve, and what improvement and loss does a stable reconstruction introduce? | C.16.IR for compatible cases; MMP.11 and MMP.7 for the forward and recording relations; MMP.13 for inferential uncertainty; CMP for solving the formulated problem. |
| 3 | [MMP.13 - Infer Unknowns Statistically under a Stated Observation Model](18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md) | Stable | estimator; confidence coverage; prior; posterior; predictive uncertainty; dependence; target propagation. Which inferential construction supports the statement the receiver needs? | MMP.7 for the record law; MMP.12 and C.16.IR for ambiguity; CMP.8 and CMP.9 for numerical computation; MMP.14 and MMP.8 for prediction checks and decisions. |
| 4 | [MMP.14 - Find and Repair a Mathematical Model's Failed Predictions](19-mmp-14---find-and-repair-a-mathematical-model-s-failed-predi.md) | Stable | model criticism; predictive comparison; residual; conditional response; selection; repair; held-out prediction. Which discrepancy changes the use, what assumption can repair it, and what consequence must be recalculated? | MMP.7, MMP.11 and MMP.13 for comparable predictions; B.5.RR for affected revision; CMP.8 and CMP.9 for numerical error; C.11.DUA for worthwhile further checking. |
| 5 | [MMP.15 - Identify an Intervention Effect from Available Data](20-mmp-15---identify-an-intervention-effect-from-available-data.md) | Stable | causal identification; intervention; adjustment; mediation; population transfer; support; partial identification. Which intervention consequence follows from the available laws and causal assumptions? | C.28.MR for intervention meaning; MMP.7 and MMP.13 for recording and estimation; C.16.IR for compatible possibilities; MMP.16 for worthwhile distinguishing observations. |
| 6 | [MMP.19 - Construct and Bound a Mathematical Counterfactual Comparison under a Causal Model](21-mmp-19---construct-and-bound-a-mathematical-counterfactual-c.md) | Stable | counterfactual; same case; factual inference; common input; joint response; pathway; bounds. What would happen to the same case under another action, and what does the available information determine? | C.28.MR for changed mechanisms; MMP.7 and MMP.13 for factual records and inference; MMP.15 for identification; MMP.10 and MMP.16 for bounds and useful observations. |
| 7 | [MMP.16 - Design Observations to Separate Mathematical Model Alternatives](22-mmp-16---design-observations-to-separate-mathematical-model.md) | Stable | observation design; discrimination; nuisance; recording law; value of information; feasible design. Which obtainable observation separates a consequential ambiguity, and can its benefit repay its burden? Which tests will suffice if I can send only a short report (§4.5.1)? | MMP.11 for model alternatives. MMP.12 for remaining ambiguity or bounds. MMP.7 for predicted record laws. MMP.13 for inference. MMP.8 and MMP.8.SD for decisions. C.11.DUA for worthwhile further work. Subject methods for realization. |

## C. Change the model while retaining its use

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [MMP.9 - Derive a Reduced Mathematical Model of State Evolution](23-mmp-9---derive-a-reduced-mathematical-model-of-state-evoluti.md) | Stable | reduction; hidden state; closure; memory; approximation; error; sufficient bound. What contribution is left by eliminated detail, and which replacement preserves the consequence needed? | A.3.3.TR for evolution; C.29.1 for preserved structure; MMP.11 for a replacement family; B.5.RR for affected revision. |
| 2 | [MMP.17 - Construct a Surrogate for Selected Model Responses](24-mmp-17---construct-a-surrogate-for-selected-model-responses.md) | Stable | surrogate; selected response; input region; approximation; correction; tail; refinement. Which cheaper construction can supply the model response the next operation needs? | MMP.11 for retained structure; CMP.7 and CMP.6 for learning and updates; MMP.14 for consequential mismatch; MMP.18 for coupled use. |
| 3 | [MMP.18 - Couple Models with Compatible Exchanges and Scales](25-mmp-18---couple-models-with-compatible-exchanges-and-scales.md) | Stable | coupling; interface; scale; conservation; closure; shared uncertainty; double counting. How can component models exchange quantities and information without changing the required joint answer? | A.3.3.TR and MMP.10 for joint conditions; MATH.18 for retained consequences; MMP.9 and MMP.17 for missing contributions; CMP.8 and CMP.14 for interacting computation. |
| 4 | [MMP.20 - Obtain a Computable Continuation When Physical Constraints Change](26-mmp-20---obtain-a-computable-continuation-when-physical-cons.md) | Stable | multimode DAE; changing constraints; consistent initialization; hot restart; mode-change array; impulse; event. How can a composed physical model continue when its active equations change? | MMP.18 for a joint model; A.3.3.TR for events and continuation; C.29.2 for effective computation; CMP.8 for numerical approximation; subject laws for the transition. |

## D. Compare and construct ways of working mathematically

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [MMP.21 - Compare Interacting Operations through Mathematical Models](27-mmp-21---compare-interacting-operations-through-mathematical.md) | Stable | order; interaction; shared capacity; retained observation; composition; schedule; counterexample. Which arrangement preserves the receiving result, and what do its joint constraints permit? | MMP.10 for formulation; MMP.18 for exchanges; MATH.17 and MATH.18 for operations and preservation; C.32.MWA.PP for the practical comparison. |
| 2 | [MMP.22 - Construct a Way of Working through Mathematical Transformation](28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md) | Stable | mathematical redesign; factorization; reordering; shared preparation; dependence; reusable rule. Could we do without an expensive step? How can we realise the gain from a mathematical transformation in this work? | MATH.17 and MATH.18 for transformation; MMP.21 for comparison; C.39.RQ and C.32.MWA.PP for criteria and practical arrangements; A.3.1.MV for a Method variant. |

## Links from earlier editions

### “MMP.10:4.3 - Derive structural conditions and translate requirements”

In this edition, [derive the rules for assignments and express the constraints on the objects](12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md#mmp1043---derive-the-rules-for-assignments-and-express-the-constraints-on-the-objects).

### “MMP.10:4.5 - Revise the formulation from the changed requirement”

In this edition, [revisit the formulation when the work or the question changes](12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md#mmp1045---revise-the-formulation-when-the-work-or-the-question-changes).

# Mathematical Modeling - Readme

## Practical entries

Bring the question you need a model to answer. It may concern an unexplained observation, a proposed intervention, a design, a prediction or the way work is performed. A useful result can be a relation that makes calculation possible, a conditional answer, a reason to reject a proposal or a more precise question.

The methods in this language work together through the results they produce. A formulation says which possibilities the model admits. An observation model says which records those possibilities can produce. Recovery and inference determine what can be learned from those records. An information-dependent choice uses the resulting distinctions only when they are available in time. A failed prediction can send the work back to the observing procedure, a model relation or the calculation.

Enter where the difficulty occurs and reuse results you already have. If the question is not yet mathematical, FPF B.5.FM helps choose participants and propose relations; B.5.TU helps interpret an unfamiliar theory. C.29 connects the construction with what it represents. For example, a cart's total distance does not determine its final position. Signed displacements and a starting position answer that question on a straight path; a question about visits along the way needs further information. Once the needed objects are recognizable, MMP.10 expresses their constraints; MMP.11 constructs a family when a relation remains unknown.

Use an adequate model, theorem or argument where its premises hold. Which choices remain yours? [Choose what to represent](03-mmp-reference-3---solution---connect-the-contributions-the-q.md#mmpreference31---form-the-first-account-and-recover-its-interpretation) by what the recipient must explain, produce or do. Derive what the model lets you obtain. Vary an admissible condition to look for a missing distinction if needed. To examine your own initial choices, try the exercise before consulting a worked construction.

You can ask an assisting agent: “Explain the result and give feedback in the language of my work, without framework jargon.”


If the active constraints of a coupled physical model change, check whether the state reached at the event satisfies the new equations. When the continuation is in doubt, use [MMP.20](26-mmp-20---obtain-a-computable-continuation-when-physical-cons.md). Start with the old and new equations and the values inherited at the event. Obtain a consistent next state and computable segment, or identify what prevents continuation, such as a missing law or incompatible constraints. Its circuit and rope examples include executable code and show what changes when the impact law or event changes.

### MMP-OBSERVATION-TO-ACTION - Turn an observing model into a workable instruction

- **Situation:** A proposed way of working includes an observation followed by a decision, but their combined benefit is unclear.
- **Question:** What instruction can use that report, and which change to the work is worth making?
- **First useful result or blocker:** An instruction with its required information, timing and supported performance, or a contribution still needed before it can be used.
- **Start with:** [MMP.8](14-mmp-8---formulate-information-dependent-choices-mathematical.md) to formulate the choice; [MMP.7](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md) when its reporting law is missing; B.1.5.CM when the observing and acting methods must be combined or changed.
- **Stop or return:** Use a sufficient instruction. A changed recording procedure reopens the observation model; changed timing, allowed choices or success requirements reopen the decision. Use C.11.DUA when the benefit of further inquiry is uncertain.

#### Worked connection for MMP-OBSERVATION-TO-ACTION

**Who should get a scarce resource?** In [MMP.8 §5.2](14-mmp-8---formulate-information-dependent-choices-mathematical.md#mmp852---decide-which-participant-gets-a-scarce-resource) exactly one of two requests needs it. A report tells us which, with errors. The channel used is unknown. For each request in need, average the reporting probabilities across channels using the channel frequencies for that request (MMP.7). Compare the available instructions using only reports that arrive in time. For average success, use the request frequencies where they can change the comparison. A fixed allocation can win on average and fail one request every time.

Use [FPF B.1.5.CM](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/09-b-1-5-cm---construct-and-qualify-a-composite-method.md) §4.1 to check how observation and action fit together. Who can receive the report and act in time? Here even a fixed allocation requires a prior report. Where permitted, compare acting directly. Weigh the improvement against the cost of obtaining the report (C.11.DUA). If observing changes the situation, derive the changed reporting and outcome laws first (C.28.MR).

### MMP-RECORDS-TO-ANSWER - Reach a usable conclusion from incomplete and noisy records

- **Situation:** A fitted model produces an answer, but ambiguity in the unknowns or in the observing procedure may change what that answer supports.
- **Question:** Which conclusion do the records warrant, and what must be revised when a consequential assumption fails?
- **First useful result or blocker:** A conclusion warranted by the records for the intended use. This can be an estimate of a determined target, a bound sufficient for the decision despite ambiguity, or a difference the available records leave unresolved.
- **Start with:** [MMP.7](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md) for the record law, [MMP.12](17-mmp-12---formulate-an-inverse-problem-and-choose-whether-and.md) for recovery and ambiguity, [MMP.13](18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md) for inference, and [MMP.14](19-mmp-14---find-and-repair-a-mathematical-model-s-failed-predi.md) when a prediction needs repair.
- **Stop or return:** Use a sufficient result under its stated assumptions. Make any required checks. Consider further observations or diagnostics if they could change the warranted conclusion, its grounds or its use. A changed target, recording rule or dependence returns to the contribution it affects.

#### Worked connection for MMP-RECORDS-TO-ANSWER

**1. Construct what can be observed.** Suppose two nonnegative contributions, u and v, produce only a total T=u+v in a measuring procedure. The task is to determine whether T is below 10.5 in the stated units. Initially the measuring practice supplies the model y_i=T+e_i for nine complete readings, with independent normally distributed errors of mean zero and known standard deviation 3. Their observed mean is 8.

MMP.7 turns that account into the joint law of what the measuring procedure records. A change of sampling plan would change the calculation. If the procedure samples independent readings until it has enough in range and supplies only those values, use the included-reading law. If it makes nine known attempts and retains four values plus five out-of-range indications, those indications also bear on T. Include the counts or flags and the reporting rule. An unexplained blank may have another cause. MMP.11 is needed earlier if the relation between the unknowns and the observations has yet to be constructed.

**2. Ask what the law can distinguish.** MMP.12 examines changes that leave the law of all possible records unchanged. Replacing (u,v) by (u+h,v-h), while both remain nonnegative, leaves T and the record law unchanged. No increase in the number of these total readings identifies the two contributions separately. Under the original plan, different totals give different expected readings. T remains identifiable, so its estimation need not wait for that unresolved decomposition. A question about u alone would require a restriction, another observation relation or a sufficient bound.

**3. Construct the claim needed for the decision.** Return to the original nine complete readings. Under their stated law, MMP.13 gives a standard deviation of 3/sqrt(9)=1 for the sample mean. The rule “mean plus or minus 2” has about 95.45% repeated-sampling coverage for T. Applied here it gives [6,10]. Its upper end is below 10.5. Whether the interval warrants acting depends on the consequences of a wrong answer and the uncertainty the recipient accepts. Authority to act is a separate condition. The confidence level describes the rule across repetitions, not a posterior probability for this realized interval.

This inference uses the total that MMP.12 found recoverable and the dependence assumptions that MMP.7 made explicit. A different requested claim, such as a posterior probability or the distribution of the next reading, needs the corresponding MMP.13 construction. A regularized split of u and v supplies neither of those claims.

**4. Recalculate after the observation premise changes.** An existing calibration investigation now establishes that all nine readings can share an unknown offset b, with |b|≤2. The measuring practice supplies this bound; a residual plot alone would not establish it. This changes the relation used by MMP.7 to y_i=T+b+e_i.

MMP.12 now exposes ambiguity between T and b. MMP.13 retains the interval for T+b and expands it over the admitted b values, giving [4,12] for T with at least the earlier coverage for each fixed admissible offset. The former threshold conclusion no longer follows. More repeated readings reduce the independent noise but do not determine b. A useful next move is a sufficient existing calibration bound, a qualified narrower answer or a different observation when its benefit warrants the work.

**5. Return to the question that will consume the result.** If an action must be selected despite the remaining uncertainty, MMP.8 formulates that choice using the information available when the action must be chosen. If the question concerns changing the mechanism, FPF C.28 and C.28.MR identify the causal question and replacement: observing a variable at a value differs from forcing it to that value. MMP.15 then determines whether the available laws and causal assumptions identify the requested intervention consequence. An observational fit alone cannot supply that inference. If the original inferential answer is sufficient, the connection ends there.

If instead a consequential difference between predicted and observed records is the unresolved difficulty, MMP.14 compares them under the modeled conditions and helps locate the contribution to repair. A supplied change of premise, as in step 4, can return to the affected construction without that additional diagnosis.

The same joins support other observing procedures. Their general contribution is carrying a model's remaining ambiguity into the inference and its receiving use, then revising only the affected construction when an assumption changes.

### MMP-SUFFICIENT-ANSWER - Answer the working question before reconstructing every detail

- **Situation:** A model omits internal distinctions, and reconstructing them may cost more than the requested answer needs.
- **Question:** Which consequences are shared by the remaining possibilities, and do they already decide the question?
- **First useful result or blocker:** The conclusion supported despite the omitted detail, or the remaining possibilities that lead to different answers. In the example below, the question asks whether a total falls below a threshold.
- **Start with:** [MMP.9](23-mmp-9---derive-a-reduced-mathematical-model-of-state-evoluti.md) for lost evolution information; [MATH.20](../math/23-math-20---bound-a-mathematical-unknown-by-comparable-constru.md) for bounds; FPF C.29 for subject interpretation and C.11.DUA when further inquiry is a live choice.
- **Stop or return:** Use a settled answer under the supplied premises. A changed threshold, observation, law or time horizon returns to the affected comparison.

#### Worked connection for MMP-SUFFICIENT-ANSWER

**1. Make the receiving question specific.** A supplied account has two nonnegative populations with laws x'=-x and y'=-2y, where time uses the unit in which these rates are stated. The initial total is 1, but its split is unknown. Is the total remaining at time 3 below 0.1? This case starts with those laws; establishing a physical or other subject law is a different contribution.

**2. Recover the omitted contribution.** With z=x+y, MMP.9 gives z'=-x-2y. The same z=1 can have derivative -1 or -2, so the current total alone does not determine its rate of change. This result identifies the missing distinction and supplies alternatives for a bounding calculation.

**3. Derive an answer shared by those alternatives.** Put x(0)=a and y(0)=1-a, with 0≤a≤1. The equations give `z(t)=a*exp(-t)+(1-a)*exp(-2t)`. MATH.20 uses this convex combination to derive exp(-2t)≤z(t)≤exp(-t) for t≥0. At time 3, exp(-3)<0.05<0.1. The upper bound settles the question for every initial split. No estimate of a is needed for this answer.

**4. Return the consequence to the work.** C.29 asks what the populations, rates, total and threshold represent and which assumptions permit the interpretation. Under the supplied account, the condition is satisfied at time 3. For an actual population, establish which groups the initial total covers, at what time and on what scale. If it comes from a sample, check which members could have been included and how the estimate was obtained. Check what enters and leaves each group, including transfers. Establish that the decay laws and time unit fit. If the initial one means the entire starting population, compare the bound with a threshold on that same fraction.

**5. Reopen what changes the answer.** Suppose the next question is whether z(1)<0.2. The bounds straddle 0.2. The same formula reduces the decision to a<(0.2-exp(-2))/(exp(-1)-exp(-2)), approximately 0.278. An available bound on a may settle this. Obtaining more about a is useful when it can change the decision enough to justify its cost; C.11.DUA helps make that choice. Changed evolution laws instead return to step 2, since the old enclosure may fail.

To apply the bound to another population or physical decay process, establish the same laws and interpretation. You can reuse the reasoning more widely. Find the distinction lost in reduction, bound its effects and compare the bound with what the recipient needs.

### MMP-INTERVENTION-AND-INFORMATION - Decide whether an observation will improve the next action

- **Situation:** Several actions have different consequences in circumstances that the current record does not fully distinguish.
- **Question:** What can the available data establish about those actions, and is another observation worth obtaining before acting? When the observation supplies a training label, which request and continuation improve the rule's further use enough to justify their cost?
- **First useful result or blocker:** A justified action comparison and an instruction for acting now or after an observation, or an assumption, distinction or timing condition still needed.
- **Start with:** [MMP.15](20-mmp-15---identify-an-intervention-effect-from-available-data.md) if the intervention effects still need identifying. For a training label, check [how the rule will use the answer](_index.md#obtain-labels-for-a-rule-that-will-be-used-on-further-cases). Use [MMP.16](22-mmp-16---design-observations-to-separate-mathematical-model.md) to compare obtainable information; [MMP.8.SD](15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) when observing and acting form successive choices.
- **Stop or return:** Use the sufficient existing instruction when further information cannot repay its burden. A changed recording law, effect of observing or available action reopens the affected construction.

#### Worked connection for MMP-INTERVENTION-AND-INFORMATION

**1. Establish what the actions would do.** Estimate how long recovery would take under each procedure in each failure mode. To use the means in [MMP.16 §5.2](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1652---a-useful-signal-is-still-too-costly), suppose earlier randomized work covers both procedures in each mode, with consistent versions, no interference and conditional means that transfer to this service (MMP.15). The example stipulates population means. Finite estimates need an uncertainty account (MMP.13).

**2. Construct the instruction.** For each possible report, multiply the current probability of each failure mode by the chance of that report in that mode (MMP.7). Divide each product by the sum of the products to [update the mode probabilities](18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md#mmp1344---construct-a-posterior-when-conditional-probability-is-needed). Here the report arrives in time, leaves the mode and interventions unchanged and tells us nothing further about losses within a mode. With no later choices, select the lower conditional mean after each report. Before deciding to test, average these losses over the reports (MMP.8.SD). In MMP.16 §5.2, B after a positive report and A after a negative one save 0.6 hours on average over B alone. Test if it takes 0.2 hours. Skip it at 0.7. Check who can test and act in time (C.32.MWA.PP).

**3. Follow a change to the decisions it affects.** If both modes produce a positive report half the time, neither report changes the choice. Use B directly. If the report comes too late, use the information available when the response is due. If testing changes the failure mode or consequences, model that change first.

**4. Recover the comparison if the question changes.** A later inquiry may ask which cases would have benefited from the other response, rather than which response minimizes future expected loss. [MMP.19](21-mmp-19---construct-and-bound-a-mathematical-counterfactual-c.md) constructs the relation between a case's alternative responses. For an observed case, MMP.7 and MMP.13 first recover what its factual record implies about the underlying conditions; C.28.MR then changes the mechanism while retaining that case information.

Check what the available laws determine. In MMP.19:5.2, two models have the same success probability for each action and give every action–outcome pair the same probability under fair random assignment. Yet for a case observed to succeed under action 1, they give different probabilities of success under action 0. MMP.19 returns that ambiguity; a feasible observation is considered through MMP.16 only if it could resolve a useful distinction. Returning to the future expected-outcome criterion can make the unresolved same-case relation irrelevant. When the expected outcomes already settle the choice, no such inquiry is needed for it.

The connection can stop at a sufficient existing choice. The needed comparison determines whether to construct a report, a continuing instruction or a same-case counterfactual.


#### Obtain labels for a rule that will be used on further cases

The next action can be another query rather than the final subject action. Use this branch when examples are available without their labels and obtaining a label can improve a rule used on further cases. The result is a policy: which label to request now, what to do with each possible answer, when to request another, and what rule to use when questioning ends. Use an adequate existing rule without further labeling when it already serves the receiving work.

**Construct the query and its consequence together.** First name the cases on which the rule will be used, the response it must give and the loss of a wrong response. A query that reveals much about a rare case can be less useful than a less uncertain query that changes many consequential predictions. Learning a rule and estimating the accuracy of a fixed rule are also different purposes; the same selected labels need not serve both.

Recover what is observable before asking. In a pool, the unlabeled cases are already available; in a stream, rejecting a case may lose the opportunity to label it. A synthesized input may be uninterpretable or impossible to label with the available source. Specify the available answer, its reliability and delay, and the full cost of requesting it, including preparation and waiting. If asking changes the object, include that transition as in the diagnostic connection above.

[CMP.7](../cmp/15-cmp-7---construct-a-learner-from-examples-and-feedback.md) supplies an effective procedure for obtaining and updating the rule from examples. MMP.16 then compares requests through what that procedure and the receiving use would obtain. Establish which labels will be learned from ordinary use before the next decision. For each affordable query, model its possible answers and update the rule under each answer. For expected loss, use the resulting conditional probabilities of labels on the receiving cases to weight the cost of each possible mistake. Keep the estimate conditional on that model. Average over the answers that have not yet been observed; do not use the future true label as if it were available when selecting the query. Include the query's cost in the same comparison as acting now.

Choose the organization that is feasible:

- **One-step adaptive choice:** compare the next query assuming the returned rule is then used. Repeat after each answer arrives if further queries remain possible. This uses feedback but can miss a query whose value lies in its continuation.
- **Conditional continuation:** use MMP.8.SD to compare the present query together with later choices contingent on its answers. Retain the remaining requests, resources, timing and other conditions that change those choices, not just the current probabilities.
- **Fixed batch:** choose a set before receiving its answers. This can avoid waiting between requests, but pays for every member and cannot skip one made unnecessary by an earlier answer. Evaluate the set jointly; the highest individual scores can select redundant cases.

The full comparison may itself be too costly. Uncertainty, disagreement among plausible rules, expected change in a rule and coverage of the receiving cases are possible cheaper indicators. They estimate different things. Use one because its relation to the present use and cost is adequate, not because “most uncertain” defines “most useful.” Retain a way to investigate plausible regimes omitted by a confident but inadequate model. Preparing a sophisticated policy is worthwhile only when its improvement can repay that preparation as well as the queries.

**A finite construction.** A service will classify 100 documents: 95 of observable type X and 5 of type Y. Each wrong classification takes one minute to correct. Three candidate rules assign the following labels, with supplied initial probabilities:

| Rule | Label for X | Label for Y | Initial probability |
| --- | ---: | ---: | ---: |
| h1 | 0 | 0 | 0.45 |
| h2 | 0 | 1 | 0.45 |
| h3 | 1 | 1 | 0.10 |

The case uses the following assumptions. Exactly one rule is assumed true, every document of a type has that type's label, and the available specialist answers without error. Requesting X costs two minutes; requesting Y costs three. These are full costs. At most these two requests are available, and an answer can arrive before the next request and before classification. The service commits all classifications before it sees corrections. Acquisition does not alter the labels or subsequent correction costs.

Construct the learner by retaining the rules consistent with each answer and renormalizing their probabilities. For a type, predict the label with smaller conditional expected correction loss; choose label 0 if the losses tie. Applying the returned rule to the documents is distinct from computing these updates. If an answer leaves no consistent rule, this construction has failed its premises and must return to the model or answer account.

With no request, predict X as 0 and Y as 1. The expected correction time is

`95 × 0.10 + 5 × 0.45 = 11.75 minutes`.

Work backwards from the final classification choice. After each possible first answer, compare stopping with obtaining the remaining label. This constructs the value of a first request from its obtainable continuation rather than from its uncertainty alone.

| First request | Possible answer and update | Best continuation under the stated costs |
| --- | --- | --- |
| X | X=0 has probability 0.9, leaving h1 and h2 at 0.5 each. | X is settled. The expected remaining correction time for Y is 2.5 minutes. Learning Y costs 3, so stop and use the tie rule for Y. |
| X | X=1 has probability 0.1, leaving h3 alone. | Both labels are settled; stop. |
| Y | Y=0 has probability 0.45, leaving h1 alone. | Both labels are settled; stop. |
| Y | Y=1 has probability 0.55, leaving h2 at 9/11 and h3 at 2/11. | Unresolved X costs `95 × 2/11`, about 17.27 expected minutes. Obtain X for 2 minutes, then apply h2 after X=0 or h3 after X=1. |

Thus requesting X first costs `2 + 0.9 × 2.5 = 4.25` expected minutes in total. Requesting Y first with its conditional continuation costs `3 + 0.55 × 2 = 4.10`. Select Y first under these premises and costs.

This choice is not obtainable by treating every first request as the last. Y alone leaves 9.5 expected minutes of correction, so its total of 12.5 is worse than the original 11.75. A one-step comparison chooses X instead. A fixed batch of X and Y costs 5 and settles both labels, but purchases X even when Y=0 already identifies h1. The conditional policy saves that unnecessary request. These numbers compare the stated acquisition and correction costs; if constructing the policy adds material work, add that burden before adopting it over the simpler choice.

**Use the actual answer.** On receiving the answer, record it and take its branch. With timely answers under the stated assumptions, Y=1 leaves h2 and h3 with probabilities 9/11 and 2/11. In that case ask for X and apply the corresponding rule. If Y=0, apply h1 without another query. If Y arrives too late for a second query, the Y=1 branch cannot be completed as planned. Use only what is known when classification is due, including anything the delay reveals. With an uninformative delay, predict X=0 if Y=1 is known but X is still unknown, since h2 outweighs h3. If neither answer is known and no other evidence has arrived, use the initial predictions X=0 and Y=1. Before asking anything, if only one request will be possible and the other premises are unchanged, choose X, whose total remains 4.25. A feasible alternative that returns both batch answers in time can still be compared at its full cost.

**Recalculate what changed.** Suppose the full price of Y rises from 3 to 3.2 minutes. The response probabilities do not change. The Y-first policy now costs `3.2 + 0.55 × 2 = 4.30`, while X-first still costs 4.25, so choose X first. Y remains the more uncertain answer, but that fact no longer selects the better policy. After X=0, stop with Y unresolved: its remaining expected correction time is 2.5, less than the cost of settling it. This is a sufficient economic choice for this use, not knowledge of every label.

Changed proportions of X and Y, correction losses, time available or permissible predictions likewise reopen the affected comparison. Repeating an already answered type adds no information under the noiseless, constant-label premises. Noisy or dependent answers require their actual likelihood and a new update; a second answer cannot be treated as independent merely because it is a second request. A later observation of X=1 and Y=0 contradicts every rule in the example. Check the labels and the type definition, then revise the family or the response model through MMP.14 rather than continuing to report a zero model risk.

**Keep stopping and further-use evidence distinct.** A stopping decision can mean that the present rule is adequate, that additional expected benefit does not repay its cost, or that resources are exhausted while a required result remains unresolved. Return which of these holds. A narrow cost comparison does not establish a broader required accuracy level.

The example's expected losses are conditional on its supplied class, probabilities and constant labels. They are not measured accuracy on actual future documents. For an empirical accuracy claim, use assessment cases and a justified uncertainty account suited to the receiving population. Keep them separate from cases used to fit, select or repeatedly tune the rule. The average error on adaptively requested labels is generally not the receiving population's average: requests were chosen for another purpose. MMP.13 preserves the selection and stopping law in an inference. If assessment is itself adaptive, use a method qualified for that design; an ordinary fixed-sample interval or a naive reweighting does not supply that qualification. MMP.17 supplies a related adaptive construction when queries obtain responses of a costly source model, while keeping agreement with that model distinct from agreement with the world.

[Settles's Active Learning Literature Survey](https://burrsettles.com/pub/settles.activelearning.pdf), §§2–4 and 6, develops query settings, alternative selection criteria and their practical limitations. [Huan, Jagalur and Marzouk](https://arxiv.org/html/2407.16212v1), §5, develop the distinction between fixed designs and policies that use intermediate observations. [Farquhar, Gal and Rainforth](https://sebastianfarquhar.com/assets/papers/farquharStatistical2021.pdf) show why correcting an adaptively selected risk estimate and improving the learned predictor are different questions. The worked calculation uses three possible rules to choose a query and decide what to do with its answer. It does not implement the cited estimators for adaptively selected data.

### MMP-REPLACE-AND-COUPLE - Use cheaper models without losing the combined answer

- **Situation:** A required answer combines expensive model contributions, and cheaper replacements are available.
- **Question:** What must each replacement supply, and which errors or shared dependencies can change the combined result?
- **First useful result or blocker:** A sufficient coupled answer with propagated approximation limits, or the component contribution that still needs refinement.
- **Start with:** [MMP.17](24-mmp-17---construct-a-surrogate-for-selected-model-responses.md) for the replacement's target and use region; [MMP.18](25-mmp-18---couple-models-with-compatible-exchanges-and-scales.md) for the exchanged quantities and dependencies; MATH.20 for the needed bound.
- **Stop or return:** Keep a sufficient approximation. If the bound leaves the answer open, can the known relations tighten it? Otherwise revisit the affected source model or exchange. Use MMP.14 if observations challenge the model.

#### Worked connection for MMP-REPLACE-AND-COUPLE

Two components contribute distinct amounts u and v to a total, in the same units and over the same interval. The stipulated balance counts each amount once. Under that premise the required combination is u+v. In your own application establish which transfers enter which component accounts and whether one already includes a contribution to the other (MMP.18). MMP.17 selects surrogates for these two amounts on the input region being used.

For the present input, suppose their estimates are 0.42 and 0.48, with supported absolute error bounds 0.03 and 0.04. The resulting total is in [0.83,0.97]. It is below a threshold of 1 throughout that interval. No independence assumption is needed for this worst-case sum bound. Errors measured only on a few training cases would not, by themselves, supply the stipulated bounds.

Now lower the threshold to 0.94. The interval no longer settles whether the total is below it. If obtaining the second component from its source model is worthwhile, and that calculation returns 0.46 with absolute error at most 0.001, retaining the first surrogate gives [0.849,0.911]. That narrower combination settles the new question without replacing both surrogates.

A change of question can change what the two models must exchange. Suppose the recipient now asks when the total first crosses a threshold. With only the two final amounts, an early transfer and a late transfer can fit the same report. If an established law fixes the change within the interval, use it with the reported amounts. If different crossing times remain possible, MMP.18 locates the missing temporal information and MMP.17 changes the response a replacement must preserve.

### MMP-REPRESENT - Why does counting the records overcount the assignments?

- **Situation:** A request can be left unassigned or assigned option 0 or 1. The data format uses a presence bit and an option bit.
- **Question:** Does counting the records count the intended assignments?
- **First useful result or blocker:** A representation with three possibilities per request, or weights that correct duplicate representations. When the presence bit is zero, either option bit denotes the same absent assignment.
- **Start with:** [MMP.10 - Construct and Revise a Mathematical Constraint Formulation](12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md), §4.3 (worked case in §5.2). For records that each represent one object, check that every intended object is covered. Add the weights of the records for each object and compare with its required weight. For counting, give each object unit weight.
- **Stop or return:** Use a sufficient count or representation. Reopen the translation when requirements or the requested operation change; a representation adequate for finding an assignment can still distort counting.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Mathematical Modeling DPF Architectural Reference

- [MMP.Reference:1 - Problem frame - Make a mathematical question useful](01-mmp-reference-1---problem-frame---make-a-mathematical-questi.md) (14 lines)
- [MMP.Reference:2 - Problem and forces - Choose what the model must retain](02-mmp-reference-2---problem-and-forces---choose-what-the-model.md) (20 lines)
- [MMP.Reference:3 - Solution - Connect the contributions the question needs](03-mmp-reference-3---solution---connect-the-contributions-the-q.md) (86 lines)
- [MMP.Reference:4 - Archetypal Grounding - A report, an instruction and a changed question](04-mmp-reference-4---archetypal-grounding---a-report-an-instruc.md) (22 lines)
- [MMP.Reference:5 - Conformance Checklist - Can the result do its intended work?](05-mmp-reference-5---conformance-checklist---can-the-result-do.md) (13 lines)
- [MMP.Reference:6 - Common Anti-Patterns and How to Avoid Them](06-mmp-reference-6---common-anti-patterns-and-how-to-avoid-them.md) (10 lines)
- [MMP.Reference:7 - Consequences, biases and limits](07-mmp-reference-7---consequences-biases-and-limits.md) (10 lines)
- [MMP.Reference:8 - Architectural Rationale - Organize by model-forming operations](08-mmp-reference-8---architectural-rationale---organize-by-mode.md) (14 lines)
- [MMP.Reference:9 - Source use and currentness](09-mmp-reference-9---source-use-and-currentness.md) (10 lines)
- [MMP.Reference:10 - Relations to continued inquiry and work](10-mmp-reference-10---relations-to-continued-inquiry-and-work.md) (8 lines)
- [MMP.Reference:End](11-mmp-reference-end.md) (2 lines)

### A. Formulate the subject question

- [MMP.10 - Construct and Revise a Mathematical Constraint Formulation](12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md) (205 lines)
- [MMP.11 - Construct a Mathematical Model Family from Known Relations](13-mmp-11---construct-a-mathematical-model-family-from-known-re.md) (230 lines)
- [MMP.8 - Formulate Information-Dependent Choices Mathematically](14-mmp-8---formulate-information-dependent-choices-mathematical.md) (234 lines)
- [MMP.8.SD - Construct a Sequential Decision Model from Information and Consequences](15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md) (298 lines)

### B. Infer, distinguish and revise

- [MMP.7 - Construct a Probability Model of the Recorded Data](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md) (227 lines)
- [MMP.12 - Formulate an Inverse Problem and Choose Whether and How to Use Regularization](17-mmp-12---formulate-an-inverse-problem-and-choose-whether-and.md) (283 lines)
- [MMP.13 - Infer Unknowns Statistically under a Stated Observation Model](18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md) (292 lines)
- [MMP.14 - Find and Repair a Mathematical Model's Failed Predictions](19-mmp-14---find-and-repair-a-mathematical-model-s-failed-predi.md) (281 lines)
- [MMP.15 - Identify an Intervention Effect from Available Data](20-mmp-15---identify-an-intervention-effect-from-available-data.md) (363 lines)
- [MMP.19 - Construct and Bound a Mathematical Counterfactual Comparison under a Causal Model](21-mmp-19---construct-and-bound-a-mathematical-counterfactual-c.md) (222 lines)
- [MMP.16 - Design Observations to Separate Mathematical Model Alternatives](22-mmp-16---design-observations-to-separate-mathematical-model.md) (290 lines)

### C. Change the model while retaining its use

- [MMP.9 - Derive a Reduced Mathematical Model of State Evolution](23-mmp-9---derive-a-reduced-mathematical-model-of-state-evoluti.md) (276 lines)
- [MMP.17 - Construct a Surrogate for Selected Model Responses](24-mmp-17---construct-a-surrogate-for-selected-model-responses.md) (274 lines)
- [MMP.18 - Couple Models with Compatible Exchanges and Scales](25-mmp-18---couple-models-with-compatible-exchanges-and-scales.md) (253 lines)
- [MMP.20 - Obtain a Computable Continuation When Physical Constraints Change](26-mmp-20---obtain-a-computable-continuation-when-physical-cons.md) (387 lines)

### D. Compare and construct ways of working mathematically

- [MMP.21 - Compare Interacting Operations through Mathematical Models](27-mmp-21---compare-interacting-operations-through-mathematical.md) (305 lines)
- [MMP.22 - Construct a Way of Working through Mathematical Transformation](28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md) (242 lines)
