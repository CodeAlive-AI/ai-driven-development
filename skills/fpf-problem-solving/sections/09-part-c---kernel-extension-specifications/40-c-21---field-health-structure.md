## C.21 - Field Health & Structure (Discipline-CHR)

> **Status:** Stable
> **Type:** Pattern

> *Purpose.* Characterize the health, maturity, and structure of a scientific or engineering discipline in a typed, reviewable way, without collapsing the result into taste, anecdotes, a dashboard view, an audit label, or one score. C.21 defines discipline-health Characteristics and the conditions under which their readings may be compared. It does not make a dashboard, publication, record, or Work occurrence part of the discipline.

### C.21:0 - Use This When

Use this pattern when you need to characterize the health, maturity, or structure of an already identified discipline for an assessment or decision. Typical questions concern reproducibility, formal standard status, actual adoption, cross-tradition alignment, disruption balance, evidence resolution, diversity, engineering-claim recoverability, or pressure to mistake representations for their subjects.

**What goes wrong if missed.** Field-health claims become labels: incompatible readings are compared, ordinals are averaged, formal approval is treated as adoption, one reads entropy as concentration, stale evidence looks current, and a dashboard or standards list is treated as the discipline or as proof of health.

**What this buys.** The practitioner can state and interpret a bounded health claim, compare compatible readings and identify what additional measurement or correspondence a proposed use needs.

**First useful move.** Start with the question about the field and what the recipient will do with the answer. Which practitioners, claims or occasions does the answer concern? Try two possible answers. Trace what you would observe about the work in each case. Look for a Characteristic whose values would distinguish the answers (§4.1). Hold the proposed reading fixed. Could a change in who did what, which cases were observed or when the work took place change the answer or its grounds? If so, recover the missing distinction. State the population or corpus and period covered. If the recipient needs several conditions to hold together, establish which must hold for the same units or at the same time. Report the supported answer. A single reading or a bound can settle the question. Complete any further check or explanation due.

**Not this pattern when.** Use C.20 to decide whether the candidate is a discipline, C.16 to construct a measurement, A.19 for comparison or aggregation work, F.9 only when the use relates distinct local senses, E.24.PUB for audience availability, G.12 for a reusable dashboard view, and G.4 for a selected formal acceptance interface. C.21 supplies none of those results merely by naming a health Characteristic.


### C.21:1 - Problem Frame

A discipline can persist as its constituents and associated epistemes, practices, standards, institutions, and Work change. Teams routinely say “replication is improving,” “the field is fragmented,” or “standards are converging.” Such a sentence can be useful before it becomes a dashboard row, but any relied-on comparison needs exact Characteristic, Scale, scope and comparison-basis semantics, with measurement conditions when measured readings are used.

C.21 treats health as separately typed coordinate claims, not one scalar health value. A threshold or preferred band belongs to the receiving decision rule rather than the Characteristic; use G.4 when its formal acceptance interface is selected. A dashboard represents already constituted claims.

### C.21:2 - Problem

Five recurrent failures make discipline-health claims unreliable:

1. **Object collapse.** A definition set, Method, MethodDescription, measurement Work, result episteme, series episteme, publication occurrence, form, and carrier are called one “DHC artefact.”
2. **Scope slippage.** `ClaimScope` and a selected `TargetSlice` are treated as interchangeable, although the scope states where the claim holds and the slice is only an optional computation or publication input.
3. **False crossing.** Different sources or editions are assumed to require a Bridge even when C.16 direct-comparability conditions hold; conversely, distinct local senses are compared without their obtaining F.9 relation and loss account.
4. **Scale collapse.** Formal recognition is ordered with adoption, alternative ratios are called one Characteristic, or entropy and HHI are placed in one field despite measuring different properties.
5. **Assurance inflation.** A cheap readable claim is forced through evidence graphs, registries, dashboard pins, and publication machinery that its receiving use does not consume.

### C.21:3 - Forces

| Force | Tension |
| --- | --- |
| Comparability vs nuance | A wider field picture is useful, but exact definitions, populations, windows, schemes, and local meanings must survive. |
| Readable minimum vs replay | One ordinary claim should be cheap; a numerical comparison or reusable series needs enough identity to be repeated. |
| Ordinal vs interval or ratio | Ranks and categories invite illegal arithmetic. |
| Formal status vs actual adoption | Approval by a standards body and use by a population can vary independently. |
| Direct comparison vs cross-local relation | Compatible readings compare directly; a comparison that relies on a cross-local semantic relation needs its truth, bounded use, and loss account established separately. |
| Recency vs stability | Health changes through time; a trend needs explicit windows and current definition editions. |
| Evidence vs publication | Support, measurement, series content, dashboard representation, and audience availability answer different questions. |

### C.21:4 - Solution — Discipline Health Characterisation (DHC)

#### C.21:4.0 - The objects used by DHC

“DHC” names this vocabulary and method of use.

| Object | What it is | What it is not |
| --- | --- | --- |
| DHC Characteristic and Scale declarations | Exact A.17 Characteristic and A.18 Scale definitions, with Unit and polarity when applicable. | A dashboard field or a health verdict. |
| `DHCDefinitionSet` when a reusable selection is needed | One C.2.1 episteme about the already identified discipline. Its ClaimGraph states the intended use and selects exact Characteristic, Scale, Unit, and measurement-definition editions. | A slot-set kind, the discipline, or a publication. Ordinary one-coordinate use needs no such episteme. |
| `DHCMethodRef.edition` | The existing C.16 measurement-definition value for one Characteristic and Scale. It resolves the exact `U.Method`, any `U.MethodDescription` edition, model, calibration basis, uncertainty treatment, construction, and time or population policy used by the reading. | The Method, MethodDescription, measurement Work, or result. |
| DHC coordinate result | A C.16 measurement result and, when persisted as a claim, one C.2.1 result episteme about the discipline. | A time-series publication, dashboard row, or acceptance decision. |
| `DHCSeries` when repeated use needs one | One C.2.1 episteme whose EntityOfConcern is the discipline and whose ClaimGraph orders exact coordinate-result episteme refs by window under one intended use, ClaimScope, comparison basis, and definition basis. Changed claim content identifies another episteme; historical continuation is tested separately under C.2.1's applicable edition rule. | A publication occurrence, form, carrier, table, or the Work that assembled it. |
| dashboard row or slice | A C.29 or G.12 representation over exact result or series refs. | The result, evidence, series episteme, publication, or discipline. |
| publication occurrence | An obtaining E.24.PUB availability relation among one selected episteme edition, audience declaration, bounded-use declaration, form, carrier, and availability interval. | Rendering, upload, release, measurement, or series-assembly Work. |

Rendering, measuring, assembling a series, uploading, and maintaining availability may each be Work when performed. A work record or carrier does not make that Work occur.

#### C.21:4.0a - One replay basis for every persisted coordinate

Every persisted, compared, aggregated or published C.16 measurement coordinate makes the following values recoverable. This is a field group, not another public kind. An ordinary non-measurement health claim retains its own support; writing or publishing it does not create a measurement chain:

`DHCReplayBasis := <DisciplineRef, IntendedUse, ClaimScopeRef, ComparisonBasis, CharacteristicRef.edition, ScaleRef.edition, UnitRef.edition?, DHCMethodRef.edition, MethodRef, MethodDescriptionRef.edition?, MeasurementModelRef.edition?, CalibrationBasisRef?, TimeOrPopulationBasis, DHCDefinitionSetRef.edition?, TargetSliceRef?, DistanceDefRef.edition?>`

- `DHCMethodRef.edition` resolves the same Characteristic, Scale, Method, MethodDescription, model, calibration, and uncertainty semantics named by the active fields. A mismatch is not repaired by choosing one field as “primary.”
- `DHCDefinitionSetRef.edition` appears only when a named reusable definition selection exists.
- `TargetSliceRef` appears only when the named computation or publication consumes an A.2.6 selection. Every selected slice must be shown to belong to, or otherwise be covered by, the authoritative `ClaimScope`; the slice never substitutes for that scope.
- `DistanceDefRef.edition` appears only when the Scale comparison or target-distance rule uses a separately declared distance.
- Evidence paths, lane tags, currentness, assurance, acceptance, public names, and publication refs are added only when the receiving use consumes those separate results.

#### C.21:4.1 - Portable Characteristics

Each bullet below names one exact Characteristic and Scale family. A DHC use selects only the coordinates needed by its question.

1. **ReproducibilityRate** — ratio in `[0,1]`, Unit `replicated_claims/tested_claims`, for a nonempty tested population. Identify which claims were actually tested and how they entered the denominator. If several teams tried the same claim, say which results suffice to count it once. Declare the protocol, independent-team condition, source corpus or cohort and time window. A higher ratio means a greater share replicated among the claims tested. An estimate for a wider population also needs grounds for extending the result to the untested claims. To find teams that reproduced a body of work, turn the question around. Hold the team fixed across the claims, recover its preparation and help, and count the teams passing the stated test for that body of work. For a future assignment, trace what each success required. Will the same help, skills and conditions be available? Check that the team could undertake the required replications together within the agreed limits. A team may have used the same allowance on separate occasions. If only the success count per claim survives, [C.2.2 §4.3.1](04-c-2-2---reliability-r-in-the-f-g-r-triad.md#c22431---who-passed-enough-tests) gives the possible and guaranteed numbers meeting a threshold and the further information needed to nominate a team. That calculation requires a common set of teams and tests with binary outcomes. An unattempted replication can leave the outcome open.

2. **FormalRecognitionStatus** — nominal by default. Values such as `none`, `draft`, `approved`, `withdrawn`, or another lifecycle vocabulary belong to one named standards body and exact status scheme. Use an ordinal only when that scheme itself supplies a lawful order. There is no general `de facto < de jure` ladder and no default health polarity.

3. **PracticeAdoptionRate** — ratio in `[0,1]`, Unit `adopting_units/eligible_units`, for a nonempty eligible population. Identify the eligible units and state which units enter each reported denominator. Give the adoption criterion, window and treatment of partial adoption. With incomplete observations, distinguish confirmed adopters, confirmed non-adopters and units whose status is unknown. A rate calculated over respondents answers a question about those respondents. To estimate adoption across the eligible population, account for how units were observed and what is known about the others. For a threshold of `t` adopters, count confirmed adopters `a` and unresolved units `u`. The threshold holds if `a ≥ t` and fails if `a + u < t`. Otherwise both answers remain possible if the unresolved statuses are unrestricted. When recovering statuses, update both bounds after each inquiry. A bound or a shared constraint can settle the threshold before all statuses are known. If that was the whole request, stop. Check any other required conclusion or observation separately.

4. **AlignmentDensity** — ratio; Unit `obtaining_relations/100_compared_cells`. For `c > 0` compared F.17 cells and `r` distinct obtaining directed F.9 relations in that set use `100r/c`. For each counted relation, state its orientation and admitted-use qualifier; keep observed loss in its evidence account, separate from any bounded-use claim under section 4.2. Count the directed relations themselves, not directions of use (F.9 §4). A higher value means more such relations per 100 cells. A receiving policy can select a subset for a particular use (G.7). Report that selection separately. Any preferred health band needs a receiving criterion, using G.4 when formal acceptance is selected.

5. **DisruptionBalance** — interval reading over one exact disruption/consolidation method and corpus. A receiving use may select target-is-best polarity with an explicit target band and distance rule. The raw reading supplies no preferred band; use G.4 when formal acceptance is required.

6. **EvidenceUnitResolution** — ordinal, compare-only, under one exact segmentation scheme whose levels are nested, for example `artifact < section < claim < subclaim`. Higher means a finer addressable unit under that scheme. It does not say how many claims an artifact contains or how densely claims are supported.

7. **ClaimsPerArtifact** — ratio; Unit `claims/artifact`, with exact claim segmentation and nonempty artifact population. It measures claim breadth or packing, not support density. Declare a target band when the use needs one; no universal monotone health polarity applies.

8. **SupportAnchorsPerClaim** — ratio; Unit `anchors/claim`, with exact anchor admissibility and segmentation into a nonempty set of claims. It measures support-anchor density, not claim size. For coverage of a finite set, count the distinct claims in scope reached by admissible anchors. Every claim has at least one if and only if that count equals the number of claims in scope. Extra anchors on one claim can raise the average while leaving others without any (§6.2). It has no universal monotone health polarity.

9. **TraditionShareEntropy** — How uncertain is the tradition of one randomly selected contribution? For mutually exclusive, exhaustive categories with shares `pᵢ`, average the information `−log₂ pᵢ` over the draw. This gives Shannon entropy `−Σ pᵢ log₂ pᵢ` bits over positive shares. For a fraction of the maximum divide by `log₂ K` for a fixed set of `K > 1` categories. Hold the population definition, categories, log base and normalization fixed. Higher entropy means greater dispersion on that scale.

10. **TraditionShareConcentration** — How often will two independent draws from the same distribution come from the same tradition? They both come from category `i` with probability `pᵢ²`. Sum over the disjoint possibilities for a match to obtain the Herfindahl–Hirschman index `HHI = Σ pᵢ²`. Its complement `1 − HHI` measures the probability of different traditions. Name the chosen Scale and direction. An alternative concentration measure needs its own definition. A preferred band for either question and a rule for comparing answers across measures require separate grounds.

    A large share contributes quadratically to matches. A very small share contributes little to matches but can have high information per occurrence. In fact both HHI and entropy can rise. Take shares `a > 2b > 0` and an empty category. Move `2ε < b` from the smaller share, half to the larger and half to the empty category. Expanding the squares gives an increase of `2ε(a − 2b) + 6ε²`. The changes in entropy from the two occupied categories are bounded in magnitude by a constant times `ε` for sufficiently small transfers, since their slopes stay finite. The gain `−ε log₂ ε` from the new category then outweighs both. See §6.4 for a finite change.

#### C.21:4.1a - Engineering-grade extension Characteristics

A discipline-health use may add these coordinates when its question needs them. They do not become evidence, assurance, gate, release, Work, or project-authority results.

11. **EngineeringClaimJustificationRecoverability** — ordinal, polarity higher-is-more-recoverable. It asks whether the exact construction, source, model, lens, or relation carrying an engineering claim's force can be recovered for the intended use. Start with what the engineer has to establish. Trace the stated justification in the material available to the intended reader. Fix the preparation and conventions the engineer can rely on. Reconstruct each inference from those and the available material. Identify any premise or step you had to supply. If the material admits different readings of the stated justification, report what follows on all of them and what remains unsettled. Failure to find a step alone does not show that it is unavailable. A different argument can justify the same conclusion without recovering the one under review. Cite the direct pattern and rule and say how much of the argument that reader could recover.

12. **SemioSubstitutionPressure** — ordinal or ratio as separately declared, polarity lower-is-less-substitution-pressure. It asks how often a representation, fluent wording, record, dashboard, view or source chain is mistaken for its engineering subject, relation or claim. Choose occasions independently of reported mistakes. For each occasion, compare what the representation establishes with the inference actually drawn. To assess unaided judgement, recover the response before any hint. For ordinary use include the help available then. Check the grounds the practitioner actually used, including independent sources. For a rate, count established substitutions under the declared rule and give the denominator. Keep unclear cases unresolved (§4.1, item 3). Wording alone can show a risk.

When either extension is active, explain the claim kind or use boundary and the direct pattern or rule that supports the reading. Include a limit, prohibited use or reopen condition when it changes how the result may be used.

#### C.21:4.2 - Comparison and legality rules

1. **Direct same-semantics comparison.** Compare readings under the same Characteristic and compatible Scale semantics and scope. Measured readings also retain C.16's applicable measurement-definition, model, calibration, Unit and time or population conditions. State the basis used; different source labels or editions alone require no Bridge. For a claim about the whole field based on part of it, give the sampling or measurement assumptions that support the extension, or show that at least one account of the population fits the records and report what holds for every such account. Vary eligibility and outcome together when they depend on the same facts (G.12 §4.2). Restricting a report to the observed population changes the population it describes. A new observation may settle an answer under the existing model. For strict model refinement under B.5.MR, the new model must preserve the earlier assertions under the shared interpretation, admit at least one possible case and exclude an answer the earlier model allowed for the same inquiry.
2. **Cross-local comparison.** When a comparison relies on a semantic relation between distinct F.17 local senses, cite the exact obtaining F.9 Bridge only after its predicate and dependencies hold. Keep its separate C.2.1 bounded-use claim, with the use, direction, correspondence rule, permitted-loss tolerance, and polarity, distinct from observed loss and current reliance. To rely on this relation for the comparison, establish an affirmative claim for that use. Follow F.9's A.10 reliance branch or, for a named assurance claim, its B.3 branch for the same bounded use. If the assurance use requires an R adjustment, cite the applicable domain model and keep the adjustment in that use's AssuranceResult. The relation supplies none of ClaimScope, measurement, comparison, or acceptance semantics.
3. **Reference-plane crossing.** When a reading is used across distinct world, concept, or episteme planes, cite the exact crossing basis. Any R adjustment follows the named assurance-use and domain-model condition in rule 2. A dashboard row or source label does not establish the crossing.
4. **Cross-scale transformation.** A conversion, normalization, distance, or aggregate names its exact Method, Scale, legal operation, and loss or uncertainty. No common scale is inferred from similar labels.
5. **Freshness.** A persisted or reused coordinate carries its observation window and applicable currentness rule. Staleness leads to the receiving pattern's degrade, abstain, or reopen result; it does not rewrite the historical measurement.
6. **Target bands.** “Target-is-best” is not “higher-is-better.” A comparison to a band uses an explicit distance-to-band rule and keeps the receiving acceptance criterion separate from the raw reading.

**Did practice change within the field?** A pooled rate can rise when work shifts toward traditions with higher rates. Split the eligible work into disjoint groups covering the field under the same definitions in both periods. Write the pooled rate in each period as the sum of the group rates multiplied by their shares of the denominator. To ask how the later rates would fare on the earlier mix, weight both sets of rates by the earlier shares. The difference is the contribution of changing rates on that mix. The remaining difference comes from changing the shares at the later rates. To establish a change in the practice of the same units, follow them across the two periods or bound the change despite membership differences. A group with a positive reference share and no later observation leaves the first comparison open unless other evidence or a bound suffices.

If the decision concerns the field as it now operates, retain the effect of the changed mix. If it concerns where the exchange between knowledge and practice broke down, locate which work stopped drawing on a claim or stopped returning evidence for its revision ([C.20 §4.5](39-c-20---composition-of-u-discipline.md#c2045---require-a-composition-grounded-whole-characteristic)). Neither rate comparison identifies a cause.

| Scale family | Lawful ordinary operations | Prohibited shortcut |
| --- | --- | --- |
| nominal status | equality, membership, mode when justified | lifecycle ranking or arithmetic without an ordered scheme |
| ordinal resolution | order, median or mode where meaningful | mean, ratio, or affine arithmetic |
| ratio rate or density | operations allowed by its exact Scale and Unit | unit mixing or comparison across changed construction |
| interval balance | differences and target distance under its exact rule | ratios or silent target-band polarity |
| entropy and concentration | operations under their own definitions | treating entropy and HHI as interchangeable or assuming their changes always have opposite signs |

### C.21:5 - Three progressive uses

#### C.21:5.1 - Minimal readable health claim

State the discipline, intended use, one Characteristic, the ClaimScope, comparison or observation basis, time stance, and ordinary result. Name the support relied on. Stop when this answers the working question and any separately required check or explanation is complete. Do not require an EvidenceGraph, UTS row, registry, dashboard, definition set, series, or publication occurrence.

#### C.21:5.2 - Measurement, comparison, or aggregation

Apply A.18 to the operations on each Scale. For measured readings use C.16, make the DHC replay basis recoverable and identify measurement Work and result separately. For direct comparison use the same-semantics branch in section 4.2. For a comparison that relies on a cross-local semantic relation, add the exact F.9 branch. Open G.0, A.19, normalization, distance, evidence-reliance, or assurance only when the operation or receiver consumes it.

#### C.21:5.3 - Reusable series, dashboard, or publication

Create a `DHCDefinitionSet` only when a reusable selection of definitions is needed. Create a `DHCSeries` episteme only when the receiving use needs ordered coordinate-result refs across windows. Use G.12 for a dashboard representation and refresh wiring. When an audience must be able to obtain a selected edition, use E.24.PUB and keep the availability relation, form, carrier, and any publishing Work distinct. Public naming and registry behavior remain conditional on a named use.

### C.21:6 - Archetypal Grounding (five domains)

#### C.21:6.1 - Computer vision: direct comparison without a Bridge

Two `ReproducibilityRate` results concern the same named set of tested benchmark claims in matching 24-month windows. They cite the same Characteristic and ratio Scale editions, the same `DHCMethodRef.edition`, and compatible model, calibration and independent-team conditions. The team can compare the rates for that set. If two reports tested different subsets of a common benchmark, state what was tested in each. An inference about the common benchmark population also depends on how the claims were selected. The source reports have different publication editions, but no distinct F.17 local senses are being related, so no F.9 relation is required.

**Which team reproduced enough findings?** The rate alone may leave open how many teams succeeded on each claim. Now follow each team across claims. Which did it attempt, after what preparation and with whose help? Running the supplier’s program can reproduce a score while leaving independent implementation untested.

For example, count a claim as replicated if at least one independent team reproduces it. Ten such teams each try the same three claims. The numbers succeeding are 10, 7 and 1 respectively. The rate is 3/3. How many teams reproduced at least two? All ten reproduced the first claim. If the team that reproduced the third was among the seven that reproduced the second, seven qualify. Otherwise eight do. The general calculation gives the same upper bound. Nine teams would need 18 passes and could account for at most 9 + 7 + 1 = 17. With only the three totals and no further restrictions, at least seven qualify, but you cannot name one yet. To nominate one, inspect up to three team records (after three failures every remaining team qualifies) or have the record holder pick from four agreed names ([C.2.2:4.3.1](04-c-2-2---reliability-r-in-the-f-g-r-triad.md#c22431---who-passed-enough-tests)). Requiring **all three** changes the answer to zero or one.

**For a new assignment**, check whether the qualifying performances used the same preparation and help the team will have. To assess who can revise the supplier’s method, examine that work (C.22.1:7.1).

**A separate question about adoption.** Formal benchmark approval and actual benchmark adoption have separate results, `FormalRecognitionStatus` and `PracticeAdoptionRate`. Ten teams are eligible this quarter. Count a team as an adopter if it used the benchmark in a qualifying test during that quarter. The records establish use for four teams and no qualifying use for two. Either status remains possible for each of the other four, with no further joint restriction. Between four and eight of the ten could be adopters. A decision that requires at least six adopters is still open. Confirming qualifying use by two distinct teams among the four with unknown status would settle it even if the last two statuses remain unknown. The rate among the six teams with known status answers a different question.

#### C.21:6.2 - Biomedicine: evidence resolution without ratio substitution

An editor asks whether the corpus lets a reviewer locate support for each biomedical claim and how much support is cited. Choose the unit and the relation before asking for a count. `EvidenceUnitResolution = claim` under `ClinicalClaimSegmentation-3` says where support can be attached. `SupportAnchorsPerClaim = 2.4 anchors/claim` gives an average across the declared corpus. The same average can occur when some claims have no anchor, so inspect the claim-to-anchor links if coverage of every claim matters. Counting claims per artifact answers a question about documents.

#### C.21:6.3 - Software performance engineering: explicit cross-local use

The compared cells are `OpenTelemetry:SLO/latency-objective@E4` and `VendorB:SLO/service-level-target@E7`. For this example, take `F9-SPE-SLO-12` as an independently established directed F.9 Bridge from the OpenTelemetry cell to the VendorB cell under a satisfied predicate profile.

A separate C.2.1 bounded-use claim states suitability for “compare service-latency objective coverage in the 2026 survey” in that direction, using only rows with the aligned 30-day window and tolerating no rolling-window mismatch. The evidence loss note records that the target cell permits a different rolling-window convention; the comparison still requires current A.10 reliance on the bounded-use claim.

Count that directed relation once in the numerator of AlignmentDensity and the compared cells in the denominator (§4.1). The relation leaves other tracing-ecosystem comparisons open.

#### C.21:6.4 - Decision-making: entropy and concentration stay separate

For two independent selections of work from the same distribution, the chance of encountering different traditions is `1 − HHI`. For the expected information in the tradition of a single draw, use entropy (§4.1). Here the category set stays fixed at three.

**Both HHI and entropy can increase.** If the shares change from `1/2, 1/2, 0` to `3/4, 1/8, 1/8`, the leading share alone contributes `9/16` to HHI, above the old `1/2`. HHI reaches `19/32`, so the probability of drawing different traditions falls to `13/32`. The third tradition now has a share and entropy rises. Before the common normalization, `3 − (3/4) log₂ 6 > 1` bit because `6³ < 2⁸`.

#### C.21:6.5 - Evolutionary architecture: banded disruption

`DisruptionBalance` is computed over one declared corpus and method edition. Suppose the receiving policy prefers smaller distance to a target band, measured by the gap to its nearest edge outside the band and zero inside it. A rise that leaves the reading below the band improves its standing. The same rise starting above the band makes it worse. Use the band's actual distance rule (§4.2). Architecture decision records and fitness tests remain inputs or neighboring objects, not evidence that the field itself is healthy.

### C.21:7 - Making a health claim

1. State the question about the field and what result the recipient needs.
2. Identify the discipline under C.20. Select the Characteristics and Scales that distinguish the answers that matter for this use. Test the selection by varying the cases behind the same reading (§0).
3. State the ClaimScope, observation or comparison basis and period for each reading. If several conditions must hold for the same cases, identify the relation among the observations or a bound sufficient for that conclusion. Counts over separate groups can be accurate while leaving their overlap open.
4. For an ordinary claim, give the answer with its grounds (§5.1). Stop when it answers the question and any separately required check or explanation is complete.
5. For a measurement, comparison or aggregate, apply §5.2 before using that result. Give the claim with these grounds. Complete any checks or explanations still due. Continue to other uses only as required.
6. If the recipient needs an ordered account across windows, construct a series episteme from exact result refs. A local comparison or view can use the refs directly (§§5.2–5.3, G.12 §4.2).
7. Use G.12 when the needed dashboard represents measured DHC coordinate results.
8. If audience availability matters, establish E.24.PUB publication separately.

### C.21:8 - Bias-Annotation

C.21 counters dashboard, standard-status, popularity, and pseudo-precision bias. A public standard can have little adoption; a widespread practice can lack formal recognition; a dense relation map can preserve important losses; and a polished dashboard can represent weak or stale claims. The progressive path keeps the remedy proportional.

### C.21:9 - Conformance Checklist

| Check | Passing condition |
| --- | --- |
| `CC-C.21-1` | The discipline, intended use, ClaimScope, observation or comparison basis, and time stance are recoverable. Each Characteristic needed for the conclusion has a defined Scale. A joint conclusion has grounds that connect the readings for the units and period it concerns. |
| `CC-C.21-2` | `ClaimScope` is authoritative. A `TargetSliceRef` appears only when consumed and its exact relation to the scope is stated. |
| `CC-C.21-3` | A minimal readable claim may stop without a definition set, EvidenceGraph, registry, dashboard, or publication apparatus. |
| `CC-C.21-4` | Every persisted, compared, aggregated, or published measurement coordinate carries the active DHC replay basis; no generic “metric edition” substitutes for an exact object. |
| `CC-C.21-5` | Characteristic, Scale, applicable Unit, polarity or target rule, and legal operations are coherent. Ordinals are not averaged and Units are not mixed. |
| `CC-C.21-6` | Direct comparison uses the compatible-semantics branch in section 4.2, with C.16 conditions for measured readings. A comparison relying on cross-local semantic correspondence keeps the obtaining F.9 relation, separate bounded-use claim, observed loss and current reliance distinct. |
| `CC-C.21-7` | Formal recognition and actual adoption or convergence are separate Characteristics; neither reading proves health or SoTA. |
| `CC-C.21-8` | EvidenceUnitResolution, ClaimsPerArtifact, and SupportAnchorsPerClaim are separate; their constructions and Units are not interchanged. |
| `CC-C.21-9` | Distinguish entropy from concentration. Say what an increase in each means and declare any transformation and receiving Scale. |
| `CC-C.21-10` | Measurement definition, exact Method, MethodDescription, model, calibration, Work, result, result episteme, series episteme, dashboard representation, publication occurrence, form, and carrier remain distinct where present. |
| `CC-C.21-11` | Freshness, evidence reliance, assurance, acceptance, public naming, and refresh machinery appear only when a named receiver consumes them. |
| `CC-C.21-12` | Unknown inputs remain unknown under the receiving method; missing inputs are not coerced to zero or to a health verdict. |
| `CC-C.21-13` | Engineering-grade extension readings cite the direct pattern and rule and do not become evidence, assurance, gate, release, Work, or project authority. |

### C.21:10 - Common Anti-Patterns and How to Avoid Them

* Treating discipline health as one scalar before separately typed coordinates exist.
* Treating `ClaimScope` and `TargetSlice` as two spellings for one object.
* Requiring a Bridge merely because sources, schemes, or editions differ.
* Making a comparison that relies on semantic correspondence between distinct local senses without the obtaining F.9 relation and its use/loss basis.
* Ordering formal status and adoption on one universal maturity ladder.
* Calling `claims/artifact` and `anchors/claim` alternative Units of one Characteristic.
* Writing `<entropy/HHI>` as if either formula answered both questions. For uncertainty about one draw use entropy. For the chance that two independent draws from the same distribution belong to the same tradition, use HHI (§4.1, items 9–10).
* Treating a definition set, method description, Work record, series, dashboard row, or publication carrier as the measurement result.
* Requiring publication and assurance machinery before one useful health claim exists.

### C.21:11 - Consequences

**Benefits.** Field-health claims remain readable, scale-admissible, comparable when justified, and reusable without turning a dashboard or standard into authority.

**Costs.** A numerical or reused claim must expose its definition and comparison basis. A comparison that depends on semantic correspondence between distinct local senses additionally needs the obtaining relation, bounded-use claim, loss account and applicable reliance basis.

**Risks avoided.** The pattern prevents false maturity ladders, hidden polarity reversal, scope substitution, unnecessary Bridges, stale trends, treating a publication as a result, and treating a record as assurance.

### C.21:12 - Rationale

Discipline health has multiple dimensions. Reproducibility, formal recognition, adoption, alignment, disruption, evidence resolution, and diversity answer different questions and can move independently. Their definitions, measurement results, series, representations, and publications also change for different reasons. Keeping those distinctions explicit makes the result both more precise and easier to use.

### C.21:12.1 - SoTA-Echoing

| SoTA or practice anchor | Contribution used here | Use boundary |
| --- | --- | --- |
| Open Science Collaboration (2015), Munafò et al. (2017), and current reproducibility and metascience practice | Reproducibility, claim resolution, support visibility, freshness, and population definition remain separate coordinates and bases. | A field-level rate does not certify one claim as true. |
| Fortunato et al. (2018) and Wu, Wang, and Evans (2019) disruption-index work | Citation-based disruption and consolidation distinguish kinds of contribution within a declared corpus and method. Any preferred target band is a separate choice for the receiving use. | Disruption is not quality, truth, safety, or usefulness by itself. |
| Standards lifecycle and ecosystem-adoption practice | Formal recognition and observed adoption are separate. | Official status, popularity, and convergence do not prove one another or SoTA. |
| Plural-tradition and relation-mapping practice | AlignmentDensity counts exact obtaining directed relations with visible loss. | A relation count is not universal language, consensus, or authority. |
| Diversity measurement practice | For one draw, average the information in its tradition to obtain entropy. For two independent draws from the same distribution, add the squared shares to obtain the probability of a match in tradition (HHI). Both measures can rise together (§4.1). | Similar labels do not make their Scales interchangeable. |

### C.21:13 - Relations

* **Builds on:** C.20 for the discipline, A.17-A.18 for Characteristic and Scale, C.16 for measurement and comparability of measured readings, A.2.6 for ClaimScope and optional selected slices, and C.2.1 for result and series epistemes.
* **Coordinates with:** F.9 for actual cross-local sense relations; G.0 and A.19 for numerical operation, comparison, or aggregation; G.4 for a selected formal target-band or acceptance interface; G.9 for parity; G.11 for currentness and refresh; G.12 for dashboard representations; A.10/G.6 and B.3 only for named evidence-reliance or assurance uses; E.24.PUB for publication availability.
* **Constrains:** G.5 and G.10 when they consume a DHC coordinate: they carry the same active DHC replay basis rather than a generic method-spec or metric-edition pin.

### C.21:14 - Practitioner Quick Template

```text
Minimal DHC claim
  Discipline: <exact discipline>
  Intended use: <question or action>
  ClaimScope: <where the claim holds>
  Characteristic(s) and Scale(s): <definitions and what the readings distinguish for this question (§0)>
  For a joint claim: <what connects the observations for the relevant units and period, or a sufficient bound>
  Comparison or observation basis: <population/corpus/cohort/window>
  Ordinary result: <answer, grounds and limits>

Only if measurement, comparison, or aggregation is current
  DHC replay basis: <for measured inputs, active exact refs and editions from C.21:4.0a>
  TargetSlice: <optional; only if consumed, with relation to ClaimScope>
  Comparison branch: <direct compatible semantics | exact F.9 relation + separate affirmative claim for this use, direction, rule and tolerance + loss evidence + current reliance>
  Legal operation or target-distance rule: <exact ref>

Only if a reusable series, dashboard, or publication is current
  Series episteme: <only if repeated windows are needed; exact coordinate-result refs and windows>
  Dashboard representation: <optional G.12 row/slice refs>
  Publication: <optional E.24.PUB relation, audience, bounded use, form, carrier, interval>
```

### C.21:End
