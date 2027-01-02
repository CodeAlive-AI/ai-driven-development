## C.16.P - Restore Precision to Characteristic and Scale Wording

> **Type:** Characterization precision-restoration pattern
> **Status:** Stable
> **Normativity:** Normative unless explicitly marked informative

**Plain-name.** Characteristic-scale wording repair.

**Intent.** Restore the meaning of a characterization claim when a compact word hides what is characterized, how it is assessed or compared, or what the result supports. Once those relations are clear, use the applicable subject pattern.

### C.16.P:0 - Use this when

Use this pattern when a word such as `metric`, `strong`, `indicator` or `threshold` carries a characterization claim whose basis is unclear. A score may hide its Scale, an indicator its relation to the property indicated, or an apparent improvement the comparison that supports it.

**First useful move.** Ask what is being characterized, what the sentence asserts about it, and which basis the reader needs to interpret or use that assertion. Repair only the missing contribution. An ordinary sentence can be sufficient.

When the meaning and applicable conditions are already recoverable, use the subject pattern or ordinary domain explanation directly. The neighboring patterns in §6 govern their own questions; use C.16.P only for the unresolved wording.

### C.16.P:1 - Problem frame

Working texts often use compact characterization words. A problem arises when a term implies a comparison or further conclusion while hiding the construction that could support it.

The repair question is:

> What does the sentence assert about which subject, what supports its intended comparison or use, and which rule governs any further FPF claim?

### C.16.P:2 - Problem

The same compact word can denote different constructions. An “axis” can be a coordinate in a model, a Characteristic or an ordinary explanatory direction. A score can supply a value for a comparison without establishing a wider claim about evidence, readiness or permission.

The repair must recover the meaning needed by the receiving work. It should not require a new measurement, characteristic space or formal record when an ordinary explanation or an already applicable subject rule settles the question.

### C.16.P:3 - Forces

| Force | Tension |
| --- | --- |
| Compact comparison vs recoverable construction | Readers want quick words such as strong, weak, metric, score, and level; FPF needs characteristic, scale, value, and use boundaries. |
| Measurement discipline vs ordinary evaluation | Some words are informal cues, some are measurement claims, and some are quality-term or evaluative characterization. |
| Proxy usefulness vs proxy overread | Indicators and scores can be useful proxies but can also hide distortion, threshold choice, and non-comparability. |
| Characteristic-space breadth vs gate discipline | A characteristic space can guide comparison without becoming a gate, decision, or release authority. |
| Mathematical-lens use vs scalar shortcut | A mathematical lens may expose structure, but `C.29` lens-use result is not repaired by score wording alone. |
| Small repair vs full form | Many cases need one repaired phrase or compact note, not a full measurement or characteristic-space publication. |

### C.16.P:4 - Solution

Rewrite the claim so the reader can recover its subject, the relevant characterization or comparison, its basis and the use it supports. Keep necessary applicability and stop conditions.

#### C.16.P:4.1 - Recovery sequence

1. **Read the trigger in context.** Recover what the expression asserts and who needs to understand or use it. If a decision depends on its interpretation, identify that decision. Distinguish the question asked from a comparison the available data happen to support. Retain the source wording when the repair needs an inspectable comparison.
2. **Recover the bearer.** Name the subject being characterized. For a relational Characteristic, retain the tuple required by its definition.
3. **Recover the construction.** Use §5 to find out what to ask. Trace the characterization or comparison to what the author observed, calculated or required and the terms used for it. What does the sentence let the recipient recover without supplying a missing premise? If several readings remain, apply each to the same material. Which difference would change the recipient’s conclusion? Look for the rule or undertaking that settles it. When the evidence supports several readings, report the corresponding answers. A familiar word alone need not denote an FPF kind.
4. **Use a recovered subject rule directly.** Once the construction is clear, apply its subject pattern from §6 or the relevant domain practice.
5. **Repair what remains hidden.** Recover the contributions needed by this claim: for a proposed measurement, its Characteristic, Scale and method; for an observed value, its observation and interpretation; for a computed or assigned value, the model or rule and the inputs it uses; for a calculation, the operations that the Scale admits; for a comparison, its reference or comparator set; for a threshold, its predicate and applicability; for an indicator, the indicated property or claim and the direct relation, including distortion risk for a proxy. For a proposed decision, which condition does this result settle? For an actual one, which rule, if any, did the participants use? Keep necessary use and stop conditions. If an indicator relation is required but no governing rule can state or test it, return `missing-governor` rather than storing an `indicatorRole` label. Use A.6.RCD:0.1 to distinguish that absent rule from missing case facts or a failed positive test. Add explanatory non-use guards only under the F.19:4 test.
6. **Separate further claims.** A measurement or score may contribute to evidence, a decision or another use. Apply the governing conditions for that additional claim; repairing the characterization alone does not establish it.
7. **Return a useful statement.** Say what the reader can now recognize, compare or conclude, or which missing contribution leaves the claim unresolved. Type-correct wording with no useful interpretation is insufficient.

**What improved, and which values now meet the applicable limit?** Recover where the comparison applies. For change on each case, match cases on the conditions held fixed and compare within each pair. For change in a summary, apply the same summary rule to each body of observations on the intended basis. If the mix changed, use [C.16.IR §4.4](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question) to establish what can be compared at a common mix.

To tell whether **all** readings in a finite nonempty set meet a common upper limit on one ordered scale, use the greatest reading if it exists. Under a partial order several readings can be maximal. Check each one. Every reading is at or below some maximal reading, and each maximal reading itself has to pass. To identify **which** readings pass, include those at or below a passing one. Readings below a failing one may still pass. Compare any remaining readings with the limit or infer their verdicts from the order. If the condition is “at or below the limit”, a reading known to be incomparable with the limit fails it. An unknown comparison leaves that test open. For a limit on a summary, compare the summary instead. Could the same reported summary come from a set where all pass and one where at least one fails? If so, it leaves the first question open. Even improvement on every case can leave a reading above the limit.

When the receiving work needs a separate inspectable note, the following scaffold can retain the repair. Include only fields relevant to that claim:

```text
CharacteristicScaleRepairNote:
  triggerSpan:
  boundedTextSpanOrPublicationUnit:
  bearer:
  candidateConstruction:
  recoveredCharacteristic?:
  recoveredScale?:
  recoveredCoordinate?:
  recoveredValue?:
  recoveredScore?:
  unit?:
  scoringMethod?:
  indicatorRelationRef?: U.RelationRef for the selected indicated-characteristic, proxy, measurement-use, evidence-use, or other direct relation
  indicatorRelationDisposition?: direct-relation | ordinary-indicator-wording | missing-governor
  comparisonReferenceOrComparatorSet?:
  thresholdRuleOrReference?:
  proxyDistortionRisk?:
  relationFunctionClaimRef?:
  repairedWordingOrDemotion:
  admissibleUse:
  nonAdmissibleUse?:
  remainingReaderUse:
  disposition:
```

A local rewrite is sufficient when the sentence conveys the needed meaning and conditions. An ordinary PatternID can locate the governing rule. Include `relationFunctionClaimRef` only when the use depends on the identity of its defining or constraining ClaimGraph. Include `indicatorRelationDisposition` when an indicator or proxy relation is under repair, following §4.1. An explanatory `nonAdmissibleUse` guard is optional under F.19:4's independent-ground, plausible-reader, contribution and smallest-clear-correction test; its absence needs no entry.

### C.16.P:5 - Trigger split

| Trigger wording | First recovery question | Not enough |
| --- | --- | --- |
| `metric` | Is there a declared `Characteristic` and `Scale`, with the measure, unit when applicable, scoring method when used, and admissible use required by the claim? | Saying "metric" as a synonym for evidence, quality, performance, or success. |
| `score` | Which inputs and rule produce the score? Where it reports an observation, how was that observation obtained? Does the scale support the proposed operation on the scores? | A score or an average taken as proof, gate passage, readiness, or release. |
| `axis` or `dimension` | Is this a `Characteristic`, coordinate in a characteristic space, mathematical factor, latent coordinate, structural aspect, or ordinary explanatory direction? What does it distinguish or predict here? | `Axis` or `dimension` as self-evident ontology. |
| `feature` or `property` | Is this an observed feature, characteristic, model feature, entity property, relation property, or ordinary prose? | `Feature` or `property` as automatic characteristic. |
| `strong` or `weak` | Does it state a degree of a characteristic or another claim? For a degree, on which scale and under which comparison reference or comparator set? | A degree of a characteristic without its scale. |
| `robust` | Find the disturbances the claim covers in the operating limits, test conditions or derivation. Identify the reference and what is claimed to stay true or how much the result can change on the stated scale. For a model, try the disturbance on a relation or prediction the claim concerns. For a proposed use, compare the resulting changes with what that use can tolerate and any applicable limit. | Robust as general praise. |
| `level` | Which entities or values are ordered, and by what relation? Use C.29.PO when the comparison relation remains to be established. For a rating, recover the category and measurement scale. For a part and its encompassing whole, recover their kind and the constituent relation (C.39.SA:4). For membership in a control layer, identify the organizing function. When an ordering, exchange or influence across layers matters, establish that particular relation. When its Methods are claimed as constituents of one Method, establish that composition. For model refinement, hold the inquiry and interpretation fixed. Under B.5.MR:4.2–4.3 a strict refinement admits at least one completion. Every such completion, interpreted in the earlier model’s terms, satisfies that model’s assertions, and at least one previously possible answer to the question is ruled out. | A new rating, a move to a constituent or a deeper place in a hierarchy used as proof of model refinement. |
| `indicator` | Indicator of what characteristic or claim, through which direct relation? If it is a proxy, what is the proxy relation and distortion risk? | Indicator as the indicated property. |
| `threshold` | What condition must which values satisfy? Does it apply to each reading or to a summary (§4.1)? Identify the applicable comparison operator, cut value, band, region or dominance condition; any scalarization policy; the comparison reference or comparator set; any gate or acceptance relation used by the claim; and necessary applicability or stop conditions. Add an explanatory non-use guard only under F.19:4. | Threshold as characteristic, measure, scalar score, decision, or proof by itself. |
| `benchmark` | Benchmark for which characteristic, comparison set, front, archive, or harness? | Benchmark result as proof or release. |

### C.16.P:6 - Adjacent Claim Governance Named by Value

| Recovered construction, claim kind, or admissible-use boundary | Subject pattern |
| --- | --- |
| `Characteristic` | `A.17` |
| `Scale`, value set, value, coordinate, unit, scoring method, measurement use | `A.18` for the Scale and admissible operations, `C.16` for measurement and `A.19.USCM` for a declared scoring mechanism |
| `CharacteristicSpace` | `A.19` or `A.19.ECS` when the question concerns evaluation-characteristic-space construction |
| Q-bundle or quality-family decomposition into contributors with distinct roles | `C.25` |
| Quality-term or evaluative characterization wording | `C.16.Q` after any needed characteristic and scale repair |
| Pattern-quality coordinate or pattern-quality evaluation | `E.21` |
| Mathematical function, choice or use of a mathematical representation, relations it conveys or leaves out about its subject, or model adequacy | `C.29` for the mathematical-lens-use part; direct model or domain pattern for a non-lens adequacy claim; ordinary mathematics when no FPF-governed use is claimed. |
| CHR mechanism, characteristic-space mechanism, selector, suite, or set-return law | `A.19.CN`, `G.0`, `A.19.UINDM`, `A.19.USCM`, `A.19.ULSAM`, `A.19.CPM`, `A.19.SelectorMechanism`, `G.5`, `C.11`, or the pattern governing the recovered mechanism |
| Evidence or proof | The pattern governing the evidence or proof claim; `A.10` when the source-to-use account for a relied-on claim remains implicit. |
| Assurance or engineering justification | `B.3` or the governing assurance pattern for an assurance claim with a named target claim and use; otherwise the pattern governing the engineering justification. |
| Gate, constraint, release, readiness threshold | `A.20`, `A.21`, release or admissibility pattern, or gate pattern governing the claim |
| Decision, choice, selected option | `C.11` |
| Causal-use claim | `C.28` |
| Work, method, operation, implementation | The subject pattern defining the claim; `A.15` for alignment; `A.15.4` only for appearance-based reliance. |
| Source, publication, carrier, dashboard, documentation | `C.2.P`, `E.17`, or publication or source-use pattern governing the claim |
| Relation construction, comparison relation, or wording that says one value supports or is based on another | `A.6.P` while relation meaning is hidden; otherwise the direct relation governor. |

### C.16.P:7 - Archetypal Grounding - Worked cases

| Wording | Repair |
| --- | --- |
| "This pattern is stronger." | Recover which claim is meant, including any characteristic and scale it uses. If the sentence means pattern-quality evaluation, use `E.21`; if a relation is still unclear, use `A.6.P` before assessing its strength; if the claimed degree has no basis, state the supported narrower gain or leave that degree unresolved. |
| "Architecture score improved." | Recover whether this is a score on a declared scale, pattern-quality coordinate, grounded architecture adequacy value, selected-structure characteristic value, Q-bundle value, benchmark result, gate threshold, or ordinary comparison. Check what the two scores refer to and how each was obtained. Could a change of cases or scoring rule account for the difference? State what improved under the applicable preference on a comparable basis, or what comparison is still missing. Use an adequate existing account directly. |
| "The metric supports launch." | Which launch condition could the value settle? What was measured, computed or assigned and how? Recover the scale, any scoring rule, the applicable limit or reference and the remaining launch conditions. For an actual launch, establish what part, if any, the result played in the decision. |
| "The model has robust quality." | Look for a change the model was meant to withstand (§5). Identify a prediction or action the recipient relies on. For example, vary an input within its specified limits and check whether the prediction stays within the agreed error or the action still achieves its purpose. If the limits are missing, qualify the claim by the changes actually examined and the results you could still obtain. Recover the quality-term or evaluative characterization under `C.16.Q`, Q-bundle under `C.25`, or mathematical-lens use under `C.29`. |
| "Latent axis explains behavior." | Recover the coordinate, factor, characteristic or local meaning of `axis`. Which behaviours does it separate or help predict, under what comparison? Establish any causal role separately (C.28). Use C.29 where the mathematical representation remains in question. |
| "The benchmark proves the method is better." | Recover the benchmark, conditions of testing, comparison set, characteristic and scale. What does the evidence support? Check any statistical inference and use in a decision. Use the patterns governing the evidence, decision and work claims as needed. |

**Worked comparison.** A report calls a new implementation “stronger.” The receiving question is how typical response time changed across four specified, matched workloads. The agreed summary is the median, here the mean of the two middle ordered times. Response time is elapsed duration on a ratio Scale. The earlier times are 80, 100, 120 and 140 ms. The corresponding new times are 70, 90, 110 and 130 ms. For these four cases, median response time fell from 110 to 100 ms.

If the requirement is a median of at most 105 ms on these cases, the new result meets it. If **each** case must finish within 105 ms, the 110 and 130 ms cases violate it, even though every paired case was 10 ms faster. The same records settle both questions. They provide no comparison for other workloads without grounds for transfer. A change in the tested workload mix would also require grounds for comparing the two editions.

### C.16.P:8 - Bias-Annotation

| Bias | Symptom | Correction |
| --- | --- | --- |
| Scalar verdict bias | `strong`, `weak`, `robust`, or `high` is used as a verdict without characteristic, scale, and comparison reference. | Recover the intended construction and its basis, state a supported narrower gain, or leave the characterization unresolved. |
| Proxy promotion bias | An indicator, metric, score, or benchmark result is treated as the thing indicated. | Trace how the indicator is obtained and how it bears on the property. Could the same indication support different answers to the intended question? State what the relation warrants, including any risk of distortion. Check any wider claim under its own method. |
| Gate-by-number bias | A threshold or score is treated as release, readiness, proof, or decision authority. | Establish what the threshold test settles under the applicable rule. Which other grounds or decisions does the claim require? Apply the method for that claim (§6). |

### C.16.P:10 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-C16P-1` | The repaired statement makes its subject, relevant characterization or comparison, basis and supported use recoverable. It identifies an applicable subject rule when that rule is needed; a separate note is conditional on the receiving work. Necessary subject applicability and stop conditions remain explicit; an explanatory `nonAdmissibleUse` is optional under the full F.19:4 test. |
| `CC-C16P-2` | The words in §5 are triggers for interpretation, not recovered kinds by themselves. |
| `CC-C16P-3` | When the construction is already recoverable, apply `C.16`, `A.17`, `A.18`, `A.19`, `C.25`, `C.29`, `E.21`, or the relevant subject pattern directly. |
| `CC-C16P-4` | Evidence, assurance, gate, work, decision, causal-use, release, publication, benchmark, and authority claims are governed by their direct patterns. |
| `CC-C16P-5` | The repair does not create a scalar verdict, undefined maturity-status scheme, or release decision. |
| `CC-C16P-6` | Check each use the passage promises. Keep what the reader can still establish or do on the available grounds and identify what remains unresolved. Type-correct wording that the reader cannot use does not meet this requirement. |

### C.16.P:11 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Metric-as-evidence | A metric is used to assert evidence, proof, gate passage or decision authority without the conditions that establish that relation. | Recover characteristic and scale construction, then apply `A.10` or the pattern governing the evidence, gate or decision claim, if that claim is being made. |
| Score-as-gate | A score is treated as gate passage, readiness, release, or decision. | Apply the rule to the score on its stated scale and comparison basis. Check which conditions this settles and whether a further decision is required (§7, C.16 §11). |
| Axis-as-ontology | Axis or dimension is treated as if it already named a characteristic or factor. | Trace what varies along the axis and what the author uses that difference to distinguish or predict (§5). Recover the `Characteristic`, coordinate, latent factor, mathematical representation, structural aspect or ordinary meaning that supports that use. |
| Strong-without-scale | Strong or weak asserts a degree of a characteristic without its scale or comparison reference or comparator set. | Recover the Characteristic and Scale. For a relative claim, establish what it is compared with and on what terms. If the degree lacks support, state the narrower result the evidence warrants. |
| Indicator-as-indicated-characteristic | Indicator wording hides the indicated characteristic or proxy relation. | Name the indicated characteristic or claim, direct relation, and proxy-distortion risk when a proxy is used; return `missing-governor` only when no governing rule can state or test that claim. Keep missing facts and failed positive tests distinct under `A.6.RCD:0.1`. |

### C.16.P:12 - Consequences

**Benefits.** The reader can interpret the characterization, identify the supported comparison or use, and locate a missing contribution without constructing a larger measurement account unnecessarily.

**Trade-offs.** Some compact phrases become longer because the bearer, characteristic, scale, threshold, proxy, or subject pattern must be named. The gain is that measurement, quality, mathematical-lens, evidence, assurance, gate, decision, and causal-use claims do not hide inside one scalar word.

**Stop condition.** Stop when the intended characterization, its basis and applicable conditions are recoverable. An adequate ordinary statement can finish the repair. Continue to a subject pattern only for a remaining question that needs it.

### C.16.P:12.1 - Rationale

A compact word can summarize a construction once the reader can recover it. Restoring only the missing subject, relation or condition lets that shorthand remain useful while making its implication inspectable.

### C.16.P:12.2 - SoTA-Echoing

Measurement and comparison practice distinguishes characteristics, scales, measures, indicators and their intended uses. These sources contribute different parts of that recovery:

| Practice source | Contribution to wording repair | Use boundary |
| --- | --- | --- |
| ISO/IEC/IEEE 15939:2017, systems and software measurement process | Connects measures, indicators and measurement use to an information need. | The word “metric” alone supplies neither a measure's construction nor its evidence or decision use. |
| ISO/IEC 25010:2023, product quality model | Distinguishes quality-characteristic families and their interpretation in comparison. | Its characteristics retain their source meanings; FPF quality-term and evaluative uses follow C.16.Q, C.25 or E.21 when applicable. |
| ISO/IEC 80000 quantities and units practice and VIM-style metrology vocabulary | Distinguishes quantity, unit, value and measurement meanings. | Qualitative and ordinal characterizations retain their own Scale conditions rather than importing physical-quantity arithmetic. |
| NIST AI RMF 1.0, measurement and risk-management practice | Connects validity, monitoring and risk tolerance to interpretation of indicators, proxies and thresholds. | A risk reading can contribute to a named assessment; a wider assurance or release claim requires its own grounds. |

### C.16.P:13 - Relations

- `E.10` catches hidden characteristic and scale wording and selects this pattern only when construction is hidden.
- `E.10.ARCH` defines the shared wording-use recovery order and applicability row.
- `A.17`, `A.18`, and `C.16` govern characteristics, scales, values, measures, and measurement use.
- `A.19` governs characteristic-space construction.
- `C.25` governs Q-bundles.
- `C.16.Q` governs quality-term or evaluative characterization wording.
- `E.21` governs pattern-quality evaluation characteristic spaces.
- `C.29` governs mathematical-lens use.
- Evidence, assurance, gate, work, decision, causal-use, release, benchmark, and publication patterns define or constrain their own claims.

### C.16.P:End
