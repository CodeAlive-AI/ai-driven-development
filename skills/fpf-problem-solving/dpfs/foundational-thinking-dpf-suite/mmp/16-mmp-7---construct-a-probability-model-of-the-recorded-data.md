## MMP.7 - Construct a Probability Model of the Recorded Data

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.7:1 - Problem frame

Use this pattern when inference depends on how events, responses or quantities become records, and that procedure has not yet been expressed in the probability model. A feedback log may contain successes more often than failures. A timed trial can end before its event occurs. Several readings can share one calibration error. In each case, fitting a familiar distribution to the visible numbers can answer a different question from the one you intended.

Start with one possible event and follow what the observing procedure would record. Include the possibility that it leaves no record, reports an interval or shares an influence with another observation. Repeat for a contrasting event. Use the contrast to look for a lost distinction. Derive the full set of possible reports from the recording procedure before choosing their distribution.

The result is a probability law for the recorded outcome under stated assumptions, together with its relation to the quantity being inferred. It can supply a likelihood, a distribution of future records or a reason the intended inference remains ambiguous. This pattern develops probabilistic formulation within mathematical modeling. The subject practice supplies the meaning of the event, the observation procedure and plausible relations among quantities.

You need conditional probability and sums over alternatives; continuous cases also use densities and integration. A collaborator can supply those operations when you can describe the observation procedure and interpret the returned law. If an existing model represents that procedure and answers the question, use it. When only compatible ranges are needed, C.16.IR can provide a sufficient answer without probabilities.

### MMP.7:2 - Problem

The distribution of a subject property and the distribution of its records can differ. Selection changes which cases appear. Coarsening combines several possible values into one report. Observations can be independent at each fixed value of a shared influence and dependent when that influence varies between groups of observations. These transformations remain part of the inference even when a dataset presents every row in the same format.

A formula such as independent errors around a predicted value makes assumptions about those transformations. If those assumptions remain implicit, more data and more accurate computation can reinforce a mistaken interpretation.

The difficulty is to construct the law of the observations from the modeled subject and its recording procedure, preserving the dependencies that matter to the question.

### MMP.7:3 - Forces

| Choice | What changes in the inference |
| --- | --- |
| Target population and included cases | A result about reported cases may require a selection model before it describes the target population. |
| Retain or remove unobserved quantities | Keeping them can clarify construction; summing or integrating them out can simplify computation. |
| Separate and shared influences | Averaging a joint law over one shared quantity can induce dependence even when the conditional law factors. |
| Rich observation model and obtainable information | Extra parameters can represent real effects while leaving the desired answer less identifiable. |
| Probabilistic answer and sufficient conditional answer | A likelihood can be useful before choosing an estimator or a prior. A bound may settle the action. |

### MMP.7:4 - Solution

Construct the possible recorded outcomes from the observation procedure. Combine the subject and recording laws, remove the unobserved alternatives by the appropriate probability operation, and inspect what the resulting law permits you to infer. Return to the procedure or assumptions when its output does not answer the working question.

#### MMP.7:4.1 - Choose the target and the recorded outcome separately

State what the answer concerns: a rate in a population, a property before measurement, a future response, or another quantity selected by the work. Specify the population, conditions and time range when they change its meaning. Use C.16 for the characteristic being measured and C.16.MR for the relation from the property to an indication. For a count, rate or proportion, establish what contributes one unit to the target and which observations that unit can produce. If the target is per recipient and one recipient may generate several reports, model that relation before using a report count as the denominator. A complete report total can be the answer when reports themselves are the requested unit.

Describe one complete outcome of the observing procedure. It may contain a value and an inclusion flag, a duration and a timeout flag, or several related readings. The mathematical outcome space must distinguish every report the procedure can produce that affects the inference.

State what the observation plan fixes. Following a known cohort produces information about excluded cases that a sample drawn only from submitted reports may lack. Stopping after a specified time, after a specified number of records, or after an event can produce different data laws. Trace a candidate case from eligibility through selection to what would be recorded. Before inferring an outcome from a missing report, establish how a report is linked to that case and which outcomes would necessarily have left a matching report. Use the rules of the procedure or independent evidence of its coverage. If the link or coverage is uncertain, retain the alternatives (§5.1). For a proposed plan, try histories on which different stopping rules would stop at different points. For an existing file, check the stopping instruction against the run history or other evidence of how the run ended. If several plans fit, carry their differences into the calculation before treating any count as fixed.

#### MMP.7:4.2 - Construct the joint law from the modeled dependencies

Introduce variables for the quantities used by that procedure. Explain their domains and meanings before assigning distributions. Let Z denote an underlying event or value and O its recorded outcome. Parameters theta describe quantities held fixed in the proposed probability model. When these laws are represented by probability masses or by densities under an appropriate reference measure, write the subject law as p_theta(z) and the conditional recording law as k_theta(o given z). Their joint expression is:

`p_theta(z,o) = p_theta(z) k_theta(o given z).`

Each factor needs an interpretation. The first describes variation in the subject under the stated conditions; the second describes how the procedure records it. For a deterministic recorder, fix all its inputs. It then assigns probability one to its specified output and zero to the others. If z leaves an input open, average over that input given z when its law is available (§4.3), or keep it explicit. This accommodates rounding and threshold reports as well as random response or selection.

Use a sequence of conditional laws when more stages matter. Multiplication follows the chain rule. If you use **the same law** after dropping a conditioning variable, show why it is unchanged across the values of that variable still possible. Otherwise derive the new law by averaging over those values given the information retained (§4.3). Separate rows in a file give no grounds for independence.

Keep an unknown fixed parameter as unknown. Give it a probability distribution only when that additional modeling choice is justified for the intended inference. A shared but unknown calibration offset can remain a parameter in a joint likelihood. A distribution over possible offsets supports a different, explicitly extended model.

#### MMP.7:4.3 - Obtain the law for what was actually recorded

The general operation averages the chance of an observed event over the underlying cases. Let K_theta(B given z) be the chance that the report falls in a set B, given underlying value z. Then:

`P_theta(O in B) = integral K_theta(B given z) P_theta(dz).`

To average over the law P_theta of Z, use a weighted sum for discrete cases or an integral for continuous ones. A deterministic recorder O=g(Z) has K equal to one when g(z) lies in B and zero otherwise. This constructs its output law even when the joint pair (Z,O) has no ordinary joint density (§5).

When the masses or densities used in :4.2 are available, the same averaging operation gives the mass or density for an individual report. For discrete unobserved alternatives, sum:

`p_theta(o) = sum_z p_theta(z) k_theta(o given z).`

For continuous alternatives, integrate the product of the subject density and the recording factor. A report produced exactly when Z lies in a fixed set A has recording factor one inside A and zero outside. Its probability reduces to the integral of the density over A. If the procedure chooses which set to report, retain that choice in k_theta(A given z). Merely checking that A contains z can overlook the other truthful reports the procedure could have chosen (§5).

For an individually observed continuous value, use a density with respect to the stated measurement convention. A point density and the probability of an interval have different meanings.

**Which quantity was selected, and which did you see?** If sampling supplies an included case, let S=1 denote inclusion. For a subject value Z with probability mass or density p_theta(z) and inclusion probability s_theta(z) given z, its law among included cases is

`p_theta(z given included) = p_theta(z) s_theta(z) / P_theta(included).`

The denominator sums or integrates the numerator over z and must be positive. Divide by it even when it is constant in theta. The conditional law then has total probability one. For likelihood ratios at a fixed record, a positive factor common to the parameter values compared can cancel (§4.4). If the record instead gives a noisy reading Y, derive the joint law of **that reading and inclusion**. For a density or mass use

`p_theta(y given S=1) = p_theta(y,S=1) / P_theta(S=1).`

Start with the unselected joint contribution `p_theta(z) p_theta(y given z)`. Multiply by the probability of inclusion given both z and y, then sum or integrate over hidden z to get the numerator. If inclusion is independent of Y given z, the multiplier is s_theta(z). If the instrument selects exactly when Y lies in a set A, the multiplier is one for y in A and zero elsewhere. Applying s_theta(z) as well would count selection twice.

Recover what the sampling plan fixed (§4.1). A given number of independent draws from included cases yields the product of their conditional laws. For a known cohort or observed stopping history, first model the joint report, including the flags, counts or identities that were observed. Conditioning away a random count can lose evidence about theta (§5.1).

**Which cases can have a chance to appear?** Suppose we can choose which results to record for a known finite group. What evidence would disappear once someone helped with the work? Work back from that moment and from the deadline for finishing the work itself (C.39 §4.3.4.12). For each proposed set, establish how to secure those observations and still deliver even when several calls for help coincide. When the sets are known in advance and we may draw one, give each feasible set a probability. The probabilities must be nonnegative and sum to one. For each case, add the probabilities of the sets containing it. These are exactly the inclusion chances the draw can give us. To secure a minimum chance for each case, require every such sum to reach it. If choices must start before the cases are known, construct feasible rules for choosing on the information then available (MMP.8.SD). A collection that fits in hindsight may be out of reach.

Suppose the draw merely selects which fixed contributions we see and each case has a known positive chance of inclusion. Add up the observed contributions, dividing each by its own chance. In expectation over the draw each contribution then counts once, even when some cases can never be observed together. For a nonempty group divide by its known size for an estimate of the mean. This estimate can fall outside the range of the individual values. The estimate alone need not tell us the contribution of a case left out. With zero chance of inclusion the calculation cannot recover that contribution. If the help, the choice of cases or the expectation of observation can change the results themselves, first reconsider what comparison can be made (MMP.15).

**What varies together?** For any shared fixed parameter, use a single value throughout the joint law. If the model instead draws one B for a group and the readings are independent given B, multiply their conditional factors first. Average the product once over the law of B for that group. Multiplying the averages would model fresh independent draws. For a contrast, first check whether the shared term cancels in the quantity requested. For a prediction, establish whether the next reading shares the earlier offset. For a shared random B, average the next reading's conditional law over the distribution of B given the earlier records. For an independent recalibration, use the new offset law.

#### MMP.7:4.4 - Connect the law to inference and prediction

When the observation laws have a common probability-mass or density representation, insert the recorded outcome o into p_theta(o). As a function of theta, this gives a likelihood, up to a positive factor independent of theta. It need not sum or integrate to one over theta. Estimation or a posterior distribution requires the chosen inferential method and its assumptions (MMP.13). The observation law is the input to that work.

**Can you omit the recording mechanism for this inference?** Compare the likelihood of the actual record, including the pattern of missing values, with the proposed shorter likelihood. To preserve all likelihood ratios, check that the shorter likelihood is a positive constant times the full one across the parameter values compared. This includes agreement on which values give zero.

One sufficient case is *realised missing at random* with distinct parameters. For the observed missingness pattern and the values actually seen, suppose every possible completion gives that pattern the same probability at each fixed recording parameter. Then this factor comes outside the sum or integral over completions. If the recording and subject parameters can vary independently and the factor is positive, it cancels in ratios comparing subject parameters at that recording parameter. If this argument fails, check the joint likelihood directly. Even when the ratios agree, prediction of the next pattern or repeated-sampling performance can require the recording law.

Before drawing an inference, check whether the recording rule admits the entire received report for at least one parameter value and one compatible history. A continuous reading can be admitted even though its single-point probability is zero. Determine admissibility from the modeled observation mechanism and the cases it permits. If no admitted case produces the report, return the conflict and locate which assumptions or recording steps need reconsideration, using C.16.IR:4.4. A deterministic rule gives the same output whenever all its inputs repeat. Different outputs then rule out a model that requires those inputs to be identical on every repetition (§5).

Identify how the requested quantity depends on theta or on a future outcome. Two parameter settings can induce the same law for every possible record while assigning different values to the target. Constructing such a pair shows that this observation model cannot identify that distinction. C.16.IR supplies the corresponding compatible-case reasoning; numerical fitting alone cannot resolve it.

**What can still be decided?** With a known law of the records, consider the target over **all** joint laws that produce it under the stated assumptions. For finite cases, give each allowed subject–report pair a nonnegative probability. Sum over subject cases for each report and equate the sum to that report's probability. Impose the recording rule and any other restrictions, including common parameters across reports. No solution means the assumptions conflict. With solutions, minimize and maximize the target over them or bound it in the direction that matters. To claim endpoint values, exhibit laws that attain them. Keep track of excluded endpoints when the decision uses equality.

For a binary result that is either reported truthfully or missing, add the probability of a reported success to the probability of a missing result multiplied by the success rate among missing cases. This gives the overall success rate. Use zero for the missing contribution if none are missing. Without further restrictions, assigning all missing cases to failure or all to success attains both limits. If the procedure or the subject law restricts the assignments, rederive the limits. When comparing two actions, hold the underlying assumptions fixed across the comparison. Use each admissible law for both if the actions leave it unchanged. If an action changes how outcomes or reports arise, derive the law under each action from the same account of the mechanisms (§4.4, C.28). A bound on their difference across admissible laws can settle the choice even when their separate ranges overlap or neither total is known (MMP.22 §4.5).

A finite sample usually leaves the record law itself uncertain. Use MMP.13 to account for sampling when drawing population conclusions. A known count in a fixed cohort can settle a question about that cohort directly.

For a future record, specify whether its recording procedure is the same. For the underlying population quantity, return through the subject law rather than interpreting a selected-case rate as the population rate. A proposed intervention requires its changed relations under C.28; changing a predictor value in a fitted association is insufficient when the intervention changes how the data arise.

#### MMP.7:4.5 - Test a consequence and revise the construction

Establish normalization from the recording law on its stated domain. If its treatment of an actual recording step is in doubt, trace a distinguishing case, enumerate the finite outcome space or pass generated outcomes through the recorder, then compare the result with the probabilities or summaries the law predicts. C.29.2 supplies a computational construction when enumeration or integration needs further work.

When the inclusion rule, timeout, shared calibration or receiving question changes, revise the affected relation and carry its consequence through the calculation. Compare a plausible alternative condition when the comparison can change the intended use or returned claim. Under unchanged conditions, a sufficient construction can be used directly.

A simulation can check whether the formula reproduces the behavior of the recorder under the model. An available observation can challenge those assumptions; selected domain assurance determines which empirical comparison is worth performing. C.11.DUA helps choose between further observation, a conditional answer and acting with remaining uncertainty. Preserve a sufficient result without demanding another dataset merely because an influence remains unknown.

### MMP.7:5 - Archetypal Grounding

**Which reports can the recorder produce?** If a device copies a continuous value Z exactly, the pair (Z,O) lies on the diagonal O=Z. That line has zero area, so the pair has no ordinary two-dimensional density. Section 4.3 still gives the probability of any report set B. It is the probability that Z lies in B.

Now let Z be equally likely to be 0 or 1. A truthful recorder always reports {0,1} for Z=0. For Z=1 it reports {0,1} half the time and {1} otherwise. The chance of receiving {0,1} is `1/2 + (1/2)(1/2) = 3/4`, although the chance that Z lies in {0,1} is one. The choice of report matters.

**When do two different bits contradict a model?** Suppose a device compares the same fixed signal plus a constant offset directly with an unchanged threshold. It uses a fixed rule at equality and there is no other source of variation. Every choice of the signal and offset gives a constant sequence, so mixed bits exclude the entire family (§4.4). If each reading also has independent noise of either sign, a signal plus offset at the threshold can give both bits. Check what enters the comparison before ruling out the signal.

#### MMP.7:5.1 - Infer a success rate from a selectively submitted log

A team wants to estimate the probability that an attempt succeeds under current conditions. In a proposed model, each attempt succeeds with probability p. Every success is logged; each failure is logged independently with probability 1/4. Initially the team has a fixed-size sample of independent draws from the distribution of logged attempts, with no information about how many attempts produced the source log.

The event variable Y is success or failure. The recording flag R says whether the attempt enters the log. Their joint probabilities are:

| Outcome | Probability |
| --- | --- |
| Success, logged | p |
| Failure, logged | (1-p)/4 |
| Failure, unlogged | 3(1-p)/4 |

The included-case success probability is `q = p / [p + (1-p)/4] = 4p/(1+3p)`. If the observed fraction of successes is 1/2, the likelihood estimate of q is 1/2, and transforming it gives `p_hat = q_hat/(4-3q_hat) = 1/5`. Sampling uncertainty remains; this calculation corrects which rate is being estimated.

Suppose instead that a failure is logged with an unknown probability `0 < r ≤ 1`. Then `q=p/[p+r(1-p)]`. If we knew the **law** gave q=1/2, solving for p would give `p=r/(1+r)`. Every rate in `(0,1/2]` is possible, and none outside that interval. Observing half successes in a finite sample does not impose this upper bound. Even at p=3/4 and r=1, a sample of two has a positive chance of one success.

Now a register names a fixed cohort of N independent attempts, each with the same success probability p, and links every submitted report to its attempt. Since every success is logged, each unreported attempt is a failure. For N positive, k success reports give the cohort's success fraction k/N exactly.

With the original failure-reporting probability 1/4, the likelihood for p is proportional to `p^k (1-p)^(N-k)`. Its maximum is at k/N for `0 ≤ p ≤ 1`. If failures are logged independently with probability r(p) depending on p, include `r(p)^j (1-r(p))^(N-k-j)` for j logged failures. This can move the maximum while leaving the cohort fraction unchanged. Analyzing just the submitted entries loses the information in the register.

This is a change in the team's observing method. Use A.3.2.DE to describe the proposed rule for whoever can decide whether to introduce it. Show how to match each report to a single attempt in the register and count each success once. Could an attempt succeed without leaving a matching report? Check how the procedure ensures coverage or compare the log with an independent account of outcomes for the cohort. Where coverage is uncertain, qualify the inference from missing reports. Use C.32.MWA.PP to compare who can carry out and support the two recording procedures. To decide whether to introduce the register, consider what knowing the cohort fraction and any gain in estimating p would change in the team's work.

#### MMP.7:5.2 - Preserve a common influence across readings

Two sensors measure quantities x1 and x2 with one shared calibration offset b. Their readings are `Y1=x1+b+E1` and `Y2=x2+b+E2`, with independent zero-mean errors of variance sigma squared. Begin by retaining b as a common parameter. The joint conditional law factors given b; each factor uses that same value.

For the difference, `Y1-Y2=x1-x2+E1-E2`: the offset cancels. Its error variance is `2 sigma^2`. A measurement of the difference can therefore be useful while either absolute value remains uncertain.

For repeated measurements of one x, suppose a common random offset B has mean zero and variance `tau^2` and is independent of the errors. Each pair of distinct readings has covariance `tau^2` because only the offset varies in common. The average still contains B once, while its independent noise has variance `sigma^2/n`. Its total variance is therefore `tau^2 + sigma^2/n`. Drawing a fresh independent offset for each reading would give `(tau^2+sigma^2)/n`.

If the instrument is independently recalibrated before every reading, the arrangement changes. A separate-offset model can then be appropriate. The governing operation is to trace which influences are shared and preserve that sharing in the probability construction.

#### MMP.7:5.3 - Use a timed-out trial as an interval report

A test asks how long an event takes. Each independent trial is observed until its event or a fixed timeout c. Record both `V=min(T,c)` and a flag D indicating whether the event occurred before timeout. As an illustrative subject assumption, let T have exponential density `lambda exp(-lambda t)` for t at least zero, with lambda positive.

An event at time t before c contributes the density `lambda exp(-lambda t)`. A timeout contributes `P(T>=c)=exp(-lambda c)`, obtained by integrating the density over the unobserved tail. For m completed trials and total observed time S, including the timeout durations, the likelihood is proportional to `lambda^m exp(-lambda S)`.

With completions at times 1 and 2 and one timeout at 4, `S=7` and `m=2`. Maximizing this illustrative likelihood gives `lambda_hat=2/7`. Treating the timeout as a third event instead gives 3/7; dropping it gives 2/3. The flag determines which operation is correct.

If the sample consists of a fixed number of independent draws from completed trials, use the density before c divided by `1-exp(-lambda*c)`. For the two times 1 and 2 with c=4, the derivative of the log likelihood is `2/lambda - 3 - 8/(exp(4*lambda)-1)`. It is negative at 2/3. Even under this changed design, merely deleting the timeout from the first calculation misses the estimate. If the count over a fixed period is also known, check what its law contributes. Another duration law supplies its own event density and tail probability.

### MMP.7:6 - Bias-Annotation

The visible dataset invites treating its rows as the whole observation procedure. Begin from how a row, absence or interval report is produced. A second temptation is to add one independent error to every row; trace shared influences before factorizing. More detailed modeling can also conceal missing knowledge, so retain uncertainty in the recording mechanism when the available information does not determine it.

### MMP.7:7 - Conformance Checklist

- From the question, specify the unit and scope of the target. Trace how the procedure can record or omit each unit. If two reports are treated alike, show why their difference cannot affect this inference (§§4.1–4.4).
- Do the subject and recording factors describe the stated procedure, including what it fixes and what it reveals?
- How did you account for unobserved alternatives? Justify the sum, integral or conditioning step you used.
- Was selection based on a hidden value, a noisy reading or both? Does the law normalize the reports actually sampled? Why would omitting a recording factor preserve the inference?
- Which influences stay fixed or vary together? Does a future reading share them? What do the records tell you about excluded cases?
- Does the conclusion concern a particular sample, the law of reports or the underlying population? If several laws fit, do their differences change the decision?
- What can you return under which assumptions? Distinguish a likelihood, an estimate, a prediction, a bound and a distinction the records leave open.
- Can the formulation be changed when the observing procedure or receiving question changes?

### MMP.7:8 - Common Anti-Patterns and How to Avoid Them

| Failure in this work | Repair |
| --- | --- |
| Reported-case frequency is substituted for population frequency despite selective reporting. | Derive the included-case law and relate it to the population rate under the recording assumptions. A one-sided bound can settle a threshold question. Find the full range when required. Account separately for sampling uncertainty. |
| An interval report is replaced by an event at its endpoint. | Sum or integrate the joint subject-and-recording law over the underlying values that can produce the report. |
| A shared influence is averaged out independently for each reading. | Keep a fixed parameter common to all affected readings. For a shared random influence, check whether it cancels in the requested contrast. Otherwise average their joint law over the same draw. |
| A likelihood is read as a probability distribution over the unknown parameter. | For a fixed record, compare how likely it is under different parameter values (§4.4). To obtain a posterior law for the parameter, supply a justified prior and update it with that likelihood (MMP.13). |
| A fitted model is trusted because its simulator reproduces its own assumptions. | Separate computational agreement from the subject comparison needed for the use. |

### MMP.7:9 - Consequences

The constructed law allows computation to answer the intended observation question and can expose an ambiguity before expensive fitting. A changed reporting procedure becomes a model change that can be analyzed. The work may also show that the target needs assumptions or information absent from the records; a narrower conditional answer can remain useful.

### MMP.7:10 - Architectural Rationale

The observation procedure connects the subject to the data used in inference. Keeping that connection explicit makes deterministic coarsening, random selection and shared uncertainty instances of one construction. It also separates modeling choices from the later choice of an inference algorithm.

The factors are chosen for the procedure and question. Their order as a probability factorization does not establish a causal direction in the represented world. Several factorizations can describe one joint law; the subject account and intervention question determine any causal interpretation.

This method uses C.16's measurement and resolvability work while supplying the probability operations those patterns leave to statistical modeling. Trace what each underlying case can produce. Average the chance of the requested report over the law of those cases (§§4.2–4.3). The sampling plan tells you whether to condition on inclusion or keep the count as evidence. A random influence shared by several readings enters their joint calculation once. A fixed timeout gives a tail probability when reaching that time without the event is exactly what the report records.

### MMP.7:11 - SoTA-Echoing

[Gelman, Vehtari and McElreath, Statistical Workflow (2025), sections 1.1-1.7](https://sites.stat.columbia.edu/gelman/research/published/Statistical_Workflow_article.pdf), emphasize measurement, assumptions, shared information and the distinction between model parameters and inferential targets. **Adopt** this link between the question and the model. When the target changes, check whether the same observations and assumptions still support the new inference (§4.5). Retain the law if it suffices, or revise the affected relations before choosing how to infer the target (MMP.13).

[Manski, *Partial identification with missing data: concepts and findings*](https://doi.org/10.1016/j.ijar.2004.10.006) motivates retaining the range of answers allowed by the data law and assumptions. **Adapt** that question to §4.4. The two extremes for a missing binary result follow by allocating the unobserved probability mass. A narrower range needs grounds for excluding allocations.

[Rubin, *Inference and missing data* (1976), §7](https://doi.org/10.1093/biomet/63.3.581) and [Seaman, Galati, Jackson and Carlin, *What is meant by “missing at random”?*, equation (7)](https://arxiv.org/pdf/1306.2812#page=7) give the basis for the sufficient likelihood argument in §4.4. **Adopt** the distinction between conditions at the observed record and claims about other possible samples. A mechanism may be irrelevant to this likelihood ratio and still matter for another question.

[Mandel, Farr and Gair, *Extracting distribution parameters from multiple uncertain observations with selection biases*](https://arxiv.org/pdf/1809.02063#page=3) derive selection using noisy data. **Adapt** the conditioning to what selected each report (§4.3). If selection acts on the reading, use the inclusion chance given that reading and the underlying case. When only the underlying case matters, its inclusion chance suffices. For the law of included readings, divide the joint contribution of the reading and inclusion by the probability of inclusion. At a fixed record, a shorter likelihood gives the same likelihood ratios if it passes the proportionality test in §4.4. Return to the joint law when the sampling plan or the observed counts can change the ratios.

The [Stan User's Guide 2.39, *Truncation and censoring*](https://mc-stan.org/docs/2_39/stan-users-guide/truncation-censoring.html) gives the single-observation tail probability and code using `N_cens * normal_lccdf` for independent upper-censored observations with a common normal law and limit. **Adapt** the product of tail probabilities in §5.3 to the specified duration law. For a fixed number of independent draws from completed trials, normalize over the retained range. If the report instead gives the number completed out of a known number of attempts along with their completion times, use the joint law of the count and those times. Check which factors cancel for the inference you need. Both laws can also be computed directly without Stan.



### MMP.7:12 - Relations

C.16.MR constructs the relation from a sought property to its indication. MMP.7 constructs the law of the records. C.16.IR identifies what the resulting observations can resolve. MMP.13 uses the law and the inferential assumptions to estimate the target or make a prediction. C.29.2 constructs a computation for marginalization, estimation or prediction when needed, and C.29.3 addresses its realization. C.28 governs a causal use of the result. MMP.8 uses the observation model to determine the information available to a decision. B.5.MPC.R coordinates a repair spanning subject interpretation, mathematical formulation and computation. MMP.22 uses a mathematical transformation to construct a changed observing rule. C.32.MWA.PP compares its practical conditions and A.3.1.MV retains a consequential Method variant.

### MMP.7:End
