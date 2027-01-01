## C.28 - CausalUse-CAL: Causal-Use Questions, Identification, and Realizability

> **Type:** Calculus (C)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Causal-use calculus.

**Intent.** Explain an outcome, derive an intervention consequence or assess a causal claim.

**Primary EntityOfConcern.** The causal-use question. What explains the difference? What would change under the intervention? What can we infer about a counterfactual?

**Scope.** Establish what follows from the subject's causal models, interventions, outcome definitions and evidence, and where it holds.

### C.28:0 - Use This When

Use C.28 when an explanation or decision depends on **what caused an outcome or what a change would achieve**. “Recipients did better, so the method works”, “this policy would have prevented failure”, “the metric proves fairness” and “the benchmark establishes causal superiority” all need the question behind the claim. Which conclusion will someone rely on?

**When to stop.** A measurement, temporal change or simulator trace can stand as a report (:4.11). If the trace is used to predict what a policy would cause, establish the model, assumptions, validation and supported use.

#### C.28:0.1 - What Goes Wrong If Missed

- association becomes an intervention-effect claim;
- a changed metric becomes causal fairness;
- a simulated trace becomes realized counterfactual evidence;
- an estimated number is treated as proof that its estimand was identified;
- support for one population or environment is transported to another without an endpoint or assumption; or
- a support verdict is mistaken for permission to publish, deploy, or certify.

#### C.28:0.2 - What This Buys

Find which claims survive across the accounts compatible with the evidence. A range can settle a choice even when the exact effect is unknown (§§4.4, 4.13). If the answer remains open, identify what could settle it. Add a specialist result (:4.0) only when the question needs it.

#### C.28:0.3 - First-Minute Questions

1. Which outcome, proposed change or claim needs explaining or assessing?
2. Do we need an association, an intervention result or a counterfactual?
3. Which observations, experiments, assumptions and derivations do we have?
4. Could confounding, timing, missing comparisons, interference, measurement error or a change of population overturn the answer?
5. What can we say now? What evidence or calculation would change it?

Assessing the evidence may finish a review. An explanation also needs a mechanism and grounds. Use an adequate model or develop the missing relations and alternatives in C.28.CM. If still open, give what follows and the exact gap. For a rule correcting an initial choice, separate what we can infer about the rule from whether we can get that choice in time (:4.10).

#### C.28:0.4 - First Output

**Ordinary first result.** State the comparison the evidence warrants and what else could account for it. To find another explanation, follow the cases from before the first possible difference to the outcomes recorded. Could a change in which cases were included or how the outcome was measured account for the comparison (§4.3)? Follow the rival explanations to the consequence in question. Where they disagree, look for an observable difference and check what each account predicts we could record (C.28.CM §§4.5–4.6). A bound may already settle the question (§4.4, illustrated in §5.1).

That answer can stand alone. For separate references use:

```text
CausalUseTriageRecord:
  causalUseQuestionRef?: CausalUseQuestionRef
  causalUse: yes | no | unclear
  targetCausalityLadderRung?: CausalityLadderRung
  comparatorOrCounterfactualRef?
  availableSupportCues?
  liveThreats?
  supportedUse?
  unsupportedUse?
  nextCausalUseAction?
```

`supportedUse` states the warranted claim or reliance within its limits. `unsupportedUse` gives the nearby stronger use still open. In triage or on the local card (§4.2), omit `nextCausalUseAction` when returning the assessment completes the task.

```text
nextCausalUseAction =
  stopNoCausalUse |
  reportAssociationOnly |
  keepNonCausalSimulationUse |
  downgradeCausalWording |
  requestIdentificationOrBound |
  requestEstimate |
  requestCounterfactualSamplingRealizabilityCheck |
  requestPerformedSamplingEvidence |
  requestTransportCheck |
  requestEvidenceDesign |
  requestModelConstruction |

  sendFairnessUseToD5BiasAuditReport |
  sendParityUseToG9 |
  abstainDownstream
```

Use triage to locate any explanatory work still needed.

### C.28:1 - Problem Frame

What does the evidence support, and what would overturn that conclusion?

### C.28:2 - Problem

Observation, intervention and comparison with the same case under another action can give different answers. Data, identification, estimation, direct sampling and simulation can contribute together. Their combined support still leaves separate decisions about publication, choice, deployment, fairness and assurance.

### C.28:3 - Forces

| Force | Tension |
| --- | --- |
| Causal safety vs affordability | Ordinary claims need a quick screen; consequential claims need replayable support. |
| Formal precision vs readable practice | Graphs, estimands, assumptions, and proofs matter, but a cold reader still needs a clear first action. |
| Identification vs estimation vs realizability | The target may be identifiable but not yet estimated, bounded but not point-identified, or directly sampleable only under special constraints. |
| Domain breadth vs one pattern | Potential outcomes, SCMs, target trials, causal ML, transport, causal RL, representation learning, and fairness use different specialist methods. |
| Shared support vs local authority | Neighbours need the result, but keep their own decision and publication rules. |

### C.28:4 - Solution

Recover the question and subject. Assess the offered claim, check threats and add only the required specialist results. Reuse adequate prose directly. A card can help when the question needs a separate reference. Supply a referenced conclusion through `CausalUseSupportResult` when required.

*What would we change, for whom and when? What would happen otherwise? Who would still be observed under each course? Could the same evidence support another account with different consequences? What can we conclude or decide across those accounts?*

#### C.28:4.0 - Public contract and support components

When a question or result must be referenced, recover its content and use the corresponding contract:

- `CausalUseQuestionRef` identifies the exact question content, normally a C.2.1 episteme.
- `CausalEstimandRef` identifies the mathematical target or the episteme that describes it under its direct pattern.
- `PotentialOutcomeContrastRef` identifies the exact contrast or its description.
- `CausalUseSupportResultRef` identifies one C.2.1 result episteme defined below.

Support is composable. A result may use several components:

```text
CausalSupportComponentRefs:
  evidencePathRefs?
  empiricalDataRegimeRefs?
  identificationResultRef?
  estimateResultRef?
  counterfactualSamplingRealizabilityResultRef?
  simulationResultRef?
  targetTrialMappingResultRef?
  offPolicyCausalEvaluationResultRef?
  causalVariableRepresentationRecordRef?
  transportabilityResultRef?
```

Combine the exact components needed. Keep assumptions, limits on use, uncertainty or sensitivity and conditions for review with each as required. The common `CausalUseSupportResult` retains its own `supportedUse`, `unsupportedUse`, `limits`, optional evidence window and `reopenCondition`. A topic name supplies no result.

| Component | Question it answers | Does not establish |
| --- | --- | --- |
| evidence path and data regime | What observations, assignments, or samples are available, and where did they come from? | identification or a valid estimate |
| identification result | Can the estimand be expressed or bounded from those data and assumptions? | a numerical estimate or direct sampling |
| estimate result | What value and uncertainty were obtained under an identification or design basis? | identification by the number alone |
| counterfactual-sampling realizability result | Can samples from the declared target distribution be obtained under the stated constraints, and how was that decided? | a WorkPlan, performed sampling, resulting data, or identification of every target |
| simulation result | What did the model produce under its assumptions and validation? | realized evidence or an intervention effect |
| target-trial mapping result | How does the declared trial protocol map to one observational data source, and which gaps, residual-confounding risks, and sensitivity checks remain? | identification, low risk of bias, or a valid estimate by reporting completeness alone |
| off-policy evaluation result | What does logged behaviour support about one evaluation policy under the stated history, confounding, overlap, endpoint, estimator, and uncertainty conditions? | authority to deploy or unqualified policy optimality |
| causal-variable representation record | Which learned, selected, or abstracted variables preserve the interventions, invariances, and queries needed for this use? | causal validity for every query, shift, or domain |
| transportability result | Which support transfers between exact endpoints, under which assumptions? | transfer by a shared label or population name |

`CausalEmpiricalDataRegime` is a local classification used only when it helps distinguish evidence:

```text
CausalEmpiricalDataRegime =
  observationalOrNaturalBehaviorData |
  randomizedInterventionData |
  governedInterventionData |
  realizedCounterfactualSamplingData
```

`realizedCounterfactualSamplingData` requires an A.10 path to dated sampling Work and the resulting data. Neither feasibility nor a WorkPlan suffices. Keep model output in `simulationResultRef`.

#### C.28:4.1 - Causality-Ladder Rung

```text
CausalityLadderRung =
  observationalAssociationRung |
  interventionalActionRung |
  counterfactualComparisonRung
```

- observational: a distribution or association under observation of the naturally occurring process;
- interventional: an outcome distribution or effect under a specified intervention, experiment or policy;
- counterfactual: a joint comparison across alternative interventions, or an intervention outcome conditioned on the factual history of the same case.

Potential-outcome notation alone does not select the third rung. The population average effect `E[Y(1)] - E[Y(0)]` uses two interventional marginals and can be a second-rung question. To obtain `P(Y(1) > Y(0))` we need to relate the two outcomes for each case. That joint claim and an alternative outcome conditional on the same case’s factual history need the corresponding third-rung information (§§5.1–2). See [Yang and Bareinboim, §2](https://causalai.net/r130.pdf) for the hierarchy's distinction among those distributions.

Bridge rungs by an identification argument, bound or other checkable result. The rung concerns the *question*. Abstraction levels (`B.5.MR:4.3`) concern what the model specifies. The same model can support questions on all three rungs. Naming an intervention leaves its execution and effect open. Even a documented action needs outcome evidence to establish what followed.

#### C.28:4.1a - Causal-Use Claim Kind

```text
CausalUseClaimKind =
  causalEffectClaim |
  counterfactualComparisonClaim |
  causalFairnessClaim |
  causalPolicyClaim |
  causalBenchmarkParityClaim |
  causalEvidenceSupportClaim |
  causalAssuranceSupportClaim
```

Choose the kind by the claim being supported, not by the tool or source. For a review of the evidence for an explanation, use `causalEvidenceSupportClaim`. Simulation for a causal claim uses the appropriate claim kind plus `simulationResultRef`; it does not need a simulation-only claim kind.

#### C.28:4.2 - Question cards and support result

A question that must remain separately recoverable can use this local card; reuse an existing account when it already preserves the needed content:

```text
LocalCausalUseQuestionCard:
  causalUseQuestionRef: CausalUseQuestionRef
  targetCausalityLadderRung: CausalityLadderRung
  causalUseClaimKind?
  comparatorOrCounterfactualRef?
  causalEstimandRef?
  supportedUse
  unsupportedUse
  nextCausalUseAction?
```

For a reusable or consequential claim whose receiving use needs the fuller distinctions, use this durable card. Identify the mathematical target whenever the question calls for one:

```text
DurableCausalUseQuestionCard:
  causalUseQuestionRef: CausalUseQuestionRef
  targetCausalityLadderRung: CausalityLadderRung
  causalUseClaimKind
  comparatorOrCounterfactualRef?
  causalEstimandRef?: CausalEstimandRef
  potentialOutcomeContrastRef?: PotentialOutcomeContrastRef
  interventionOrAssignmentWindowRef?
  followUpWindowRef?
  outcomeMeasureRef?
  causalAssumptionRefs
  rivalCauseRefs?
  causalSupportComponentRefs
  commonThreatScreenRef?
  supportedUse
  unsupportedUse
  stopOrReopenCondition
```

When another pattern needs a stable conclusion, issue this C.2.1 result episteme:

```text
CausalUseSupportResult:
  causalUseQuestionRef: CausalUseQuestionRef
  causalUseClaimKind: CausalUseClaimKind
  targetCausalityLadderRung: CausalityLadderRung
  causalEstimandRef?: CausalEstimandRef
  causalSupportComponentRefs: CausalSupportComponentRefs
  commonThreatScreenRef?
  verdict: supported | bounded | unsupported | undecided
  supportedUse
  unsupportedUse
  limits
  evidenceWindowRef?
  reopenCondition
```

Its identity and reference follow C.2.1. A receiving decision consumes it under :4.9.

#### C.28:4.3 - Common causal-validity screen

**What could change the answer?** Describe both courses from just before they could first differ. Separate making an intervention available from taking it up. Could participants change their plans in anticipation ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality))? Recover the population eligible before that first change, including work later withdrawn. To assess an action after receipt, establish which cases could reach that choice and what the recipient could still do then. Comparing only actions carried out can lose precisely the effect of preventing an action (§5.1).

Trace what led to each choice and what produced the recorded outcome. Where could the proposed comparison select different work, change the meaning of the outcome or move the burden to someone else? Assess revision and withdrawal on the same basis as proceeding. An outcome defined only on completion may require a different question. To compare the cases that would finish either way, ask what establishes membership of that group (§4.4). Use an existing result that settles the question. [Trace the paths of dependence](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm44---inspect-the-whole-relevant-structure) and [look for a consequence that distinguishes the accounts](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm45---derive-a-consequence-that-can-distinguish-the-accounts). Restrict the conclusion wherever a remaining difference can overturn it.

```text
CommonCausalThreatScreen:
  causalUseQuestionRef
  interventionWellDefinedOrConsistency?: clear | liveThreat | notApplicable
  temporalOrdering?: clear | liveThreat | notApplicable
  exchangeabilityOrConfounding?: clear | liveThreat | notApplicable
  positivityOrOverlap?: clear | liveThreat | notApplicable
  interferenceOrSpillover?: clear | liveThreat | notApplicable
  selectionCensoringOrMissingness?: clear | liveThreat | notApplicable
  measurementErrorOrConstructShift?: clear | liveThreat | notApplicable
  transportToTarget?: clear | liveThreat | notApplicable
  routedThreatRefs?
  resultingSupportBoundary
```

For each threat that could change the answer, identify what rules it out or limits its effect. What do the assignment, observations and follow-up establish for this population, comparison and window? A missing comparison can prevent an exact answer while leaving a useful bound. Refer to the design and estimate where they supply the grounds (§5.1).

#### C.28:4.4 - Identification result


Identification answers whether the estimand can be expressed or bounded from the available data and assumptions. The bounds for nonidentified counterfactual queries in [Raghavan and Bareinboim, 2026, §5](https://arxiv.org/html/2602.23541v1) belong to this identification problem. The conclusion must be replayable:

```text
CausalIdentificationResult:
  causalUseQuestionRef: CausalUseQuestionRef
  causalEstimandRef: CausalEstimandRef
  availableDataRegimeRefs
  causalAssumptionRefs
  modelOrDiagramRefs?
  calculusOrDerivationMethodRef?
  status: identified | bounded | nonidentified | unclear
  identifyingExpressionOrDerivationRef?   # required when identified
  boundResultRef?                         # required when bounded
  obstructionOrFailureWitnessRef?         # required when nonidentified
  falsificationOrNegativeControlRef?
  sensitivityAnalysisRef?
  supportedUse
  unsupportedUse
```

An `identified` label without an identifying expression or derivation is incomplete. A `bounded` result cites the bound. A `nonidentified` result exposes the obstruction or failure witness. Identification is neither a numerical estimate nor direct physical sampling.

**Adjustment for the population effect.** Suppose the measured pre-treatment variables Z meet the back-door criterion ([C.28.CM §4.4](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm44---inspect-the-whole-relevant-structure)). Match treatments and outcomes to the target and check support for both treatments wherever the target has weight. Within each Z group, justify why the outcomes actually observed under each treatment after selection represent what the entire target group would average under that treatment. For discrete Z take the treated minus untreated mean in each such group and weight the differences by the target shares. Retain the data regime, grounds and changes in confounding or overlap that reopen this result. Random assignment with full follow-up under the design conditions can instead support a comparison by assignment. Selective receipt can undo comparability by treatment received (§5.1).

**What can we still decide without a comparison group we trust?** Take two well-defined alternatives 0 and 1. Suppose each case has an outcome in `[L,H]` under each alternative, and its observed outcome `y` is the one under the alternative actually taken. Preserve the target population and its weights. To bound the mean gain from 1 over 0, first bound that difference for each case.

* Where action 1 was taken, subtract the possible outcome under 0 from `y`. The gain lies in `[y − H, y − L]`.
* Where action 0 was taken, subtract `y` from the possible outcome under 1. The gain lies in `[L − y, H − y]`.

Average the lower ends and the upper ends separately. If those are the only restrictions, both limits are attainable. Set each missing outcome to the endpoint giving the corresponding limit. If outcomes are linked, impose the links before claiming attainability. Keep cases with neither outcome recorded at `[L − H, H − L]` when both are defined and only their range is known. To use a sample for a population claim, account for selection and sampling uncertainty. A bound wholly on one side of the decision threshold can suffice without a point estimate. [Manski, 1990, pp. 319–321](https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf).

**What if the action changes who finishes?** Take two courses A and B for the same starting population. Suppose success can be assessed only on completion. Use the shares that would finish under each course, a and b, and the shares that would finish successfully, s and t. All four are fractions of the starting population. Establish them on intervention grounds. Rates among those who happened to choose each course may differ from these rates.

What can we say about the gain in success rate from A over B among cases that would finish either way? Let h be the share of those cases. Because the union has share `a + b − h` at most one, and the intersection fits inside each group,

`max(0, a + b − 1) ≤ h ≤ min(a,b).`

If `min(a,b) = 0`, the comparison group has zero share and no success rate can be formed. Stop here if no positive h is possible. If both zero and positive shares fit, the comparison is conditional on a positive share. For each possible positive h, at most `a − h` of the successes under A can fall outside that group. At most all s and at most h can fall inside it. Thus the success rate there under A lies between

`max(0, s − (a − h))/h` and `min(s,h)/h`.

Use b and t in place of a and s for B. For the lower bound on the gain subtract B’s upper rate from A’s lower rate at the **same h**. Reverse the choices for the upper bound. The lower rates cannot decrease as h grows, since each has the form `max(0, 1 − (a − s)/h)`. The upper rates cannot increase. The widest bounds therefore occur at the smallest admissible positive h if there is one. If admissible positive shares have no smallest member, take the limits as h decreases to their infimum through admissible values. That infimum can be zero.

With only these margins and freely assignable probability mass, every such h and both bounds at it are attainable. Place shares `h, a − h, b − h, 1 − a − b + h` in the four completion groups. Allocate each course’s successes first inside or first outside the intersection as required. The two allocations can overlap freely. For equally weighted finite cases use counts and whole cases. Further connections between the outcomes or known memberships can narrow the range. Apply sampling uncertainty separately (§5.1).

**Can the evidence settle the claim?** Hold fixed the laws supplied by the observations and experiments and every justified assumption. First establish that at least one model fits. If none does, resolve the conflict in the premises. Is the target defined in every compatible model? If it is undefined in some, identify the missing condition or agree a question that applies throughout. For a defined target, try to construct two permitted models that agree on these laws and differ on the target. One such pair defeats identification. More observations of the very same laws cannot separate them. To establish point identification, show that the target has the same value in every compatible model. For a threshold, ask whether compatible answers could fall on opposite sides, including equality on the side specified by the rule (§5.2).

For a supplied causal model, [derive the consequence by replacing the selected mechanisms](58-c-28-mr---derive-an-intervention-consequence-by-mechanism-re.md#c28mr43---construct-the-modified-model). Keep the other mechanisms and joint input law. Solve the relations needed by the query and [compare the alternatives within each account](58-c-28-mr---derive-an-intervention-consequence-by-mechanism-re.md#c28mr45---calculate-the-consequence-under-the-retained-conditions). An observed output can rule out inputs that could not produce it under the procedure in use at the time. Even when all inputs remain possible, their relative support can change. With prior weights and a probability model for the observation, update those weights by the likelihoods (C.28.MR §5.1). Forcing the output changes how it is produced. To learn about an earlier input from a later observation, follow the possible inputs through the actual intervention and recording steps (C.26.1 §4.4). See §5.2 and [F.0.2:5.5][fpf-f0-2-5-5-ref] for the use of that distinction when comparing explanations.

#### C.28:4.5 - Counterfactual sampling realizability

Use this result to answer whether a declared target distribution can be sampled under current constraints. Unpack one required draw. Match its outcomes to units, assignments and any earlier history they must share. Compare these demands with the permitted operations and accessible histories. For a proposed way of drawing, follow the assignments and any selection of cases through to the joint distribution they produce. Show why it agrees with the target under the stated assumptions. A conflict can defeat one procedure. Check the other permitted constructions before ruling out sampling itself. [Raghavan and Bareinboim, 2025, Definition 3.4 and Theorem 3.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/e59c4efcaed615db8911fecb84c1d51b-Paper-Conference.pdf) give a construction-or-failure decision for their graph and available-action setting. The result is prospective: it does not say that sampling was planned, performed, or yielded data.

**Can we obtain the draw by intervening after the ordinary choice is formed?** Start with the variables the draw must report. For each, find which earlier values have to come from the same unit. At a decision, separate what the ordinary mechanism would propose from the action that takes effect (§4.10). Can you select a unit under the target conditions, read its proposal before it acts and set the action that the proposed rule calls for? Check what the read or override could change, including which later operations would receive the original proposal or the replacement.

For instance, to draw the pair consisting of the ordinary proposal and the outcome under its reversal (§4.10.1), take a unit from the target population. Read its binary proposal without disturbing the relevant mechanisms, reverse it before execution and observe the outcome. If the read preserves the proposal and the unit responds as it would to that replacement, each unit supplies exactly the requested pair. Sampling units with their target probabilities and keeping every such pair therefore gives the target law. For a sequence, establish the initial distribution and check the next draw conditional on each history that can occur. Matching those conditional laws preserves the distribution of the extended histories, step by step. Recording an extra variable for later analysis need not make it available to the chooser.

This does not give the two outcomes under opposite assignments on the same unit. To challenge a proposed sampling procedure, try two accounts that disagree on the target. Do they give the same law for everything available at the start? On every history the procedure can reach, do they give the same conditional law for the next observation given that history and the chosen operation? If so, a rule using just that information and its own independent random draws produces the same law of histories in both accounts, step by step. It cannot return the different target laws required in the two accounts. To exclude **all** procedures on that basis, check the agreement for every permitted history and operation, including any way of selecting units, reading proposals or changing assignments. Otherwise look for a distinguishing operation or leave feasibility open.

```text
CounterfactualSamplingRealizabilityResult:
  causalUseQuestionRef: CausalUseQuestionRef
  targetCounterfactualDistributionRef
  targetCausalityLadderRung: counterfactualComparisonRung
  modelOrDiagramRefs?
  sameUnitConflictCheck
  ancestorRegimeConflictCheck
  physicalConstraintRefs
  ethicalConstraintRefs
  operationalConstraintRefs
  unitHistoryAvailabilityRef?
  decisionMethodRef
  decisionDerivationRef?
  positiveSamplingConstructionRef?  # required when realizable

  obstructionOrFailureWitnessRef?   # required when nonrealizable
  status: realizable | nonrealizable | unclear
  supportedUse
  unsupportedUse
```

A `realizable` result cites the sampling construction that the decision Method accepts for the exact target and constraints. A `nonrealizable` result exposes the obstruction or failure witness. `unclear` names what remains unresolved. Bounds on a counterfactual probability belong to the identification result at :4.4; they constrain what can be inferred about that probability, while this result asks how draws from the target distribution can be obtained. “Realized counterfactual sampling” never means observing incompatible outcomes for one unit in one realized world.

If the team plans to draw samples, use a separate A.15.2 WorkPlan. For a claim of sampling Work, establish each actual performer's A.13 basis and the dated occurrence under A.15.1. A run record can identify the sampling system, protocol and output even when the operator's name is unknown. Use F.6 when the claim relies on a precise assignment. If the samples are used as evidence, cite the resulting data through an A.10 evidence path. Actual sampling support requires both the dated Work and resulting data or evidence ref; neither `realizable` nor a WorkPlan can stand in for them. Identification from those data, when claimed, is another `CausalIdentificationResult`.

#### C.28:4.6 - Applied profiles

**Target trial.** The [TARGET Statement, 2025](https://www.bmj.com/content/390/bmj-2025-087179) supplies reporting guidance for an observational study explicitly emulating a target trial. Use it for the protocol-to-data account below, with causal validity checked separately.

```text
TargetTrialProtocolRecord:
  causalUseQuestionRef: CausalUseQuestionRef
  targetPopulationRef
  eligibilityCriteriaRef
  treatmentStrategyRefs
  assignmentProcedureRef?
  timeZeroRef
  followUpWindowRef
  outcomeMeasureRef
  potentialOutcomeContrastRef?: PotentialOutcomeContrastRef
  causalEstimandRef: CausalEstimandRef
  analysisPlanRef
```

An observational emulation keeps the protocol and its mapping to available data as separate results:

```text
TargetTrialMappingResult:
  causalUseQuestionRef: CausalUseQuestionRef
  targetTrialProtocolRef
  observationalDataSourceRef
  eligibilityCriteriaMappingRef
  treatmentStrategyMappingRefs
  assignmentAndTimeZeroMappingRef
  followUpWindowMappingRef
  outcomeMeasureMappingRef
  identifyingAssumptionRefs
  protocolToDataGapAccountRef
  residualConfoundingAssessmentRef
  sensitivityMappingRefs
  supportedUse
  unsupportedUse
  reopenCondition
```

Every mapping field identifies the mapping. `protocolToDataGapAccountRef` points to one account that lists the observed gaps or states that none was found within the declared source and window. The residual-confounding and sensitivity fields remain present even when their bounded result is favourable. Reporting completeness is not a risk-of-bias, identification, or estimate verdict.

For each condition in the target protocol, establish what the records actually reveal and at what time. Which assigned strategies remain indistinguishable in those records? Could eligibility or measurement depend on receiving the strategy or staying under observation? Trace any mismatch to the comparison it changes. Revise the mapping, restrict the conclusion or obtain what is missing (§5.3).

**Estimation.**

```text
CausalEstimateResult:
  causalEstimandRef: CausalEstimandRef
  identificationResultRef?: CausalIdentificationResultRef
  designBasedIdentificationResultRef?
  dataRef
  estimatorMethodRef
  diagnosticRefs?
  uncertaintyResultRef
  sensitivityAnalysisRef?
  estimationConsistencyResultRef?  # when consistency is a live support condition
  methodSpecificDetailRefs?        # only for the selected estimator family
  supportedUse
  unsupportedUse
```

At least one identification or explicit design-based basis is required before the estimate supports a causal use. Use `methodSpecificDetailRefs` for the choices the estimator relies on, including the orthogonal score, nuisance models and cross-fitting when required by the chosen [DML Method](https://academic.oup.com/ectj/article/21/1/C1/5056401). `estimationConsistencyResultRef` points to the consistency result defined by the selected estimation Method or its direct evaluation pattern.

**Counterfactual fairness.** Before D.5 uses a counterfactual-fairness support result, its C.28 components cite the identification result and the extra assumptions needed to connect the available data to that counterfactual question. When the fairness conclusion depends on an estimate, they also cite the estimate and its `estimationConsistencyResultRef`. If the required grounds are missing, return `bounded` for a supported narrower claim or `unsupported` for the failed justification. If their adequacy remains open, use `undecided` (§4.9). More data, even an unlimited amount of the same data, does not repair missing counterfactual identification or an inconsistent estimator. Associative or interventional fairness claims use their own rung and do not inherit this stronger branch by label.

When the study design supplies the grounds for identification, check whether the estimator still compares the assigned groups under the stated treatment of missing outcomes. Give its uncertainty on the scale and over the follow-up used in the claim (§5.3).

**Transport.** For the first-moment population-measure problem under covariate shift, use [Boughdiri, Berenfeld, Josse and Scornet, *A Unified Framework for the Transportability of Population-Level Causal Measures*, 2025, §§2–4](https://proceedings.neurips.cc/paper_files/paper/2025/hash/795679e4056817ee71d37680939e980f-Abstract-Conference.html) with its internal trial-validity, overlap and selected exchangeability conditions. Other endpoint changes need their own identifying result.

```text
CausalTransportabilityResult:
  causalUseQuestionRef: CausalUseQuestionRef
  sourcePopulationRef?
  targetPopulationRef?
  sourceDomainRef?
  targetDomainRef?
  sourceEnvironmentRef?
  targetEnvironmentRef?
  sourceDataGeneratingRegimeRef?
  targetDataGeneratingRegimeRef?
  selectionAssumptionRefs?
  domainShiftAssumptionRefs?
  sourceWindowRef?
  targetWindowRef?
  overlapEvidenceRef?
  transportComparatorOrFormulaRef
  semanticBridgeRef?          # only when interpretation differs
  supportedUse
  unsupportedUse
  unresolvedAssumptionRefs?
```

Compare how cases enter, how work is assigned and done, and how outcomes are recorded in each setting. Include cases that can enter only one setting. For a proposed use, follow the arrangements planned for it. Identify every endpoint dimension that differs in the current claim. Could the same action face a different load, or the same outcome be recorded differently? Locate the estimates, comparisons or other steps that rely on the old conditions. Population, domain, environment, data-generating regime, and semantic scheme answer different questions. A shared label does not establish transportability; a semantic Bridge is added only when its F.9 relation independently obtains.

**Off-policy evaluation.** Follow the new policy from the target starting conditions. Can the logs support its actions at the histories it could reach? At each choice check comparability, support for the proposed actions, their effect on the next observations and transfer to the target. Where coverage ends, use a justified model, give bounds or leave that part open.

```text
OffPolicyCausalEvaluationResult:
  causalUseQuestionRef: CausalUseQuestionRef
  evaluationPolicyRef
  behaviorPolicyRef
  sequentialHorizonRef?
  unitHistoryConditioningRef?
  confoundingAssumptionRefs?
  overlapOrSupportCheckRef
  policyTransportabilityResultRef?
  estimatorRef?
  uncertaintyResultRef?
  supportedUse
  unsupportedUse
  reopenCondition
```

**Causal representation.** Use this record only when variables are learned, selected, or abstracted rather than supplied by the domain:

```text
CausalVariableRepresentationRecord:
  causalUseQuestionRef: CausalUseQuestionRef
  sourceRepresentationRef
  selectionOrAbstractionMethodRef
  representationAssumptionRefs
  interventionValidityResultRef
  invarianceResultRefs?
  abstractionFidelityResultRef?
  counterfactualQueryPreservationResultRef?
  uncertaintyResultRef?
  shiftLimitRefs?
  supportedUse
  unsupportedUse
  reopenCondition
```

When the outcome is an aggregate, establish how its constituents contribute to the outcome the question asks about. When the intervention itself is specified on an aggregate, establish which changes to its constituents count as implementing it. Follow the permitted implementations to the requested outcome under the retained mechanisms. If their answers differ, identify the intended implementation, justify the distribution over implementations, or give the supported range. If every permitted implementation meets the required threshold, that bound can answer the question. State the interventions and queries for which the representation preserves the required conclusion.

To challenge an abstraction, keep the proposed representation fixed. Find what the representation treats alike. Work back through its construction to the observations, possible states or ways of intervening that it combines. Test which hidden differences can alter an admissible intervention, the response along a later path or the answer at a longer horizon. Recover that difference or limit the representation to the questions it preserves (§5.3).

#### C.28:4.7 - Graph and calculus names

Use C.28.CM when the causal relations, material alternatives or observing process still need to be modeled. It supplies a model with explicit premises and a useful consequence or unresolved distinction. Use C.28.MR for a required intervention derivation in a supplied model. These contributions return to the support question here; constructing a graph does not establish its empirical adequacy.

Use specialist names only when the result depends on them. For a counterfactual graphical-model derivation, use the conditions and calculus in [Correa and Bareinboim, 2025](https://proceedings.mlr.press/v267/correa25a.html) and cite the derivation used:


```text
CausalGraphRepresentationKind =
  causalDirectedAcyclicGraphRepresentation |
  acyclicDirectedMixedGraphRepresentation |
  singleWorldInterventionGraphRepresentation |
  structuralCausalModelTwinNetworkRepresentation |
  ancestralMultiWorldNetworkRepresentation |
  counterfactualGraphicalModelRepresentation

GraphSeparationCriterionKind =
  dSeparationCriterion |
  mSeparationCriterion |
  singleWorldInterventionGraphSeparationCriterion |
  ancestralMultiWorldNetworkSeparationCriterion |
  counterfactualGraphSeparationCriterion

CausalInferenceCalculusKind =
  doCalculus |
  ctfCalculus |
  potentialOutcomeCalculus |
  gFormulaCalculus
```

These values classify the formal support form. References point to the model, diagram, derivation, assumptions, or proof. A graph-class label is not a proof and does not replace the plain statement of what was identified or bounded.

#### C.28:4.8 - Causal evidence design and Work

When evidence work is due or worth considering, use `CausalUseEvidenceDesignRecord` if the design needs a separate reference:

```text
CausalUseEvidenceDesignRecord:
  causalUseQuestionRef: CausalUseQuestionRef
  targetCausalityLadderRung
  causalEstimandRef?
  interventionOrProtocolRef?
  plannedDataRegimeRefs?
  identificationQuestionRef?
  estimationQuestionRef?
  samplingRealizabilityQuestionRef?
  transportQuestionRef?
  targetTrialMappingResultRef?
  offPolicyCausalEvaluationResultRef?
  causalVariableRepresentationRecordRef?
  causalEvidenceMethodDescriptionRefs?
  causalEvidenceWorkPlanRef?
  realizedCausalEvidenceWorkRefs?
  workAttributionResultRefs?
  evidencePathRefs?
  modelAssumptionRefs?
  simulationValidationRef?
  decisionThresholdAffected?: yes | no | unclear
  evidenceValueOrProbeWorthinessRef?
  costOrRiskRef?
  supportedUseIfSuccessful
  unsupportedUseWithoutFurtherEvidence
```

The three optional specialist refs are included only when an existing target-trial mapping, off-policy evaluation, or causal-variable representation result shows what additional evidence could change the support boundary. Before execution, cite a MethodDescription or WorkPlan only when used. An observation can be adequately documented even when the observer is unnamed. Check the conditions of production, interpretation and timing against the question. To report a new observation, obtain it. To report a named observer's contribution, establish what that observer did. When the question requires independent observations, trace how each was obtained. Count each shared observation once (§5.3). For an explicit Work claim, establish each actual performer's A.13 basis and cite the dated occurrence under A.15.1. Use F.6 for attribution through a precise assignment. If performed counterfactual sampling is used as evidence, also cite the resulting sample or data through `evidencePathRefs`; Work without output data and data without its Work and provenance path each remain incomplete for that claim. Do not copy performer-kind, assignment, or occurrence mechanics into this record unless one of those facts changes causal validity, safety, authorization, or supported use.

Follow the competing explanations to the question that still matters. Where they give different answers, what difference could reach the observer in time? [Try the proposed investigation in each account](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past), including the way the result is selected and reported. If no single test settles the question on every outcome, could a choice of further tests based on earlier findings do so? Could [obtaining the evidence itself change that difference](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer)? Establish separately what the participant knew, how it entered the choice and what would have happened otherwise (§5.1). When both help and an investigation are due, [choose their order while both are possible](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie42---when-would-we-lose-a-way-to-act-or-to-find-out). If acting could erase evidence, decide how to act and what to preserve together (C.28.IE §§4.3–4.5). If several studies share the same uncertainty, use [RMP.12 §4.2](../../dpfs/rmp/33-rmp-12---design-studies-that-can-challenge-one-another.md#rmp1242---choose-what-to-share-and-what-to-change) to decide what to vary and what to keep comparable. Additional evidence is worth planning only when it can change a material causal statement or downstream decision enough to justify cost, risk and delay, or when the commission or a governing rule requires it.

#### C.28:4.9 - Support is not authority

`CausalUseSupportResult.verdict` has four values:

- `supported`: the named causal statement or evidential reliance is supported under the stated limits;
- `bounded`: only the narrower statement or reliance is supported;
- `unsupported`: an established gap or conflict defeats the proposed justification. This can leave the effect itself open.
- `undecided`: whether the grounds suffice is still open. State what remains to be settled.

For `undecided`, consider seeking evidence, abstaining or using a non-causal result. For a decision, trace any finding you can support to its proposed use. Check what that use needs beyond the finding, which rules apply and who can act. Even “report association only” leaves open whether to publish, choose or deploy and who may do so.

#### C.28:4.10 - Causal action policy class

**Which rule can we assess? Which can we run?** Identify the decisions, horizon, ordinary mechanism and information available at each choice. Compare specific rules or an admissible family. When recording `CausalActionPolicyClass` distinguish the rule that produced the data from the one being evaluated. Omit the field if it changes no support, comparison or decision. `unknown` leaves classification open.

In causal order let `X°` be the action the ordinary mechanism would select at the current step. The allowed prior information Z excludes descendants of this and later actions. Following Maiti and Bareinboim, [*Sequential Causal Games*](https://causalai.net/r145.pdf#page=5), Definitions 2.3, 2.5, 2.7–2.8:

* `naturalBehaviorPolicy` follows the ordinary mechanism.
* `interventionalPolicy` replaces it with `X = g(Z)`, possibly randomized.
* `counterfactualPolicy` may observe X° and use `X = g(Z, X°)`.
* `mixedPolicy` makes both natural and interventional alternatives available.

The union in Definition 2.8 specifies available alternatives. For an actual mixture give the components, when each choice is made and the law of selection. Choosing **by the value** of X° can require the wider counterfactual family, which also contains the identity and rules ignoring X°. Give the simplest adequate classification and any further restrictions. See §5.4 for the actions each rule selects.

##### C.28:4.10.1 - What would reversing every choice achieve?

Consider **one binary choice** at fixed Z with no interference between jobs. For each case let N = X° and let Y₀, Y₁ be outcomes under the two actions. Use one target population, outcome, horizon and subsequent regime. Each action must be possible. Its consequences for that case must be the same however it was assigned. Include any effects of interrupting the work or delaying a decision when checking that condition.

Use the ordinary mean n = E[Y_N] and the two intervention means m₀ = E[Y₀], m₁ = E[Y₁]. Obtain each on its own grounds (:4.4–:4.6). The mean among those who chose 0 can differ from the mean if everyone used 0.

**Following and reversing cover both actions once in every case.** Hence

`Y_N + Y_(1−N) = Y₀ + Y₁`, so `E[Y_(1−N)] = m₀ + m₁ − n`.

These are all four deterministic rules using N alone. Independent mixing averages their values. For a larger-is-better outcome, reversing beats both fixed choices and following exactly when n is below the smaller fixed mean. Its gain over the best of those three then equals `min(m₀,m₁) − n`. Compare that gain with the cost of acting on N. If Z varies, apply the comparison within supported strata before averaging a rule that uses Z.

**What can you infer and what can you run?** The three means give the mean outcome of reversal without revealing individual proposals. Carry estimation uncertainty through the subtraction. The averages generally leave open which jobs would do better. Try varying the outcomes of the other action among jobs with the same proposal while keeping their weighted total fixed. This preserves both fixed means and the mean from following the proposal. If admissible variations change who gains, the means cannot settle that question. To use the rule you need the proposal for each job *before* acting (C.28.MR:4.3).

If you request a proposal, call the reply R. Even an unchanged reply can take time to obtain and leave less time for action. To assess reversing R, use the mean when following R and both fixed-action means under the same request. Reuse earlier means where they still apply. For the case-by-case argument, the reply for each job must be the same under both following and reversing. Obtain it before the rule can affect it, checking for earlier clues, or establish why it would stay the same. The same argument applies: following and reversing R cover both actions once per case. If the rule could change the reply, the two rules might select the same action for that job. In that case, or if assignment affects the outcome beyond which action is taken, compare the actual procedures ([C.28.CM:4.6.2](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer)).

If reversal is worth considering, compare the cost and effect of obtaining each proposal in time with the benefit attainable under the actual procedure (§5.4).

##### C.28:4.10.2 - Which changes to a choice rule can the totals settle?

**When can we evaluate a switch without recording individual choices?** Take one choice among K actions (K > 1) under the conditions of §4.10.1. For each job, the proposal must be the same whether we follow it or switch. Let n be the mean when following it and mₐ the mean if everyone took action a. Use the same conditions for all these means, including any request for a proposal. For each job, sum the outcomes under all K actions and subtract the outcome under its proposal. This leaves the sum for the K − 1 other actions. Give each of them the same chance on this job, drawing independently of their outcomes. The expected outcome for that job is their average. Averaging over jobs gives `(Σ mₐ − n)/(K − 1)`. This also works when several actions could succeed. Carrying out this rule still requires knowing which action to exclude.

For a different draw based on the same proposal, multiply the outcome under each action on a job by the chance of choosing that action there. Sum these products and average over jobs. Could the higher outcomes belong to actions the rule would seldom choose for those jobs? Vary the outcomes within the known constraints. If two admissible assignments preserve the totals but change the weighted average, the totals leave the answer open. The bounds below use this reasoning both for fixed choices and for draws conditional on the proposal.

**Which rules can we always evaluate from these means alone?** Before collecting any further data, write down the chances of choosing each action for each proposal. Keep the conditions above. The chances can depend on the proposal, and the draw must be independent of the potential outcomes given the proposal. Take one column per action a. When a was **not** proposed, is the chance of using it the same for every other proposal? If so in every column, the K fixed-action means and the mean from following suffice.

* Call that common chance in column a `cₐ`. Each row sums to one, so the chance of taking the proposed action i is `cᵢ + d`, where `d = 1 − Σ cₐ` is the same for every proposal. For each job the expected outcome is the sum of `cₐ` times its outcome under a, plus d times its outcome under the proposal. Thus the population mean is `Σ cₐ mₐ + d n`. The coefficient d may be negative.
* To see why the column condition matters, let two different proposals other than a give a different chance of choosing a. Take equal positive shares of jobs with those proposals. Let just one share succeed under a. Exchange the two shares’ outcomes under a, leaving all else fixed. This preserves each fixed-action mean and the mean from following. It changes the mean under the proposed rule by the exchanged share times the difference in chances, up to sign.

Thus the condition is also necessary for a guarantee across all populations admitting arbitrary proposal shares and binary outcomes, even if we know the shares. For a particular population, empty groups, extreme totals or linked outcomes may settle more. When comparing two rules, run the same test on **differences** in their chances. Each row then sums to zero, so use `d = −Σ cₐ`. The difference can be determined even when neither mean is.

To design **one** rule we can evaluate, use its actual chances again. When d is nonnegative, follow with probability d and assign each fixed action a with probability `cₐ`. When `d = −b < 0`, each `cₐ` is at least b because `cₐ − b` is a probability. With probability `(K − 1)b` switch uniformly among the other actions. Assign each fixed action a with the remaining weights `cₐ − b`. These weights sum to `1 − (K − 1)b`, and the switch restores b to each action except the proposal. Check whether the resulting procedure is permitted and what information it needs to run (§5.4).

**Bound the gain of one rule g over another h.** Keep the single-choice conditions above. Use one way of obtaining the proposal throughout. Take the ordinary choice N or the reply R under one specified request, available before the choice of rule can influence it. Use that same procedure for the proposal shares, the means n and mₐ and the gains Δ below. Equal frequencies of N and R can conceal different outcomes from following them ([C.28.CM §5.3](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm53---separate-ai-assistance-from-assignment-and-selection)). For binary success, let pᵢ be the share proposing i and dᵢ the share proposing i **and** succeeding when that proposal is followed, both out of all jobs. Picture one row per proposal i and one column per action a. For equal weights, count jobs in row i that would succeed under a and divide by the number of jobs in the whole population. Enter that fraction in the cell. For unequal weights use the corresponding joint share. Its capacity is pᵢ. Each column totals mₐ and its diagonal cell is dₐ.

Use shares throughout. For B equally weighted jobs, convert the shares to whole-job counts. The proposal groups have sizes Bpᵢ summing to B. In column a the capacity outside the diagonal is B(1 − pₐ). A job can succeed under several actions or none, so the cells of a row need not sum to its group size. Keep the coefficients below unchanged, allocate whole jobs and divide the final difference by B. For probabilities only the stated margins constrain allocations. For fixed unequal job weights use the whole-job calculation below.

1. In column a subtract the chance of choosing a under h from the chance under g for each proposal row. Use that signed difference as the row coefficient. Under deterministic rules the coefficient is +1 if only g sends the row to a, −1 if only h does and 0 otherwise. For draws, keep the independence condition above. Multiplying each cell by its coefficient and summing over rows and columns gives the difference in expected success rates.
2. Count the diagonal with its coefficient. The remaining success share `mₐ − dₐ` must lie between 0 and `1 − pₐ`. Also check `0 ≤ dₐ ≤ pₐ` and that the pᵢ form a distribution. If n is given, check that the dᵢ sum to n. Resolve inconsistent inputs before using the bounds.
3. To maximize the difference, allocate the remaining successes by decreasing coefficient outside the diagonal, filling each row up to its capacity before starting the next. Under deterministic rules the order is +1, 0, −1. Reverse the order to minimize. Sum the contributions across actions.

Moving an equal share of successes from a lower coefficient to a higher one with space left increases the sum by that share times the difference in coefficients. Within a tie it preserves the sum. Any allocation can thus be brought to the stated order without reducing its value. Both limits are attainable given only these constraints. Within each row the same jobs can succeed under several actions, so successful subsets for different columns can overlap freely. Additional restrictions such as exactly one workable route can couple columns. Then the limits still enclose the answer but may be loose.

**When do the totals settle the difference exactly?** For probabilities or equally weighted jobs, ignore empty rows and the known diagonal in each column. A zero residual, a full residual capacity or equal coefficients on the remaining rows fixes its contribution. Otherwise take one job from each of two rows with different coefficients. Give one a success and the other a failure under this action. Both are available, so the rest fits. Exchange their outcomes. All supplied totals stay fixed and the difference changes. For probabilities exchange two equal positive shares small enough to fit both rows and the available success and failure masses. Given only these margins, one such column keeps the answer open.

For two given deterministic rules, accumulate the off-diagonal + and − capacities in one pass over rows. Each differing row adds to at most two columns. The remainder of `1 − pₐ` has coefficient zero. This takes linear work and space in K for indexed actions. If the limits straddle the decision threshold, look for a row whose allocation differs between the extremes in a column that affects the comparison. Can we establish the effect of assigning that action there? For a guaranteed distinction look for a feasible observation with no possible report in common under those two accounts. If the reports can coincide, could some results still rule one account out? Could the accounts give different chances to a report, and would that change what we do ([C.28.CM §4.6](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm46---challenge-the-consequence-with-available-evidence))? Distinguishing one pair can still leave other accounts open (§5.4).

**What will let someone else compare rules?** If the effects are established, keep the gain Δ(i,a) over following the proposal under that same procedure from changing just proposal group i to action a. Include the group share in each gain. Set Δ(i,i) = 0. For deterministic rules `gain(g,h) = Σᵢ (Δ(i,g(i)) − Δ(i,h(i)))`. For draws, sum each Δ(i,a) times the difference in the two chances of choosing a on proposal i. Groups partition the jobs. If the recipient can ask about any such rule, each single change can itself be requested. The answers must then allow recovery of every Δ. Bounds on them can share a constraint. Optimize the difference jointly as above.

**Which proposals must the agent choosing the action be able to tell apart?** Suppose a message about the proposal is all they can use to choose the action directly. For one permitted deterministic rule, group the possible proposals by the action required. If any permitted deterministic rule can be chosen independently of the proposal after the message, split each group wherever one such rule prescribes different actions. Stop when every permitted rule gives one action per group. Reporting the group suffices if the sender can identify it and the recipient learns the rule in time. Merge any two final groups and some rule would require different actions on the same report. When the rule itself can tell the recipient something about the proposal, compare only combinations that can actually occur ([A.15.7 §4.2](../07-cluster-a-v---constitutional-principles-of-the-kernel/22-a-15-7---situation-responsive-work-steering-and-next-action.md#a15742---run-the-seven-step-steering-method)).

**Would more detail improve the result?** Now suppose we can choose any action separately for each group in a proposed report. For each action sum its established gains Δ(i,a) over the proposals in one group. Choose an action with the greatest sum. Revealing the individual proposals would let us sum the separate maxima instead. The two values agree exactly when some action is best for every proposal in the group. Otherwise every common action loses on at least one and can gain on none. Thus even a report that preserves the best attainable result can prevent a particular switch. [Compare the gain with the cost of asking](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4344---compare-whole-continuations-from-the-starting-conditions). If the request or the new rule changes how proposals arise, [rebuild the comparison from that change](58-c-28-mr---derive-an-intervention-consequence-by-mechanism-re.md#c28mr43---construct-the-modified-model).

**Whole jobs of unequal weight.** Use one unit in which all job weights are positive integers. Use shares of **weight** throughout, with W the weight of all jobs. Check the consistency conditions in step 2 above and require Wpᵢ, Wdᵢ and Wmₐ all to be integers.

1. Fix which jobs belong to each proposal row. For this calculation its [attainable subtotals](61-c-29-1---mathematical-result-transfer.md#c2914412---which-contributions-could-have-made-up-the-reported-total) suffice. Check the row weighs Wpᵢ and can supply Wdᵢ from whole jobs.
2. In each column a allocate exactly W(mₐ − dₐ) outside the diagonal. If each remaining row covers every integer through its capacity, fill in the order of step 3 above. Otherwise [optimize the score at that weight](62-c-29-2---computational-formulation.md#c292431---when-does-capacity-tell-me-every-attainable-amount), using the row coefficients as scores per unit. An unattainable total rules out this composition.
3. Add the signed diagonal contributions and divide the summed limits by W. With only these constraints, the limits are sharp. Successes for different actions can overlap freely within each row. Equal limits settle the gain.

**What if we have the weights but lost the assignments?** The same assignment to proposal rows must work for **all** columns. On a short list, try placing jobs in rows within their capacities. Discard assignments that fail any check above. Take the least and greatest over the survivors. If none survive, check the margins and assumptions. For J jobs there are at most `K^J` assignments. First try the outer bounds allowing weights to split if you have grounds that the reports are consistent. Where they leave the choice open, can you trace the proposal on a job that would distinguish the rival assignments?

If whole jobs cannot be divided, a change in one column’s total can settle a question about another column. Compare assignments that still give different answers. Can they all accommodate the changed total with the same job weights in each row? Before asking about individual jobs, check whether any disagreement survives that constraint. A new trial can distinguish the assignments only to the extent that its result transfers to the jobs in question (§5.4).

#### C.28:4.11 - Neighbor selection

| Current issue | Use | C.28 contribution |
| --- | --- | --- |
| model or intervention question | `C.28.CM`, `C.28.MR` or `C.28.IE` | Build or challenge the account with CM. Given a model, derive consequences with MR. If the change could erase evidence needed later, plan both with IE. Return the result under its stated assumptions. |
| measurement or metric | `C.16` | causal support only when the measure is used causally |
| temporal trend or rate | `C.27` | Use C.28 for attribution or the effect of a change on the rate, whatever the proposed grounds. |
| evidence path and provenance | `A.10` | support-result and component refs |
| assurance | `B.3` | one possible basis for a separate bounded assurance result |
| local choice | `C.11` | question, support result, and policy class when needed |
| live-pool policy | `C.19` | causal data or policy support when needed |
| call plan | `C.24` | causal action-use field when planned calls serve a causal claim |
| bias or fairness audit | `D.5` | causal question, rung, estimand, support result, and the additional counterfactual-identification and estimation-consistency conditions when that branch is current |
| method dispatch | `G.5` | causal method-use classification and support refs |
| benchmark parity | `G.9` | rung, estimand, support-component, transport, and support-result parity |

#### C.28:4.13 - Give the strongest conclusion the evidence supports

Identify the recipient’s proposed use. Which part of the claim follows on the evidence under the stated assumptions? Keep its population, comparison, conditions and horizon. To narrow a claim, locate the first unsupported inference. What can the recipient establish using only the steps up to that point? Can a bound still settle the required choice (§4.4)? Check any separate obligation to estimate, explain or test. Give the ground that would reopen the stronger use (§5.5).

#### C.28:4.14 - Payoff check

Keep only fields that change the supported statement, block an overclaim, change evidence work or inform a decision. Prefer triage where it preserves those limits.

#### C.28:4.15 - Publication-unit boundary

When only wording inside one publication unit is unclear, use the publication and wording patterns. Open C.28 only when the wording is relied on causally.

#### C.28:4.16 - Find why a proposed causal claim could fail

Try to preserve the evidence while changing what the claim says would happen. Follow assignment and observation through the possible loss of a comparison (§4.3). For a specified effect, check identification and the support for any estimate separately (§§4.4, 4.6). When relying on a model or an earlier result, what carries its conclusion to the target? If the claim compares methods, do their questions, outcomes and windows support the same comparison? For a fairness claim establish which rung the judgement needs before drawing on the result (§4.6).

Distinguish an obstacle to the offered justification from evidence against the claim itself. Report the part that survives (§4.13). If two answers remain possible, what information could still discriminate between them, and by when could it be used (§§4.8–9, 5.5)?

### C.28:5 - Archetypal Grounding

**System.** Higher completion among recipients of X than other eligible users in the same period gives a group difference. With recipients alone use :4.16. Before relying on the difference for deployment, compare the proposed use with the study. Check who would get X instead of what alternative, how it would be delivered and what would count as completion. Check what warrants attributing the difference to X (§§4.4, 4.9).

**Counterfactual fairness.** For this claim after a policy change, recover the rung, estimand and extra identification assumptions. If using an estimate, check consistency too. Missing grounds reduce support even with more data. D.5 makes the audit judgement in `BiasAuditReport@Context`.

**Policy.** For a new rule evaluated on logs use :4.6 and :4.16. State the horizon, changed endpoints, estimate, uncertainty and limits on optimality. Whoever is authorised to choose can use C.11 to compare the alternatives (§4.9).

**Causal RL.** An online learner combines logs, interventions and a proposed counterfactual source. Can it obtain samples? Did it? What do they establish? Replay reward alone cannot settle optimality.

**Evidence Work.** A lab's `CounterfactualSamplingRealizabilityResult` gives its Method and construction. The WorkPlan still looks ahead. Apply :4.8 to dated Work, resulting samples and any relied-on assignment before claiming `realizedCounterfactualSamplingData`. Identification remains separate.

**Simulation.** Assumptions and validation may support rehearsal or sensitivity analysis only. See :0 for pure output reports.

**Transport.** Care environment and measurement can change for the same population. Give both environments and data-generating regimes, assumptions and transfer formula.

**Benchmark.** Comparing an observational predictor, intervention optimizer and counterfactual policy in G.9 can establish a comparison, leave only a narrower question answerable or require abstention after :4.16. Use G.5 if selection is also required.

#### C.28:5.1 - Who would finish under either course?

**Ordinary first result.** Suppose teams choosing method A completed more tasks than other teams. Report the association. Could task difficulty or prior capability explain both uptake and success? Find a design or evidence distinguishing those accounts before crediting A. Comparing teams that finished after method A with teams that finished without it could change who enters the comparison (§4.3).

**When could a warning change the work?** One choice is whether to make a forecast available during planning. Another is what to do on receiving it. An agent already expecting a warning may have changed the proposal. For the first question recover the work eligible before that expectation, including proposals later withdrawn. For the second, establish what still lay within the recipient’s power when the warning arrived. If a forecast may have prompted revision, keep the earlier proposal, the grounds for the forecast, what reached the chooser, their reasons and the revision when the question requires them. These can establish that the warning informed the choice. To establish its effect, derive or bound the outcome under the alternative procedure (§4.8).

**Can the apparent advantage reverse?** Suppose we know what each of two procedures A and B would achieve for a population of ten equally weighted jobs. Eight would finish under each. Seven would succeed under A and six under B. Of those that finish, A has the higher fraction of successes. What about the jobs that would finish either way?

At least six jobs belong to both groups (§4.4). Suppose exactly six do. A can put two successes outside the six and five inside. B can put all six successes inside. On those same six jobs A would then do worse by one success. At the opposite extreme A puts six successes inside and B only four. With no further constraints the difference in success rates within the common group ranges from a loss of one sixth to a gain of one third. A larger overlap cannot widen the bounds. If all eight finishers are the same, A gains one success in eight. Which grounds would let us use that last comparison?

**What supports the comparison?** For `treatment_effect_in_population_P`, a study using `AdjustmentSet_Z` records the data regime, adjustment argument and conditions for reconsidering confounding and overlap in `backdoor_adjustment_derivation_7` (§4.4).

**Ordinary effect case.** A randomized treatment study records `interventionWellDefinedOrConsistency=clear`, `temporalOrdering=clear`, `positivityOrOverlap=clear`, `interferenceOrSpillover=notApplicable`, `selectionCensoringOrMissingness=clear`, and `measurementErrorOrConstructShift=clear` for its declared target and window. The screen points to the trial and estimate results; it does not repeat them.

**Countercase.** An observational cohort has the right rung label and a plausible estimand, but records `exchangeabilityOrConfounding=liveThreat` and `positivityOrOverlap=liveThreat` because severity is unmeasured and one treatment region has no comparator. The claimed effect remains `unsupported` until a suitable design or new evidence closes those threats; a suitable bound can instead support a correspondingly bounded claim. “Observational data” was classified correctly; that label does not establish validity.

#### C.28:5.2 - Which change would separate the explanations?

**Replayable nonidentified case.** In a constructed binary treatment/outcome example, the observed law is `P(X=0,Y=0)=0.5` and `P(X=1,Y=1)=0.5`. Two models allowed by the stated assumptions reproduce that same law:

- Model M0 has an unobserved fair binary input U, `X=U` and `Y=U`. Replacing X by either constant leaves `P(Y=1)=0.5`, so the average intervention contrast is 0.
- Model M1 has the same U and `X=U`, but `Y=X`. Replacing X by 1 gives Y=1; replacing X by 0 gives Y=0, so that contrast is 1.

The two compatible models give different values of `E[Y|do(X=1)]-E[Y|do(X=0)]`. An exact value therefore cannot be identified in a class admitting both. More observations of that same joint law cannot settle which effect is correct.

For this stipulated population law with consistency and binary outcomes, every observed 0 under action 0 gives the interval `[0,1]`. So does every observed 1 under action 1. The mean gain therefore lies in `[0,1]`, with M0 and M1 attaining the endpoints. This rules out a negative mean effect but leaves open whether the mean improves by at least 0.25.

Set X to 1 throughout the same target population. M0 predicts a probability for Y = 1 of 0.5 and M1 predicts 1. Merely replacing X with an independent fair draw would leave the marginal probability of Y = 1 at 0.5 in both models. In that experiment, compare outcomes by assigned value. To establish what evidence we could obtain, check assignment, measurement and whether the intervention would preserve the other mechanisms (§§4.3–4.4).

**Replayable sensor case: observation and intervention.** Let `H` denote binary high load and `S` a binary alarm. Stipulate `P(H=1)=0.5`, `P(S=1|H=1)=0.9` and `P(S=1|H=0)=0.1`. Bayes' rule gives `P(H=1|S=1)=0.9` and `P(H=1|S=0)=0.1`. These are observational questions about the stated joint distribution.

For the query `P(H=1|do(S=0))`, additionally specify a structural model: H is determined by an exogenous random input; S is a noisy measurement of H with separate independent noise; S has no influence on H. Replacing the S mechanism by the constant zero preserves the H mechanism and its input distribution, giving `P(H=1|do(S=0))=0.5`. This derivation is an identified model-based result under those assumptions. The [corrected Pearl, Glymour and Jewell primer, p.55](https://bayes.cs.ucla.edu/PRIMER/mueller-edits-questions-pearl-etal-2016-primer-errata-pages-august2019.pdf) explains the mechanism-replacement operation.

If the alarm controls cooling, specify the intervention time and the subsequent load mechanism before answering a later-load question. [F.0.2:5.5][fpf-f0-2-5-5-ref] uses this distinction when comparing source theories for an explanation.

For the same past episode, conditioning on the alarm that actually sounded and then considering forced silence leaves a high-load probability of 0.9 under these mechanisms ([C.28.MR §5.1](58-c-28-mr---derive-an-intervention-consequence-by-mechanism-re.md#c28mr51---observing-an-alarm-and-forcing-its-output)). That comparison adds a condition about this episode to the question in §4.1.

#### C.28:5.3 - What do the records establish?

**Constructed target-trial mapping.** `HypertensionEmulationMap-2025` maps `HypertensionTargetTrial-1` to `ClinicRecords-2022-2024`: age and diagnosis fields implement eligibility; prescription records distinguish the two treatment strategies; the prescription date supplies assignment and time zero; encounter records map the twelve-month follow-up; and the recorded systolic-pressure field maps the outcome. `GapRecord-17` states that adherence after prescription is not observed, `ResidualConfoundingAssessment-17` retains unmeasured severity as a live threat, and `SensitivityMap-17` points to the negative-control and quantitative-bias analyses. The result supports construction and review of this emulation. It does not by itself establish identification, low bias, or a transportable effect; new severity or adherence data reopen it (§4.6).

**Constructed non-DML estimate.** A randomized trial cites `random_assignment_identification_4`, `trial_data_8`, `DifferenceInMeansMethod_2`, `standard_error_result_5`, and its attrition sensitivity check. It needs no orthogonal-score, nuisance-model, or cross-fitting fields. The estimate supports only the declared population, outcome, assignment, and follow-up window.

**Testing a proposed representation.** A staffing record gives the hours available each day. Move some hours from the early shift to the late one without changing the total. Can the early shift still carry out the proposed intervention? If the answer changes, retain the timing or restrict the claim to what holds across the permitted allocations (§4.6). Even when both shifts can act, follow the change through later work. If a later answer changes, a representation adequate for the first decision may still fail for the longer horizon. For performance under a policy establish identification and evidence for the target. Check the correspondence again for another site, measurement scheme or family of interventions.

An authenticated meter log can establish a reading when calibration, configuration and time match the question, even if the operator is unnamed. Two reports copied from that reading share one observation. Which additional fact would we need to attribute the reading to a named operator (§4.8)?

#### C.28:5.4 - Which change of policy can we evaluate and carry out?

| Class | What selects the action? | Example for X° = 0, 1 |
| --- | --- | --- |
| `naturalBehaviorPolicy` | The ordinary mechanism | Follow it → 0, 1 |
| `interventionalPolicy` | Replace it with `X = g(Z)`, possibly randomized | Always use 0 → 0, 0 |
| `counterfactualPolicy` | May observe X° and use `X = g(Z, X°)` | Reverse it (`1 - X°`) → 1, 0 |
| `mixedPolicy` | Both the natural and interventional alternatives are available | May follow the ordinary choice or use a specified replacement |

An independent fair coin might choose between following and always using 0. A choice based on the value of X° would require checking the rule against the distinctions in §4.10.

**Reversal (§4.10.1).** Two repair routes each work for half the jobs if always used. With ordinary routing a quarter succeed. Reversing would give three quarters. To achieve that rate in expectation, the dispatcher needs each ordinary proposal in time to send the job the other way. [C.28.CM §5.3](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm53---separate-ai-assistance-from-assignment-and-selection) illustrates how eliciting a proposal can change the answer. Stopping the work to ask could itself alter the outcome.

**Example. Why does the draw matter?** With three routes, suppose equal shares initially take each route, none succeed and always using any one route would succeed on a third of all jobs. Arrange the routes in a circle. Each job might succeed only on the next route, or only on the preceding one. The same totals allow moving everyone one place forward to succeed on all jobs or none. Yet switching uniformly to one of the other two gives one half for every compatible account. Assigning the next route within one known group and observing success or failure would separate the two proposed accounts under these exact outcomes. Other accounts may remain (§4.10.2).

In the rule that moves one place forward, route A gets probability one after one of the other proposals and zero after the other. That is the column that fails the test. With uniform switching every route gets probability one half whenever another is proposed. Here each `cₐ = 1/2` and `d = −1/2`. Subtracting half the ordinary mean from half the sum of the three fixed means recovers one half. Suppose the alternative rule instead gives equal chances to moving forward and to following the proposal. The gain of moving forward over this alternative would be half the unknown gain over following. In each column the two remaining groups have coefficients ½ and 0. Each can hold all the successes in that column. Filling the higher coefficient first gives a gain of ½ across the three columns, and filling the lower first gives zero. To compare two rules whose difference *is* determined, keep the same chance of moving forward in both and spend the remaining chance on following in one and on always using A in the other. With equal chances, the first minus the second gives `(n − m_A)/2 = −1/6` in both accounts.

**Unequal weights (§4.10.2).** Jobs weigh 1, 2, 3 and 4. The proposal groups A, B and C weigh 3, 3 and 4. Ordinary routing and fixed routes A and B have no successes. Fixed C succeeds on weight 1. Moving only group A to C gains 1/10 if A contains the first job and zero otherwise. Look for that job’s original proposal in the dispatch record. If it is still missing and the alternatives still matter, ask for evidence of what was proposed then.

* Change just the weight of successes under B to 1. Only the lightest job can supply either success. Its proposal cannot be B or C since all ordinary outcomes were failures. It must be A. The extra margin settles the gain without asking the dispatcher.
* Instead keep B at zero and let fixed C succeed on weight 3. Even knowing A contains the first two jobs leaves gains of both 3/10 and zero possible. The successes could be the first pair or the job weighing 3. Evidence of success or failure under C on any of those three would distinguish the accounts. A new trial supplies it only if its result transfers to that job.

To switch A to C the dispatcher need only know whether B was proposed. Both other proposals lead to C. To retain the option of following the original proposal too, distinguish A from C as well.

#### C.28:5.5 - How far can the conclusion travel?

**What could we report now (§4.13)?**

| Case | Plain bounded result |
| --- | --- |
| association only | “Association established. Effect open.” |
| temporal change only | “Change recorded. Cause open.” |
| non-causal simulation | “The simulator produced these traces.” |
| simulation used causally | “The validated model supports this conditional comparison. We have no field or intervention evidence from it.” |
| metric-only fairness | “Disparity measured. Causal fairness open.” |
| logged policy | “Evaluation covers these policies and overlap. Optimality open.” |
| cross-rung benchmark | “Trace each comparison to its question. State the grounds for carrying any part of the result across, and what remains open. Qualify parity or abstain.” |

**What would it take to defend the stronger claim (§4.16)?**

| Case | Result |
| --- | --- |
| “Users who received X improved, so X works.” | Comparable before and after observations permit within-group change. Comparing by receipt requires variation in receipt. Attribution also needs a warranted alternative. |
| “We changed X once, so the policy works everywhere.” | Separate the action, what followed and what would otherwise have happened. For transfer, follow each changed condition in the new setting to the inference that relied on the old one (§4.6). |
| “The simulator shows what would have happened.” | Exit to model reporting or supply the validation, assumptions and limits in :0 and :4.13. |
| “The trial was randomized, therefore the estimate is valid.” | What was assigned? Check the intended contrast, interference, attrition, measurement, adherence and analysis (§4.4). |
| “The observational estimand is identified.” | For `identified` give the expression or derivation, for `bounded` the bound, for `nonidentified` the obstruction or witness. |
| “The fairness metric improved, therefore the intervention is fair.” | Report the metric. For counterfactual fairness apply :4.6 before D.5. |
| “Logged replay says this policy is optimal.” | Follow the new rule to histories it could reach. Check what the logs support there (§4.6). Allow for confounding, transfer and uncertainty. Optimality still needs a comparison with the alternatives. |
| “Method A beats Method B causally.” | Compare rungs, estimands, support components, endpoints and windows in G.9. Apply :4.13 to mismatches. |

### C.28:6 - Bias-Annotation

Watch for causal words, proxies, graphs or labels standing in for grounds. Check traces claimed as observations, feasibility claimed as execution, data attributed to a run without a link, or one score hiding differences between comparisons.

Recover the question, support components, live threats, supported statement, unsupported statement, and reopen condition in the shortest form that remains replayable.

### C.28:7 - Conformance Checklist

1. The outcome, intervention or offered claim and the causal question it raises remain identifiable through to the supported answer and its limits.
2. Every reference required by the current use resolves to the exact question, target or result defined at :4.0; a sentence-level triage can finish without such references.
3. Data regime, identification, estimate, sampling realizability, performed sampling evidence, simulation, and transport remain distinct and may be combined.
4. Those using a causal-support result for a decision stay within its stated limits. They use the receiving pattern to check what else the decision needs and who may act (:4.9).
5. For identification (§4.4), give the identifying expression or derivation, the bound on possible values or the obstruction to identification, as applicable. For a narrower supported use (§4.9), state what the evidence supports and what remains open.
6. A causal estimate cites an identification or explicit design-based result. Method-family details appear only when that Method is selected.
7. Resolve each relevant threat from available grounds or restrict the affected conclusion (§4.3).
8. Non-causal simulator reporting and simulation-supported causal use take different routes at first entry.
9. A counterfactual sampling feasibility result gives its decision Method, any derivation, and the required construction or obstruction. For `unclear` state the gap. `realizable` alone claims no Work or data. Keep quantity bounds under identification.
10. Using performed counterfactual sampling as evidence requires independently admitted dated Work and the resulting data through A.10. Losing the data can leave evidence that the run took place.
11. Apply :4.8 to evidence design. Cite a MethodDescription or WorkPlan only if used. For Work, check the performers (A.13), occurrence (A.15.1) and any attribution through a precise assignment (F.6).
12. Transport identifies every changed population/domain/environment/data-generating-regime endpoint separately from semantic schemes.
13. A counterfactual-fairness escalation exposes its additional identification assumptions and, when an estimate is used, estimation consistency before D.5 consumes it.
14. For `CausalActionPolicyClass` preserve :4.10’s rule or family, reductions, mixtures and unknowns across uses. Omit unused fields. Check the information required to act separately from that required to evaluate.
15. Every specialist field changes support, a downstream decision basis, evidence work, or a reopen condition.
16. A target-trial mapping result identifies the observational source and every protocol-to-data mapping, gap, residual-confounding assessment, and sensitivity mapping needed for its bounded use.
17. Every retained specialist result that can independently change support can enter `CausalSupportComponentRefs`; when it shapes further evidence, the evidence-design record can cite the same result without copying it.
18. From the reported comparison, trace the cases included, how they reached each alternative and what was recorded (§§0.4, 4.3). Derive the ordinary finding and its limits from those facts and stated assumptions in the terms of the work. Identify any stronger step that needs a graph or another specialist result (§§4.4, 4.7).

### C.28:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Fill-all-cards default | Start with triage and add only the live profile. |
| Rung label as validity proof | Run the common threat screen and cite the results. |
| One support-basis enum | Keep data, identification, estimate, sampling, simulation, and transport separate. |
| Estimate creates identification | Require an identification or design-based result first. |
| Graph-only causality | Cite the model or diagram, assumptions, and replayable derivation or bound. |
| Feasibility as performed evidence | Keep the sampling-realizability result separate from a WorkPlan, dated Work, and resulting data. |
| Work or plan as data | Require the A.10 path to the resulting sample or data before claiming the empirical regime. |
| Simulation as realized evidence | Use `simulationResultRef` and state unsupported realized/interventional use. |
| Shared context label proves transport | Name exact causal endpoints, assumptions, and formula. |
| Support verdict authorizes action | Return the support result to the downstream decision pattern. |
| Specialist branch named but not consumable | Put its exact result ref in the common component contract and keep its assumptions, limits, uncertainty, and reopen condition with that result. |
| Ontology dossier as precision | Keep specialist refs behind the ordinary question, threat, and support statement. |

### C.28:9 - Consequences

A quick review may close with one sentence. Stronger uses pay for recovering the question, components, threats, limits and source window.

### C.28:10 - Rationale

Temporal change, a better metric, a persuasive graph or simulation may leave the effect open. Observations can suffice with a valid identification argument. Neither result decides who may act.


### C.28:11 - SoTA-Echoing

**Which question does the available model answer?** In §5.2, applying §4.4 to the observed alarm distribution gives `P(H=1 | S=0)=0.1`, while replacing the alarm mechanism gives `P(H=1 | do(S=0))=0.5` under the stipulated no-feedback model. Reusing the observational answer is cheaper but answers the wrong question when the user proposes to set the output. Mechanism replacement, as explained in [Pearl, Glymour and Jewell's corrected primer, p.55](https://bayes.cs.ucla.edu/PRIMER/mueller-edits-questions-pearl-etal-2016-primer-errata-pages-august2019.pdf), supplies the operation used in the second derivation.

Use the observation directly when it suffices. To derive an intervention result from a model, change how the selected output is produced and trace what now depends on it (C.28.MR). If the alarm starts cooling, this includes the later load.

**What supports a counterfactual-fairness conclusion?** The analysis by [Ma, Melnychuk, Frauen and Feuerriegel, 2026](https://proceedings.mlr.press/v323/ma26a.html) identifies two failures in counterfactual-fairness baselines: missing counterfactual-identifiability assumptions and inconsistent counterfactual estimation. Their analysis uses identification up to a measure-preserving indeterminacy and a compatible consistency condition. More of the same data does not generally supply either missing condition.

For disparity alone, stop at association. For the stronger guarantee :4.6 requires identification and, if estimating, consistency before D.5. Preserve the remedy's assumptions and scope. Reopen on changes to premises, estimator or fairness question.

**Can we use the ordinary choice?** [Stensrud, Laurendeau and Sarvet, Lemma 1](https://arxiv.org/pdf/2203.03020#page=9) recover a binary action mean within an ordinary choice group by removing the contribution of the other group. [Laurendeau, Sarvet and Stensrud](https://arxiv.org/abs/2404.11510) study what bounds on effects permit in choosing a regime. For the population contrast in :4.10.1 we sum before dividing, so even an empty group needs no conditional mean. For more actions :4.10.2 allocates the residual by the two rules' differences. This can spare collecting a full table, but does not supply missing intervention means or access to a proposal.

**How much interface is useful?** In :0.4 a short report preserves the question, grounds and limits. For several recipients, identifying shared components (:4.0–:4.2) can save repeated extraction of a proof, estimate or sampling construction. Reuse an adequate existing result. Revisit the form if it obscures a distinction or demands unused information.

### C.28:12 - Relations

- **C.28.CM** constructs and challenges causal models when the mechanism relations or material alternatives are still missing; the returned model retains its assumptions and evidential limits.
- **C.28.MR** derives an intervention consequence within a supplied causal model, with the replacement, retained conditions and solution needed by that query.
- **C.28.IE** finds how to act in time while keeping the evidence a later inquiry will need, or where those obligations conflict.

- `C.16` keeps measurements and scales; `C.27` keeps temporal-claim adequacy.
- `A.10` keeps evidence paths and provenance and may cite C.28 support components and result.
- `A.2.4` classifies how an episteme is used; it cannot promote simulation output or association into stronger causal evidence.
- `A.15` keeps Method, plan, Work, and attribution for interventions, target trials, and sampling.
- `B.3` may cite a C.28 result as one basis for a separate bounded assurance result.
- `C.11`, `C.19`, and `C.24` keep choice, pool treatment, and call planning and consume only the needed causal refs.
- `D.5` keeps bias/fairness audit and uses `BiasAuditReport@Context` when a causal fairness question is consequential or reusable.
- `G.5` keeps method dispatch; `G.9` keeps parity and benchmark conclusions; `G.11` keeps refresh planning.
- `C.26` is used only for a residual quantum-like modelling issue after ordinary causal explanations are tried.

#### C.28:12.1 - C.29 mathematical-lens relation

`C.29` may describe a mapping as abstraction-like, quotient-like, coarse-graining-like, simulation-like, or macro-model-like. It does not decide causal support. When intervention, policy, counterfactual, causal explanation, or causal decision use is current, apply C.28; otherwise record no causal-use claim or the blocker.

[fpf-f0-2-5-5-ref]: ../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/02-f-0-2---semantic-synthesis-across-source-ontologies.md#f0255---compare-causal-accounts-on-one-sensor-case

### C.28:End
