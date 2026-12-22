## C.11.CRC - Configuration-Relative Contribution Comparison

> **Tech name:** `ConfigurationRelativeContributionComparison`
>
> **Plain name:** compare what this finite change adds to the current configuration
>
> **Type:** C-pattern
>
> **Status:** Stable
>
> **Use:** construct a finite contribution comparison for a named choice, design or control question

### C.11.CRC:0 - Use This When

Use this pattern when a proposed finite change is being justified by “what it adds,” but its contribution has not been compared with the current configuration under the conditions that matter to the receiving decision. The change may add, replace or remove something; it may also acquire information before a later commitment.

**First useful result.** Tell the decision maker what would change with the proposal over the period they care about, compared with continuing without it. Include who gains or loses, the resources needed and any later choice it opens or closes. State which findings are estimates and what would change the comparison. This account is a `C.2.1` episteme. It supplies a premise for a choice (C.11), for planning later actions (C.43), or for the receiving design Method.

**Cheap exit.** If an existing domain calculation or `A.19`/`C.11` account already states the same finite baseline and change with the material comparison conditions and reopen condition, use it directly.

**Not this pattern when.** Do not use it for a source-only comparison with no realizable configuration change; for a purely causal question under `C.28`; for a mathematical-lens question already answered by `C.29` and a field Method; for an archive/front relation under `C.18`; or as a substitute for field-specific finance, optimization, operations, engineering, experimental-design, or capability-development calculation.

### C.11.CRC:1 - Problem Frame

Candidates are often described by an isolated score, average benefit, frequency, local gradient, shadow price, or expected information gain. The receiving decision concerns something else: whether a finite change is worthwhile *from this current configuration*, over this horizon, for these affected Systems, under these resource and authority constraints.

The same candidate can contribute differently when prerequisites, complements, substitutes, bottlenecks, thresholds, congestion, implementation capability, uncertainty, reversibility, and future options differ. A good isolated characteristic can therefore coexist with a dominated configuration change, and a weak-looking local result can preserve valuable options or reveal a critical blocker.

### C.11.CRC:2 - Problem

Without an explicit configuration-relative comparison, practitioners make at least six transfers:

- a finite change is approximated by a derivative outside its valid region;
- a shadow price for one active constraint is multiplied into the value of an asset that changes several constraints;
- a candidate is compared with an empty system instead of the actual current configuration;
- several result and resource coordinates are hidden inside one scalar;
- interaction and common-cause overlap are counted as independent contribution; and
- information, option value, or reversibility is treated as realized benefit.

`A.19` provides comparison mechanisms and characteristic spaces, `C.29` governs mathematical lenses, and `C.11` governs the choice. The remaining recurring practitioner action is to construct the finite comparison claim that those patterns can consume.

### C.11.CRC:3 - Forces

| Force | Tension |
| --- | --- |
| Local simplicity vs finite reality | Derivatives and local prices can be useful while the realizable change is indivisible, thresholded, or interacting. |
| Multiple results vs decision closure | Several benefits, harms, and resources must stay visible without preventing a bounded choice. |
| Current value vs future options | Waiting, learning, staging, reversibility, and path dependence can change later possibilities. |
| Reuse vs domain authority | FPF can supply the comparison grammar; practitioners must use domain Methods to calculate quantities and judge evidence. |
| Recognition vs assurance | A well-formed comparison can still lack trustworthy inputs, implementation capability, or required assurance. |

### C.11.CRC:4 - Solution

Construct a finite counterfactual comparison sufficient for the choice or construction in question.

1. **Name the receiving question.** State who needs the comparison, the choice or construction it informs, when the result must be available, and which consequence could change that work. For a local `C.11` choice, identify its deciding System, `DecisionSubject` and current `OptionSet` or option-set question. For ongoing control, policy design or development, identify the continuation, rule, direction or means being compared and its receiving Method; a local option set need not already exist.
2. **Establish the baseline.** Identify the actual or currently relied-on configuration `S0`. Describe how it would operate without the proposed change over the comparison period, including changes already expected. Set the system boundary, identify the affected Systems, who holds or benefits from what, and what is held fixed. When an omitted affected System could change the answer, use A.1.CSD and bring back consequences applicable to this configuration, change, period and evidence window. Give the grounds for using a historical, empty or ideal baseline if the question calls for one.
3. **Name the finite change.** State the addition, replacement, removal, intervention, or probe `Δ`, the realizable candidate configuration `S1`, admissibility conditions, implementation capability, planned transition work, reversibility, and excluded variants.
4. **Fix the horizon and scenarios.** Compare both configurations over the same interval under the same external scenarios. Preserve differences in timing or later conditions caused by the proposed change. Where the evidence covers different intervals, explain how it supports that comparison or leave the affected consequence unresolved.
5. **Declare result coordinates.** Name the result vector whose coordinates can change the decision and the protected coordinates that may not be silently scalarized. Include affected-System consequences and distributional differences when they matter to the comparison.
6. **Declare resource coordinates.** For the action, transition, information acquisition, and computation, name the attention, capital, time, material, energy, and other resources consumed or expected to be consumed in this field case. State required authority separately as an admissibility condition. Keep costs of evaluating and realizing the change distinct.
7. **Recover constraints and interactions.** State active and potentially activated constraints, complements, substitutes, thresholds, congestion, downstream effects, common causes, overlaps, and double-counting risks.
8. **Recover option effects.** Which later choices does the change open, preserve, delay, close or make irreversible? If a test consumes the means of acting on its findings, [compare the responses still available with each report](21-c-11---decision-theory.md#c11422---probe-worthiness-rule). Establish any realized benefit separately.
9. **Qualify evidence and uncertainty.** Identify source claims, currentness, uncertainty, sensitivity/robustness results, transfer limits, rival explanations, and `A.10` reliance dispositions where an evidence-bearing claim is used.
10. **Write the comparison claim.** State what `S1` contributes relative to `S0` only under the declared coordinates, horizon, scenarios, constraints, interactions, and evidence. Use dominated, non-dominated, beneficial, harmful, or indeterminate wording only when the stated relation supports it; do not force one scalar winner.
11. **Route mathematical near-misses.** Apply the distinction in `C.11.CRC:4.2`; the finite comparison may consume a derivative, sensitivity, shadow price, variational, or inference result without becoming identical to it.
12. **Return to the receiving work.** Supply the comparison to the named question from step 1. Use `C.11` when a local chooser and options are ready: it combines the claim with preferences, belief state, outcome model, probe worth and other premises to obtain a `ChoiceResult`. Use `C.43` when the consequence must first be connected to conditional future action, realization or revision; a subject design or development Method can consume the comparison directly. Identify changes that could alter the comparison or undermine its grounds. State the range already covered. Claim a smallest change only under a specified ordering with a minimum attained. Crossing a strict threshold need have no least step.

#### C.11.CRC:4.1 - Lightweight comparison form

`ConfigurationRelativeContributionComparison@Context` is a form name for one comparison episteme. It is not a root U-kind, universal delta value, selector result, or decision.

```text
receivingQuestionRef:
currentConfigurationRef: S0
candidateFiniteChangeRef: Δ
candidateConfigurationRef: S1
systemBoundaryAndAffectedSystems:
horizonAndScenarios:
resultCoordinateRefs:
protectedCoordinateRefs:
resourceCoordinateRefs:
constraintsAndInteractions:
transitionAndImplementationBasis:
futureOptionEffects:
evidenceAndUncertaintyRefs:
comparisonClaim:
unsupportedOverreads:
reopenCondition:
nextGoverningPattern: named receiving Method; C.11 when the result supplies its local choice
```

An ordinary comparison sentence or existing calculation can carry this result when the material premises are recoverable. Omit a field when it cannot change the comparison and that omission is apparent from the bounded case. The current configuration and receiving question remain necessary.

#### C.11.CRC:4.2 - Mathematical and model-routing distinction

| Expression encountered | Question | Required boundary |
| --- | --- | --- |
| Finite difference or counterfactual configuration comparison | What changes between realizable `S0` and `S1` over the declared horizon? | Default here for indivisible, non-smooth, thresholded, path-dependent, or strongly interacting changes. Do not infer additivity. |
| Derivative or gradient | What is the local rate of change with respect to a coordinate under smoothness and small-change assumptions? | It approximates the finite contribution only when the validity region and remainder are adequate for `Δ`. |
| Sensitivity | How does a result vary with a parameter, assumption, input, model, or scenario? | It supplies robustness or assurance information; it need not describe a realizable configuration change. |
| Shadow price or dual variable | How does the best attainable value respond to a specified change of a constraint? | Establish the direction, units and sensitivity conditions for the formulated problem. At a kink an optimal multiplier may supply a bound. For the value of a finite change, derive the response over that interval, solve the changed problem or use bounds sufficient for the decision. |
| Functional variation / calculus of variations | How does a functional change when the varied object is a function, path, trajectory, field, control, or shape in a declared admissible variation space? | Name the functional, admissible variations, constraints, boundary conditions, the claim being made about variation, stationarity or an extremum, and the sufficiency or validation grounds that claim requires. An Euler–Lagrange equation is not a generic contribution claim or proof that a physical System optimizes. |
| Variational inference | Which member of an approximation family best approximates a target probability distribution under a declared divergence or bound? | The result is an approximate distribution and uncertainty account, not an extremal physical trajectory, capability acquisition, or general marginal value. |
| Evolutionary variation | How are retained variants generated and selected in an evolutionary or cultural process? | The shared word *variation* does not identify the mathematical object or Method above; route to `C.18`, `C.36`, or the field practice. |

This is why calculus of variations matters without becoming the default interpretation of marginality. When the candidate is a whole trajectory, field, function, control, or shape, pointwise finite-coordinate reasoning can miss the coupled admissible deformation. Use `C.29` when the mapping from the world or domain model to that mathematical object, its preservation/loss or its transfer limits remain at issue. An adequate domain formulation can be used directly. Specialist practice governs derivation, discretization, solver choice, optimality and sufficiency checks, and validation.

#### C.11.CRC:4.3 - Recognition and assurance split

**Recognition.** A user can recognize a conforming comparison when `S0`, finite `Δ`, `S1`, boundary, horizon, result and resource coordinates, interactions, uncertainty, and receiving decision are visible.

**Assurance.** Trust in the numbers and relations remains separate. Field evidence must support the baseline and candidate behavior; implementation capability and the basis for planned transition work must be credible; causal claims use `C.28`; source reliance uses `A.10`; for an assurance claim, use `B.3` with the named target claim and assurance use; authority and permission use their direct patterns. This pattern creates none of those results.

### C.11.CRC:5 - Worked Slices

#### C.11.CRC:5.1 - Flood-pump modernization

Station `FPS7-C19` currently supports bounded discharge use. Compare two ways of operating it over the coming service interval. In `S0` the station continues with its existing diagnostics and scheduled maintenance. In the proposed `S1` it uses an additional bearing-temperature sensor. The change `Δ` includes placement, cabling, controller changes, access for maintenance, calibration and operating procedure. Both forecasts use the same loading scenarios. Neither forecast establishes that the sensor has been installed.

Result coordinates include discharge continuity, failure detection, maintenance access, recoverability, and evidence continuity. Resource coordinates include outage time and maintenance burden plus the resource costs of installation work, calibration, and observation.

Two gaps affect this proposal. Establish whether the proposed location can be reached during an allowed maintenance window. To assess earlier warning, apply both warning rules, with and without the extra sensor, to the same independently established events at the relevant loads. Check lead time against the time needed to respond. Include misses and false alarms. A load observation alone cannot establish access. Price each attainable check against the choice it can change (C.11.DUA). If access is impossible at this location, compare a feasible placement or retain the current configuration if still admissible.

#### C.11.CRC:5.2 - Capability-development programme

For the same later assignment, compare continuing with the present programme and normally available support against adding the proposed practice. Include prerequisites, practice time, the support provider's time and work displaced elsewhere, and the expected time to competent use. Determine what the participant did and what an assistant supplied. A jointly completed artifact can meet the immediate need. To judge a gain in the participant's capability, compare earlier performance with performance on a later comparable task under the support conditions promised for later work. For independent use, check performance without that help. To credit practice, account for changes in support and other explanations of the difference. Check transfer, retention and critical errors separately where needed.

#### C.11.CRC:5.3 - Operations constraint intervention

Suppose each unit of output requires both stages of a production line and each stage can process ten units in the period. With continuously divisible output and no other binding constraints, the model maximizes throughput `q` subject to `q ≤ a` and `q ≤ b`, where `a` and `b` are the two capacities. The optimum is `min(a,b)`. Each station by itself bounds the possible throughput. At `a = b = 10` both bounds equal the feasible optimum, and an optimizer can assign dual weights `(1,0)` or `(0,1)`. Raising only the first capacity leaves the optimum at ten, even for an arbitrarily small increase. The unchanged second capacity supplies the decisive bound. Raising both capacities to eleven gives eleven. The value of the coordinated change can therefore exceed the sum of the gains from making each change alone.

A shadow price established for the proposed direction is useful within its range of validity. For a machine purchase, compare the attainable configurations over the decision period, including staffing, maintenance, setup, downstream capacity, energy and resilience where they affect the answer.

#### C.11.CRC:5.4 - Capital allocation

Compare the portfolio over the decision horizon with and without the proposed project. If it would displace another investment, include what that investment would have produced in the feasible alternative. Compare shared resources, cannibalization, risk concentration, financing constraints, staging, irreversibility and information available before later commitments. Corporate Finance supplies the NPV, real-options, scenario and portfolio Methods. Return the finite comparison to that practice or to C.11 when it informs a local choice.

### C.11.CRC:6 - Bias Annotation

- **Scalar bias:** do not hide protected coordinates or distributional effects inside one score.
- **Smoothness bias:** do not replace a realizable finite change with a derivative outside its validity region.
- **Additivity bias:** inspect complements, substitutes, overlap, thresholds, congestion, and common causes.
- **Baseline bias:** compare what would happen with and without the change over the same horizon. A current snapshot can establish the starting configuration.
- **Physics-prestige bias:** a variational or thermodynamic form does not establish a physical mechanism or decision authority.
- **Information-as-result bias:** expected information and option value are inputs to choice, not already realized benefit for the intended recipient System.

### C.11.CRC:7 - Conformance Checklist

1. Is the receiving choice or construction question named, including who needs the comparison and what it can change?
2. Are `S0`, finite `Δ`, and realizable `S1` explicit?
3. Are system boundary, affected Systems, horizon, scenarios, and evidence window compatible—and, when a missing bearer could change the comparison, was `A.1.CSD` used before freezing this coordinate?
4. Are result and resource coordinates explicit, with protected coordinates not silently scalarized?
5. Are implementation capability, planned transition work, reversibility, and excluded variants recoverable?
6. Are constraints, interactions, overlap, thresholds, congestion, and downstream effects considered where material?
7. Are future option effects distinguished from realized results?
8. Are evidence, uncertainty, sensitivity/robustness, transfer limits, and unsupported overreads visible?
9. Is each derivative, sensitivity, shadow-price, functional-variation, variational-inference, or evolutionary-variation result used only for its question?
10. Does the output remain a comparison claim returned to its named use, with `C.11` retaining any `ChoiceResult` sought under that calculus?
11. What changes could reopen the comparison? What range does the conclusion cover?

### C.11.CRC:8 - Common Anti-Patterns and Repairs

| Anti-pattern | Repair |
| --- | --- |
| Candidate value is constant across configurations | Name `S0`, interactions, horizon, and affected Systems. |
| Average benefit chooses the next element | Preserve result and resource coordinates and return the comparison to the governing choice Method. |
| Derivative times step equals finite contribution | State smoothness region and remainder or perform the finite comparison. |
| A solver multiplier is taken as the value of an asset | Establish which change in the optimum the multiplier measures or bounds, then compare feasible configurations for the proposed intervention. |
| Functional stationarity proves physical optimality | Establish the physical/domain claim and its required sufficiency and validation grounds. Use `C.29` when the mathematical correspondence or its transfer limits remain unresolved. |
| Variational inference is calculus of variations or “learning” | Recover the target distribution, approximation family, objective, returned approximation, and diagnostics. |
| More information is already more capability or value | Treat information as a decision input and test the target result separately. |

### C.11.CRC:9 - Consequences and Reopen Condition

**Benefits.** Finite additions, removals, replacements, probes, and investments become comparable without requiring additivity, smoothness, or a universal scalar. Domain calculations can be reused while their validity regions remain visible. The result supplies a stable comparison input to local choice, design or control while leaving the receiving judgement and its authority to their governing practice.

**Costs.** Practitioners must name a baseline, vectors, interactions, and uncertainty that an isolated score could hide. Some cases remain indeterminate until field evidence or implementation capability is available.

Revisit the comparison when changed conditions could alter its claim. A newly available substitute, tighter resource constraint, changed horizon or loss of relied-on evidence can require a new assessment; retain unaffected premises and claims.

### C.11.CRC:10 - Rationale

The pattern is narrow because its result is neither a new value ontology nor a decision. The reusable action is to construct a finite configuration-relative claim for a receiving choice or construction. The claim can remain useful while alternatives or a conditional policy are still being developed. `A.19` remains the comparison-mechanism owner, `C.29` the mathematical-lens owner, and `C.11` the choice owner.

### C.11.CRC:11 - SoTA Echoing

| Source line | Adopted move | Limit retained here |
| --- | --- | --- |
| Boyd and Vandenberghe, [*Convex Optimization*, §5.6](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) | Use the optimal dual variables to bound the perturbed optimum under the stated duality conditions. Differentiability gives local sensitivities. | Check the direction of perturbation at a kink and the interval for a finite change. |
| Ortega and Braun, [information-processing costs in decision making](https://arxiv.org/abs/1204.6481), 2013 | Keep the resource costs of information acquisition and computation explicit in the decision. | Statistical-physics form is a model under assumptions, not proof of literal physical free-energy minimization. |
| Blei, Kucukelbir, and McAuliffe, [*Variational Inference: A Review for Statisticians*](https://www.cs.columbia.edu/~blei/papers/BleiKucukelbirMcAuliffe2017.pdf), 2017 | Keep target distribution, approximation family, optimization, speed/scale, and uncertainty trade-offs visible. | Historical field anchor; it does not define calculus-of-variations design or general contribution. |
| MIT OpenCourseWare, [*Matrix Calculus for Machine Learning and Beyond*](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/pages/lecture-notes-and-readings/), 2023 calculus-of-variations material | Treat a function, trajectory, or field as the varied object under admissible variation and boundary structure. | Course material supplies a mathematical distinction, not FPF ontology or physical evidence. |
| Huan, Jagalur, and Marzouk, [optimal experimental design review](https://arxiv.org/abs/2407.16212), 2024/2026 | Keep design variables, utility, model assumptions, computational cost, robustness, and myopic/non-myopic boundaries explicit. | Specialist experiment design remains outside this finite comparison pattern. |

### C.11.CRC:12 - Relations

- **Builds on:** `C.2.1`, `A.10`, `A.19`, `C.16`, `C.27`, `C.28`, and `C.29`.
- **Supplies:** a finite comparison claim to `C.11` for local choice, to `C.43` for a connected control continuation, or directly to a field-specific portfolio, programme, intervention, architecture or experiment Method. The receiving use determines which connection is needed; these are not mandatory successive stages.
- **Coordinates with:** `A.1.CSD` when affected-System consequence coordinates are missing; `C.18` when the candidate changes the possibility space; `C.19` for pool governance; `B.3` for assurance; `A.15` for the distinction between transition plans (`A.15.2`) and performed transition Work (`A.15.1`); and the direct field practice for calculation and validation.
- **Keeps outside:** universal marginal value, a new delta kind, domain formulas and thresholds, causal proof, assurance, permission, selected-set declaration, and `ChoiceResult`.

### C.11.CRC:End
