## C.2.2a - Language-State Chart over `U.CharacteristicSpace`

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Language-state chart.

**Builds on.**
`A.19`, `E.10`, `F.18`.

**Used by.**
`C.2.LS`, `C.2.3`, `C.2.4`, `C.2.5`, `C.2.6`, `C.2.7`, `A.16.0`, `A.16`, `A.16.1`, `A.16.2`, `B.4.1`, `B.5.2.0`, `F.9.1`, `A.6.P`, `C.16.Q`, `A.6.A`.

**Use this pattern when.** You need to assess or compare accounts, route an inquiry or decide what to publish. Your answer depends on what “early”, “ready” or “settled” means. A polished document may leave the claim open. A rough cue may already justify inquiry.

**Which readings could change the finding, the next action or the grounds you need to give?** Recover the relevant expression, articulation, closure or representation properties, their grounds and any separate source or use conditions. If only the earlier decision survives, start at §4.10.

### C.2.2a:0 - First useful chart

When a chart position is needed, make the following content recoverable; a row is one possible form:

- the episteme publication being positioned;
- only the facet values or supported sets of possible values needed for the assessment or action. Use intervals where the Scale admits them and mark any consequential unknown as `unknown`;
- the grounds for those readings, with any source, evidence, access or action conditions on which the next use depends;
- any local threshold used by the named next action and whether the readings meet it, fail it, or leave the result undecided;
- publication form, face, or carrier only when that distinction changes interpretation, preservation, or the next action.

If the task is to refer an unresolved question, check what the receiving procedure needs to take it up. The cause may still be open (§5).

**When to stop.** Use an adequate description, direct reading or existing chart. Declare further slots or evaluate a predicate only where the assessment, decision or its justification needs them. The position informs the decision. Authority to act has its own grounds.

### C.2.2a:1 - Problem frame
Practitioners often need to place a published `U.Episteme` before they know which subject pattern will use it. A disturbance, bodily tension, model output or discrepancy with telemetry can prompt the assessment or supply evidence for it. The question here concerns the episteme.

A cue pack, routed cues, abductive prompt, typed projection, partial normal form or endpoint record can express that episteme. Distinguish the completed record from the reusable arrangement or notation. Neither the form nor a change of carrier determines the chart reading.

### C.2.2a:2 - Problem
When relevant facets and use conditions remain implicit:

1. teams collapse several facets into one maturity story;
2. `F` is silently misused as a surrogate for articulation, closure, source and use conditions, and representation factors;
3. thresholds are published as vague readiness statements instead of explicit facet conditions;
4. source phenomena, epistemes, publication forms, publication faces, and carriers are conflated;
5. bridge and endpoint work inherit under-described upstream states.

### C.2.2a:3 - Forces
| Force | Tension |
| --- | --- |
| **Multi-facet fidelity vs readable publication** | The chart must preserve several independent facets without becoming unreadable. |
| **Stable basis vs local thresholds** | Basis slots should stay stable across contexts, while thresholds remain context-local. |
| **Position semantics vs publication semantics** | A position claim is not identical to the source phenomenon, publication form, or carrier through which it is currently expressed. |
| **Comparability vs non-collapse** | Teams need to compare positions, but not by flattening them into one pseudo-scale. |
| **Bridge reuse vs local authority** | Cross-context work benefits from a stable upstream chart, yet each context keeps local threshold authority. |

### C.2.2a:4 - Solution
A language-state chart is a declared `U.CharacteristicSpace` whose basis slots use selected language-state Characteristics and Scales under `A.19`. A profile containing several Characteristics expands into their separate slots; it is not one atomic Coordinate.

#### C.2.2a:4.0a - Chart, position claims and publication

The space declaration identifies the chart and makes its basis, optional overlays and typing hooks recoverable under A.19. A position claim states facet readings about the selected published `U.Episteme` edition; the E.24.PUB publication occurrence remains separate. A score table or local route map can express the declaration and position claims. Its reusable form and carrier remain distinct from those contents.

Changing a slot's Characteristic, Scale or position requires a changed space declaration under A.19. Revising a reading changes the position claim and can use the same space. Changing a threshold changes the predicate under A.19:5.1.8. Changing only the form or carrier of these unchanged contents changes neither the space, reading nor predicate.

#### C.2.2a:4.1 - Core use
Try the next task with the account in hand. Try varying what the account states and, separately, how it expresses the same claim. Match the distinctions the job needs to the available characteristics (§4.3). Select the relevant slots and their interpretation, establish the readings, then apply the local thresholds or comparisons. Can the publication form change without changing the answer?

#### C.2.2a:4.2 - Position reading under `A.19`
A language-state position is a partial, slot-explicit coordinate claim in the declared language-state `U.CharacteristicSpace`.

`ValueSet(Scale)` in A.19 is the full Scale domain. Publish each selected slot's reading as one value or as a supported set of remaining possible values within that domain. This set describes incomplete information about the slot's value. Use an interval only where the Scale admits it; state a consequential `unknown` separately when the available information does not determine the needed reading. For closure, `{CD1, CD2}` can report two remaining possible values while the assessment is incomplete. Separate source and use claims follow C.2.6:4.3: two unresolved possible sources differ from an established contribution by both.

When several readings matter together, retain the dependencies that can change the answer or its grounds. Establish that at least one combination fits the evidence. A constraint or bound can settle the question without the exact position. Suppose the grounds leave only `(AE4, CD1)` and `(AE2, CD3)` possible. A rule requiring both `AE4` and `CD3` fails in every remaining case, although each required reading is individually possible. This settles that test. To report the exact closure level you still need to distinguish the two cases.

`position` here abbreviates these slot-explicit `A.19` coordinate claims.

#### C.2.2a:4.3 - Facet basis
The language-state chart is coordinated by explicit facet subject patterns rather than by an informal master progression. Select the Characteristics and Scales needed for the assessment or action from:

- `C.2.3` for the selected expression properties in a formality assessment, or an explicitly justified local summary;
- `C.2.4` for articulation explicitness;
- `C.2.5` for language-state closure degree;
- `C.2.7` for the language-state representation-factor bundle.

The selected basis slots together define the chart under A.19. Each Characteristic has its own Scale and slot. In particular, neither a formality profile nor a representation-factor bundle is silently treated as one Coordinate. `C.2.2a` does **not** govern the internal meanings or Scale semantics of those Characteristics.

C.2.6 supplies the source, evidence, access and action-condition account needed beside the coordinates. That account contributes no slot by itself. A local summary contributes a slot only when its one aspect and Scale are defined under C.2.6:15.1 and A.18/A.19; changing that basis requires an explicit chart change.

#### C.2.2a:4.4 - Position, grounds and publication
What does the assessor position? Which disturbance, trace, discrepancy, model output, bodily tension, example or contrast supports the reading? Where can the recipient find it? Keep the published episteme, grounds, reusable form (including any E.17 MVPK face), publication occurrence and physical or digital carrier distinct (E.24.PUB). C.2.6 separates the derivation of a reading, evidence for a claim and conditions of use.

#### C.2.2a:4.5 - Position publication rule

Identify the edition, relevant readings and grounds (§0). Mark a consequential unknown. For a move, comparison, routing or endpoint decision, state the receiving action, its threshold if any, and any separate source, evidence or interaction predicate. Cite applicable declarations when available. Include form, MVPK face, carrier or SCR/RSCR lane where it affects interpretation, preservation, distribution or the next action.

#### C.2.2a:4.6 - Non-substitution of `F`
A formality profile contributes one slot per selected Characteristic. A justified local summary can supply a single slot (C.2.3). Name any further reading the action uses. Formality alone settles neither closure nor routing. Assess source and use relations independently of the publication face, and representation factors independently of articulation.

#### C.2.2a:4.7 - Position versus publication form
Identify the expression or component whose properties supplied each reading, and the expression in which the assessor reports it. Reformatting the assessment can leave its subject and all readings unchanged. Rewriting the assessed expression can change how explicitly it states its claims even if the assessor uses the same table (§13.2). Check the affected facet on the changed expression. The table can follow a reusable publication form, including an MVPK face, and its carrier can be identified under E.24.PUB. A subsequent publication has to satisfy the conditions of its receiving pattern.

#### C.2.2a:4.8 - Threshold publication discipline
For a move or endpoint entry, state each chart condition on its slots. Who selected the properties, who set the threshold, who implemented the comparison and who relied on its result? Trace each choice that matters to the change (A.15 §4). A service may have applied a rule its operator cannot change.

#### C.2.2a:4.9 - Comparison and bridge note

Positions may be compared directly only under one shared chart meaning and the applicable local comparison rule. When comparison or reuse depends on distinct local meanings, recover the two exact F.17 local senses and test the F.9 predicate. Cite a Bridge only when that predicate obtains. State the proposed bounded use and any reliance separately; a loss note is optional and belongs to that use, not to the fact that the contexts differ.

If no Bridge obtains, preserve both local positions. Name the comparison or translation relation needed by the receiving use, or return the applicable missing-governor result instead of inventing correspondence.

#### C.2.2a:4.10 - Use the recovered position

Apply the receiving rule. Does the position meet the threshold, fail it or leave the answer open? Retain, route or investigate accordingly. An unknown reading blocks only conclusions that need it.

**If all I have is “ready”, what can I still decide?** Ask who issued that verdict. Look for the instructions or program in use then, the cases they covered and any exceptions the issuer could make. For each possible rule, work back from the verdict. Could it indicate the chart test alone, a decision also requiring permission, or a default when information was missing? Include each way the issuer could have produced this verdict. Hold that report fixed. Which positions and use conditions could have produced it? Establish that some admissible position and conditions fit the report. For a new question, see whether one answer or action, with the required grounds, works throughout that range (C.39 §4.3.4).

Keep the expression and its assessment conditions fixed. A pass under a stronger condition settles a weaker one. Failing the weaker rules out a pass under the stronger. Does a pass carry over in the other direction? Try satisfying the earlier condition while leaving the new one unmet. Such a case rules out inferring a new pass from the earlier pass alone. Could the earlier pass also occur with the new condition met? If both outcomes fit the evidence, the new verdict is open. If no such joint pass is possible, the new test fails. To know which explanations remain open, recover the alternatives and what settled them (C.2.5 §4.5). Permission to reopen depends on the governing rule.

**What should I ask for while the assessor is available?** For reports on sets of mandatory properties, use C.29.PO §4.2.4 to find which properties still need checking. Seek a distinction the assessor can actually supply. If even the full profile leaves the same difficulty, try holding it fixed and varying access to evidence, tools or an opportunity to act (C.2.6 §4.1.1). To change how the next variant is built and checked, continue with C.2.3 §4.5.

### C.2.2a:5 - Archetypal Grounding
One note can be used in an operator's acknowledgement procedure yet still have low closure. Another can report an architecture document's assertions in symbolic form while its route choice remains open. Both notes have positions in one language-state chart, but not on one maturity progression.

The operator sees a pressure indication at the console. Whether pressure in the installation itself has changed is a question about the plant. “I treat this 70 kPa indication as grounds for a diagnostic check on Pump P7. Sensor bias, low supply and an open bypass could each account for it, so I cannot yet name the cause.” In `Pump-alert-21` (:13.2), the assessed episteme is the alert content. Its position combines the declared observation terms and unit-bearing values, `CD1`, and local/sparse/symbolic readings for the defined indicator code. The console makes that content available. Acknowledgement and selection of the check are actions in the operator’s procedure.

The research note in :13.1 names a discrepancy and two possible causes. Its reader can compare the causes but cannot yet attribute the discrepancy to either one. To assess the internal encoding of the readings, the reader would need evidence about the meters. The typography of the note supplies no such evidence.

### C.2.2a:6 - Bias-Annotation
The pattern favors separate facet readings over one stage adjective when a decision depends on them. Ordinary descriptions remain sufficient under the non-use boundary in :0.

### C.2.2a:7 - Conformance Checklist
- `CC-C.2.2a-1` The language-state chart **SHALL** be a declared `U.CharacteristicSpace` under A.19, not a disguised `F` progression.
- `CC-C.2.2a-2` Published positions **SHALL** cite explicit facet subject patterns when those positions matter for movement, routing, or endpoint entry.
- `CC-C.2.2a-3` Position claims **SHALL** use slot-explicit values, supported sets of remaining possible values, or intervals admitted by the slot's Scale; uncertainty **SHALL NOT** be hidden inside stage words such as `ready`, `early`, or `mature`.
- `CC-C.2.2a-4` A position claim in the chart **MUST NOT** be conflated with the current ground, witness, publication form (including an MVPK face), or carrier.
- `CC-C.2.2a-5` Comparison or reuse that depends on distinct local meanings **SHALL** recover the two exact F.17 local senses and test the F.9 predicate. Cite a Bridge only when it obtains; keep the bounded-use claim, reliance, and any optional loss note separate. If it does not obtain, keep the local positions distinct and use the applicable comparison or translation rule or identify which one is missing.
- `CC-C.2.2a-6` Corridor and navigation notes **MUST NOT** be read as relocation of facet, seam, bridge, or downstream subject-pattern semantics into the chart subject-pattern set.
- `CC-C.2.2a-7` If a position claim is used for routing, endpoint entry, or gate-adjacent reasoning, its relied-on threshold **SHALL** remain explicit or recoverable from the cited applicable upstream publication. The positioned episteme publication **SHALL** remain identifiable. Include form, MVPK face or carrier distinctions when they affect interpretation or the next action, as in :4.5.

### C.2.2a:8 - Common Anti-Patterns and How to Avoid Them
- **Maturity monism.** Replace the needed distinctions with one stage word. Publish the relevant slot values and state any required source or use condition separately.
- **Formality capture.** Use `F` to stand in for articulation, closure, or source and use conditions. Name the relevant pattern and establish the reading the next task needs (§4.3). Recover the source and conditions of use separately under C.2.6.
- **Carrier collapse.** Treat a document, cue pack, or routed note as if it were the position itself. Repair by distinguishing the position claim, publication form (including an MVPK face) and carrier.
- **Threshold folklore.** Hide a relied-on facet threshold behind a readiness label. Repair by making its slot conditions explicit or citing the applicable declaration.
- **Bridge by vibe.** Similar stage language is treated as equivalence. Recover the two exact F.17 local senses and test F.9; cite a Bridge only when its predicate obtains. Otherwise keep both positions local and route the comparison or translation question.
- **Corridor inflation.** Treat the navigation cluster or corridor map as if it were the subject-pattern set for all downstream semantics. Repair by naming the pattern that governs the current chart, seam, or downstream claim; identify any seam publication form separately.

### C.2.2a:9 - Consequences
Practitioners can state the language-state readings of a `U.Episteme` and their grounds without hiding them inside one maturity adjective. Where the receiving use needs a chart position, the publication must make its relevant slots, grounds and any relied-on threshold recoverable.

### C.2.2a:10 - Rationale
Language-state work needs one explicit statement of what this chart is before individual facet, move, and endpoint patterns start using it. Its declared basis and each facet's rule let readers interpret a position and test any threshold used by the next action.

### C.2.2a:11 - SoTA-Echoing

The external comparisons below concern publication distinctions and scoped profiles. The chart basis remains grounded in A.19 and its facet patterns.

| Claim need | Practice contribution | Primary source | Alignment with `C.2.2a` | Adoption status |
|---|---|---|---|---|
| Distinguish the represented subject from its description and chosen description conventions. | The 2022 standard distinguishes architecture from an architecture description and specifies requirements for architecture-description frameworks, languages, viewpoints and model kinds. | [ISO/IEC/IEEE 42010:2022, official abstract](https://www.iso.org/standard/74393.html) | The analogous FPF question is which episteme a position claim concerns and how it is expressed. C.2.1, A.19 and E.24.PUB supply those distinctions here. | **Adapt, bounded comparison.** |
| Select profile content for the named use. | AI RMF 1.0 §6 describes use-case profiles based on requirements, risk tolerance and resources, and comparison of Current and Target Profiles. It leaves profile templates open. | [NIST AI RMF 1.0 (2023), §6](https://airc.nist.gov/airmf-resources/airmf/6-sec-profile/) | This supplies a comparison for tailoring selected readings to the receiving use. FPF chart slots and any threshold predicate follow A.19 and the applicable facet rule. | **Adapt, bounded comparison.** |

For chart readings use A.19 and C.2.3–C.2.5 and C.2.7. The two comparisons concern what is described and which information a particular use needs.

### C.2.2a:12 - Relations
- Builds on: `A.19`, `E.10`, `F.18`.
- Coordinates with: `C.2.LS`, `C.2.3`, `C.2.4`, `C.2.5`, `C.2.6`, `C.2.7`, `A.16.0`, `A.16`, `F.9`, `F.9.1`, `E.17.1`.
- Constrains: threshold publication, positional claims, and anti-collapse discipline across the language-state cluster.

### C.2.2a:13 - Worked Examples

#### C.2.2a:13.1 - Inquiry cue before endpoint capture
An inquiry note says that two meters gave different readings under the same recorded operating conditions. It identifies the meters and their units. It names calibration drift and a sampling-time difference as possible causes, with no observation yet to distinguish them. A reader can recover a diagnostic question and two live explanations. The display uses names and numbers. If the comparison concerns the code inside either meter, its distribution across internal units is still unknown. Use the established readings for the diagnostic inquiry. Entry to a pattern that needs a specific relation or causal conclusion depends on that pattern’s own conditions.

#### C.2.2a:13.2 - Routed operator alert note
Use `Pump-alert-21` from C.2.LS:13.1 to compare the three stated diagnostic alternatives before selecting a check. The alert names Pump P7, its indicated pressure of 70 kPa, the alarm condition `p_indicated(P7,t21) < 90 kPa`, and the contrasting implications of sensor bias, low supply, and an open bypass. Its chart readings and separate use condition are:

- `F`: the pressure variables and units are defined, the alarm predicate is explicit, and the question and diagnostic contrasts are expressed in prose;
- `AE = AE4`: the diagnostic question has the participants, conditions, and bounds needed for this comparison;
- `CD = CD1`: the three alternatives have explicit contrasts, but none has yet been excluded and no diagnostic route has been selected;
- use condition under C.2.6: the console connects the alert to the operator's acknowledgement and diagnostic-check selection; this is stated beside the coordinates;
- `RepresentationFactorBundle = {local, sparse, symbolic}` for the alert's indicator-code component only: one of eight named units is active, the fixed decoder gives its report label, and the active fraction `1/8` meets the example's local sparse criterion. C.2.LS:13.1 supplies the unit order, decoder, and criterion.

Keep `CD1` for the alert. If the revised diagnosis note uses an accepted reference reading of 72 kPa for the same sample t21 to exclude sensor bias under this rule given the prediction for that alternative in C.2.LS §13.1 and retains the other alternatives, assign `CD2` to that note. The question remains fully stated. The code, expression properties and operator-loop connection are unchanged.

Keep the live responses explicit in the route-bearing seam publication. Before publishing an endpoint-subject-qualified work record or reliance record, test the applicable downstream pattern's conditions; these chart readings do not decide that result.

#### C.2.2a:13.3 - Viewpoint-bound adequacy note
A review note asks whether the architecture description specifies who acknowledges a storage fault. The cited edition names two possible responders and leaves their assignment open. A reviewer can identify the unresolved choice and the evidence still needed. Before assigning a closure level, check whether either responder has been ruled out or chosen and what would allow that choice to be reopened. Compare the note with an observation report on the same chart only for facets assessed on the same basis. Keep the source of each assessment available.

#### C.2.2a:13.4 - Polished prose is not closure
A prose rewrite may look cleaner, more compact, or more manager-readable than the source cue and still remain low in closure or articulation explicitness. If the underlying slot values, uncertainty, and route plurality remain unchanged, then publication polish changes the rendering or carrier lane, not the chart position by itself.

### C.2.2a:14 - Position Publication Package Discipline

Make any relied-on freshness or inherited references recoverable. From the published account (§0), accessible sources and the recipient’s stated knowledge, recover the combinations still possible (§4.2). Where a threshold applies, derive the verdict or show what remains open (§4.10). Check the following distinctions along the way.

1. Can the recipient identify the episteme edition through changes of form or carrier and distinguish it from the evidence?
2. Are the relevant readings, uncertainties and dependencies available together?
3. Can the recipient recover the grounds and local threshold?
4. Can the recipient distinguish meeting that condition, failing it or lacking evidence from the decision that uses the result?
5. If the use depends on distinct local meanings, was F.9 tested on the two exact local senses rather than inferred from similar wording?

### C.2.2a:15 - Extended corridor map

After the first position account is understood, the wider `Language-State & Semantic Routing Corridor` can be read as a distributed overlay over `C.2.2a`, `C.2.LS`, `C.2.4`–`C.2.7`, `A.16`, `A.16.0`–`A.16.2`, `B.4.1`, and `B.5.2.0`.

The earliest durable form here is `A.16.1`’s `PreArticulationCuePack`. Use it to preserve what stood out and why, even before its use is clear. To publish possible continuations or a reasoned choice from a cue stabilized in this or an equivalent form, use `B.4.1`. When the recipient needs a question for comparing explanations, use `B.5.2.0` to state what needs explaining without presupposing an answer. `C.16.Q`, `A.6.A`, `A.6.P`, `B.5.2`, `A.15`, and `C.25` are downstream subject patterns, not members of the language-state chart. The map explains navigation only; it relocates none of their semantics into C.2.2a.

### C.2.2a:End
