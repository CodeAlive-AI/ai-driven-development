## C.2.LS - Language-State Facet Profile: Publish Readings and Use Conditions Together

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Language-state facet profile.

**Technical alias.** `LanguageStateFacetProfile` names the optional record form below. A filled profile is an assessment account governed by C.2.1.

**Use this pattern when.** You need to interpret, compare or reuse language-state readings and the conditions for using them. If a rule changed, does the old report distinguish the cases that matter now, including cases it omitted (§4.3)? Which judgement about a published `U.Episteme` is hidden in “ready” or “still forming”? A profile lets authors, reviewers and integrators recover the readings, sources and conditions together. Each facet keeps its own meaning and test.

**When to stop.** Reuse an adequate description, reading or profile. Cite existing assessments. Include only what the receiving use needs.

### C.2.LS:1 - Problem frame
When several language-state readings are needed together, collect their references, assessment scopes, grounds and use conditions in one recoverable account. This makes their separate contributions to the receiving judgement inspectable. If that judgement needs a language-state chart position, its declared `U.CharacteristicSpace` supplies the basis.

### C.2.LS:2 - Problem
When authors need several facet readings together, a vague maturity label can conceal their different contributions, or `F` can become their surrogate. That blocks admissible threshold publication, undercuts `A.16` move guards, and makes school-to-school bridge work harder than it needs to be.

### C.2.LS:3 - Forces
| Force | Tension |
|---|---|
| **Thin profile bundle vs practical coordination** | Keep the bundle small, but still give one stable place where the language-state facets are named together. |
| **Reuse vs duplication** | Reuse A.18/A.19 characteristic machinery and A.16 moves; use E.18 only for an independently selected TransformationFlowStructure. |
| **Local thresholds vs cross-context comparability** | Receiving uses can require different local thresholds; facet meanings must remain recoverable for comparison, bridge work and viewpoint bundles. |

### C.2.LS:4 - Solution
For one episteme edition use C.2.2a §§0, 4.2–4.5 to obtain the readings and thresholds. Keep each Characteristic’s meaning, Scale, value, scope and grounds. Preserve the predicate, participants and grounds of separate source or use claims. Use a declared chart when you need a position in it. The following optional fields can point to existing results.

- `formalityRef` -> the expression-property assessment governed by `C.2.3`, including its selected basis and any justified local ordered summary
- `articulationExplicitnessRef` -> the articulation reading governed by `C.2.4`
- `languageStateClosureDegreeRef` -> the closure reading governed by `C.2.5`
- `languageStateAnchoringModeRef` -> the source, evidence, access or action-condition claims selected under `C.2.6`; cite their account or an explicitly defined local summary with its criterion
- `languageStateRepresentationFactorBundleRef` -> the selected representation-factor readings governed by `C.2.7`
- `thresholdRefs?` -> context-local threshold declarations over the named facets
- `routeNotes?` -> informative notes that help interpret routing or reopening decisions

A formality or representation profile may refer to several Characteristics. In an A.19 space give each its own slot. A reference supplies no Coordinate. For a local summary of a C.2.6 account apply C.2.2a §4.3. Use A.18/A.19 for Characteristics, A.16 for moves and E.18 for an independently selected TransformationFlowStructure.

#### C.2.LS:4.0a - Kind and profile-bundle boundary

The optional `LanguageStateFacetProfile` expresses an assessment under C.2.1. Its EntityOfConcern is the episteme edition assessed. E.24.PUB governs publication. No further individual or U-kind is needed.

**What can we reuse?** The selection identifies Characteristics and Scales, their chart slots where needed, and any separate C.2.6 questions. Many assessments can use it. The filled assessment states readings and relations about one edition in scope. A change to those claims changes its content even when all definition references stay the same.

For a new decision recover the applicable edition, scope, meanings, chart basis, readings, relied-on grounds and conditions, directly or by reference. Changing the predicate calls for a new evaluation (A.19 §5.1.8). The readings can stay the same. Rearranging the same account in a table can preserve both claims and predicate.

**Choose direct readings or a shared profile.**

Use direct readings when they suffice. To interpret several together, show which expression or component each concerns. State which facts each condition uses and whether it holds, fails or remains unresolved. A shared profile saves reassembly. It adds no warrant.

#### C.2.LS:4.1 - Contribution boundary
Use the definitions of F, AE, CD and representation factors in §4’s cited patterns. Keep C.2.6 relations separate. The profile supplies no universal rank, reopening or backoff rule, endpoint class or Bridge kind.

#### C.2.LS:4.2 - Threshold publication discipline
When the receiving use relies on a threshold, make its condition and input readings recoverable from the profile or an applicable cited source. Do not describe hidden sub-levels of `F` when the issue is articulation, closure, a source or use condition, or the representation-factor bundle. Test a required relation under its direct predicate. An A.19 `CharacteristicSpacePredicate` retains its declared space, Characteristic and Scale bindings, domain and test under A.19:5.1.8; only declared Characteristic readings supply its slot values.

#### C.2.LS:4.2.a - Local profile-reading witness
Starting with the profile and the applicable sources available to the reviewer, identify the assessed edition, scope, facet selection, readings, any chart and relied-on source or use claims. For each use trace the threshold and its inputs to those materials, including the dependencies needed to apply it (§4.3). Link informative notes and overlays to the explicit facets. Apply the governing test to each claimed move, Bridge, gate state or downstream result.

#### C.2.LS:4.3 - Composite readings
Begin with the judgement hidden in the description. Could someone recover the question and every proposed answer yet still have no grounds for choosing among them? Compare what the expression distinguishes with what the evidence excludes. For a diagnosis, derive what you could observe under each explanation. Rule out an explanation when no prediction it permits fits the observations at the available precision. A clearer question may leave the same explanations open. New evidence can settle the choice without changing the original message. Assess the revised account separately. If the judgement depends on how the signal was encoded, examine that encoding at its source. The symbols a reader sees can be produced from different internal codes.

**Can we use an earlier report under a changed rule?** Which inputs does the new rule use? Which of them can you recover from the old report and other sources? Hold the report and the recipient’s other information fixed. Vary the inputs they leave open within the applicable rules. Check whether the verdict or its required justification could change. If an action is due, try each permitted one and strike it out if a compatible case defeats it ([C.2.2a §4.10](05-c-2-2a---language-state-chart-over-u-characteristicspace.md#c22a410---use-the-recovered-position)). If the grounds or verdict can change, or no action remains, look for the missing distinction at its source. If the old rule also determined which cases were recorded, apply the comparison to the omitted cases too. Even a complete account of each selected case can leave it impossible to identify newly eligible ones. Use the [changes under consideration](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back) to derive what to capture before selection. Who can change what is captured there ([C.40 §4.2](122-c-40---develop-branching-search-from-reusable-material.md#c4042---continue-without-losing-the-question-or-the-material))? See §13.1 for a change that divides the reported cases and another that admits previously omitted ones.

#### C.2.LS:4.4 - Corridor map note
For a map of the related language-state patterns, see `C.2.2a:15`.

### C.2.LS:5 - Archetypal Grounding
A team may say a draft is "still forming" for different reasons. The profile lets the team identify whether the issue is low articulation, low candidate-space closure, an unavailable observation or use condition, or an unresolved representation-factor bundle.

**Operator alert.** An operator alert note can have stable alert terms and structure and low closure, while participating in an operator acknowledgement-and-check procedure.

**Inquiry note.** In §13.2 a reader can locate the reported observation and still lack grounds for naming its cause. Contrast the explicit alternatives in §13.1. A further observation can narrow those alternatives while leaving the original alert unchanged. Check which account the profile assesses (§13.5).

### C.2.LS:6 - Bias-Annotation
Making selected facet readings explicit costs more than using one stage adjective. It makes their contribution to the receiving judgement inspectable, including any threshold that judgement uses; retain the ordinary wording or existing reading when that already serves the use.

### C.2.LS:7 - Conformance Checklist
- `CC-C.2.LS-1` A language-state facet profile **SHALL** reference the patterns that define its facets rather than invent local unnamed factors.
- `CC-C.2.LS-2` `C.2.LS` **MUST NOT** redefine the C.2.3 assessment or conceal several expression properties in one undeclared rank.
- `CC-C.2.LS-3` A threshold relied on for routing, reopening, or lexical repair **SHALL** be stated or cited with the readings it consumes. Required relation conditions retain their direct predicates.
- `CC-C.2.LS-4` Trajectory accounts that rely on facet profiles **SHOULD** reuse A.16 move kinds. Apply E.18 only to an independently selected TransformationFlowStructure; use E.18.2 when its mathematical description is needed.
- `CC-C.2.LS-5` Composite labels such as `early`, `settled`, or `ready` **SHALL NOT** stand in for the explicit facet bundle when those states matter operationally.
- `CC-C.2.LS-6` Composite readings, overlays, and route notes **SHALL** remain decomposable into named facets and **MUST NOT** behave as hidden master factors.
- `CC-C.2.LS-7` Profile references or notes **MUST NOT** replace the governing move, Bridge, gate or downstream rule. Cite the applicable rule when a proposed consequence depends on it.

### C.2.LS:8 - Common Anti-Patterns and How to Avoid Them
- **Shadow progression.** Treating `early/late` as a master scale. Split the judgement into the named facets.
- **Formality capture.** Letting `F` stand in for closure or articulation. Publish those facets explicitly.
- **Bundle inflation.** Turning the profile into a second `A.19`. Keep it thin and referential.
- **Opaque readiness.** Using words such as `ready` or `mature` without naming which facet justifies the claim.
- **Route-note capture.** Letting an informative route note act as a move rule, gate state, or endpoint rule. Keep route notes informative. Use `A.16` for admissible moves, the applicable pattern for a downstream definition or test, the applicable gate or Work pattern for those claims, and an `authoritySourceRef` only when an external authority supplies the rule.

### C.2.LS:9 - Consequences
The benefit is clearer source and rule references: early cue work, bridge annotations, and reopen moves can all refer to one explicit facet profile. The trade-off is making the selected readings and their use conditions recoverable, including any threshold used.

### C.2.LS:10 - Rationale
The profile brings together the references needed to interpret facet readings together and test any local threshold used by the receiving judgement. Each referenced pattern supplies the corresponding definition and test; the profile preserves their different contributions to the receiving judgement.

### C.2.LS:11 - SoTA-Echoing

**Source boundary.** The facet meanings and profile rules come from `A.18/A.19` and the neighboring FPF patterns. The external comparisons below contribute scoped conditions and publication distinctions.

| Claim need | Bounded comparison | Exact source | Use in `C.2.LS` | Disposition |
|---|---|---|---|---|
| Conditions are selected for the receiving use. | AI RMF profiles are tailored to application requirements, risk tolerance and resources; the framework prescribes neither a universal tolerance nor a profile template. | [NIST AI RMF 1.0 (2023), §1.2.2 and §6](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | Select needed language-state readings and make any relied-on threshold explicit. | **Adapt.** |
| A publication can keep several named description elements visible without making their container identical to those elements. | Architecture-description vocabulary distinguishes named elements and their correspondence in a published description. | [ISO/IEC/IEEE 42010:2022, §§3.4 and 3.11](https://www.iso.org/standard/74393.html) | Use this only as a narrow publication comparator; it does not establish the language-state facet ontology. | **Narrow comparator only.** |

**Local stance.** The useful result is a decomposable profile of the readings and conditions needed for the receiving use.

### C.2.LS:12 - Relations
- Builds on: `A.18`, `A.19`, `C.2.1`, `C.2.2a`, `C.2.3`, `E.24.PUB`.
- Coordinates with: `C.2.4`, `C.2.5`, `C.2.6`, `C.2.7`, `A.16.0`, `A.16`, `A.16.1`, `A.16.2`, `B.4.1`, `B.5.2.0`, `E.18`, `F.9` for any Bridge and bounded-use claim, and `F.9.1` only for an optional stance note about that claim.
- Constrains: language-state threshold publication and profile composition.
### C.2.LS:13 - Worked Examples and Composition Notes

#### C.2.LS:13.1 - Operator-facing early alert
In this constructed case, the console publishes `Pump-alert-21` for an operator comparing diagnostic alternatives before selecting a check:

> At sample t21, Pump P7 indicates 70 kPa, below its alarm threshold of 90 kPa: `p_indicated(P7,t21) < 90 kPa`. Which of sensor bias, low supply, or an open bypass explains this indication? Keep these three alternatives live until an observation distinguishes them.

For this comparison, the three candidates have these stated implications:

| Candidate | What must hold if this explanation applies |
|---|---|
| Sensor bias | An accepted independent reference gauge would read at least 90 kPa despite the indicated 70 kPa. |
| Low supply | The reference gauge would read below 90 kPa and the upstream pressure below 80 kPa. |
| Open bypass | The reference gauge would read below 90 kPa and the bypass would be open. |

Initially no reference-gauge reading, upstream-pressure reading, or bypass-state observation is available. The alert makes the contrasts explicit without excluding a candidate or selecting a diagnostic route. Its receiving use is comparison within this stated candidate field. The console connects the alert to the operator's acknowledgement and selection of the next diagnostic check.

The alert's code component uses eight indicator units in this order: `NORMAL`, `LOW_PRESSURE`, `HIGH_PRESSURE`, `LOW_FLOW`, `HIGH_TEMPERATURE`, `VIBRATION`, `SENSOR_FAULT`, `LINK_LOSS`. Exactly one unit is active at a time. The fixed decoder assigns the active unit its corresponding report label; `LOW_PRESSURE` denotes the alarm predicate above. Thus `[0,1,0,0,0,0,0,0]` denotes this low-pressure alert. For this code comparison, the local criterion calls an active-unit fraction at most `1/4` sparse and a greater fraction dense.

The profile states:

- its formality assessment covers the displayed alert condition and question: the pressure variables and units are defined, the threshold predicate is explicit, and the question and diagnostic contrasts are expressed in prose;
- `AE = AE4` for the initial diagnostic question, because its subject, indicated condition, alternatives, contrasting implications, and bounded receiving use give a complete branch-appropriate expression (C.2.4:4.2);
- `CD = CD1`, because the contrasts weakly stabilize the stated candidate field while all three alternatives remain live and no route is selected (C.2.5:4.2);
- the C.2.6 account states that the console connects the alert to the operator's acknowledgement and diagnostic-check selection; this action condition is separate from the chart readings;
- `RepresentationFactorBundle = {local, sparse, symbolic}` for the indicator-code component: one unit identifies the report, the active fraction `1/8` satisfies the stated local criterion, and the named units have an explicit decoding rule (C.2.7:4.1). These readings concern the code; assess the surrounding prose separately if its representation factors matter.

**Changed condition.** An accepted reference reading of 72 kPa for t21 excludes sensor bias by the table above. Low supply and an open bypass remain live. The revised diagnosis note narrows three alternatives to two (`CD2`) and still expresses the question fully (`AE4`). It preserves the pressure vocabulary, alarm rule, code and operator interaction. The original alert still presents three alternatives (`CD1`).

**Now change the alerting method.** Suppose the alarm limit falls to 75 kPa. The original indication of 70 still triggers it. Compare another indication of 80. Both gave the old code. Only one triggers the revised alert. The reference reading of 72 helped narrow the explanations. The rule still consumes the original indication.

If the limit rises to 95 instead, every old alert qualifies. Suppose an unlogged sample could have read either 91 or 96. Even exact readings in an alerts-only log leave that difference invisible. To identify the additional alerts, seek a trace before filtering (§4.3).

Can the operator who selects the next diagnostic check also change what the service records before filtering?

#### C.2.LS:13.2 - Research cue before lexical repair
An observer reports a vibration just after startup. The note identifies the machine, the observer and the occasion. It leaves open what changed and which part vibrated. The next investigator can locate the observation and seek a comparison or a trace. If a later summary proposes a cause, identify which evidence supports that claim. A.16.1 can preserve the initial cue. Use A.6.P for an unclear relation or B.5.2 when the material supplies the conditions for an abductive prompt.

#### C.2.LS:13.3 - Architecture-description case
A note evaluates whether a named edition of an architecture description assigns a responder to each failure mode. For one mode the description names two possible responders and gives no rule for choosing between them. The note can express this finding precisely. The assignment remains open in the description. To determine who responded in service, inspect the incident record. What counts as a response here? Does the record show an assignment, an acknowledgement or work on the fault? Trace the response to whoever performed it. If the record stops at assignment, seek evidence from the work or leave the response open.

#### C.2.LS:13.4 - Same `F`, different profile
For the formality comparison, ask whether each note gives an explicit threshold predicate with a named quantity and unit. The operator’s note says `p_indicated(P7,t21) < 90 kPa` and leaves the cause open. A second note checks the specified lower limit on discharge pressure: `p_out ≥ 100 kPa`. It reports an accepted lower bound of 101 kPa at the specified load. Both express the threshold in the required form. The first guides the next observation. The second settles compliance at that load.

#### C.2.LS:13.5 - Reuse the selection while readings or thresholds change

After the reference reading in §13.1 keep CD1 for the alert. Reuse the facet selection and form for the revised diagnosis note. For its CD2 cite the reading and the excluded alternative.

A diagnostic meeting needs the explicit question and contrasts supplied at AE4. A dispatcher asks which check the operator chose. CD2 still allows low supply and an open bypass. A protocol prescribing an upstream measurement tells us what was required. Look for evidence of the choice. Without it the dispatcher's question remains open.

### C.2.LS:14 - Authoring and Review Guidance

#### C.2.LS:14.1 - For authors
When publishing a language-state facet profile:

1. identify the decision or operation for which the recipient will use the profile;
2. work back from that decision or operation to the facet readings and conditions it requires. With the recipient’s other information fixed, could two cases agree on what you propose to publish yet call for different conclusions, actions or justifications? Recover any distinction that the required conclusion or justification depends on (§4.3). For a choice, also try applying each proposed action to all the cases the report leaves open. Even if each pair admits a common action, the recipient may still be unable to cover them all with one choice. Cite the assessments that supply the readings and conditions you use;
3. state or cite any threshold the recipient must apply or needs to check the finding or decision;
4. when a label such as "mature", "raw", or "ready" carries an operational claim, make the relevant facet readings and conditions visible.

#### C.2.LS:14.2 - For assurance readers

Use :18.1 to check the profile's meanings, relied-on conditions and claimed consequences.

#### C.2.LS:14.3 - For integrators
Integrators should preserve the profile references. A local alias is acceptable when the underlying facet references remain recoverable and unambiguous.

### C.2.LS:15 - Extension and Migration Notes

#### C.2.LS:15.1 - Local extension rule
Contexts may extend the profile with local threshold refs, route notes, or additional descriptive aids, but they shall not add a new master facet that collapses the named facet set into one summary factor.

#### C.2.LS:15.2 - Migration from surrogate prose
When “early”, “immature”, “ready” or “raw” affects a decision, recover the readings, conditions and grounds behind it. Test any threshold and recover the rule for the move. For a change of use start with C.2.2a §4.10. Ordinary descriptions without such a claim need no expansion.

#### C.2.LS:15.3 - Boundary reminder
Use the profile to refer to facet readings and applicable thresholds. Definitions and tests for moves, Bridges, Scales and bundles remain with their governing patterns.
#### C.2.LS:15.4 - Use a facet selection in an assessment

To turn a selection into an assessment, retain its definition references. Add or cite the assessed edition, scope, readings and relation claims.

### C.2.LS:16 - Profile Publication Package Discipline

#### C.2.LS:16.1 - Minimal publishable profile package
A publishable `LanguageStateFacetProfile` carries what its receiving use needs:

- the selected refs from :4, with the relevant readings or relation claims, stated here or cited;
- the thresholds required for the assessment or relied on in routing, repair, bridge interpretation or setting the review effort;
- the relation to `F` when readers might otherwise treat `F` as a surrogate;
- any missing or unknown reading or unresolved source or use condition that could change the receiving judgement.

One-line publication is admissible only if the applicable facet definitions and tests, and the grounds of any relation claims, remain recoverable.

#### C.2.LS:16.2 - Partial-profile rule
Include just the necessary facets. One can suffice. If AE and CD settle the question, leave unrelated conditions out. Mark consequential gaps in readings (C.2.2a §4.2) and relations (C.2.6 §4.3) separately.

#### C.2.LS:16.3 - Overlay discipline
Local overlays such as "explicit-but-open", "derived from trace T", or "requires operator acknowledgement" are admissible only when their meanings are recoverable from the readings or relation claims stated or cited in the profile. Overlays remain secondary to the declared profile and must not replace the facet bundle.

### C.2.LS:17 - Cross-Facet Reading Rule

#### C.2.LS:17.1 - No master-facet reading
Do not infer the whole language-state profile from one facet. High `AE` does not entail high `CD`; an operator acknowledgement condition does not fix `AE` or `CD`; symbolic representation does not establish the expression properties needed by the receiving use; low `CD` does not imply low operational consequence.

#### C.2.LS:17.2 - Threshold interaction rule
For each threshold recover the other conditions on the same use. For example, entry to B.5.2.0 may require an explicit question and enough openness for rivals to remain live. A local A.6.P rule may require AE3 or above and an open interpretation of the relation. Check the named branch and joint constraints (C.2.2a §4.2). A bound may suffice. If the verdict can change, seek the difference it depends on. Check the authority for any binding consequence.

#### C.2.LS:17.3 - Transition reading rule
A clearer note can leave the choice open. More symbolic notation can leave a predicate unspecified. Receiving a report in place of direct access can leave CD unchanged and prevent a check. Establish the readings, source, use and route conditions required by the move, then determine what it changes.

### C.2.LS:18 - Review Matrix and Migration Tests

#### C.2.LS:18.1 - Review matrix

First try the recipient’s judgement with the information available at the time of use. Could the same report permit cases that differ on the verdict or its required grounds? If a choice is due, does any permitted action work in all those cases? Include cases the reporting rule could have left out (§4.3).
An assurance reader should ask:

- does each published facet keep the definition and test supplied by its own pattern rather than by surrogate prose;
- does any overlay introduce a hidden scalar or gate decision;
- are threshold claims tied to the facet that bears them;
- do cited moves in `A.16`, `A.16.1`, `A.16.2`, `B.4.1`, or `B.5.2.0` match the facet bundle;
- if reuse depends on distinct local meanings, were their exact senses recovered and the F.9 predicate tested, preserving a false or unresolved result; if a Bridge obtains, does its separate bounded-use claim support the proposed reuse under F.9:4.2, with any optional loss account or F.9.1 stance note kept separate from the facets;
- if viewpoint conformance is claimed, was it tested under `E.17.0`?

#### C.2.LS:18.2 - Migration test for source prose
When a receiving use depends on a source phrase such as "still immature" or "already stable enough", recover the claimed reading or relation, its grounds, any threshold or route consequence, and the cited rule that warrants that consequence. Add an external `authoritySourceRef` only when an external authority supplies the rule.

#### C.2.LS:18.3 - Comparative profile use
Compare profiles on the named facets. A bound may settle a comparison over a nonempty range of jointly admissible readings. Leave it open if the remaining possibilities give different answers. A reporting aggregate needs a declared local model and operations admissible for the Scales under A.18/A.19; publishing an aggregation rule alone does not establish that basis. The receiving rule determines whether the aggregate supplies a sufficient input. Keep component readings or an accessible return to them whenever that rule, interpretation or reliance needs their distinctions or grounds.

### C.2.LS:End
