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

Use this pattern when a proposed finite change is being justified by “what it adds,” but its contribution has not been compared with the current configuration under the conditions that matter for a choice, design or control question. The change may add, replace or remove something; it may also acquire information before a later commitment.

**First useful result.** Tell the recipient what would change with the proposal over the period they care about, compared with continuing without it. To value a purchase, also compare the offer with the best result attainable without buying, or use bounds (§4.2). Include who gains or loses, the resources needed and any later choice it opens or closes. State which findings are estimates and what would change the comparison. This account is a `C.2.1` episteme. It supplies a premise for a choice (C.11), for planning later actions (C.43), or for the receiving design Method.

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

*What would happen if we carried on as planned? What would change, for whom and by when? What could we achieve with what we already have? What must be ready together? What else would need those means? Which options would open or close? What could change our conclusion?*

Construct a finite counterfactual comparison sufficient for the choice or construction in question.

1. **Name the receiving question.** State who needs the comparison, the choice or construction it informs, when the result must be available, and which consequence could change that work. For a local `C.11` choice, identify its deciding System, `DecisionSubject` and current `OptionSet` or option-set question. For ongoing control, policy design or development, identify the continuation, rule, direction or means being compared and its receiving Method; a local option set need not already exist.
2. **Establish the baseline.** Identify the actual or currently relied-on configuration `S0`. Describe how it would operate without the proposed change over the comparison period, including changes already expected. What the parties would do can fall short of what they could do. For a proposed purchase, [compare the offer with the best attainable result without it](22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction) or establish bounds. To value capacity alone, vary only that limit and find what is achievable on each side. If no plan meets the obligations with the old means, compare ways to meet them. Set the system boundary, identify the affected Systems, who holds or benefits from what, and what is held fixed. To find whom the comparison might miss, follow each changed use of a resource or service to others who rely on it. Follow the effects to the places and times they could reach. Who else could experience them there? If those consequences could affect the answer, use A.1.CSD §4.1 and bring back consequences applicable to this configuration, change, period and evidence window. Give the grounds for using a historical, empty or ideal baseline if the question calls for one.
3. **Name the finite change.** State the addition, replacement, removal, intervention, or probe `Δ`, the proposed candidate configuration `S1`, admissibility conditions, implementation capability, planned transition work, reversibility, and excluded variants. If feasibility still depends on a missing fact, keep the affected comparison conditional.
4. **Fix the horizon and scenarios.** Compare both configurations over the same interval under the same external scenarios. Preserve differences in timing or later conditions caused by the proposed change. Where the evidence covers different intervals, explain how it supports that comparison or leave the affected consequence unresolved.
5. **Declare result coordinates.** For each affected party, examine what they rely on and what could make the change worthwhile or unacceptable. Follow each effect from step 2 into the work it could help or disrupt. Check what the parties agreed and where a limit applies. Ask the parties or their representatives where their judgement is needed. Identify what you cannot yet establish. State the result vector and which limits or promises must be met separately even when the overall score improves. Include affected-System consequences and distributional differences when they matter to the comparison.
6. **Declare resource coordinates.** For the action, transition, information acquisition, and computation, name the attention, capital, time, material, energy, and other resources consumed or expected to be consumed in this field case. State required authority separately as an admissibility condition. Keep costs of evaluating and realizing the change distinct.
7. **Find the interactions.** For a proposed gain, trace each contribution it needs to the time and place of use. What else would need the same means? Include what the baseline would have delivered with them. Where the gain requires releasing several constraints, work back from the target through **each** of them (§4.2). Reconstruct the joint result before adding gains. If removing either of two contributions would destroy the same result, counting that loss once for each would charge it twice. Can another contribution replace this one? When would a larger flow first cause a wait or make a new constraint bind? Follow shared inputs back to a failure that could disable several alternatives together.
8. **Recover option effects.** Which later choices does the change open, preserve, delay, close or make irreversible? If a test consumes the means of acting on its findings, [compare the responses still available with each report](21-c-11---decision-theory.md#c11422---probe-worthiness-rule). Establish any realized benefit separately. What could we prepare before knowing which report will arrive? When a later response requires an earlier commitment, [compare the whole plans available at that earlier choice](21-c-11---decision-theory.md#c11422---probe-worthiness-rule). Include the appraisal itself if it changes the work. If a test can lead to a further test, include what you could still learn and do after each result. A first test can earn its cost by changing which test to make next (§5.1).
9. **Qualify evidence and uncertainty.** Identify source claims, currentness, uncertainty, sensitivity, conclusions that survive all supported combinations of changes, transfer limits, rival explanations and any required `A.10` reliance dispositions. For a gain attributed to one participant, establish which contributions others supplied and which of those the participant could still use under the proposed conditions (§5.2). For an early report, when could a response still take effect in time? Work back to what the recipient could know when they must act. [What might asking first change](24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua422---what-should-i-find-out-before-i-give-advice)? Could either procedure miss the occasion altogether? Seek evidence of opportunities including those that produced no report. Follow how the report changes preparations, actions and later observations in each course. If action can prevent the predicted event, its subsequent absence alone settles neither forecast accuracy nor the effect of the warning ([C.28.CM §4.6.1](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past) on surviving evidence, [§4.7](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm47---return-the-model-with-the-use-it-can-support) on whether this outcome depended on the warning).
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

**When several limits bind.** Suppose the result to maximize must satisfy each of several upper bounds in the same units. If an old best result attains several of them, leaving any one of those bounds unchanged precludes an increase. To reach a proposed higher target, subtract each available limit from the target wherever the target exceeds it. This gives necessary increases, including in bounds that did not limit the old result. Now construct a single feasible way of reaching the target under the changed conditions. If it attains the least remaining upper bound, it is optimal. Where several ways of doing the work face different constraints, derive the increases needed to reach the target separately for each ([MA.10 §4.2.1](../../dpfs/management-dpf-suite/ma/17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order)). A limit on one way need not bound the others.

**How much does extra capacity add?** Use a measure of output for which differences have meaning. Keep the period, external conditions and obligations fixed. First check which plans can still meet them. If none works with the old means, [find what would make the work possible](../../dpfs/management-dpf-suite/ma/17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order). Treating an impossible plan as a plan with zero output would invent a comparison. Suppose the best attainable output with the old means is `B` and a proposed plan with extra capacity would deliver `D`. If the current plan still qualifies and would deliver `A`, then

`D − A = (B − A) + (D − B)`.

Which plan would give us `B`? If we can adopt it, [include that alternative](../../dpfs/psda/22-psda-5---generate-decision-alternatives.md#psda545---challenge-coverage-and-stop-proportionately) with its costs and commitments. If the current plan still qualifies, we can gain `B − A` by replanning alone. In either case compare the proposal with the best plan using the old means. The difference `D − B` can be negative even when the proposal improves on current output. Compare the two capacities at their best only if `D` too is the best attainable output. If the old plans have no best member or finding one is costly, bound their outputs. If the upper bound falls below `D`, the proposal beats every plan with the old means on output. Check costs and other protected results separately.

**How far can we count on a rate per unit?** Suppose the best use of the old means delivers `B`. For every increase `x` under consideration, suppose we can show that no plan can deliver more than `B + p x`. For production that adds across activities, find how much each available activity produces and how much of each resource it uses per run. Try assigning nonnegative weights to the resources so that the weighted consumption covers the output for every method. Multiply each comparison by the nonnegative number of runs planned for that activity and add. Output cannot exceed weighted resource use. If use also adds across activities, it cannot cost more in these weights than the weighted sum of the resource limits. If the old plan reaches it and just one limit rises by `x`, the weight on that limit gives `p`. If the old plan falls short of the bound, include the gap in the upper bound on the gain. For a dual bound with the same change to the right side of a resource limit, minimize the negative of output. With strong duality and an attained dual optimum, relaxing a constraint by `x` lowers the bound on that minimum by its optimal multiplier times `x` (§11). Reversing the sign gives the upper bound on output. Use matching units and the same objective and other constraints. If several optimal multipliers are available, each gives a bound. For the proposed change use the tightest you can establish (§5.3). A local estimate alone gives us no such guarantee. To claim the full gain `p x`, find one feasible plan that reaches the bound.

Work back from that target. If every plan still needs another stage with a fixed limit of `L` units of output, we need `B + p x ≤ L`. For `p > 0` this allows at most `(L − B) / p` extra units at that rate. Check every limit. To find the limit directly, make `x` a choice in the plan. How far can we increase it while respecting the limits, fulfilling the obligations for the period and delivering `B + p x`? Check whether we can attain the limiting size itself. If we can mix two feasible plans in any proportion and obtain the same weighted averages of their capacities and outputs, reaching the bound at both ends proves it throughout the interval. The weighted average of the two bounds is the bound for the mixed plan. For indivisible changes check the available sizes. A bound can exclude a promised gain at one of those sizes even when the rate alone cannot tell us what we will gain. A plan that falls short settles only what **that plan** can do.

**Would the whole purchase pay?** For each available quantity [establish what we can obtain, pay for and use](../../dpfs/eco/11-eco-1---recover-the-basis-for-an-economic-calculation.md#eco142---connect-the-comparison-to-feasible-exchange-and-use). Compare net returns in the same units over the same period. Sometimes we can decide without solving either planning problem in full. A feasible plan without buying sets a target. Bound what we could earn with the purchase before charging for it. Subtract the full price once. If even that upper bound cannot beat the target, this purchase cannot give a strict gain. Conversely, a feasible plan with the purchase establishes a strict gain if its net return beats an upper bound on all plans without buying. If neither test settles the choice, try a better plan or a tighter bound (§5.3).

When the candidate is a whole trajectory, field, function, control or shape, check which variations of the parts are possible together. Use `C.29` when the mapping to that mathematical object, its preservation, loss or transfer limits remain at issue. An adequate domain formulation can be used directly. Specialist practice governs derivation, discretization, solver choice, optimality and sufficiency checks, and validation. For a probability model, fitting an approximation by varying a distribution answers a different question. If using that approximation would save time, compare the time saved with the consequences of any changed decisions. Which uncertainties can affect what the recipient will do?

#### C.11.CRC:4.3 - Recognition and assurance split

**Recognition.** A user can recognize a conforming comparison when `S0`, finite `Δ`, `S1`, boundary, horizon, result and resource coordinates, interactions, uncertainty, and receiving question are visible.

**Assurance.** Trust in the numbers and relations remains separate. Field evidence must support the baseline and candidate behavior; implementation capability and the basis for planned transition work must be credible; causal claims use `C.28`; source reliance uses `A.10`; for an assurance claim, use `B.3` with the named target claim and assurance use; authority and permission use their direct patterns. This pattern creates none of those results.

### C.11.CRC:5 - Archetypal Grounding

#### C.11.CRC:5.1 - Flood-pump modernization

Station `FPS7-C19` currently supports bounded discharge use. Compare two ways of operating it over the coming service interval. In `S0` the station continues with its existing diagnostics and scheduled maintenance. In the proposed `S1` it uses an additional bearing-temperature sensor. The change `Δ` includes placement, cabling, controller changes, access for maintenance, calibration and operating procedure. Both forecasts use the same loading scenarios. Neither forecast establishes that the sensor has been installed.

Result coordinates include discharge continuity, failure detection, maintenance access, recoverability, and evidence continuity. Resource coordinates include outage time and maintenance burden plus the resource costs of installation work, calibration, and observation.

Two gaps affect this proposal. Establish whether the proposed location can be reached during an allowed maintenance window. Suppose the current rule uses only the old sensors and the proposed rule also needs the new reading. Do records from both sets of sensors exist for the same events? If not, check whether an authorized trial can collect them with the new sensor at the proposed location. If paired records are unobtainable, use a justified transfer from comparable equipment or leave the expected warning time open. For a replay, use independently timed records from both sets on a common time basis without delaying any required response. To assess earlier warning, run each rule with its own inputs on the same independently established events at the relevant loads. Check that recording the new signal leaves those events and the old readings undisturbed. If responding to an alarm would change the later readings, the replay alone cannot establish the effect of operating under the new rule (§4, step 9). Check lead time against the time needed to respond. Include misses and false alarms. A load observation alone cannot establish access. Carry out the required checks. For an optional check, weigh what it could add to the comparison, its grounds or the choice against its full cost (C.11.DUA). If access is impossible at this location, compare a feasible placement or retain the current configuration if still admissible. If the access check can rule out the placement before the team commissions the warning study, what would that save? An early study may still be useful if it also applies to the alternative placement. Check that transfer before counting the saving (§4, step 8).

#### C.11.CRC:5.2 - Capability-development programme

For the same later assignment, compare continuing with the present programme and normally available support against adding the proposed practice. Include prerequisites, practice time, the support provider's time and work displaced elsewhere, and the expected time to competent use. Determine what the participant did and what the assistant supplied. If the assistant recalls an earlier choice, [who made it](130-c-40-dc---construct-directions-with-support-configurations.md#c40dc42---turn-a-label-into-a-complete-contribution)? A jointly completed artifact can meet the immediate need. To judge a gain in the participant's capability, compare earlier performance with performance on a later comparable task under the support conditions promised for later work. For independent use, check performance without that help. To credit practice, account for changes in support and other explanations of the difference. Check transfer, retention and critical errors separately where needed.

#### C.11.CRC:5.3 - Operations constraint intervention

Suppose each unit of output requires both stages of a production line and each stage can process ten units in the period. With continuously divisible output and no other binding constraints, the model maximizes throughput `q` subject to `q ≤ a` and `q ≤ b`, where `a` and `b` are the two capacities. The optimum is `min(a,b)`. Each station by itself bounds the possible throughput. At `a = b = 10` both bounds equal the feasible optimum, and an optimizer can assign dual weights `(1,0)` or `(0,1)`. Raising only the first capacity leaves the optimum at ten, even for an arbitrarily small increase. The unchanged second capacity supplies the decisive bound. Raising both capacities to eleven gives eleven. The value of the coordinated change can therefore exceed the sum of the gains from making each change alone.

With capacities of ten and twelve, raising the first by `x` lets us produce `10 + x` up to twelve. Beyond two extra units the second stage prevents any further gain (§4.2). For a machine purchase, compare the attainable configurations over the decision period, including staffing, maintenance, setup, downstream capacity, energy and resilience where they affect the answer.

If the first stage can expand only in blocks of three, the first block takes it to thirteen. We can produce twelve and the second stage rules out more. If extra throughput is the only gain, the return on two units must cover the price of three for us to break even. [What if the old plan used only nine units?](../../dpfs/eco/11-eco-1---recover-the-basis-for-an-economic-calculation.md#eco153---a-useful-marginal-value-inside-a-model) There the demand limit plays the part of the second stage. The tenth unit needs no purchase. Check what the whole block would add and whether the workshop can pay in time.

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
2. Are `S0`, finite `Δ`, and `S1` explicit? What establishes feasibility, or what condition still limits the claim?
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
| Candidate value is constant across configurations | In each starting configuration, trace what the change would add or displace for those affected over the same period. Check which other contributions must be available together (§4, steps 2–7). |
| Average benefit chooses the next element | Compare feasible plans with and without the next addition, including other uses of the same resources (§4.2). Return the differences in results and costs to whoever must choose. |
| Derivative times step equals finite contribution | State smoothness region and remainder or perform the finite comparison. |
| A solver multiplier is taken as the value of an asset | Establish which change in the optimum the multiplier measures or bounds, then compare feasible configurations for the proposed intervention. |
| Functional stationarity proves physical optimality | Establish the physical/domain claim and its required sufficiency and validation grounds. Use `C.29` when the mathematical correspondence or its transfer limits remain unresolved. |
| Variational inference is calculus of variations or “learning” | Recover the target distribution, approximation family, objective, returned approximation, and diagnostics. |
| More information is already more capability or value | Compare what the recipient could still do after each report with what they could do without the inquiry (§4, step 8). Establish any actual gain separately. |

### C.11.CRC:9 - Consequences and Reopen Condition

**Benefits.** Finite additions, removals, replacements, probes, and investments become comparable without requiring additivity, smoothness, or a universal scalar. Domain calculations can be reused while their validity regions remain visible. The result supplies a stable comparison input to local choice, design or control while leaving the receiving judgement and its authority to their governing practice.

**Costs.** Practitioners must name a baseline, vectors, interactions, and uncertainty that an isolated score could hide. Some cases remain indeterminate until field evidence or implementation capability is available.

Revisit the comparison when changed conditions could alter its claim. A newly available substitute, tighter resource constraint, changed horizon or loss of relied-on evidence can require a new assessment; retain unaffected premises and claims.

### C.11.CRC:10 - Rationale

The pattern is narrow because its result is neither a new value ontology nor a decision. The reusable action is to construct a finite configuration-relative claim for a receiving choice or construction. The claim can remain useful while alternatives or a conditional policy are still being developed. `A.19` remains the comparison-mechanism owner, `C.29` the mathematical-lens owner, and `C.11` the choice owner.

### C.11.CRC:11 - SoTA Echoing

**Does the estimate answer the question about a whole change?** We **adopt** the bounds and distinctions below for §4.2 and **adapt** the information and experiment comparisons in §4, steps 6–9. A local rate saves work if it settles the comparison on the range in question. When it cannot, compare feasible plans or bound the remaining gain. A test with little immediate effect on the decision can change the usefulness of another test (§5.1). Include that continuation if it could change which test to run. Reopen the comparison when the allowed changes, the support for a bound or the work possible after a report changes.

| Source line | Adopted move | Limit retained here |
| --- | --- | --- |
| Boyd and Vandenberghe, [*Convex Optimization*, §5.6, especially (5.57)](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) | Under strong duality with a dual optimum, the authors bound the minimum from below. Apply their inequality to the negative of output to bound the maximum from above. | Differentiability gives local sensitivities. At a kink check the direction. Attaining a bound for a finite change requires a feasible plan. |
| Ortega and Braun, [information-processing costs in decision making](https://arxiv.org/abs/1204.6481), 2013 | Keep the resource costs of information acquisition and computation explicit in the decision. | Statistical-physics form is a model under assumptions, not proof of literal physical free-energy minimization. |
| Blei, Kucukelbir, and McAuliffe, [*Variational Inference: A Review for Statisticians*](https://www.cs.columbia.edu/~blei/papers/BleiKucukelbirMcAuliffe2017.pdf), 2017 | Keep target distribution, approximation family, optimization, speed/scale, and uncertainty trade-offs visible. | A faster fit may change a decision through its estimate of uncertainty. Check that consequence before claiming a gain (§4.2). |
| MIT OpenCourseWare, [*Matrix Calculus for Machine Learning and Beyond*](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/pages/lecture-notes-and-readings/), 2023 calculus-of-variations material | Treat a function, trajectory, or field as the varied object under admissible variation and boundary structure. | Course material supplies a mathematical distinction, not FPF ontology or physical evidence. |
| Huan, Jagalur, and Marzouk, [optimal experimental design review](https://arxiv.org/abs/2407.16212), 2024/2026 | Keep design variables, utility, model assumptions, computational cost, robustness, and myopic/non-myopic boundaries explicit. | Specialist experiment design remains outside this finite comparison pattern. |

### C.11.CRC:12 - Relations

- **Builds on:** `C.2.1`, `A.10`, `A.19`, `C.16`, `C.27`, `C.28`, and `C.29`.
- **Supplies:** a finite comparison claim to `C.11` for local choice, to `C.43` for a connected control continuation, or directly to a field-specific portfolio, programme, intervention, architecture or experiment Method. The receiving use determines which connection is needed; these are not mandatory successive stages.
- **Coordinates with:** `A.1.CSD` when affected-System consequence coordinates are missing; `C.18` when the candidate changes the possibility space; `C.19` for pool governance; `B.3` for assurance; `A.15` for the distinction between transition plans (`A.15.2`) and performed transition Work (`A.15.1`); and the direct field practice for calculation and validation.
- **Keeps outside:** universal marginal value, a new delta kind, domain formulas and thresholds, causal proof, assurance, permission, selected-set declaration, and `ChoiceResult`.

### C.11.CRC:End
