## C.16.MR - Construct a Measurement Relation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.MR:1 - Problem frame

Use this pattern when you have an indication or a proposed measurement procedure, but the relation between that indication and the property you want to determine is missing or unsuitable. A connected voltmeter can change the voltage. A test response can depend on both capability and the assistance offered. A counter can report the remainder after a wrap rather than the total number of events.

**First useful move.** Follow one indication back through the procedure that produces it. Name the sought property, the conditions under which it is sought, and one interaction or transformation that can make the indication differ from it. Express the relation supplied by that interaction. For an ideal source with open-circuit voltage E and series resistance Rs, a voltmeter of resistance Rm reads V=E\*Rm/(Rs+Rm). This shows why the indication alone need not determine E.

The Method constructs a measurement relation: how sought values, the measuring arrangement and relevant influences produce an indication, or how those contributions jointly constrain the sought value. The relation may use laws, an applicable calibration, an empirical response model or their combination. It can be used to plan a measurement or interpret an obtained indication.

The worked constructions concern quantities and event counts; they require elementary algebra and, in the assessment case, conditional probabilities. Subject Methods supply the physical laws, instrument response, assessment meaning or computational operations. C.16 supplies the Characteristic, Scale and performed-measurement account. This construction can return a conditional relation before any measurement is performed.

When a usable relation already supplies the needed answer under the current procedure and conditions, use it. If the relation is available but several sought values fit the indication, the next work is to determine what that indication can resolve. If an existing measurement disagrees with a prediction, compare possible changes to the models and arrangements.

### C.16.MR:2 - Problem

An instrument display, test outcome or log value is produced by a procedure. Its meaning depends on that procedure and on the conditions in which the property is sought. Substituting the display for the sought value can therefore answer a different question.

A correction copied from another arrangement can also fail. Its sign, magnitude and uncertainty depend on the relation that produced it. Unknown influences can leave multiple compatible values even when the displayed number is stable.

The working difficulty is to construct the relation at the level of detail needed to interpret the indication for the intended use. This requires selecting consequential influences and checking whether familiar formulas apply to the stated conditions.

### C.16.MR:3 - Forces

| Force | Tension |
| --- | --- |
| Sought property and observed response | A procedure can transform or disturb what it observes. |
| Available relation and changed conditions | A calibration can save construction work while depending on its arrangement and range. |
| More detail and useful interpretation | Adding an influence costs information and computation; omitting a consequential one changes the answer. |
| Physical and statistical accounts | A deterministic response and a distribution of responses support different inversions. |
| Direct calculation and joint constraints | Some relations give the sought value directly; others require solving several relations together. |
| Planning and obtained measurement | A conditional model can guide an experiment before the data and conditions of an actual measurement exist. |

### C.16.MR:4 - Solution

Fix the property and conditions of interest. Follow the production of the indication, combine the relations that connect it to the sought value, and retain the influences that can change its interpretation. Obtain a first conditional result or expose the missing relation.

#### C.16.MR:4.1 - Fix what the measurement is meant to determine

Specify the subject, Characteristic, Scale and conditions needed to distinguish the sought value. Include timing, location, population or averaging interval where they change the question. Use C.16:5.1-:5.2 for that specification.

Distinguish values that can differ across stages of the procedure. The open-circuit voltage before connecting a meter and the terminal voltage during measurement are different sought quantities. Either can be a legitimate target; choosing one determines the required relation.

Name the receiving question. Estimating a value, deciding whether it exceeds a limit and detecting a change can tolerate different remaining uncertainty. This choice helps decide which influences are consequential.

#### C.16.MR:4.2 - Follow the production of the indication

Trace the interactions, transformations and sampling that lead to the indication. Use a supplied law, operation, conversion or calibration where it applies. Recover a missing construction (B.5.RC), develop a first model (B.5.FM) or identify the empirical relation still needed.

**What changed on the way?** Separate a change in the subject from the response to its resulting state. In §5.1 both equations use the same current. In §5.2 use the fraction able after help in the response equation only if its rates refer to ability then. A calibration against the original property can cover both stages at once.

For a statistical procedure distinguish the expected response from a realized sample. Establish how the probabilities depend on the property and conditions. Estimating or transferring them calls for the relevant subject methods.

#### C.16.MR:4.3 - Include the influences needed by the question

Ask which features of the arrangement can change the interpretation at the intended range or decision boundary. Relevant candidates include loading the subject, offsets, limited resolution, sampling, timing, saturation and dependence on environmental or operating conditions. Follow the procedure to choose among them.

Describe a consequential effect where it enters the relation. An offset at an instrument's input can propagate differently from an offset added to its displayed output. A known correction follows from that relation; an uncertain effect retains its uncertainty. Several effects can be modeled together when their combined contribution is sufficient for the use.

Retain an unknown influential value as unknown. Available bounds or a justified probability model can support a useful conditional answer. Do not assign zero solely because the influence has not been measured.

What would including the influence change for this use? An ideal limit may check the relation. For actual operating conditions, establish or bound the combined effect of the proposed omissions, including interactions. Would the estimate still meet the accuracy requirement with the remaining uncertainties? Could a decision change? Retain the conditions and tolerance.

#### C.16.MR:4.4 - Compose the relation and obtain a first result

Combine relations only after their shared quantities, units, stages and conditions agree. Use substitution, a joint equation system, a conditional response calculation or another operation appropriate to the supplied model. C.29.2 helps construct the computation when obtaining the consequence is itself difficult.

A direct formula for the sought value is convenient but not required. Keep an implicit relation when solving it needs additional information or when several sought values remain compatible. A computational procedure can express the relation when its steps and interpretation are available.

Derive the sought value, compatible set or remaining limitation from the known inputs and the relation. Use substitution or an informative limit where it tests the construction. In §5.2, for instance, does the expected positive fraction still distinguish the populations when the two response rates coincide?

Carry uncertainty that can change the conclusion. C.16:5.4 gives its interpretation requirements; the mathematical propagation Method depends on the relation. Algebraic solvability alone does not determine whether a near-threshold decision is resolved.

#### C.16.MR:4.5 - Return the relation and its next useful use

Return the relation with the meanings of its inputs and sought value, the conditions that make it applicable, and the first result it supports. Preserve this information in the calculation, model or explanation being used; a new record is needed only when the receiving work requires one.

If the relation leaves a consequential ambiguity, name the indistinguishable values or the missing contribution. The next measurement should be selected for how it can resolve that distinction. C.11.DUA helps compare the value and cost of obtaining it.

When a discrepancy calls for repair, keep open the distinct possibilities of changing the subject model, the measurement model, the subject arrangement or the measuring arrangement. Additional mathematical detail is one option. Removing an unwanted interaction or restoring the specified procedure can be simpler.

Reopen the affected part when the target conditions, measuring procedure, calibration range or consequential influence changes. Use B.5.MPC.R when that change also affects connected physical, mathematical and computational work.

### C.16.MR:5 - Archetypal Grounding

#### C.16.MR:5.1 - Recover an open-circuit voltage from a loaded indication

An ideal source of voltage E in series with resistance Rs ≥ 0 drives a voltmeter of input resistance Rm > 0. It reads the terminal voltage V exactly. For their common current I,

    E = I*Rs + I*Rm
    V = I*Rm
    V = E*Rm/(Rs+Rm)
    E = V*(1+Rs/Rm)

For Rs = Rm = 1 MΩ and V = 5 V we get I = 5 µA and E = 10 V. Substitution gives 5 V across each resistance. For terminal voltage we already had the answer.

Can we ignore loading? The correction E − V = V·Rs/Rm is at most 0.005 V at 5 V if Rs/Rm ≤ 0.001. It tends to zero as Rm increases with E and Rs fixed. Compare it with the required accuracy and other uncertainties.

Even with unknown Rs, a bound may suffice. With V = 5 V, Rm = 1 MΩ and 0.8 ≤ Rs ≤ 1.2 MΩ, the ideal model gives 9 ≤ E ≤ 11 V. For an actual measurement include uncertainty in readings, resistances and model adequacy.

#### C.16.MR:5.2 - Build the relation for an assessment of independent performance

**When could they do it?** Fix the action, population, working conditions and time. Let p be the fraction able to perform independently then. Suppose the probabilities of a positive response among those able and unable are s and f respectively. Splitting the population gives the expected positive fraction

    q = s*p + f*(1-p) = f + (s-f)*p.

Thus p = (q − f)/(s − f) when s differs from f. At equality the expected fraction cannot distinguish any two values of p. The expected q must lie between the rates. For s = 0.9 and f = 0.1 a sample positive fraction of 0.7 gives the estimate 0.75. Account for sampling, rate uncertainty and applicability. A sample fraction can fall outside the expected range. Reconsider the estimate if it gives an impossible fraction.

**Suppose help was given.** If the rates for this procedure were calibrated against ability **before** help, the same calculation already addresses the earlier question. If calibrated against ability **after** help, it addresses the later one. With unknown rates a change in responses alone need not mean a change in ability.

**How much could have changed?** Follow the same population. Of those initially unable, let a fraction g gain the ability. Of those initially able, let a fraction d lose it. Add those who gained to those who retained it.

    p_after = g*(1-p_before) + (1-d)*p_before
    p_before = (p_after-g)/(1-d-g)    if d+g differs from 1.

Use actual fractions of gains and losses with whole counts. An empty group contributes zero. With transition probabilities these equations concern the **expected** later fraction. One observed count generally cannot determine that expectation. If the same g and d apply to all starting fractions compared and g + d = 1, all give g. This later fraction alone cannot distinguish them.

**How much difference survives?** With fixed g and d, a difference Δ between earlier fractions becomes (1 − d − g)Δ. Substitute into the response equation with fixed rates for the later assessment. The difference in expected responses is (s − f)(1 − d − g)Δ. If an estimate of each expected fraction has a guaranteed error at most ε, the ranges are disjoint when |(s − f)(1 − d − g)Δ| > 2ε.

For example, three of four can now do the work. Nobody lost the ability and at most half the initially unable **actually gained** it. Thus p_before ≤ 0.75 and 0.75 ≤ p_before + (1 − p_before)/2, so p_before ≥ 0.5. Three with no gain or two with one gain fit. At least half could do it before help. We cannot tell whether at least two thirds could.

A learning probability of 1/2 supplies no such bound. Even four beginners learning independently could produce three successes. With uncertain inputs carry their joint limits through the calculation ([C.16.IR §4](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir4---solution)).

Three in four leaves open which three. Individual assessment needs individual evidence. The fractions alone establish neither first choices nor causes.

#### C.16.MR:5.3 - Interpret a wrapping event counter

A modeled counter increments once for each event and retains a value from 0 to 15, returning to 0 after 15. Readings immediately before and after an interval are r0 and r1. The sought quantity is the number N of intervening events. Assume no reset, no missed increment and readings taken at the stated interval boundaries.

The counter operation gives

    r1 = (r0+N) mod 16
    N = d + 16*k

Here d is the least nonnegative remainder of r1−r0 modulo 16. The nonnegative integer k counts **additional blocks of 16 events**. From 14 to 3, d = 5. Even the shortest run crosses zero once. Counts 5, 21, 37 and so on all fit.

With fewer than 16 events, N = 5. With w observed transitions from 15 to 0, N = 16w + r1 − r0, since each wrap takes 16 off the running count. Without such information the displayed difference and even d may mislead. For later measurements choose a wider counter or shorter intervals against a bound on events, or record the wraps.

To infer elapsed time, another relation is needed: the counter must count timing ticks with an applicable tick-duration account. A counter of arbitrary work events alone measures no duration. This identifies a missing relation.

### C.16.MR:6 - Bias-Annotation

The examples have small, supplied subject models. Real instruments can require dynamic response, correlated influences or numerical inversion. Assessment rates can depend on population and conditions. A familiar model should therefore be reused with its applicable range and interpretation.

The construction can be shared across human, organizational and machine measurement practices. Its concrete laws and response models remain those of the subject. The general steps do not establish that a statistical assessment measures an individual's capability.

### C.16.MR:7 - Conformance Checklist

- **CC-C16.MR-1 - Sought property.** Subject, Characteristic and target conditions identify what is to be determined.
- **CC-C16.MR-2 - Indication production.** The procedure's consequential interactions and transformations have relations with recoverable meanings.
- **CC-C16.MR-3 - Shared values.** Composed relations agree on units, stages and shared quantities.
- **CC-C16.MR-4 - Influences.** Consequential effects enter where they act; unknown effects retain their relevant uncertainty.
- **CC-C16.MR-5 - First result.** The relation yields a value, compatible set, conditional result or a specific gap for the requested measurement.
- **CC-C16.MR-6 - Interpretation.** A statistical expectation, sample estimate and obtained measurement retain the qualifications needed by the use.
- **CC-C16.MR-7 - Useful return.** Further work addresses a distinction that can change the receiving result.
- **CC-C16.MR-8 - Changed conditions.** The construction identifies which relation must be reconsidered when the procedure, range or target changes.

### C.16.MR:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Effect on use | Repair |
| --- | --- | --- |
| Read the display as the sought value after the procedure changes the subject | The answer can concern the measured arrangement instead of the target conditions. | Model the interaction and state which quantity is sought. |
| Copy a correction without its measurement relation | Its direction, magnitude or range can be wrong for the current arrangement. | Recover where the effect enters and derive its contribution. |
| Fill an unknown influence with zero | A numerical answer hides unresolved alternatives. | Keep the influence unknown and use available bounds or a justified distribution. |
| Treat expected response as an error-free observed proportion | The inferred population property loses sampling uncertainty. | Keep the response model and sampling inference distinct. |
| Repeat measurements to remove structural ambiguity | The same indication can still fit different sought values. | Change the relation or observation that distinguishes those values. |
| Continue modeling an influence once its contribution has been shown to be negligible for the intended use | The work expands without changing the result. | Test the consequence of the influence for the intended use and stop with an adequate result. |

### C.16.MR:9 - Consequences

The reader obtains a relation usable for interpreting or planning a measurement. Intermediate interactions, response assumptions and unknown influences become parts of a calculation whose result can be inspected and revised. A missing contribution becomes a specific next task.

The cost is recovering the procedure and the subject relations it uses. A complete metrological or statistical investigation can be much larger than the first construction. The Method permits a useful conditional result or interval before that larger work.

### C.16.MR:10 - Architectural Rationale

The result is a relationship for interpreting an indication with respect to a specified property. A model of the subject can predict its behavior while leaving the measuring procedure undescribed. Connecting that procedure to the target property is an independently useful construction.

Construction, resolving ambiguity and repairing an inadequate arrangement cooperate but can start from different inputs and return different results. A measurement relation can be available before its data are obtained. It can also reveal that a particular indication leaves the target unresolved.

Physical interaction, mathematical expression and computational readout participate together. Their roles explain why revising a measuring instrument can require revising an equation or interpretation, and why a new display format alone may leave the underlying ambiguity unchanged.

### C.16.MR:11 - SoTA-Echoing

Use a direct calibration when it already connects the indication to the requested property over the needed range. In §5.1 the indicated 5 V answers the terminal question directly. Reconstructing the circuit gives 10 V open circuit and shows when a simpler bound suffices. In §5.2 a new procedure can change what even a perfectly calibrated result refers to.

[GUM-6:2020, §§7, 9-10](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf) develops measurement models from a principle, empirical information and effects of implementation. **Adapt:** :4.2-:4.4 combine those contributions, locate an influence where it acts, and retain unknown effects when no useful correction is available. The guide concerns quantity measurement; the assessment and counter constructions here use their separately stated response and operation models.

[Dounas-Frazer and Lewandowski (2018), §2](https://arxiv.org/pdf/1805.10334), distinguishes the investigated phenomenon, measuring equipment and their models. **Adapt:** :4.1-:4.2 recover the measurement contribution, while :4.5 preserves the separate model and arrangement repairs. The source studies experimental physics education.

For §5.2 adapt the [Rogan–Gladen correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC7619182/) for a binary classification and the distinction between [performance and learning in knowledge tracing](https://www.educationaldatamining.org/edm2024/proceedings/2024.EDM-long-papers.2/index.html). Here a population balance allows losses too. It supplies no training rates.

Track what the procedure changes in the subject and then how the instrument responds. In a circuit this separates loading from indication. In assessment it separates learning during a task from evidence about earlier ability. Use an adequate calibration directly. Reopen the relation when another interaction matters. Use specialist methods for calibration, uncertainty propagation and model identification.

### C.16.MR:12 - Relations

- **C.16** identifies measurement, Characteristic, Scale, indication, model and obtained result.
- **B.5.RC** recovers a needed construction from its description; **B.5.FM** develops a first model.
- **A.3.3.CC** constructs compatible variables and constraints; **A.3.3.TR** constructs a rule for change where a dynamic measurement requires one.
- **A.3.3.PI** retains information for a future prediction; a measurement relation supplies its observation contribution.
- **C.29.2** constructs the computation needed to obtain a modeled result.
- **B.5.MPC.R** revises connected physical, mathematical and computational contributions.
- **C.11.DUA** decides whether reducing a remaining ambiguity is worth the work.

### C.16.MR:End
