## C.16 - Measurement & Metrics Characterization (MM‑CHR)

> **Status:** Stable
> **Type:** Pattern

**Use this pattern when.** Use C.16 to make a reading interpretable or to construct the model needed for a proposed measurement. Start with what is being measured and how the procedure relates it to an indication.

**What goes wrong if missed.** Raw output, indication, actual subject state, measurement result, diagnosis, and criterion verdict collapse into one number; model and calibration assumptions disappear; uncertainty is laundered away; and a dashboard or evidence link is mistaken for work, result, assurance, or decision authority.

**What this buys.** A measurement model that connects indications to what is being measured, or a stated ambiguity that changes what to do next. For a performed measurement, the resulting account identifies the attributed values, uncertainty, conditions and work needed to interpret them.

### C.16:1 - Intent (Normative)

**Name.** *Measurement & Metrics Characterization (MM‑CHR).*

**Use this when.** A reading needs interpretation, or a proposed measurement needs a model. Ask what quantity or Characteristic is sought, how the procedure produces an indication, and what can be inferred from it under the measurement conditions.

**What changes in practice.** The practitioner constructs or recovers the relation that makes a reading informative about the subject. This can reveal an influence to include, an ambiguity to preserve, or an arrangement to change. When reporting a performed measurement, connect the attributed values and their uncertainty to the method, model, calibration and work that obtained them. A later diagnosis or decision uses that interpreted result.

**Not this pattern when.** Use A.17 for the Characteristic, A.18 for scale-operation legality, C.16.P while measurement wording is still ambiguous, A.19.CPM for comparing profiles, A.19.SelectorMechanism for selection from existing comparisons, C.28 for causal use, A.10/G.6 for provenance, B.3 for assurance, G.4 for an acceptance declaration, G.11 for currentness, and C.11 to choose among known courses of action. C.16 supplies none of those results by implication.

**Local designators.** `MeasurementSpecification`, `MeasurementMethod`, `MeasurementModel`, `MeasurementWork`, `MeasurementResult`, and `MeasurementResultEpisteme` name objects in one case; they are not new public U-kinds or universal relation types. `MeasurementMethod` is one `U.Method`; `MeasurementWork` is one dated `U.Work`; `MeasurementResultEpisteme` is one C.2.1 episteme.

**Objects used together.** A measurement specification fixes the Characteristic, Scale and applicable unit, and states which method, model and interpretation conditions govern the result. A reading attributes values to a subject under those conditions. Section :5.5.1 supplies `ReadingContent` when a reusable interface needs to classify that content; an episteme stating it has its separate C.2.1 identity. A unit supplies the adopted quantity reference and conversion meaning. An evidence stub is an optional compact locator into A.10/G.6 provenance. These objects can be expressed together while retaining the distinct specification, value, claim, episteme and performed measurement.

### C.16:2 - Scope and result boundary (Normative)

C.16 covers construction and use of measurement models. For a performed measurement, it keeps the following parts of the result account recoverable:

- the entity or ordered tuple being measured and the quantity or other Characteristic attributed to it under the stated conditions;
- one Characteristic and one Scale, with Level or Coordinate and Unit when applicable;
- the reusable measurement specification, `U.Method`, measurement model, calibration requirements, and uncertainty treatment;
- the measurement occasion and conditions needed to rely on the result, with its performer, actual bindings and resources when the claim depends on them.
- the value or set of values attributed to the measurand together with relevant information, including uncertainty and interpretation basis; and
- direct comparability within the declared basis.

C.16 does not turn an instrument message, file, dashboard tile, ledger row, or evidence citation into a measurement result. It does not own the actual subject state, diagnosis, criterion verdict, acceptance action, assurance claim, causal conclusion, or decision.

### C.16:3 - Problem Frame

A measurement is often compressed to `subject → value`. That abbreviation hides the measurand, the quantity or characteristic intended to be measured, the model relating inputs to an output quantity, the calibration basis, the work occurrence, and the uncertainty carried into later use. It also makes raw instrument output, a displayed indication, an attributed measurement result, a diagnostic interpretation, and a criterion verdict look like one object.

The failure becomes visible when two readings are compared, when a detector output is treated as the state of the subject, or when a dashboard value is reused as evidence, assurance, acceptance, or decision authority. C.16 restores the measurement-specific objects before any receiving use is judged.

### C.16:4 - Forces

- **Interpretability vs convenience.** A compact value is easy to carry; a usable result needs its measurand, Characteristic, Scale, model, calibration, uncertainty, and time stance.
- **Model dependence.** Measurement may use corrections, calibration coefficients, influence quantities, and inference. Omitting them from an account leaves those dependencies unchanged.
- **Cross-domain reuse vs scale coercion.** Physics, software quality, architecture, survey, and judging cases need common discipline without one common scale.
- **Repeatability vs occurrence identity.** A reusable method and operation declaration do not establish that measurement work occurred or that actual participants were bound.
- **Result vs later interpretation.** A value attributed to a measurand is not by itself a diagnosis, conformance verdict, causal conclusion, assurance claim, or decision.

### C.16:5 - Solution - Construct and interpret a measurement (Normative)

To develop a measurement model, begin with §§5.1-5.4. A proposed relation can supply a conditional calculation or expose an ambiguity before any measurement is performed. An existing model that answers the question can be used directly.

For a claim about a particular performed measurement, recover the relevant facts from the following account. For a claim based on the reported value, establish the measurement conditions and provenance that affect that use.

> Dated measurement work `W` applied method `M` to measurand `x`, using model `f`, calibration basis `K`, and actual input bindings `X`, and obtained output quantity value `y` with stated uncertainty `u`; episteme `E` states that measurement result under its declared Characteristic, Scale, unit, time stance, and interpretation basis.

If a fact needed for that interpretation is unavailable, state which conclusion remains undetermined and what information could resolve it.

#### C.16:5.1 - Name the measurand and measurement subject

**M‑SUB‑1.** What must the recipient establish, explain or do? If you must choose the quantity, take the question the recipient needs to settle. Follow the intended use to the comparison or calculation that needs a value. Try varying where, when or over what interval you would measure it. Check which variation could affect the conclusion or the work. If a limit applies throughout an interval, try varying the values within it while keeping the reported mean fixed. Could a violation go undetected (§8.3)? Identify the subject, the quantity or other Characteristic sought and the conditions it must describe. Which places, times and participants does the question cover? If the question leaves a choice of composition scales or levels of model abstraction, use [C.39.SA §4](115-c-39-sa---choose-which-parts-and-wholes-matter-and-what-the.md#c39sa4---solution).

**What is the limit for?** Whose use sets the tolerance on the property? Over what range does the instrument support the accuracy we rely on? How does the recipient decide whether to accept an item on the strength of a measured value? [Keep those limits separate](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir41---fix-the-sought-distinction-and-available-relation). To decide whether the property lies within tolerance, begin with what could have produced the indication, including any possible violation.

**Could the same indication give different answers?** If you know the indication, keep it and the established conditions fixed. Vary what the procedure leaves open. If all you have is a report, work back to the indications that could have produced it. What did the instrument register, which readings did the recorder select and what could reach you by the time you had to decide? For a claim about a whole, derive how observations of its parts constrain the required result ([C.13 §4.1.1](26-c-13-constructional-mereology.md#c13411---a-measured-portion-account)). Check that the readings and conditions admit at least one case ([C.16.IR §4.4](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question)). An upper bound at or below a permitted maximum then settles compliance with that maximum. To estimate the maximum actually reached, establish how far below that bound it could be. The same units and scale can serve both questions. If observations leave part of the subject open, find a relation that bounds what could happen there, extend the observations to that part or narrow the claim. A lower bound on a value in scope, or on an average of values in scope with nonnegative weights of total mass one, also bounds the maximum from below. For an estimate within a stated tolerance, check whether one permitted estimate would serve for every compatible maximum ([C.16.RM §4.3](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution), §8.3).

**M‑SUB‑2.** Preserve arity. An entity Characteristic has one subject; a relation Characteristic has the exact ordered tuple required by A.17. A relation reading is not silently rewritten as a unary property of one participant.

**M‑SUB‑3.** Distinguish the measurand from the actual subject state. A measurement result attributes values under a method and model; it does not make the physical, social, architectural, or epistemic state identical to the result episteme.

#### C.16:5.2 - Fix Characteristic, Scale, unit and time stance

**M‑CSLC‑1.** One measurement specification binds exactly one Characteristic to exactly one Scale. A reading names its Coordinate or value on that Scale, and a Level when the Scale supplies that named category or tier.

**Specification identity and resolution.** Identify the specification by its operative content: the selected Characteristic and Scale, applicable unit convention, method/model requirements, applicability, calibration and uncertainty rules, and time interpretation. A description expresses that content; its filename or template label does not identify it. Changing any of those rules or definitions changes the specification. A new use may call for a different specification even when the old one still applies to the original work.

An application can instead bind a new specimen, instrument, calibration instance or observation window under an unchanged specification when its rules permit that variation. Retain those actual bindings in the measurement account. A `DHCMethodRef`, when used as a measurement-definition reference, resolves to this exact specification and any requested description edition, rather than to the enacted Method or dated Work.

Start writing before every choice is settled: identify the wanted distinction, possible Scales, alternative models and the observations that would discriminate them. Revise that account as the model is tested in :5.3.1. A draft with an unresolved choice remains useful inquiry material; a consumer that depends on that choice needs it before using the draft as a completed specification.

**M‑CSLC‑2.** When units apply, name the quantity kind and presentation Unit. Conversions are admissible only when they preserve the quantity kind and the Scale supports the operation. Nominal and ordinal labels do not acquire interval or ratio arithmetic by being encoded as numbers.

When using a catalogue, check whether it says that a unit measures this quantity kind or only places it under that heading. Derive the conversion and its range of validity from the unit definitions.

**M‑CSLC‑3.** What comparison does the Scale warrant? Where the Scale supplies an order, use it and state what an increase means. When a later evaluation asks which value is preferable, state its preference under A.17/A.18. A measurement or magnitude comparison needs no preferred direction (§8.3).

**M‑CSLC‑4.** At what instant or over what interval does the attribution apply? When did the measurement finish? When did the result become available, and to whom? Check whether the times you have describe those events. A later report can refer to the earlier state. Using a later observation to infer that state needs a relation between them (§§5.3.1, 8.3).

#### C.16:5.3 - Separate method, description, model, calibration, and work

**M‑METH‑1.** `MeasurementMethod` is one `U.Method`. Its `U.MethodDescription` may state generic participants, parameters, effects, and measurement conditions; it contains no actual-participant slots and does not claim that measurement occurred.

**M‑MODEL‑1.** `MeasurementModel` relates input values and relevant influences to the values attributed to the measurand. In quantity measurement, these are input, influence and output quantities. Identify the model version, assumptions, corrections and domain of validity. Recover what its formula, software function or other expression represents. Use C.16.MR to construct that relation from the indication-producing procedure when it is missing or unsuitable; :5.3.1 connects the construction to interpretation and its next use.

**M‑CAL‑1.** Name the calibration basis required for the use: reference standard or comparison basis, dated calibration work and result when required, calibration coefficients or corrections, applicable interval, and uncertainty contribution. A calibration certificate or ledger row cites these facts; it does not establish them by being stored.

**M‑WORK‑1.** A claim identifying `MeasurementWork` as one dated `U.Work` uses A.13 and A.15.1 at the claimed scale. Establish the actual performance, enacted Method, temporal extent and applicable containing-system relation. For a particular performer, establish its contribution to that action. Apply F.6 when attribution to its assignment matters. Identify the measurand through its direct subject relation or an A.6.1 operation-application binding. Use actual resource and participant bindings where the claim needs them. A reliable earlier result may already settle a question about the measured value. An order for another measurement, or for a specified party’s own measurement, requires grounds for that performance.

##### C.16:5.3.1 - Construct the measurement relation

1. **What do you need to know?** Fix subject, Characteristic, conditions, range and intended use (§§5.1–5.2). Which values are known? Which must the procedure resolve?
2. **How does the indication arise?** Connect the measuring principle, calibration and any conversions that matter. If you have a report, include how the readings were selected and conveyed. A missing value can tell you something only to the extent that you know what would have been reported and delivered. Use subject knowledge for physical laws, response models and instrument relations. [C.16.MR §4](28-c-16-mr---construct-a-measurement-relation.md#c16mr4---solution) develops the relation. B.5 §4.2 helps recover its construction.
3. **What could change the answer?** Include relevant interactions, sampling, averaging, resolution and operating limits. Derive each correction with its sign and magnitude. Keep unknown influences, with justified bounds or distributions where available.
4. **What was true when?** If preparation, announcing the measurement or the measurement itself can change the subject, [work back to the requested state](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases). Which readings could still settle the question about it? Which could only tell us about the changed subject? Establish compatible values and uncertainty (§5.4). Trace units and domains through the calculation. Which alternatives did each restriction exclude, and what rules them out under the actual conditions? If an operation is in doubt, identify what error could change the answer. Can you settle it from the relation? If you need to check the implementation, choose an input that would reveal that error and derive the expected result independently. A contradiction can expose an omitted influence, a unit error or a lost solution. Agreement there leaves the rest of the range to establish.
5. **What would help?** Return a sufficient value, interval or conditional result. If compatible cases still give different answers that matter, look for a distinction you can [recover or observe in time](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir45---choose-the-useful-return). Could you retrieve the original readings? Could the recipient act on the present evidence even if the quantity is still uncertain? If a reading conflicts with an expectation, compare explanations in the subject, model, calculation and arrangement. If you have a summary, check how the readings were selected before attributing the discrepancy to the instrument. Consider a better relation or calibration, removing an influence or narrowing the claim. What must you record before the change? For a guarantee, [check every possible report](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution), including the possibility that the recipient gets no usable reading in time. Compare gain and work (C.11.DUA). Claiming an actual measurement requires the work and result in §§5.3–5.5.

Instrument resolution describes how small a change in the measured quantity can produce a perceptible change in indication. Extra display digits alone establish neither that capability nor a smaller uncertainty in the result. When comparing two measurement models, hold the question, subject and conditions fixed or establish how the observations bear on the same quantity. Apply B.5.MR:4.2 if the claim is that the second model strictly refines the first. A change of instrument may supply new evidence for that comparison.

#### C.16:5.4 - Recover input quantities, output quantity, and uncertainty

**M‑IO‑1.** Name each actual input quantity used by the model, including indications, repeated observations, environmental or other influence quantities, reference values, calibration coefficients, and applied corrections. Name the output quantity whose value is attributed to the measurand. These are measurement-model roles, not a universal work input-output ontology.

**M‑UNC‑1.** State the uncertainty associated with the attributed value or values whenever it affects interpretation or use. Identify the contributing input uncertainties, correlations or covariance when relevant, propagation method, coverage or interval interpretation, and significant model inadequacy. An uncertainty number without its interpretation is not complete.

**M‑UNC‑2.** Propagate uncertainty through the measurement model under the assumptions of the chosen method. For bounds, carry each jointly possible combination of inputs through the same calculation, or derive an enclosure valid for all of them. Keep repeated occurrences of one unknown tied to the same value. If the influence can change during the procedure, use the supported relation between its successive values ([C.16.IR §4.3](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives)). For a monotone function of one input on an admitted closed interval, the endpoint values bound the output because every input lies between the endpoints. Without monotonicity, bound the interior too. For a piecewise monotone model, bound each piece including any limiting values at a jump. A linear approximation, sampling estimate or probability statement needs its own grounds. Further citations can improve the grounds for a bound without narrowing it.

#### C.16:5.5 - State one measurement result and one result episteme

**M‑RES‑1.** `MeasurementResult` attributes a value or set of values to the measurand, together with the information needed to interpret that attribution. Establish the subject, Characteristic, Scale, value, Unit where applicable, uncertainty and time stance. For reliance, identify the measurement conditions, method, model, calibration and provenance to the extent that they affect this use. An authenticated result can settle a threshold question under the stated conditions even when the identity of the particular instrument or operator is open.

**M‑RES‑2.** `MeasurementResultEpisteme` is one C.2.1 episteme. Its ClaimGraph states the C.16 result, subject, interpretation basis, polarity or domain status when applicable, and uncertainty. The episteme is not the measurand, actual subject state, raw output, indication, diagnosis, or criterion verdict.

**M‑RES‑3.** When exact work and governed actual changes first establish the episteme's identity and that inception matters, A.15.PROD supplies the local entity-identity inception claim. C.16 does not introduce a work-to-result relation.

##### C.16:5.5.1 - Reading content and the range required by a receiver

A Coordinate supplies a value on a Scale. To use it as a reading, recover what receives that value, which Characteristic is attributed, and under which interpretation and conditions. Write the attribution with its basis: observation, measurement model, prediction, content evaluation, normalization, scoring or another stated derivation. These bases support different conclusions. A conditional calculation may already answer the question; a claim that measurement occurred additionally needs :5.3–:5.5. A receiving comparison or transformation also supplies its own admission and operation rules.

An ordinary sentence or existing table can express this content. Obtain the missing subject, Scale or interpretation by comparing the available records and their premises. Keep unresolved alternatives visible while doing so. A new form or finished result episteme is unnecessary merely to develop the account. When a claim-bearing episteme is needed, identify it through C.2.1 and distinguish its content from its EntityOfConcern, effective scheme, expression and external evidence.

**The recurring typed range.** `ReadingContent` is a C.3 kind individual over the `NonemptyClaimContent` entities identified in C.2.1:4.1.1–:4.1.2. Its KindSignature uses that candidate domain and the following membership criterion under the FPF interpretation supplied by A.17, A.18 and this section: the content makes one identifiable principal attribution of a value, admissible value set or distribution on one declared Scale to one Characteristic of an identified subject, ordered subject tuple or specified modeled case. It includes the qualifications that determine that attribution's meaning, including the time/population interpretation, conditional premises and uncertainty interpretation when used. A supporting equation or referenced input can concern other Characteristics; a bundle of independent principal attributions is a profile of readings.

This content-fixed criterion needs no extension enumeration. For a judgment, pin the candidate, this declaration edition and a C.3.2 slice that resolves every selector in its declared schema, including any declared version or temporal selector. It applies where the candidate retains the interpretation of C.2.1, A.17 and A.18 used here; an unestablished interpretation alignment cannot support that classification.

The criterion is not a measurement-validity test. A false or insufficiently supported attribution can be a member. A bare Coordinate, a graph encoding and a document carrier are outside the candidate content-entity domain and give C.3.2 not-applicable, not false. An interpreted claim that a measurement is required, without any value attribution, is a non-member. Missing knowledge needed to recover the attribution leaves membership unknown.

A missing reading is an input status; it supplies no zero, category or fictitious Coordinate. An explicitly stated set of possible Scale values can be a reading when its interpretation is given, even if it leaves the receiving question unresolved.

**Identity and replacement.** Apply C.2.1's content-identity rule to the whole selected attribution and its asserted qualifications. A change of subject, Scale meaning, attributed values, conditional premises or an asserted basis changes that content. A new encoding or wording can preserve it through an established interpretation correspondence. New external evidence for the unchanged claim need not change its content; adding or changing an assertion about that evidence does.

The `ReadingContent` kind itself continues while its candidate domain and membership distinction remain the same; changing one reading does not change the kind.

For a proposed replacement, first resolve its content and check membership. Then check the receiver's actual subject, basis position, Scale, scope/window, input domain and evidence conditions. Two members need not be equal or interchangeable. A unit conversion can provide a usable replacement on another Scale through its declared map; it does not make the two Scale-specific Coordinates identical. Preserve the original reading and the conversion or derivation used. An unresolved required condition blocks that dependent use, while a satisfied input test still does not perform the transformation or establish its result.

**Profiles and calculation.** A profile keeps each component's reading content and the position or contributor by which the receiver uses it. Equal numeric values do not merge different subjects, basis positions or contributions. When the operation depends on multiplicity or order, retain it in that existing profile/grouping basis; do not reduce the operands to a bare set of numbers or content values.

A copied assertion about one contributor supplies no additional physical contribution. Distinct observation occurrences or repeated uses count separately only when the declared aggregate meaning requires them. Repeating a calculation can return equal content while remaining another application under A.6.1; neither a new application nor a new result-episteme identifier creates another contributing subject.

A reference to a reading resolves to the selected content, with its interpretation and any required source edition. A reference to its result episteme instead resolves that episteme; extracting its relevant content is a separate, explicit use.

USCM reads the admitted Coordinates and conditions from `ReadingContent` and returns content attributing its declared Score. ULSAM does the same for a lawful aggregate, retaining the grouping basis; CPM consumes the interpreted profiles to return its own comparison result. UNM transforms a Scale-specific Coordinate; retaining its result as a reading also retains the subject, target Scale and transformation basis. UINDM chooses positions and supplies no missing reading. These are direct uses of shared rules.

#### C.16:5.6 - Keep comparability and scoring bounded

**M‑CMP‑1.** Direct comparability is conservative: two readings cite the same resolved measurement specification, Characteristic, Scale and unit semantics, compatible model and calibration regime, and a compatible time or population basis. Similar labels or units are insufficient.

**M‑CMP‑2.** Cross-template conversion, normalization, scoring, aggregation, comparison, selection, or cross-context transport names its method, declaration, and loss or uncertainty consequence under the pattern for that operation. Name an F.9 Bridge when cross-context semantic correspondence is required.

**M‑SCORE‑1.** A Score is another declared Scale reading. Its scoring method and actual application remain under their direct Method, Work, and operation-binding patterns. When replacing a measurement by its value in another unit, convert back before using a rule defined on the old numbers or derive the equivalent rule in the new unit. For an invertible conversion `v = h(u)`, recover the old number `u` from the new one `v`, then apply the original score `g`. This gives `g(h⁻¹(v))` on the converted range. What if the report also rounds the converted number? Find the admitted old values that could have produced this report, including the treatment of ties. If none fit, revisit the inputs and the conversion. If they all give the same score, use that score. Otherwise check whether they still give the same verdict under the applicable rule, or return for the missing precision (§5.1). If a correction changes the attribution itself, carry the revised values through every dependent comparison (§12). Keep the original result with its basis.

#### C.16:5.7 - Route provenance and later use outward

An evidence stub may carry a type-of-ground and identifier that lead to the exact A.10/G.6 provenance path. The path can cite the method description, model, calibration, work, inputs, output, result episteme, source publications, and transformations. Neither the stub nor a graph edge establishes those objects or their obtaining relations.

A later comparison, diagnosis, criterion evaluation, acceptance action, or decision is a separately governed use of the measurement result. Recover its actual operation and any result under the direct pattern. Ground dated `U.Work` when the account asserts it or the receiving use requires it. The use relies on the result episteme through an exact premise, reference, operation-argument, decision-use, or other direct relation. Currentness belongs to G.11; bounded reliance to A.10 or B.3 under their entry conditions.

#### C.16:5.8 - Lexical and neighboring-pattern discipline

Use **measurand**, **measurement subject**, **Characteristic**, **Scale**, **Level**, **Coordinate**, **value**, **Unit**, **measurement method**, **measurement model**, **calibration**, **uncertainty**, **measurement work**, and **measurement-result episteme** with their defined meanings. Plain-register *metric*, *reading*, *score*, and *output* are acceptable after first-use mapping. Do not use *measurement result*, *evidence*, *validation*, or *verification* as umbrella terms for several governed objects.

**Key relations.** C.16 uses A.17 and A.18 for Characteristic and Scale legality; A.6.1 for declaration-local positions and operation bindings; A.13 for a claim about a particular performer, A.15.1 for a dated Work occurrence, and F.6 for precise assignment-bound attribution. If claim-bearing source wording still says only “role,” use E.10.ROLE first, then use A.2 or A.2.1 only when an exact local system-role kind, classification, or assignment has been recovered. C.2.1 covers the result episteme; A.10/G.6 provenance; G.11 currentness; B.3 assurance; and the pattern for the next diagnosis, acceptance, causality, comparison, selection, or decision question.

### C.16:6 - Scale-type admissibility quick reference (Informative)

A.18 governs operation admissibility by Scale type; CG-frame admissibility profiles govern their declared mechanized uses. This table summarizes those distinctions. A Scale-compatible calculation also needs the statistical or subject-model assumptions that justify its use.

| Scale type   | Comparisons    | Location          | Differences        | Ratios                   | Admissible summaries                                  | Typical unsupported anti-patterns                                   |
| ------------ | -------------- | ----------------- | ------------------ | ------------------------ | ----------------------------------------------------- | ------------------------------------------------------------------- |
| **Nominal**  | =, ≠           | mode, frequencies | —                  | —                        | counts, proportions                                   | averaging labels; ordering categories without a declared order      |
| **Ordinal**  | <, =, > (rank) | order statistics | **not meaningful** | —                        | quantiles from order alone, retaining the central pair for an even sample median | treating means, variances or blends of ranks as magnitudes of the original property |
| **Interval** | <, =, >        | mean location     | Δ meaningful       | ratio **not** meaningful | mean, sd of **differences**, correlation              | ratio claims (“twice as hot” in °C); geometric mean                 |
| **Ratio**    | <, =, >        | mean location     | Δ meaningful       | ratios with nonzero divisor        | arithmetic mean, geometric mean for positive values, CV for positive mean, growth from a positive base          | adding heterogeneous units; log on nonpositive values               |

**Reminders (informative; see A.18 for normative rules).**

- G‑1 (Order). Ordinal transforms preserve the declared order and distinctions.
- G‑2 (Differences). On interval or ratio, **Δ** is meaningful; on ordinal or nominal, it is undefined.
- G‑3 (Ratios). Ratios of raw values require a ratio Scale and a nonzero divisor. Ratios of derived differences require their own quantity interpretation and model conditions.
- G‑4 (Unit coherence). Interval or ratio arithmetic presumes compatible units (or a declared conversion).
- G‑5 (Target polarity). To rank values against a target or range, use the declared preference rule. Rank by distance only when the Scale and that rule warrant it (A.17 §4, A17-R6 and A17-R7).


### C.16:7 - Provenance and use semantics (Normative)

#### C.16:7.1 - What an EvidenceStub is and is not

An evidence stub is an optional compact locator from the reading claim to an exact provenance path. It may identify a source publication, calibration record, instrument output, model edition, work occurrence, transformation, or other ground, but A.10/G.6 govern the path and its citations.

- Several stubs form a list of locators, not a measurement algebra. Their union is not uncertainty propagation and does not guarantee stronger warrant.
- A provenance edge may be asserted only after its direct source relation, work fact, participation, production, representation, or citation relation is independently established.
- A later user states the exact relied-on claim and local `RelianceDisposition`; use B.3 when a named assurance claim is at issue. Mere availability, citation, or graph membership does not establish actual use.

### C.16:8 - Measurement-result boundaries (Normative)

Keep the following objects distinct even when one carrier displays several of them:

| Object | Governing question |
| --- | --- |
| Raw instrument output | What signal, bytes, count, image, trace, or other emitted entity exists? |
| Indication | What displayed or decoded value did the instrument provide under its indication semantics? |
| Actual subject state | What obtains for the physical, social, architectural, or epistemic subject independently of the record? |
| Measurement result | What value or values are attributed to the measurand, with relevant method, model, calibration, uncertainty, and time information? |
| Measurement-result episteme | Which C.2.1 episteme states that result and its interpretation basis? |
| Diagnosis or causal conclusion | What later domain interpretation is supported under its own method and result algebra? |
| Criterion or acceptance verdict | What did applying the criterion establish? Does that settle acceptance under the rule, or must someone also accept the item (§11)? |
| Decision result | If a choice was needed, who decided what, on what grounds (C.11)? |

The carrier, dashboard, ledger, criterion clause, and evidence path may represent or cite several rows. None collapses their identities or establishes another row by presence alone.

### C.16:8.3 - Archetypal Grounding

**Calibrated detector receiver.** The target is mean absolute gas pressure at port P over a specified window. `PressureModel-4` converts detector counts using reference offset, temperature and calibration coefficients. The calibrated display incorporates these corrections and averaging. It reads `41.8 kPa` on the ratio scale for Pressure. The dated measurement account identifies the performer, detector, port, resources, input bindings, calibration and uncertainty propagation. Suppose these establish an error bound of `0.6 kPa` under the measurement conditions. A C.2.1 episteme reports the estimate and bound. Suppose the result becomes available at noon for the preceding hour, and reaches the operator ten minutes later. The time of receipt does not tell us the pressure at that instant (§5.2). To diagnose a leak, also distinguish pressure changes due to other causes.

**Which limit does this settle (§5.1)?** Check the local valve exactly when the hourly mean at P exceeds 43 kPa. We can skip that check. The mean is at most 42.4 kPa. Could the pressure have exceeded 43 kPa somewhere in the vessel during the hour? Even the pressure at P could have been 41.8 throughout, or 40.8 for half the hour and 42.8 for the other half. Both fit the same mean. So would 43.8 for a third of the hour and 40.8 for the other two thirds. The display leaves other ports open as well.

Suppose a separate analysis establishes that pressure at every location throughout this hour stayed within 0.5 kPa of the true hourly mean at P. Now the peak is at most 42.9 kPa and at least 41.2 kPa, since it cannot be less than the mean at P. This settles the 43 kPa vessel limit. For a peak estimate within 0.1 kPa, could two compatible peaks still be more than 0.2 kPa apart? Even two constant pressures of 41.8 and 42.2 would show that they could if all errors within the bound are possible.

**Internal-combustion-engine test bench.** One dated test-bench work occurrence binds the engine, dynamometer, fuel batch, ambient conditions, method, model, and calibration records. Torque, exhaust temperature, and emissions are three Characteristics with separate Scales and result epistemes; their input quantities, output quantities, covariance where relevant, and uncertainties remain separately recoverable. Aggregation work may later construct a declared performance summary, and evaluation work may apply an emissions criterion. Neither the summary nor the pass/fail verdict is the torque or emissions measurement result. A higher exhaust temperature means hotter. Whether that is preferable requires other grounds (§5.2).

**Architecture coupling.** The measurement subject is the exact ordered module pair under a declared dependency census window, not either module alone. The Characteristic is Coupling on an ordinal Scale. The method description defines generic dependency classes; the assessor checks which dependencies the census can detect in this edition and follows each reported link to the modules, direction and type of use it stands for. A declaration can remain after the last call has been removed. Check whether the measurement specification counts declarations, calls or both, and how it assigns the Level. The dated work binds the actual codebase edition and pair. The result episteme states the Level and basis. A later release decision may rely on it, but the dashboard tile and decision record do not establish the census work.

#### C.16:8.3.1 - A voltmeter changes the voltage it reads

A voltmeter of resistance Rm > 0 closes a circuit through a source of open-circuit voltage E and internal resistance Rs ≥ 0. It reads the terminal voltage V exactly. From the common current V/Rm we get E = V(1 + Rs/Rm). With equal resistances of 1 MΩ, 5 V at the terminals means 10 V open circuit.

If we know only that Rs is between 0.8 and 1.2 MΩ, the same indication gives 9 to 11 V. Repeating it under unchanged ideal conditions leaves that range. A [different load](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir51---one-source-two-loads-and-an-unidentified-influence) gives a second equation. What must stay the same between readings? For an actual result include relevant uncertainties in indications, resistances and the model.

#### C.16:8.3.2 - Interpreting an assessment of independent performance

For a specified action, population, time and working conditions, let p be the fraction able to perform independently. Suppose an assessment gives a positive response with probability s for those able and f for the others. The expected positive fraction is q = s·p + f·(1 − p). If s = f, q leaves p open. Otherwise p = (q − f)/(s − f). To estimate p from observations, justify using their fraction to estimate q and applying these rates to this population. With s = 0.9 and f = 0.1 an observed fraction of 0.7 then gives 0.75, subject to sampling and calibration uncertainty.

**Now give a hint.** It may change the response rates, teach the way to do the work, or both. To estimate the fraction capable **before** the hint, [check which capability the rates refer to](28-c-16-mr---construct-a-measurement-relation.md#c16mr52---build-the-relation-for-an-assessment-of-independent-performance). A new attempt without help can show what someone does **now**. To find out who chose the method in the original attempt, [recover what each participant saw and did](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4446---build-try-and-maintain-the-arrangement).

### C.16:12 - Carry a reading into a calculation and revise its basis

A retained account attributes temperature `20 °C ± 1 °C` to Pump P over window W under a named specification and model; this example admits every additive error from −1 to +1 °C and has no further constraint on temperature. Its content is a `ReadingContent` member. Relying on it as a measurement result still needs the performed-measurement and uncertainty grounds above. The Coordinate 20 on the Celsius Scale, the interval, the reading content and an episteme stating that content answer different questions.

A declared scoring rule reads that Celsius position and assigns `g(c)=c/40` on `[0,40]`, with higher temperature preferred in this illustrative use. With the required admission grounds, it returns score content for P at W: `0.5`, bounded by `[0.475,0.525]` under this interval-propagation rule. That content can pass to a comparator accepting this score Scale and bound. The scoring calculation supplies no second temperature measurement. If an upstream UNM instead supplies `293.15 K`, the number cannot fill the Celsius argument. Apply the declared inverse conversion, or select a kelvin-input scoring rule whose correspondence is established.

Now comparison of the written model and calibration record reveals that the measurement needs an exact `+2 °C` correction not included before. With the same admitted reading errors, the corrected account attributes `[21,23] °C`, and this same scoring rule gives `[0.525,0.575]`. Recover whether the specification already permitted this calibrated correction or must itself change. Preserve the earlier assertion and its basis, then reconsider the scores and comparisons that relied on it. A new window W2 instead needs a new attribution for W2; it can leave the Characteristic, Scale, specification and scoring rule unchanged. These returns follow from the general identity and replacement rules, not from the displayed numbers alone.

For the question “which temperatures are compatible with this account at W?”, 19 °C was admitted only by the earlier bound and 23 °C only by the corrected one. The correction revises the model-based attribution. A further observation at W, justified under the corrected model, could instead exclude some of its previously compatible temperatures while preserving its other assertions.

### C.16:9 - Bias-Annotation

| Bias | Symptom | Correction |
| --- | --- | --- |
| Number-as-fact | A displayed value lacks measurand, Characteristic, Scale, model, calibration, uncertainty, or time stance. | Recover what the intended inference requires (§5). Establish any separately required performance too. |
| Instrument realism | Raw output or indication is asserted as the actual subject state. | Decode the output and use the measurement model to find which subject states could give that indication. If the procedure changes the subject, check what still follows about the state of interest (§5.3.1). |
| Uncertainty laundering | A point estimate is carried forward while model and calibration uncertainty disappear. | Recover input uncertainties, correlations, propagation, and interpretation. |
| Dashboard authority | A tile or score is reused as diagnosis, assurance, acceptance, or decision authority. | Route the later use to the patterns for its Work, result, provenance, currentness, and reliance claims. |
| Common-scale pressure | Distinct scales are normalized merely because comparison is desired. | Require a specified transformation and receiving comparison pattern; otherwise preserve incomparability. |

### C.16:10 - Conformance Checklist (Normative)

For a proposed model, apply the subject, scale, model and applicable calibration checks. Apply work and result checks when asserting a performed measurement, and later-use checks when making that later claim.

1. **Subject.** Identify the entity or ordered tuple, the quantity or other Characteristic and its conditions. When the measurand had to be chosen, show how the selected quantity preserves the distinctions the requested result depends on. For an inference from a part to the whole, give the relation or bound that carries it.
2. **CSLC:** Characteristic, Scale, Level or Coordinate, applicable Unit and time stance are interpretable. Add a preference rule only for a use that judges which values are preferable.
3. **Method/model:** the method, model version, inputs, output quantity, assumptions and validity domain are recoverable. When the relation had to be constructed, §5.3.1 explains how the procedure produces the indication and what sought values it can distinguish. If the conclusion depends on a report, show what the recipient could distinguish after selection and delivery. Keep a proposed model separate from a claim of performed measurement.
4. **Calibration:** applicable calibration work/result, reference basis, coefficients or corrections, validity interval, and uncertainty contribution are cited when required.
5. **Measurement and performance.** Establish that the required subject was measured under the conditions the claim uses. For a particular dated `U.Work` or attribution, apply M‑WORK‑1 and establish the relevant measurand relation or A.6.1 binding.
6. **Result:** one C.16 measurement result attributes value or values to the measurand with uncertainty and relevant information; one C.2.1 episteme states it.
7. **Separation:** raw output, indication, actual subject state, result, result episteme, diagnosis, verdict, and decision are not collapsed.
8. **Comparability:** direct or transformed comparison names its basis and does not upgrade the Scale or mint a common scale.
9. **Provenance/use:** A.10/G.6 provenance, G.11 currentness, bounded reliance, assurance, and later work remain under their subject patterns.
10. **Boundary:** distinguish a record’s existence from grounds in its content for inferring actual participation, Work or result identity. A method description, plan, signature, carrier, ledger row, evidence edge or reference alone need establish none of them.

### C.16:11 - Common Anti-Patterns and How to Avoid Them

- **Template as occurrence.** A reusable measurement specification, model, signature, or calibration procedure is treated as proof that work occurred. Ground dated work and actual bindings.
- **Generic result field.** A record has `result=...` without saying whether it is output, indication, measurement result, diagnosis, verdict, or decision. Trace the entry to the operation that produced it. What did that operation establish? Use §8 to name the result and find what else a later claim would need.
- **Evidence algebra.** Evidence locators are unioned as though idempotence or count determined uncertainty or warrant. Use measurement-model uncertainty propagation and A.10/B.3 reliance separately.
- **Scale drift.** A template id is reused as though changed Scale, model, unit, or calibration requirements preserved the same specification. Publish a successor and state the relation; do not mutate historical readings.
- **Arithmetic on ordinal.** Encoded levels are averaged or ratio-compared. Would the conclusion survive every recoding that preserves the order and ties? Try changing the origin or the gaps between adjacent codes. To use a result that depends on those choices, justify the extra structure under a separate model or scoring method and Scale (A.18).
- **Multi-Characteristic stuffing.** A vector combines independent attributions as one reading. Keep a profile of the readings (§5.5.1) and declare any later aggregation.
- **From a reading to acceptance.** Compare the result and its uncertainty with the applicable criterion. If the rule gives a passing result binding effect, establish that the rule covers this item and occasion and that the result passes by that rule. If an authorized party must also accept the item, establish that party’s decision before reporting acceptance.

### C.16:13 - Consequences

**Benefits.** Measurement results become interpretable and reusable while remaining distinct from subject states and later judgments. A practitioner can inspect the measurand, Scale, method, model, calibration, work, uncertainty, episteme, and provenance, then enter the smallest pattern for the next question—comparison, diagnosis, acceptance, assurance, causality, or decision.

**Trade-offs.** The chain is longer than a dashboard field. Model assumptions, calibration status, and uncertainty can make a formerly crisp number conditional or set-valued. That cost is the information needed to avoid false precision and hidden result substitution.

**Failure containment.** Missing model validity, stale calibration, ungrounded work, absent actual bindings, or unreported uncertainty narrows or blocks the measurement claim.

### C.16:14 - Rationale

Measurement is not merely reading a carrier. It is performed work under a method and model that attributes one or more values to a measurand and supplies the information required to interpret those values. That architecture explains why indication, actual subject state, measurement result, result episteme, diagnosis, and verdict must remain distinct.

### C.16:14.1 - SoTA-Echoing

These sources contribute different parts of measurement interpretation. Their quantity, model and observation concepts retain their source meanings; correspondence to an FPF concept requires F.9 only when the use depends on that semantic mapping.

| Source | Measurement contribution | Use boundary |
| --- | --- | --- |
| [JCGM 200:2012, VIM3, entry 2.9](https://jcgm.bipm.org/vim/en/2.9.html) | A measurement result comprises attributed values with the relevant information needed to interpret them. | An indication, raw output, actual subject state, diagnosis, verdict or decision has a different role in the measurement and its use. |
| [JCGM GUM-6:2020, *Developing and using measurement models*](https://doi.org/10.59161/JCGMGUM-6-2020) | Model construction and adequacy connect actual inputs, output quantity, assumptions, calibration, covariance and uncertainty propagation within a validity domain. | Model input/output roles are not universal Work relations. A formula does not establish performed measurement work; more provenance pointers do not reduce uncertainty. |
| [ISO 80000-1:2022, *Quantities and units — Part 1: General*](https://www.iso.org/standard/76921.html) and [ISO/IEC 25024:2015, *Measurement of data quality*](https://www.iso.org/standard/35749.html) | Quantity, unit and data-quality-measure definitions can supply the terms used by a measurement. | A standard label alone establishes neither Scale-compatible arithmetic nor comparability, acceptance or a C.16 result. |
| [QUDT 3.4.0, relations for units and quantity kinds](https://github.com/qudt/qudt-public-repo/releases/tag/v3.4.0) and the [QUDT catalogue](https://www.qudt.org/catalog/qudt-catalog.html) | Use identifiers for quantity kinds, units, dimensions and datatypes. For a conversion in §5.2, distinguish a unit used to measure a quantity kind from one classified under it. The broader association can be present in both cases. | A shared URI alone establishes neither the same measurand nor the validity of a conversion. A citation can retain the catalogue’s meaning. If the intended local sense differs, establish the correspondence. Check the Scale, model and calibration before comparing (§5.6). |
| [W3C/OGC SOSA/SSN Recommendation, 19 October 2017](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/), [first draft of the 2023 edition](https://www.w3.org/TR/2025/WD-vocab-ssn-2023-20250916/) and [4 December 2026 draft, §§5.3.4.2.13–14](https://www.w3.org/TR/2026/WD-vocab-ssn-2023-20261204/) | Use the observation and procedure descriptions for the subject and observed property. In §5.2 ask when the result applies. The December draft distinguishes that time from availability of the result and the end of execution. Check the meaning in the [edition used](https://www.w3.org/TR/vocab-ssn-2023/). | A draft has no force as a Recommendation. An [observation graph](https://www.w3.org/TR/vocab-ssn/) alone does not establish receipt by a particular user, FPF Work identity, actual bindings, a measurement result, its episteme or a later use. A correspondence claim needs its own basis. |

**Value and result distinctions.** [VIM3 entry 1.1](https://jcgm.bipm.org/vim/en/1.1.html), [entry 1.9](https://jcgm.bipm.org/vim/en/1.9.html) and [entry 1.27](https://jcgm.bipm.org/vim/en/1.27.html) distinguish a quantity, its adopted unit reference and a quantity-value scale; [entry 2.9](https://jcgm.bipm.org/vim/en/2.9.html) includes attributed values and the information needed to interpret a measurement result. The [measurand (entry 2.3)](https://jcgm.bipm.org/vim/en/2.3.html), [indication (entry 4.1)](https://jcgm.bipm.org/vim/en/4.1.html) and [resolution (entry 4.14)](https://jcgm.bipm.org/vim/en/4.14.html) locate three different questions in the measurement. FPF also uses nominal Scales and non-measurement evaluations; VIM terminology does not classify all such readings or admit an FPF kind. `ReadingContent` is the bounded FPF interface construction in :5.5.1.

**Constructing and revising the model.** GUM-6:2020, §§7, 9-10 and 12, supplies the distinction between the measurement principle, effects of implementation and adequacy for use. Section :5.3.1 turns that distinction into a construction and an ambiguity test. The circuit and assessment cases work this instruction using their stated subject models.

[Dounas-Frazer and Lewandowski (2018), §2](https://arxiv.org/pdf/1805.10334) distinguish models of the phenomenon and measurement equipment and allow revision of either model or either physical arrangement. C.16 adopts those different returns. In §5.3.1 the intended use governs the stopping decision. A sufficient interval can end the work. A consequential discrepancy can require further investigation. B.5 and C.11.DUA supply the wider inquiry and choice.

### C.16:15 - Relations - Placement *(Informative)*

**Measurement-relation construction.** C.16.MR derives a relation from the sought property, measuring arrangement and consequential influences, and obtains a first conditional result. This construction can support a proposed measurement. For a result from an actual measurement, use the conditions above for the performed work and its interpretation.

**Indication interpretation.** C.16.IR begins with an available measurement relation and determines which values or comparisons an indication supports. Use it when influential unknowns, lost distinctions or uncertainty can change the requested answer. It can return a sufficient bound while other quantities remain unknown.

**Measurement repair.** C.16.RM begins when an existing measurement disagrees with an expectation or cannot resolve the distinction needed for use. It chooses which model, arrangement or calculation to change, recovers a result from the available observations when possible, and tests the changed contribution at the scope of the receiving question.

**Architecture measurement boundary.** `C.32.P2S`, `C.32.PAD`, and `C.32.ADA` may cite C.16 readings only after the characteristic, bearer, scale, coordinate, value, unit when relevant, and admissible use are declared. C.16 readings do not become architecture characteristics, decision criteria, eval programs, evidence, gates, or decision authority by themselves.

**Structural-information measurement boundary.** `C.33`, `C.34`, and `C.35` may name captured structure, lost structure, similarity, preservation, entropy, epiplexity estimate, compression, generated-carrier adequacy, or search-output context. Trace the recipient’s use back to the connections or choices it requires. Try omitting or changing one where the expression permits it. What could the recipient still recover? If a score is used, recompute it and compare the change with the effect on the work. The same score may conceal the loss of a necessary relation (C.2.8 §4.4). When a claim about any of those uses a value, score, coordinate, threshold, dashboard reading, or eval result, state the measurement construction and admissible-use assertions under the C.16 and evaluation/criteria predicates, with their subject patterns used as locators.

**Precision-restoration relation.** `C.16.P` is the first-stage wording-use restoration pattern for characteristic, scale, coordinate, score, metric, axis, dimension, and related characterization wording when the measurement object is not yet recoverable. Once the wording is resolved, use C.16 for the measurement-chain question or the pattern for the recovered non-measurement claim.

**C.27 temporal-claim relation.**

- C.27 may flag: a rate/rate-change reading whose admissible use depends on admissible measurement construction, evidence, sampling window, or finite-difference method.
- This pattern keeps: measurand and measurement-subject identity, method, model, calibration, input/output quantities, uncertainty, dated work, measurement result, result episteme, comparability basis, units, sampling window, and provenance routing.
- Non-admissible use: a rate-change label is not a measurement template, and temporal words such as velocity, acceleration, throughput, cadence, or recovery speed are not admissible measures by themselves.
- Neighboring-pattern use: when load-bearing, the claim cites `baseCharacteristicRef`, the relevant measure reference, sampling window, the method used to derive the rate or its change, and `C16RouteRef`. For a discipline-health reading, `DHCMethodRef` identifies its measurement specification (§5.2, C.21); C.27 keeps only the temporal-claim adequacy question.

**C.28 causal-use relation.** C.16 governs measurement construction, result interpretation, uncertainty, and direct comparability. C.28 governs the causal-use relation when the same result episteme is used to claim effect, intervention success, causal fairness, policy optimality, counterfactual comparison, off-policy causal evaluation, causal-RL evaluation, or causal method superiority. A C.16-admissible measurement result is therefore not by itself admissible for causal use under C.28.

**Evidence, currentness, and assurance.** Use A.10 and G.6 for source recovery and provenance for the method, model, calibration, Work, inputs, result episteme, and later use. Use G.11 for currentness and B.3 when a named assurance claim is at issue. Evidence, provenance, currentness, and assurance do not by themselves establish the C.16 measurement result.

**Kernel.** MM‑CHR *imports* the canonical Characteristic vocabulary and the CSLC discipline fixed by A.17 and A.18; it does not redefine them. CharacteristicSpace reasoning (for change) lives in the patterns that consume MM‑CHR readings.

**Using patterns.** KD‑CAL, Arch‑CAL, G.4, and other consumers cite C.16 measurement-result epistemes and then apply the direct patterns for their comparison, evaluation, acceptance, aggregation, or decision use, grounding dated `U.Work` when the account asserts it or the receiving use requires it. They do not produce a measurement merely by naming a template, score field, criterion, or evidence profile.

**External terminology.** A standard can be cited and used in its own sense. When a C.16 use depends on correspondence between different local senses, use F.17 to identify the terms and F.9 to establish the needed Bridge. That correspondence does not itself establish a measurement result.

### C.16:15a - Measurement and probe note for quantum-like readings

For a sensor indication, survey response, dashboard value, score or model coordinate, establish what the receiving question asks about it. A question about a proposed probe can be answered by a model of what the probe changes. A claim about an observed effect of probe order needs grounds for the performed comparison. Trace what the first probe makes available to the next. A change in available information can follow from the procedure alone. To attribute a change in responses to the order, compare responses on grounds that distinguish its effect from other differences. To attribute it specifically to the information gained, distinguish that explanation from other effects of going second (C.28, §8.3.2).

Use the subject or measurement account as far as this question requires. For an obtained result, recover the measurand, subject, Scale, Unit where applicable, time and uncertainty, with the method, model, calibration and provenance that support the intended inference (§5). Name the particular performer or Work occurrence when that attribution matters. Distinguish the indication, attributed value and any verdict. For a model prediction, state what follows under its premises.

When the ordinary account leaves a named contextual or probe-order obstruction that changes an inference or action, C.26 tests its mathematical and practical significance. For a performed measurement that needs an inspectable note, the following fields can record its basis.

| Field | Required content |
| --- | --- |
| Measurand and Characteristic | What subject quantity or characteristic is intended to be measured? |
| Scale and time stance | On what Scale and Unit, at what time or window, is the value attributed? |
| Method, model, calibration | What reusable method/model and applicable calibration basis govern the reading? |
| Work and bindings | Which facts about the measurement occasion does this use need? If the claim credits a particular performer or identifies a dated Work, what establishes it and the relevant bindings? |
| Inputs, output, uncertainty | Which model inputs determine the output quantity, and how is uncertainty propagated? |
| Result episteme | Which C.2.1 episteme states the attributed value and interpretation basis? |
| Boundary | Which raw output, indication, subject state, diagnosis, verdict, or decision remains separate? |
| Use | Which later use is supported, degraded, deferred, or unsupported? |

### C.16:15b - C.29 mathematical-lens use relation

If a mathematical lens depends on a measurement, recover the measurement grounds that use requires (§5). A proposed model may suffice for a conditional calculation. For an actual measurement, establish the work and result as well. C.29 may then state the lens-use admissibility claim; it does not construct the measurement, make values comparable, or provide provenance. A.10/G.6 retain provenance and B.3 retains assurance.

### C.16:End
