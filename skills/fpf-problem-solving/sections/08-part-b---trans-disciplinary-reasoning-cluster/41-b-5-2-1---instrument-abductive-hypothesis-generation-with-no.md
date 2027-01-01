## B.5.2.1 - Instrument Abductive Hypothesis Generation with Novelty–Quality–Diversity (NQD)

**Normativity:** Normative binding to **B.5.2 Abductive Loop**. The local **NQD-Generate** Method in §4, or an equivalent declared generator, constructs the candidates. **C.18** supplies generation, archive and front records; **C.19** supplies the applicable exploration/exploitation policy.

> **Status:** Stable

**Method and records.** Use A.17/A.18 for Characteristics and A.3.1/A.3.2 for the Method and its description. Distinguish its input and seed conditions, conditions for any actual generation Work, and the generated candidate’s later admission to comparison. C.18 records the identified generator and its results; filling that record performs no generation.



### B.5.2.1:1 - **Problem Frame**
* **Use this when** you need to design, run or assess a search for varied explanations. Use **B.5.2** directly when ordinary generation and plausibility comparison suffice.
* **Characteristics and records:** use **Creativity‑CHR** under **C.17** for the Characteristics in §3, **C.18** for generation/archive/front records and **C.19 E/E-LOG** for EmitterPolicy.
* **Reading the result (informative).** For an existing front, recover the characteristics actually measured, how they were measured and which ones governed admission and dominance. When designing an exploration, choose the measures of quality, novelty and diversity needed for its intended use. Give the search executor the distinctions, operators and conditions needed to generate and assess candidates. For a commissioned run, identify the generated candidates that were assessed and eligible. Return their **front under the declared DominanceSet**, together with any exploration archive required by the policy or commission.
* **Further work:** generated hypotheses may contribute to **B.4 Canonical Evolution Loop** when adaptation is needed. **B.5 Canonical Reasoning Cycle** selects the reasoning contribution needed by the question.
* **Who decides.** Attribute each choice to its `DecisionSubject` at the `DecisionSubjectGranularity` that applies. A committee or service may make one choice under its decision rule. If the outcome requires several independent decisions, establish who holds each and how they combine. A chooser may select a combination of candidates or actions when the options and their joint constraints permit it. The **Context** supplies the measurement spaces and admissible policies that frame the comparison.

### B.5.2.1:2 - Intent & Problem

**Intent.** For Steps 2–3 of B.5.2, use an available comparison when its candidates, criteria and evidence cover the question. When new explanations are needed or a fresh run is commissioned, use NQD-Generate or a declared equivalent under the applicable exploration policy.

**Problem.** Candidate generation can produce too little variety to expose meaningful rivals, or candidates without interpretable implications. **B.5.2** addresses these failures; this method makes candidate construction and comparison explicit through declared operations and Characteristics.

### B.5.2.1:3 - The **Creativity‑CHR**

The NQD Characteristics used here are defined by **C.17** and **A.18**:

- **`Novelty@context`** (C.17 §4.1);
- **`ΔDiversity_P`** (marginal; C.17 §5.1);
- **`Q` components** (per A.18).

Surprise is an optional coordinate; IlluminationSummary is a retained-set telemetry report under C.17. Use either in comparison only when the C.19 policy names that use and its constituted basis; promotion into dominance requires an explicit policy.
**`Use‑Value`** (*alias:* `ValueGain`) is **informative for decision lenses** (Decsn‑CAL) and **MUST NOT** enter NQD dominance by default (see C.17 §4.2).

For each coordinate used, declare its bearer, Characteristic, Scale, polarity, admissible operations, scope, window and evidence basis under C.17. Cite a constituted C.16 measurement result when the coordinate was measured, or a C.2.1 ascription under its declared rule. Candidate must-constraint eligibility and the conditions for performing generation are separate questions.

> **Lexical discipline.** The items above are **Characteristics** in the sense of **A.17/A.18**; avoid reserved names such as “validity” or “operation.”
> **Comparison basis.** Compare each Q coordinate under its declared Scale, polarity and admissible order. Different units across coordinates do not by themselves require normalization for componentwise Pareto comparison. If the chosen comparator requires a transformation, declare it and preserve the order distinctions on which dominance depends (see CC-B.5.2.1-6).
> **D and I.** For an addition, `D = ΔDiversity_P(h | R)`, where `R` is the retained set against which that addition is assessed. The pool of hypotheses being considered may include candidates outside `R`. This addition score is outside primary dominance unless explicitly promoted. IlluminationSummary reports the retained set; it is not a per-hypothesis primitive coordinate. A C.19 policy may name a tie-break or promoted use with the corresponding report and basis.
> **Measurement invariants.** The grids, distances and transforms used by the run MUST be declared, versioned and cited in provenance.

### B.5.2.1:4 - Solution — **NQD-Generate and its C.18 records**

**Creative abduction.** *What surprises me or now seems possible? Where could the difference arise? What do even my rivals assume? What other mechanism, interaction or choice of evidence could account for it? What would each predict for the same change within reach? Which differences must survive selection? What would I pursue with the next unit of effort?*

**Method name (Plain/Unified Tech).** *NQD‑Generate* — a **U.Method** that, given (i) a **HypothesisSpace** and (ii) a **CharacteristicSpace** with a **CoverageGrid**, returns a *finite* candidate package: a **front over the eligible candidates assessed in the run** under the declared `DominanceSet`, with any archive or tie-break telemetry required by the active policy or receiving use.

**Minimal signature.**

* **Inputs (declared in MethodDescription):**
 `HypothesisSpace`, `CharacteristicSpace`, `Seeds?`, `Budget (time/compute)`, `EmitterPolicy` (**E/E-LOG policy id**), `QualityMeasures (Q components)`, `NoveltyMetric?` (required when generation, comparison or retention uses novelty), `CoverageGrid/Granularity`, `CellCapacity K? (default=1)`, `EpsilonDominance ε? (default=0)`, `TieBreakPolicy? (S/I)`, `DedupThreshold?`, `Policy(TimeWindow)`, `DeterminismSeed?`

* **Outputs:**
  CandidateSet = {h_i: (desc_i, Q_i, N_i?, D_i?:=ΔDiversity_P(h_i | R_i), S_i?, UseValue_i?), genealogy_i?, provenance_i (including **policyId** from E/E-LOG and, when a DHC coordinate is consumed, **DHCMethodRef.edition** and the other active fields of C.21's `DHCReplayBasis`)} where `Q_i` is a vector and `provenance_i` captures generator settings and evaluation sources.

The coordinate entries cite the constituted results used. For an addition score, identify the retained baseline `R_i` for that candidate and decision. Competing additions to one starting archive can share a baseline. A later admission in a sequence may be assessed against a changed archive. When illumination is reported, carry IlluminationSummary separately as a report about its declared retained set. Unused optional readings need not be produced. If Use-Value is present, identify its objective or acceptance criterion and scope. For a gain claim, also identify the baseline and comparison or counterfactual Method; for a predicted reading, identify the model edition and assumptions under C.17.

`N`, `D`, `S`, and `I` are archive, tie-break, telemetry, or policy-promoted signals by default; only the declared `DominanceSet` enters the front. `Use-Value` is decision-side/supporting unless the Context declares it inside the active `Q` tuple / `DominanceSet`; when it is only recorded as a side measure, keep it outside dominance.

**Choosing the spaces for the commission.** A comparison of supplied hypotheses on agreed coordinates can use those inputs directly. If you are asked to design the search, begin with the finding, difficulty or expected effect to explain. For one finding, trace the work that might produce it and how the result could reach the report. Try varying an input to either process. If no contrast emerges, compare which steps the proposed explanations rely on ([B.5.2 §4.2](39-b-5-2---generate-and-compare-candidate-explanations.md#b5242---four-step-micro-cycle)). Follow the work from the components and their interaction through to what gets observed. Where could the contrast arise? Choose operators that can express the resulting alternatives. Could two permissible candidates receive the same proposed scores while explaining different observations or implying different answers to a question the recipient must settle? Preserve the relevant prediction or mechanism in the candidate account. Add a descriptor or comparison coordinate when the archive or the ordering must use the distinction.

**Generate a rival by moving the point of difference.** Where does your explanation first make two outcomes diverge? Keep that operation the same on both sides. Work back to a difference in what reached it, then forward to a difference in how its output was used, corrected or selected for observation. Derive both outcomes under each account. Try an interaction where either change alone leaves the contrast unexplained.

**How could two mechanisms work together?** Follow the effect of the first to an input, opportunity or constraint of the second. Construct a rival in which the first has the same effect after the second has finished using that contribution. What can you hold fixed while changing whether the effect arrives in time? Derive what would differ at the point of use, even if the final totals agree. If you cannot vary the timing, seek an observation there (§10).

**Choose a difference worth keeping.** Start with contributions that have always arrived together. Could you supply one without the other? Try changing each in turn while keeping the other fixed ([§10.1](41-b-5-2-1---instrument-abductive-hypothesis-generation-with-no.md#b521101---will-the-next-investigator-still-find-rival-predictions)). What would each account predict for the same substitution? If dropping a rival would make a risky action look safe, keep its prediction. If every account allows success and failure, the bare outcome can still affect relative plausibility. Look for an intermediate effect on which they disagree. When the proposed change also alters which work gets observed, compare from before that selection. An action that works under every live account may already settle the choice.

**What must the grid preserve?** An archive can retain a disagreement about a trial even after it loses a particular explanation. Decide which of the following the next investigator needs. Use the predictions for the *same* trial under the *same* conditions. For the calculation, take a finite nonempty set of rivals with one definite prediction each for every trial in view.

* **Substitute any member of a cell for another.** Group rivals by their complete lists of predictions. Two rivals in one cell must agree on every trial if the cell alone must supply the prediction for either. A disagreement identifies the trial that defeats the grouping. Agreement throughout suffices for this use.
* **Keep each prediction available on each trial.** Suppose a positive number of distinct rivals will be kept from each occupied cell. The numbers are fixed, with free choice within and across cells. For a given trial and prediction, try filling each cell entirely with rivals that predict something else. If every cell can be filled, that prediction can vanish. If even one cell has too few alternatives, the prediction must survive. Repeat for every prediction required on each trial. If one account must fit a whole series, use each rival’s list of predictions for that series as one outcome and repeat the filling test with those outcomes. Where some combinations of trials cannot be run together, use the series that can occur. A different survivor for each reading may leave no survivor for the series.
* **Keep the possibility of finding a disagreement.** For a trial on which the rivals differ, list for each cell the predictions that **alone** could fill its places. If a prediction appears on every list, the archive could look unanimous. Otherwise unanimity is impossible. A common prediction would have to fill every cell. This determines whether every permitted selection still leaves a disagreement on that trial ([§10.1](41-b-5-2-1---instrument-abductive-hypothesis-generation-with-no.md#b521101---will-the-next-investigator-still-find-rival-predictions)).

These tests concern predictions the retained candidates can still supply. To set the quotas, [work back from each loss to the groups that could prevent it](../09-part-c---kernel-extension-specifications/36-c-19---explore-exploit-live-pool-governor.md#c1940---develop-the-continuation-basis-when-needed). If the policy restricts combinations, ask whether a permitted choice can actually realize the loss. If a rival allows several outcomes, establish what would distinguish the accounts before treating a shared observation as agreement. A question about *which rival* made a prediction, why it did so or how to vary its mechanism can require more than the predictions.

When a proposed change is still out of reach, [use the missing condition to design a way to bring it about](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943---construct-an-explained-candidate). If you cannot yet name an action, [look for another use of a familiar means](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv42---turn-a-familiar-means-into-a-source-of-effects). An explanation can remain a useful source of designs after another explanation wins the comparison.

**Strategy (notation‑neutral).**

1. **Seeding and constructors.** Declare the explanatory question, hypothesis space and permitted variation operators in the MethodDescription. Initialize with admissible seeds: known explanations, random draws under that grammar or prior hypothesis-bearing epistemes with their grounds and limits. State how each operator changes the explanatory claim. For replacement, identify the contribution that changes. For combination, give the assumption about how the mechanisms act together. When there are no seeds, use the declared finite enumeration or sampling rule. To devise one, take a step that could account for the finding. List alternative inputs, mechanisms or observation rules the subject permits there. For a first explanation follow one alternative forward to the finding and state what else would have to hold. Vary that account by substituting one alternative or combining compatible ones. Decide which combinations to enumerate or how to sample them under the policy and budget.
2. **Construct and assess.** Apply the selected variation operators to the seeds or retained candidates within the budget; record each resulting hypothesis and its parent/operator provenance. Then test candidate must-constraints for comparison and evaluate each required Q component. Keep an excluded candidate and its reason distinguishable from a candidate not yet generated. Maintain up to K retained entries per declared cell; obtain only the N, ΔDiversity_P and Surprise readings used under C.17, and any required retained-set illumination report. If a full cell would displace an incumbent, evaluate the archive with the proposed replacement when the question concerns its resulting coverage or dispersion. The admission rule itself may use another criterion, such as the performance of the two candidates in that cell. Apply the declared deduplication rule to the return for which it is valid. Keep distinct candidate identities or a way to recover them when the commission asks for every qualifying candidate. A common cell alone establishes only agreement on the cell descriptors.

   **Before dropping a candidate**, start from a variation the successor might need. If none is named, take an observation the candidate fails to predict or imagine a change in a condition it relies on. Follow the changed condition to a step that used it. Try adapting that step or varying its inputs and derive the resulting prediction, even if the original prediction still holds. For a failed prediction, work back to the step that produced it and try a replacement. Which earlier candidates can supply it? Work back through each available constructor to the inputs it needs together. Charge the work to recover them as well as the variation itself. Losing one candidate costs that opportunity if a feasible route used it and no remaining route fits the means and deadline ([C.40 §4.2](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4042---continue-without-losing-the-question-or-the-material)). Test planned removals together. [Which inputs must you secure before you know which comparison will be needed?](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18443---can-i-build-the-next-front-just-from-this-one) If recovery takes time, [which arrivals must you notice](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18446---what-can-i-set-aside-before-more-candidates-arrive)? An unchanged front can hide this loss.

   **When reopening a rejection**, recover what happened. A prediction may have failed, the comparison or archive may have excluded the candidate, or the test may have cost too much. Trace the changed observation or assumption to every explanation that relied on it. A cheaper test changes what can now be learned. Derive its discriminatory power separately (§10).
3. **Budget‑bounded loop.** Iterate until the budget or declared coverage-convergence condition is reached, or the applicable C.19 policy ends active exploration; report the front over the eligible comparison population under the declared `DominanceSet` and any applicable ε policy. To extend the front beyond that population, account for the remaining eligible possibilities under C.18:4.4. By default use the declared `Q` components. For policy exceptions and the treatment of `Use-Value`, see §5.
4. **Traceability.** Keep the generator settings, grids/metrics versions, seeds, policy, `TimeWindow`, filled cells and each exclusion’s reason recoverable in the generation and comparison account. Use C.18 for the archive and front returns. State how the final set was produced, including `ε`, `K` and deduplication. Keep any decision rationale required by the use in that account; reuse an adequate account.
5. **Algorithmic freedom (informative).** Implementations MAY use MAP‑Elites/illumination, novelty search with local competition, Bayesian/surrogate‑assisted search, or deterministic enumerations; a tolerance that defines dominance belongs to the stated comparator. When ε or a knee-point rule is used only to thin an already computed front, preserve that front and identify the thinned return separately. For a promised approximation, establish the stated error guarantee over its domain. A coverage guarantee needs an attainable representative within the promised tolerance for every outcome it covers.

### B.5.2.1:5 - Implementation & Binding into **B.5.2** (two injection points)

**Step 2 — Generate candidates.**
**Before generation.** Establish the Method’s applicable input/seed conditions. For actual generation Work, satisfy its independently applicable authority, assignment, scope, window, budget and permission conditions, including USM coverage and an enactable RSG state when the governing use requires them. A theoretical candidate comparison does not acquire a fictional performer or permission gate. A generated candidate’s ConstraintFit is assessed after construction and controls its admission to the specified comparison.

For a generation task, use NQD-Generate or justify an equivalent. Can the proposed generator construct the required explanations and preserve their relevant differences, measurements and further variations within the available budget? Equal scores can hide a loss of the ability to vary a mechanism (§10). A service can run the generator and a different team can assess the resulting candidates. To assess an existing package, recover the population, measurements and provenance needed for that comparison. A fresh run remains due when separately commissioned. Attribute generation and assessment to the contributors whose work supports each claim. Report diversity within the declared reading. An assurance claim needs its own grounds.

**Step 3 — Plausibility filters.** Compare the candidates whose predictions or mechanisms could answer the explanatory question. A candidate dominated on the chosen coordinates can predict an observation the front leaves unexplained. Restrict this comparison to the front when the exclusions preserve the answers needed here. Apply B.5.2’s plausibility criteria:

* **Falsifiability / probeability** → require an interpretable implication or possible discriminating contrast under B.5.2. Keep a meaningful conjecture distinguishable from the present availability or worth of its check.
* **Explanatory power** → compare what each candidate explains, under which assumptions and what it leaves open. Where a Q improvement bears on that comparison, show which part of the question it helps answer (§4, §10).

Apply B.5.2 to return a qualified prime conjecture when its comparison warrants one, or an explicit abort, defer or split result. Deduction, evidence acquisition and action choice remain separate questions.

For the primary dominance test, identify the eligible assessed candidates and compute their front under the declared `DominanceSet` and applicable tolerance. When the Context consumes the ordinary default, that means the declared `Q` components. For a tie, apply the declared rule to the constituted results it requires. For example, a policy may distinguish candidates by `Use-Value` outside `Q` without changing the front (C.19 §4.1a). Optional archive or telemetry readings retain their declared use; promotion into dominance requires an explicit policy. `Use-Value` remains non-dominant unless the active `Q` tuple includes it.

**Fallback when no narrower local policy is specified**
> Use the ordinary default `DefaultId.DominanceRegime` from `G.Core/G.5` together with the active `C.19` policy-side defaults; in ordinary Q-front use this means the declared `Q` components, with `ConstraintFit=pass` as the **candidate admission condition for that front**, assessed after generation.
> **Tie-breakers:** use only the constituted `Novelty@context`, `ΔDiversity_P`, `Surprise` or `IlluminationSummary` results named by the active C.19 policy. `IlluminationSummary` remains report-only unless that policy names a tie-break or promoted use. Unused optional readings need not be produced.
> **Archive:** `K=1`, `ε=0`, deduplication in `CharacteristicSpace`.
> **Policy family.** Use an uncertainty-aware exploration policy with a declared regime key. To set a share for seeking rival explanations, work back from the observations that could distinguish them and the opportunity to act on the result. Include what their pursuit would displace ([C.19 §4.0](../09-part-c---kernel-extension-specifications/36-c-19---explore-exploit-live-pool-governor.md#c1940---develop-the-continuation-basis-when-needed)).
> **Provenance (minimum):** record `DescriptorMapRef.edition`, `EmitterPolicyRef`, `TimeWindow`, and the seeds used; include `DistanceDefRef.edition` when the run uses a distance definition. If a threshold is used for deduplication, recover its value, basis and unit from the applicable policy or supply them with the run (C.19).

**Scope of the coordinate claims.** Record the **BoundedContext** and **TimeWindow** that qualify each coordinate result.

**`Surprise`: scope and default role.**
Use `Surprise` as a secondary tie-break only when the active C.19 policy names that use, among candidates otherwise Pareto-equivalent on the declared primary characteristics. A policy may explicitly promote `Surprise` into dominance with its constituted basis. If the policy does not use `Surprise`, omit it from the comparison. Supply any separately requested reading under C.17 §4.3.

#### B.5.2.1:5.1 - Distinguish the returned results

Identify the population used for the front, the coordinates in the `DominanceSet` and the distinct answers the commission requires. Preserve its computed front before thinning. Report retained candidates under their archive policy when an archive is due (CC‑B.5.2.1‑4a). A shortlist answers a subsequent selection question. A budget stop records the end of the run. For a report on niches actually tested, include the applicable tests, including tests whose candidates were discarded. For an exact front over the full hypothesis space, establish how the rest of that space is covered.

### B.5.2.1:6 - Conformance Checklist (normative)


**CC‑B.5.2.1‑1 (CHR discipline).** If this pattern is applied in a Context, that Context **SHALL** declare the Creativity‑CHR **Characteristics** used by the generation and comparison with **A.18**‑style templates (type, unit/range, polarity).

**CC‑B.5.2.1‑2 (Instrumented generation).** When Step 2 calls for new generation, the performer **SHALL** invoke *NQD‑Generate* or use a Context-specific generator justified as equivalent for the required hypotheses, distinctions, measurable Characteristics and any further variations required within budget (§5). A matching existing package may supply a commission to assess the returned candidates. A commission to perform a new run requires that execution.

**CC-B.5.2.1-3 (Diversity coupling).** An addition score `D` SHALL identify the candidate and retained baseline to which its `ΔDiversity_P` applies, with the common measurement basis required by C.17:5.1. For the score used in a past decision, recover the baseline used then. For a claim about the net change from several admissions or a replacement, account for the resulting membership on both sides of that comparison.

**CC-B.5.2.1-Eligibility.** The MethodDescription SHALL state applicable input/seed conditions. Any actual generation Work SHALL meet its independently governed authority, assignment, scope/window and permission conditions. Assess each generated candidate’s must-constraints before admitting it to the comparison/front that consumes ConstraintFit; a result about that candidate SHALL NOT be a precondition for creating it. Preserve exclusions and their reasons.

**CC‑B.5.2.1‑4 (Non‑dominated candidate front).** The *CandidateSet* **MUST** include the front for the identified eligible comparison population under the declared `DominanceSet`. A claim of completeness for a wider domain SHALL account for that domain at the requested distinction between candidate identities and objective values (C.18:4.4). If the Context consumes the ordinary default, cite that consumed `DefaultId.DominanceRegime` rather than restating one local default doctrine. Every exclusion SHALL retain its reason.

For a dominance exclusion, identify the eligible rival and decisive coordinates when known. Under uncertainty establish that at least one joint account fits. For exclusion, show that whenever the candidate is eligible, some eligible rival dominates it in that account. The rival can change. To guarantee membership show eligibility and absence of any dominating eligible rival in every account. If the verdict varies, report the uncertainty (C.18 §4.4). Cite the rule for deduplication, archive retention or thinning when used. Preserve the complete computed front for its stated population before thinning and label the thinned result separately.

`N`, `D=ΔDiversity_P`, `Surprise`, `IlluminationSummary`, and similar signals enter dominance only under an explicit recorded promotion policy; otherwise they remain archive, tie-break, or telemetry signals.

**CC‑B.5.2.1‑4a (Archive companion when retained exploration is in scope).** If the active policy depends on retained exploration, stepping-stone retention, or open-ended search, the emitted candidate package **MUST** include the corresponding `ExplorationArchive`. Supply the archive when the commission calls for it. Where the commission permits a run without an archive and the policy allows that mode, cite the policy id for the choice.

**CC-B5.2.1-5 (Hypothesis-led testing).** Before claiming empirical corroboration, the practitioner SHALL derive the consequences needed to interpret the test and retain how the tested hypothesis was obtained. Generation SHALL NOT assign an assurance level, require a new experiment or prescribe the next reasoning contribution independently of the receiving question.

**CC-B.5.2.1-6 (Coordinate comparability).** Dominance SHALL use compatible readings on each declared coordinate and its polarity. Any required transformation SHALL be explicit and preserve the comparator's relevant order distinctions; heterogeneous units across different coordinates alone SHALL NOT trigger mandatory normalization.

**CC‑B.5.2.1‑7 (Use‑Value separation).** If Use‑Value (C.17 §4.2) is recorded outside the active `DominanceSet`, it SHALL remain outside Assurance scores and MAY inform decision lenses (Decsn‑CAL). If the Context places `Use-Value` inside the active `Q` tuple, record that declaration together with its objective id / acceptanceSpec. Do not alter **R/G** semantics based on side-measure Use‑Value. (see **C.17 §4.2** for `Use-Value` and `ValueGain` definitions)

**CC‑B.5.2.1‑8 (Provenance).** Each `h_i` in the *CandidateSet* **MUST** reference its `provenance_i` sufficient to reproduce scores given the same `Policy(TimeWindow)`, score/metric versions, and `DeterminismSeed?`.

**CC‑B.5.2.1‑9 (Secondary metrics).** **I (illumination)** and **S (surprise)** SHALL be used only for tie‑breaking/reporting unless explicitly promoted by policy; the **primary dominance test uses the declared `DominanceSet`**, which under the ordinary default means the context-declared `Q` components.

**CC‑B.5.2.1‑10 (Cell capacity & ε).** If `K>1` or `ε>0` are used, the values MUST be declared and recorded in provenance; any thinning after recording the front SHALL be documented in the generation and comparison account.

**CC-B.5.2.1-11 (Dominance set).** If the Context consumes the ordinary default `DefaultId.DominanceRegime`, the active dominance set **SHALL be the declared `Q` components** and provenance **SHALL** cite that consumed default plus the active C.19 policy or lens id. Any `Novelty@context` or `ΔDiversity_P` tie-break SHALL be named by that policy and use a constituted result on a compatible basis; an unused optional reading need not be produced. Promotion into dominance SHALL be explicit and recorded with the policy id.

### B.5.2.1:7 - Effort and first use

**Preparing or using a search.**

* *Added steps:* selecting descriptor **Characteristics** and granularity; reading the returned front. Use the front for the requested coordinate comparison. For an explanatory question, include any candidate whose specific prediction or mechanism could change the answer.
* *Mitigations:* a compact comparison note or table can suffice. Keep the required coordinate meanings and provenance available, and reuse applicable Context grids and metrics.
* *First use.* Recover what the recipient wants compared and which choices are yours. For a returned search, inspect the front over its assessed population and any required archive under the applicable policy. For a new search, use agreed inputs or construct the required spaces and characteristics under §4, declare the generator, policy, budget and stopping condition. A design is usable when its executor can perform the search and interpret what its results would establish. When execution is commissioned, run it and return the results obtained. Apply B.5.2’s plausibility criteria when the work calls for an explanatory judgement.

### B.5.2.1:8 - Placement in the Reasoning Cycle (ADI)

This pattern structures candidate hypothesis exploration within B.5.2. A receiving use determines whether deduction, evidence acquisition, assurance or action choice is needed next. Actual development transitions meet B.5.1's project and domain conditions; a conjecture does not itself make that transition.

### B.5.2.1:9 - Context‑Level KPIs (optional, informative)

Use a measure only where it informs the work. For cycle rates below count cycles with one selection. Report multiple selections and no selection separately or state a rule for those cycles before combining them. For a share with no eligible observations report the absence of a denominator. These indicators do not govern admission.

1. **Profile-specific assurance progression (optional).** When a receiving domain uses an assurance-level profile, report the fraction of cycles whose candidate meets a named level under that profile within the policy window. Name the claim, use and satisfying evidence; omit this KPI when no such profile is used.
2. **Frontier‑Hit Rate (FHR).** % of cycles where the chosen candidate lies on the **Pareto front** of the eligible population compared at selection time under the declared `DominanceSet`; track novelty/diversity contribution separately as archive, tie-break, or policy-promoted evidence.
3. **Coverage Gain (ΔI, report).** Change in the illumination summary of the retained archive over a cycle, measured with its stated descriptor grid and occupancy rule.
4. **Exploration Cost Ratio (ECR).** Under one resource metric, divide generation cost by positive downstream analysis or evidence-acquisition cost savings relative to a stated comparison baseline. State whether the savings are measured or estimated and identify the comparison or estimation Method. If positive savings are not established, report the costs and the supported saving result or unresolved saving claim separately.
5. **Refutation Learning Yield (RLY).** Among *refuted* candidates, report the percentage that added new coverage or contributed a specified increase in Surprise. For the Surprise branch, identify the constituted result and its baseline or reference set, and use a declared comparison rule on a compatible basis to determine whether the candidate counts.

### B.5.2.1:10 - Archetypal Grounding

**Explanatory rivals and a separate next action.** In a constructed service case, O1 is a latency rise above eight concurrent requests, O2 an increase in blocked threads, O3 a higher cache-miss rate, and O4 normal latency in a serial replay. The question is what explains this contrast. These are stipulated teaching inputs, not empirical results about a real service.

**Construction.** Declare hypothesis grammar v1 with three mechanism flags: lock contention, cache churn and scheduler stalls. The seeds are A, a lock-contention explanation, and B, a cache-churn explanation. NQD-Generate enumerates two declared variations: combine A with B to construct C, an interacting lock/cache explanation; replace A’s mechanism with scheduler stalls to construct D. The finite budget is four hypotheses including the seeds. Provenance records each seed, constructor and resulting claim. The comparison’s must-constraints are that a candidate addresses these service observations using the declared mechanism grammar and predicts at least one of O1–O4. A rival’s silence on an observation leaves its prediction open. All four pass after construction.

**Coordinates and comparison.** Q has two ordered count Scales: predicted observations among O1–O4, maximized, and auxiliary assumptions not established by the case facts, minimized. Prediction coverage is calculated under each candidate’s stated auxiliary assumptions; it is not independent confirmation.

A predicts O1/O2/O4 with one unverified lock-scope assumption. The seed cache model B predicts O1/O3 from the stipulated inputs with no additional assumption. C predicts all four using the lock-scope and lock/cache-coupling assumptions. D predicts O1/O4 using unverified scheduler-threshold and recovery assumptions. Their complete comparison is:

| Hypothesis | Descriptor (lock, cache, scheduler) | Predicted observations ↑ | Unverified auxiliaries ↓ | Novelty | Front result |
| --- | --- | ---: | ---: | ---: | --- |
| A: lock contention | (1,0,0) | 3 | 1 | 0 | retained |
| B: cache churn | (0,1,0) | 2 | 0 | 2 | retained |
| C: interacting lock/cache | (1,1,0) | 4 | 2 | 1 | retained |
| D: scheduler stalls | (0,0,1) | 2 | 2 | 2 | dominated by A, B and C |

The declared DominanceSet is exactly the two Q coordinates, with ε=0. Novelty is Hamming distance on the three Boolean flags to the preceding archive containing A only; it is an integer count from 0 to 3 and stays outside dominance. The descriptor grid has one cell per flag tuple, K=1. Exact duplicate claims are removed; none of these four is a duplicate.

Our archive keeps one candidate in each occupied cell, so D stays available despite domination. The comparison uses no diversity increment, Surprise or IlluminationSummary.

A, B and C form the complete front. Each trades prediction coverage against auxiliary assumptions. Under C.18 record the unthinned front separately from the archive {A,B,C,D}. Name the generation procedure, seeds and operators. A reviewer can recover the front from four rows. Repeating the enumeration would require another execution under the requested conditions.

**What do the counts hide?** A rival predicting O1, O3 and O4 with one unverified assumption would tie A on Q. For blocked threads keep the proposed mechanism and whether it predicts O2. Of these two, only A predicts O2. This comparison tests the coordinates. The run still has four hypotheses.

**Qualified abductive result.** For O2, admit explanations needing at most one unverified auxiliary. Under B.5.2, A is the qualified prime conjecture, conditional on lock scope. If the blocked threads never wait on that lock, the explanation fails. C needs two assumptions. B and D leave O2 unexplained.

A leaves O3 open. Return to the full contrast. C predicts all four on two unverified assumptions. The limit for O2 does not exclude C here. Check the assumptions or find another ground for preference. Generation and counts supply no assurance level or empirical corroboration.

**Next-use choice.** The immediate question is whether to pursue A for O2. The existing traces distinguish waits on this lock from other waits for the affected threads. Spend the available hour reading them if the choice warrants it. A record of blocked time alone would not identify the lock. C’s combined intervention takes three. This C.11 choice leaves C on the front and D in the archive. Permission to act is a separate question.

**Reopening the choice in this example.** Suppose a new facility brings the combined intervention within the hour. This removes the time objection. An improvement after changing both the lock and the cache could still have two independent causes. What would single out coupling?

For example, add two specific accounts to guide the test. In one, a cache miss makes the thread wait for the lookup to finish before releasing the lock. In the other, the same extra wait occurs after release. Hold the request sequence and the lock settings fixed. Arrange a hit and then a miss for the same lookup in matched replays. With other delays fixed, only the first account predicts a longer holding time on the miss. Can the facility distinguish those holding times within the hour? A measurement of overall latency alone could leave both accounts open. These additional assumptions supply a new comparison (C.28.CM §§4.5–4.6).

Return to the original choice. A shorter test leaves the limit of one unverified assumption for the O2 enquiry intact. Evidence against the lock-scope assumption would call for revisiting both A and C, even if only A had been investigated. The front alone would not tell the next investigator which assumption they share.

**Will keeping D help the next search?** Suppose a new operator takes D as input and makes the scheduler threshold depend on queue length. The only other way to obtain D is to apply the replacement to A. With one operation left, a successor holding D can try the refinement. Starting from A would take one operation to recreate D and another to refine it. Now allow a direct refinement from A. Losing D need no longer cost that opportunity. The earlier front stays the same. To establish actual reuse, find which explanation the successor used and what they did with it.

#### B.5.2.1:10.1 - Will the next investigator still find rival predictions?

In a second service, earlier warning has always come with priority access. Work finishes in time. Was the extra time decisive, or did priority get the work through? Keep priority as it was and vary the notice. Then hold notice fixed and vary priority. Suppose both changes can be made separately and we have the following rival explanations.

* Either advantage alone suffices.
* Early warning is necessary and sufficient.
* Priority is necessary and sufficient.
* We need both advantages.

Suppose all four predict success with both advantages. Try early warning alone. The first two predict success, the other two failure. Suppose the archive groups candidates by whether early warning alone suffices and keeps any one from each group. The next investigator can still see the disagreement over early warning alone. Could they also find a disagreement over priority alone?

[Check the possible unanimous answers](41-b-5-2-1---instrument-abductive-hypothesis-generation-with-no.md#b5214---solution--nqd-generate-and-its-c18-records). The first and third accounts would both predict success with priority alone. The second and fourth would both predict failure. Either unanimous pair can survive. To keep both disputes, one possibility is to reserve the second and third accounts together. Their predictions differ on each trial. That choice still loses the first and fourth explanations. To recover **each account’s predictions** for both trials from its cell alone, use all four pairs of predictions as separate cells. [How many places would still protect both disagreements if selectors could choose freely within each of the original two groups?](../09-part-c---kernel-extension-specifications/36-c-19---explore-exploit-live-pool-governor.md#c1954---how-would-the-governing-lens-change-the-allocation)

Before investing in those comparisons, establish whether earlier notice can really vary without changing priority and whether the trial itself changes which jobs get recorded. If notice and priority always come together by design, what could we vary closer to the operation that uses them?

### B.5.2.1:10a - Trade‑offs & mitigations

* **Cognitive effort.** A short comparison can help a reader use the front or archive (§7). Keep the coordinate meanings and provenance available. If the reader must compare explanations, check whether the summary still lets them recover the rival predictions or mechanisms that could change their answer (§4).
* **Locality.** Reuse novelty/diversity readings only where their declared comparison basis and supported use remain applicable. If a change affects that basis, obtain the needed new reading or establish a suitable mapping and its loss boundary.
* **Metric gaming & collinearity.** Check whether using correlated Novelty and Surprise readings changes the intended comparison or pool treatment. Preserve both when their distinct meanings matter; revise an unsuitable joint-use rule through the declared policy and record the rationale.

### B.5.2.1:11 - Related Patterns

* **Extends:** **B.5.2 Abductive Loop** (Step 2/3 operationalization).
* **Driven by / feeds:** **B.5 Canonical Reasoning Cycle**, **B.4 Evolution Loop** (Observe/Refine).
* **Uses:** **A.17/A.18** for characteristic discipline and **B.5** for choosing reasoning contributions. **May** refer to Context‑specific MAP‑Elites/novelty‑search implementations in the MethodDescription. C.17 (Use‑Value / ValueGain, normative definition).

### B.5.2.1:End

---
