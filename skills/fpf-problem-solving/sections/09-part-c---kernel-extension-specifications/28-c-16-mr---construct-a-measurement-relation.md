## C.16.MR - Construct a Measurement Relation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.MR:1 - Problem frame

Use this pattern when you have an indication or a proposed measurement procedure, but the relation between that indication and the property you want to determine is missing or unsuitable. A connected voltmeter can change the voltage. A test response can depend on both capability and the assistance offered. A counter can report the remainder after a wrap rather than the total number of events.

**First useful move.** Follow an indication back through the procedure that produced it. For a proposed procedure, start with a possible value of the property. Follow what the equipment or assessor would do, deriving the response at each step as far as the available laws or observations allow (§4.2). Name the sought property and conditions. Which interaction or transformation relates the property to the indication? Express that relation, even if it gives equality under these conditions. Try keeping the indication fixed and changing an unknown feature of the arrangement. Could the value you want then be different (§5.1)?

The Method constructs a measurement relation: how sought values, the measuring arrangement and relevant influences produce an indication, or how those contributions jointly constrain the sought value. The relation may use laws, an applicable calibration, an empirical response model or their combination. It can be used to plan a measurement or interpret an obtained indication.

The worked constructions concern quantities and event counts; they require elementary algebra and, in the assessment case, conditional probabilities. Subject Methods supply the physical laws, instrument response, assessment meaning or computational operations. C.16 supplies the Characteristic, Scale and performed-measurement account. This construction can return a conditional relation before any measurement is performed.

If the available relation settles the question under the current procedure and conditions, use it. If you need to know what the indication can resolve, use C.16.IR. If the measurement disagrees with a prediction or cannot answer the question, compare possible repairs to the models and arrangements (C.16.RM).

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

At what step could the property change? Locate the target on the appropriate side of that step and determine which state the instrument can register. Either state may be the one we need. If the state observed differs from the one sought, establish the relation between them (§5.1). Decide what must be observed while the original state is still available (§5.2).

Name the receiving question. Estimating a value, deciding whether it exceeds a limit and detecting a change can tolerate different remaining uncertainty. This choice helps decide which influences are consequential.

#### C.16.MR:4.2 - Follow the production of the indication

Trace the interactions, transformations and sampling that lead to the indication. Use a supplied law, operation, conversion or calibration where it applies. Recover a missing construction (B.5.RC), develop a first model (B.5.FM) or identify the empirical relation still needed.

**What could the recipient get from this measurement?** Follow one possible sample from the instrument to the person or system using it. Which sample, from which source and time, would the reading describe? What would cause it to be saved, combined with others or left out? Include what the recorder uses to make that choice, even if the recipient never sees it. Follow the resulting [record](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1642---construct-the-law-of-the-obtainable-records) through delivery. What could still arrive in time if the sample were missed or a later value replaced it?

**What changed on the way?** Follow the subject from the requested state to its state during measurement, then follow the instrument or observer from that state to the indication. Identify the quantity shared at each connection. For simultaneous interactions solve the relations together (§5.1). For successive stages substitute the result of one into the next. If calibration already relates the final indication to the original state under this procedure, applying the intervening change again would count it twice.

**Could the procedure do part of the work we meant to measure?** If the property concerns a choice, identify the alternatives the participant could still take after each instruction or demonstration. Could the procedure supply the same indication even if someone else made that choice? Could the participant have produced the same response without making the choice at all? Try following a [cue in the task or its timing](../07-cluster-a-v---constitutional-principles-of-the-kernel/27-a-15-11---make-methods-noticeable-in-work.md#a151143---place-the-cue-where-it-can-be-encountered) alone. What trace of the attempt would distinguish that shortcut from the choice you want to assess? Trace what the participant could observe before committing, including the preparations for the test. Preserve evidence of [who made the choice](50-c-26-2---enacted-distributed-state-evidence.md#c262431---did-the-next-participant-use-the-result) while it is still available. A later attempt can address a different question if the first one changed what the participant could do.

For a statistical procedure distinguish the expected response from a realized sample. Establish how the probabilities depend on the property and conditions. Estimating or transferring them calls for the relevant subject methods.

#### C.16.MR:4.3 - Include the influences needed by the question

Ask which features of the arrangement can change the interpretation at the intended range or decision boundary. Relevant candidates include loading the subject, offsets, limited resolution, sampling, timing, saturation and dependence on environmental or operating conditions. Follow the procedure to choose among them.

Describe a consequential effect where it enters the relation. An offset at an instrument's input can propagate differently from an offset added to its displayed output. A known correction follows from that relation; an uncertain effect retains its uncertainty. Several effects can be modeled together when their combined contribution is sufficient for the use.

Retain an unknown influential value as unknown. Available bounds or a justified probability model can support a useful conditional answer. Do not assign zero solely because the influence has not been measured.

To judge an omission, bound how far the answer could move if the omitted influences acted together under the conditions of use. Include interactions. If the bound is smaller than the distance to a decision boundary in the same units, these influences alone cannot carry the result across it. Include remaining uncertainty before relying on that decision. An estimate requested in its own right must also meet its accuracy requirement.

#### C.16.MR:4.4 - Compose the relation and obtain a first result

Combine relations only after their shared quantities, units, stages and conditions agree. Use substitution, a joint equation system, a conditional response calculation or another operation appropriate to the supplied model. C.29.2 helps construct the computation when obtaining the consequence is itself difficult.

A direct formula for the sought value is convenient but not required. Keep an implicit relation when solving it needs additional information or when several sought values remain compatible. A computational procedure can express the relation when its steps and interpretation are available.

**How much of the distinction survives?** Take two proposed values of the sought property. Derive the difference they would make to the indication. For a stage with fixed relation `y = a + b x`, subtracting the outputs gives `b Δx`. Along a chain of such stages multiply the slopes. A zero slope erases the distinction along that path. If the recipient always gets the final number with an error of at most `ε`, a separation greater than `2ε` keeps the possible reports disjoint. At or below that separation the ranges can overlap. With variable influences, compare the jointly possible indications directly ([C.16.IR §4.2](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases)).

For a fraction `p` of a population having a property, split the population into those with and without it. If the corresponding positive response rates are `s` and `f`, their contributions give `q = sp + f(1 − p)`. The slope is `s − f` while the rates stay fixed. Apply this once per stage, matching each rate to the population and time at which the property was assessed. With conditional probabilities this gives the expected fraction. With actual proportions the counts in each group must be possible, and an empty group contributes zero.

For the same population before and after a change, suppose at most a fraction `u` of those without the property gained it, and at most a fraction `v` of those with it lost it. The later fraction includes at least those who must have retained the property and at most all who had it plus all possible gains. Thus `(1 − v)p_before ≤ p_after ≤ p_before + u(1 − p_before)`. Use bounds on actual transitions for actual counts. Probabilities alone bound expectations instead (§5.2).

**Can we wait until after the change to count?** Suppose we need to know whether at least `k` of `N` had the property *before* the change, with `1 ≤ k ≤ N`. We will have only the exact later count. Can the change carry a population across the threshold?

* With `i` initially positive, at most `i + u(N − i)` can be positive later. This bound increases or stays level as `i` increases. For all counts below the threshold, check it at `k − 1`. If `u(N − k + 1) < 1`, even there the count cannot reach `k`.
* At least `(1 − v)i` remain positive. For counts at or above the threshold, check this bound at `k`. If `v × k < 1`, the count cannot fall below `k`, since it is a whole number.

When both conditions hold, apply the same threshold to the later count. When every starting count and every combination of gains and losses within the bounds is possible, we need both conditions. If the first fails, one gain from `k − 1` gives the same count as no change from `k`. If the second fails, one loss from `k` gives the same count as no change from `k − 1`. If other constraints rule out a history, [compare the cases that still fit](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question).

**Could we inspect just some items early?** If a single gain or loss across the threshold is possible, which item could change? Work out whether two earlier states that differ on that item alone could leave the same later evidence. If so, what [must we still check before the change](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution)? What if the user chooses the threshold after the change? For an exact guarantee at all integer thresholds consider two different original counts. Use the larger count as the threshold. The verdicts differ. So the evidence must determine the original count. Conversely the count answers all those questions. What can we [leave for the later observer to resolve](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie45---whose-note-would-settle-it)?

A repeating display poses a different problem. If one unit is added per event and the display repeats every `m` increments through distinct positions with no other changes, number the positions from `0` to `m − 1` in the order of advance. Subtract the initial position number from the final one. Add multiples of `m` to that difference and keep the sums in the admissible range of event counts. Every full period leaves the same display. With no other constraints, all remaining counts fit. To distinguish them, obtain a tighter bound or count the transitions from position `m − 1` to `0`. At a wrap the displayed change is `1 − m` instead of `1`, so the signed difference falls short of the event count by `m` for each wrap. Add `m` per transition to the signed difference (final position minus initial position), even if the shortest possible run already crosses zero. To infer a different quantity from the count, derive the relation for the interval actually observed, including what lies between its boundaries and the counted events (§5.3).

Carry uncertainty that can change the conclusion. C.16:5.4 gives its interpretation requirements; the mathematical propagation Method depends on the relation. Algebraic solvability alone does not determine whether a near-threshold decision is resolved.

#### C.16.MR:4.5 - Return the relation and its next useful use

Return the relation with the meanings of its inputs and sought value, the conditions that make it applicable, and the first result it supports. Preserve this information in the calculation, model or explanation being used; a new record is needed only when the receiving work requires one.

Can one estimate cover the compatible values within the requested tolerance? Even when the decision is settled, an estimate or explanation may still be due. If needed distinctions are missing, locate the first stage that loses them. Could an earlier observation survive that stage, or could a change in the procedure keep the responses apart? If the difference survives but falls within uncertainty, bound the reduction needed. Compare the attainable gain and cost with C.11.DUA.

When a discrepancy calls for repair, keep open the distinct possibilities of changing the subject model, the measurement model, the subject arrangement or the measuring arrangement. Additional mathematical detail is one option. Removing an unwanted interaction or restoring the specified procedure can be simpler.

Reopen the affected part when the target conditions, measuring procedure, calibration range or consequential influence changes. Use B.5.MPC.R when that change also affects connected physical, mathematical and computational work.

### C.16.MR:5 - Archetypal Grounding

#### C.16.MR:5.1 - Recover an open-circuit voltage from a loaded indication

Do we want the voltage with the meter connected or the voltage before we connected it (§4.1)? An ideal source of voltage E in series with resistance Rs ≥ 0 drives a voltmeter of input resistance Rm > 0. It reads the terminal voltage V exactly. Assume the source parameters at the two times agree. For their common current I,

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

With fixed transition probabilities this relation gives the expected later fraction. One observed count generally cannot determine that expectation. With fixed actual rates it relates actual proportions (§4.4). When the same g and d apply to all the starting fractions compared and g + d = 1, all give g.

**How much difference survives?** Hold g and d fixed across the starting fractions compared. Use the same later response rates s and f throughout. An initial difference Δ gives a later difference (1 − d − g)Δ and hence a difference (s − f)(1 − d − g)Δ in the expected fraction of positive responses. Apply §4.4 to compare its magnitude with twice the error bound on each estimate. When the rates can vary, compare the possible responses under their joint limits. Even a perfect count of present ability cannot restore a distinction erased from that count during learning.

With three of four able now, no losses and at most half of the initially unable gaining, §4.4 gives `0.5 ≤ p_before ≤ 0.75`. Two initially able with one gain and three with no gain both fit. At least half could do it before help. The two-thirds threshold remains open.

**Could we have promised to tell whether at least half were able before help?** With no losses, apply §4.4 at `k = 2`. If just one learner could do the work, one of the other three could learn it. We would then count two. We could get the same result if two were able from the start and nobody gained the ability, or if all four started as beginners and two learned to do the work. Even a perfect test afterwards might leave the question open. If we need that guarantee, [arrange to keep evidence before the change](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution). Which part of the work can you let the learner attempt unaided? Could the preparation itself [give away the choice](../07-cluster-a-v---constitutional-principles-of-the-kernel/27-a-15-11---make-methods-noticeable-in-work.md#a151143---place-the-cue-where-it-can-be-encountered)?

Suppose for the moment we could establish each learner’s earlier ability exactly without affecting anyone. We have checked three and found one able. If the fourth was initially able, two could remain able. If the fourth was unable, that same learner could gain the ability. Even identifying both learners afterwards need not settle the question. If the first three had already included two able, we could have stopped. In an actual assessment, what does a first attempt establish about ability? Could watching another learner change it before the attempt? If a learner follows a partner’s gesture, what did the gesture leave them to decide? Could repeating the same interval after every beat also have passed the test?

If the question is which thresholds the original count reached, a record saying only “at least two” can fail even with the later count. Two initially able and three initially able could both give three later. [Can the observer keep a short note and still stop early](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie53---how-much-of-the-first-assessment-should-survive-the-lesson)?

A learning probability of 1/2 does not limit actual gains to half the group that started without the ability. Even four beginners learning independently could produce three successes. With uncertain inputs carry their joint limits through the calculation ([C.16.IR §4](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir4---solution)).

Three in four leaves open which three. Individual assessment needs individual evidence. The fractions alone establish neither first choices nor causes.

#### C.16.MR:5.3 - Interpret a wrapping event counter

A modeled counter increments once for each event and retains a value from 0 to 15, returning to 0 after 15. Readings immediately before and after an interval are r0 and r1. The sought quantity is the number N of intervening events. Assume no reset, no missed increment and readings taken at the stated interval boundaries.

The counter operation gives

    r1 = (r0+N) mod 16
    N = d + 16*k

Here d is the least nonnegative remainder of r1−r0 modulo 16. The nonnegative integer k counts **additional blocks of 16 events**. From 14 to 3, d = 5. Even the shortest run crosses zero once. Counts 5, 21, 37 and so on all fit.

With fewer than 16 events, N = 5. With w observed transitions from 15 to 0, N = 16w + r1 − r0, since each wrap takes 16 off the running count. Without such information the displayed difference and even d may mislead. For later measurements choose a wider counter or shorter intervals against a bound on events, or record the wraps.

To infer elapsed time, establish what the events tell you about time. For regular ticks, count those after the start up to and including the end. Multiply by the period. Add the time since the last tick at the end and subtract the time since the last tick at the start. If the two offsets are unknown, allow for a difference of up to one period. For jobs of known duration, count only time inside the interval, count overlapping time once and include any gaps when finding total elapsed time. A count of arbitrary work events alone gives no duration. This identifies a missing relation.

### C.16.MR:6 - Bias-Annotation

The examples have small, supplied subject models. Real instruments can require dynamic response, correlated influences or numerical inversion. Assessment rates can depend on population and conditions. A familiar model should therefore be reused with its applicable range and interpretation.

The construction can be shared across human, organizational and machine measurement practices. Its concrete laws and response models remain those of the subject. The general steps do not establish that a statistical assessment measures an individual's capability.

### C.16.MR:7 - Conformance Checklist

- **CC-C16.MR-1 - Sought property.** Subject, Characteristic and target conditions identify what is to be determined.
- **CC-C16.MR-2 - Indication production.** Explain how the procedure produces the indication. For an inference from a record, include how the indications enter it and what could reach the recipient in time.
- **CC-C16.MR-3 - Shared values.** Composed relations agree on units, stages and shared quantities.
- **CC-C16.MR-4 - Influences.** Consequential effects enter where they act; unknown effects retain their relevant uncertainty.
- **CC-C16.MR-5 - First result.** The relation yields a value, compatible set, conditional result or a specific gap for the requested measurement.
- **CC-C16.MR-6 - Interpretation.** A statistical expectation, sample estimate and obtained measurement retain the qualifications needed by the use.
- **CC-C16.MR-7 - Useful return.** Respect required checks. Further optional work must contribute enough to the requested finding, its grounds or the decision to justify its cost.
- **CC-C16.MR-8 - Changed conditions.** The construction identifies which relation must be reconsidered when the procedure, range or target changes.

### C.16.MR:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Effect on use | Repair |
| --- | --- | --- |
| Read the display as the sought value after the procedure changes the subject | The answer can concern the measured arrangement instead of the target conditions. | Model the interaction and state which quantity is sought. |
| Copy a correction without its measurement relation | Its direction, magnitude or range can be wrong for the current arrangement. | Recover where the effect enters and derive its contribution. |
| Fill an unknown influence with zero | A numerical answer hides unresolved alternatives. | Keep the influence unknown and use available bounds or a justified distribution. |
| Treat expected response as an error-free observed proportion | The inferred population property loses sampling uncertainty. | Keep the response model and sampling inference distinct. |
| Repeat measurements to remove structural ambiguity | The same indication can still fit different sought values. | If the difference matters, find a constraint or observation that distinguishes the values (C.16.RM §4). |
| Continue modeling an influence once its contribution has been shown to be negligible for the intended use | The work expands without changing the result. | Bound the combined effect of the omissions, including their interactions (§4.3). With the remaining uncertainty included, check each requested conclusion and any accuracy required of the estimate. Stop when these needs are met. |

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

For §5.2 adapt the [Rogan–Gladen correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC7619182/) for a binary classification. It uses sensitivity and specificity relative to a particular state. In [their account of Bayesian knowledge tracing, §2](https://arxiv.org/html/2401.09456#S2), Shchepakin, Sankaranarayanan and Zimmaro distinguish the probability of a correct response at a given level of proficiency from the probability of learning after feedback. In §§4.2 and 4.4 ask which state the rates describe before correcting for change. Applying a second correction when the first already covers learning would change the answer. Our count argument allows losses too and requires bounds on actual changes. The probabilistic models supply no such guarantees. The balance alone gives no rate of learning.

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
