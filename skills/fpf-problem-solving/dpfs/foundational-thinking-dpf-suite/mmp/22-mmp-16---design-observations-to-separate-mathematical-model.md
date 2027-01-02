## MMP.16 - Design Observations to Separate Mathematical Model Alternatives

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.16:1 - Problem frame

Use this pattern when several mathematical accounts remain possible and the next useful answer depends on a difference between them. You can choose which cases to observe, under which conditions, or how to record them. The difficulty is to find an attainable observation that exposes the relevant difference.

The desired result may be a better decision, a supported prediction, a distinction between proposed mechanisms, or a new research direction. For example, two response laws agree at all previously tried inputs but imply different behavior in the intended use. Repeating those inputs more accurately may leave the disagreement untouched.

Work out what to observe, what records the alternatives could produce and how the records would affect the answer. You may find that no available observation resolves the distinction. Use an existing record if it settles the question. For a new observation, design the readout (PHY.9) and test (PHY.10) as needed. If only the design is requested, say what access it would take and how the team could interpret the record. If the observation itself is due, secure the necessary access and permission before carrying it out (§4). Interpret the record using the procedure actually followed (§4.6). If someone else must decide from a short message, [which tests would give them enough to act](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp16451---which-tests-and-what-report-will-let-someone-else-decide)?

Start with the receiving question, the alternative models and how each alternative constrains the record the observer can obtain. Disjoint sets of permitted readings can distinguish alternatives without assigning probabilities to them. Use the observation law from MMP.7 when the design depends on the probabilities of possible records. Probabilistic design also needs conditional probability and the inferential meaning chosen in MMP.13. An analyst can supply that mathematics while another participant supplies the observing conditions and interprets the result.

Use the present answer directly when the remaining alternatives make no consequential difference. A new observation is only one possible response to uncertainty. C.11.DUA supplies the comparison with using what is already known, changing the claim or taking another feasible step. Use the existing design when it suffices for a prescribed measurement.

### MMP.16:2 - Problem

A model can predict a large difference that the actual record cannot show. An instrument may saturate, a log may aggregate away timing, or an unknown offset may account for the apparent difference. Conversely, overlapping distributions can still support a useful distinction; requiring one observation to identify the model without error can reject worthwhile designs.

An observation can also be highly informative about something irrelevant to the requested result. Choosing a design by parameter uncertainty, fit or model label can therefore direct effort away from the question that made the modeling useful.

The problem is to construct a feasible observation whose possible records support a consequential comparison, with the uncertainty and cost that this use can tolerate.

### MMP.16:3 - Forces

| Force | Tension |
| --- | --- |
| Visible contrast and recorded contrast | Models can disagree about an unobserved quantity while predicting the same available record. |
| Model identity and receiving result | Different models may support the same answer; a single model family may contain the important disagreement. |
| Discrimination and uncertainty | One certain separating observation is attractive, but useful statistical distinctions often retain error. |
| Informative design and model adequacy | A design can be excellent within an inadequate model family. |
| Learning and available work | A better distinction can cost more time, access or computation than its contribution warrants. |
| Immediate gain and continued inquiry | One observation may prepare a later useful test without answering the final question itself. |

### MMP.16:4 - Solution

Derive which records a feasible observation design could produce and whether they distinguish the possibilities that matter to the recipient. For a design commission, return the design and its warranted resolving power or limitation. For a decision about discretionary acquisition, compare its attainable benefit with the work involved. If the order includes making the observation, check access and permission, then check whether the case, equipment and time the design calls for are available. Make the observation when those checks allow it. Report what prevents it otherwise. A result already known can answer an inquiry within its scope.

#### MMP.16:4.1 - Locate the consequential disagreement

Write the answer that would differ. It may be a threshold response, a predicted event, an intervention consequence or which conjecture to develop next. For a numerical target, write it as q(h,theta), where h selects a model and theta contains its remaining unknowns. Different theta within one model can matter as much as different model labels.

Recover what the present observations and assumptions leave possible. MMP.11 constructs the family of models; MMP.12 exposes a recovery ambiguity; MMP.13 supplies probabilistic conclusions when used. Group alternatives by the answers they allow. Within a group retain each alternative’s predictions for the tests under consideration (§§4.2–4.3).

Ask which remaining disagreements change the intended answer or a worthwhile later inquiry. If all retained alternatives support the answer the recipient needs, give it with the grounds for their coverage. If the commission also calls for an observation design, use the agreed purpose to specify what to observe and how to interpret it. A separately commissioned observation still needs to be carried out by the observing practice.

#### MMP.16:4.2 - Construct the law of the obtainable records

Let d denote a feasible design: the selected inputs or cases, preparation, observing times and recording procedure. For each alternative derive either:

- a set R(h,theta,d) of possible records under its bounded uncertainties; or
- a probability law P(Y | h,theta,d) for the records Y.

The record includes what the procedure would actually retain. Compose the modeled response with the selection, measurement, censoring, rounding or aggregation operation. If an intervention changes the subject, derive its response under that intervention; an observational association alone supplies no such law.

When readings share an unknown, use the same value for it throughout the joint record. Permitting unrelated values can create a false overlap between record sets. Try solving one reading equation for the shared quantity and substituting in the others. For a common additive offset, take differences. Retain the uncertainty of the readings used. Repetition can reduce independent noise while leaving a common ambiguity intact ([§5.1](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1651---the-largest-response-difference-disappears-in-the-readout)).

A probabilistic comparison integrates unknowns only under a supplied probability law. Otherwise retain them as conditional possibilities or compare performance across their admitted range. Choosing a convenient nuisance value separately for each model can make a design look more discriminating than it is.

For an adaptive design, later observation choices depend on the records already available. Follow each admitted history through the next choice it permits. This builds the possible records of the whole design for a guarantee or discrimination question. For a claim about probabilities, derive the features of their joint distribution needed for that conclusion, including the effect of the stopping or sampling rule.

#### MMP.16:4.3 - Find what a design can distinguish

For a unique required answer, group the remaining pairs `(h,theta)` by that answer. Take the union of R(h,theta,d) within each group. If those unions are pairwise disjoint, each possible record determines its answer. A record in two groups leaves the answer open. To use an actual record, derive the answer from it or find an admissible model and parameter choice that could give that record. Once separation is established, its answer will do. For a complete finite list and a test you can carry out, try each candidate until one fits. Check that you can do this in time. If none fits after an exhaustive search, revisit the model and the observations. Running out of time leaves the search open. If several actions are allowed, ask instead which actions work for **all** pairs admitting the record (MMP.8). A common action can make identification unnecessary.

Equal sets alone do not establish equal statistical information: probability laws can weight the same possible records differently. In a probabilistic model, compare the full record laws or a statistic whose retained information suffices for the requested result. Differences between means are one possible contrast.

An impossibility conclusion needs its scope. Two alternatives that give the same record law under every currently feasible design, yet different required answers, demonstrate a distinction unavailable through those designs. For repeated or adaptive observations establish agreement of the joint laws, including the stopping rule. Equal single-reading laws can hide different dependencies. Changing the observation type or access may make the distinction obtainable. Changing the target may remove the need for it. Failure of a numerical search to find a good design establishes only that search result.

**Could a narrower target still be obtained?** For each feasible record compare the values of the requested quantity across all compatible parameter assignments. A unique value on each record suffices even when the assignments themselves remain unresolved. For a total, check whether the changes still possible in its terms always cancel.

#### MMP.16:4.4 - Construct the design criterion from the receiving use

For a required distinction with controlled statistical error, construct a rule T(Y) that returns the answer or an unresolved result. **Which thresholds meet the error limits for two specified hypotheses?** Let their record densities be p0(y;d) and p1(y;d) relative to the same measure. For a chosen positive threshold c, a likelihood ratio test selects H1 on the region A={y: p1(y;d)>c\*p0(y;d)} and H0 otherwise. For this rule calculate P0(A), the chance of selecting H1 under H0, and P1(A-complement), the opposite error. Keep the thresholds that meet both error limits for a design. Increasing c shrinks or preserves A, so the first error can only fall or stay fixed and the second can only rise or stay fixed. Find where both conditions hold and compare the feasible designs ([§5.2](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1652---a-useful-signal-is-still-too-costly)). For a composite hypothesis, the claimed protection across its parameter range requires controlling the error across that range. A check at one fitted value gives a local result.

If a [randomised test](14-mmp-8---formulate-information-dependent-choices-mathematical.md#mmp844---construct-or-refute-a-usable-choice) is permitted, an observation exactly at the threshold can select H1 with probability `r`. Add `r` times the probability of equality under H0 to the first error and subtract `r` times the probability of equality under H1 from the second. Look for one `r` from 0 to 1 meeting both limits (§5.2). If the rule can abstain, price an unresolved answer or require a minimum frequency of answers and specify how to measure their error. Otherwise a rule can avoid every wrong decision by making none.

When probability, actions and losses are appropriate, let pi be the current joint law of the unknowns, a an available action, and L(a,h,theta) its loss. Suppose the set of actions is finite, prior commitments are fixed and the observation changes only what the chooser knows. Let Y be the record the chooser can distinguish in time. If the separate choices after each record can all be carried out under one rule, compare the expected losses before and after observing Y.

~~~
R0 = min_a E_pi[L(a,h,theta)]

R(d) = E_Y[min_a E[L(a,h,theta) | Y,d]]

value of sample information = R0 - R(d).
~~~

For each Y the inner minimum uses what the chooser then knows. Average those losses over the records the design could produce. If the chooser receives only a summary, condition on that summary. If a booking or an obligation links the responses, [compare complete rules](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c11422---probe-worthiness-rule) and any [commitments still open](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua423---which-uncertainty-should-we-investigate-first). Separate minima can promise a loss no single arrangement can attain ([calibration before or after booking](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua52---a-completed-choice-with-conditional-inquiry-content)). When ignoring the record and acting as before remains feasible, R(d) cannot exceed R0. Subtracting the full cost of obtaining and using the information can still make the design unattractive (§5.2).

If the experiment itself changes the state, available actions or their consequences, include those effects in the decision model. The simple information-only comparison above is then insufficient. MMP.8.SD constructs the continuing state, information and consequence model.

An information criterion is another branch. For a selected unknown Q, expected information gain is the mutual information I(Q;Y | d) under the supplied joint law. Choosing Q as the model label, all parameters or a wanted prediction defines different design problems. Use this criterion when resolving that uncertainty serves the stated inquiry. It does not measure every practical consequence of the observation.

The comparison need not be a probability calculation. A guaranteed separation, an ordinal improvement, or a change in attainable answers can suffice. Use the existing FPF choice and portfolio methods when several gains and burdens remain incomparable. Use the modeled consequences as inputs to that comparison.

#### MMP.16:4.5 - Construct and compare attainable designs

**Solve for the design that would expose a difference.** Leave an input, preparation, observation time or recording choice in `d` free. For two alternatives requiring different answers, equate their complete records (§4.2). Allow each alternative its admissible unknowns, respecting the dependencies within it. Which settings admit a solution? Exclude those settings for guaranteed separation. The same setting must escape every such conflict. Include the possibility of no record when acquisition could fail. Vary how you record the response if distinct responses have already become indistinguishable in storage.

For two attainable closed intervals of readings, with endpoints `L₁(d), U₁(d)` and `L₂(d), U₂(d)`, solve `U₁(d) < L₂(d)` or `U₂(d) < L₁(d)` within the feasible range. Equality admits a shared endpoint. Apply saturation and rounding before this comparison. Disjoint outer bounds suffice. Where the bounds overlap, establish that a common record is attainable before excluding the setting. With a second reading, require the same unknowns to explain both where the preparation preserves them. A change of input can defeat the compensation found in MMP.11:4.5.

**To secure one acceptable action**, look for a choice that remains feasible and succeeds for every case compatible with the record (§4.3). For finitely many actions, try the following construction on the complete list. For each action derive the records possible when that action would be unavailable or would fail, taking account of what the design itself consumes or changes. Exclude settings where one record belongs to all those sets. At that record every choice could fail. Otherwise each possible record leaves an action that works throughout its compatible cases. Check that the decision maker can implement those choices together. For a statistical objective compare the record laws under §4.4 even when exact separation is impossible.

For a small set of designs, calculate the selected criterion directly. For a large set, use the applicable search or numerical method from Computational Thinking. Count the cost of evaluating a design as part of the work. If approximate criteria cannot reliably order close candidates, return that uncertainty, retain several designs, or refine the calculation where a changed ranking matters.

**Could the information repay its cost?** In the expected-loss comparison of §4.4, first allow the action to depend on every fact that determines its loss, with the same actions available and no charge for the information. Minimise the loss separately in each possible situation and then take the expectation. This is a lower bound on the loss attainable with any observation alone. Even a rule using its record must choose an action from that same set in each situation. Subtract this bound from `R0` to obtain the [expected value of perfect information](https://doi.org/10.1080/01621459.2018.1562932) (Jackson and colleagues, p. 1438), an upper bound on the benefit. If obtaining and using the information costs more and the inquiry is optional, acting now wins on that criterion. For a [required check](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value), compare permitted ways of establishing the result. If the procedure itself is required, include it in every plan to which that requirement applies. For other benefits or a trial that changes the available actions use the broader comparison in C.11.DUA and §4.4.

For a sequence of observations, decide whether the immediate comparison represents the intended horizon. An apparently uninformative first step may enable a later separating observation. Even with two [readings of the same accuracy](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua52---a-completed-choice-with-conditional-inquiry-content), their joint law can determine whether to buy both or neither. Use [MMP.8.SD §4.5](15-mmp-8-sd---construct-a-sequential-decision-model-from-inform.md#mmp8sd45---match-the-continuation-to-the-uncertainty-and-objective) to preserve which continuations remain possible. A sufficient one-step design can settle the question.

##### MMP.16:4.5.1 - Which tests and what report will let someone else decide?

An observer chooses tests, sees the readings and sends one reliable message. A recipient acts once, knowing only that message and some local information. The observer may have to report before the recipient knows what to ask for. When can the observer stop testing? What must the recipient be able to do on each message?

We want a guarantee with finitely many possibilities and a bounded number of tests. Suppose the observer retains the private information available at the start, every earlier choice and everything learnt along the way. Include in each reading all the clues the observer can use at the next choice, even a failure to get a reply in time. Two histories the observer could tell apart will then stay distinguishable. Assume the observer can combine the choices for these histories in one plan. If both roles depend on a shared setting or the permitted rules restrict which choices go together, compare the available pairs of rules as in the case of forgetting below.

From each possible start follow each feasible test through all its possible outcomes. Include what it costs and what it leaves for action. At each choice group the histories by what the observer knows then. Within each group keep the actual circumstances, remaining means and possible local information together for each history.

**Work back with the recipient’s rules.** A rule says what to do for each combination of message and local information that can reach the recipient. Use the same list of possible rules throughout. Picture each as a table with one row per message and one column per local observation. Include all the combinations, even those possible only after a different test. A blank forbids the combination. [Agree what each row will mean](../../../sections/09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943413---what-can-i-prepare-without-knowing-the-answer). A private reading can guide the choice of row. What would tell the recipient to switch tables?

1. **Could we stop here?** Keep a table if the observer can send one message in time that works for the entire group. For each history and each local observation possible there, the action in that row and column must still be available and succeed. The same row may prescribe different actions in different columns. With no tests left these are all the tables that work.
2. **What would another test buy?** Take a test the observer can perform throughout the group. For each reading the test could yield, collect all the resulting histories consistent with it. Find the tables that work there with one fewer test available. Keep the **intersection** across readings. Remembering the reading lets the observer follow a different plan in each branch. The recipient must still be able to use one table ([§5.1](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1651---the-largest-response-difference-disappears-in-the-readout)).
3. **Which test should we choose?** Take the **union** of these sets over the available tests and include the tables that let us stop now. For each table retained, keep a test that works or a message to send now. At the start pick a surviving table and follow the choices that kept it. If the observer starts with private information, use a table common to all possible initial groups.

Why is that enough? Whenever the observer takes a test, the chosen table still works after every possible reading with a smaller allowance. Eventually the observer can send a row that settles the choice. Conversely, any successful plan supplies a single table from the recipient’s actions. In each group it either stops or chooses a test after which that table still works on every reading. Starting at the ends of that plan and working back, we must therefore retain the table all the way to the start. If no other condition changes, the first allowance that works, starting at zero, gives the minimum number of tests needed in the worst case.

One workable table and plan suffice for feasibility. Ruling out a guarantee requires covering all the options. If the recipient can also see when testing stopped, include that in the local information. If tests compete for an earlier reservation, choose that reservation before allowing the continuations to differ.

**What if the observer forgets?** Even a complete test log can omit what the observer knew before the first test. When histories become indistinguishable again, continuations chosen separately may prescribe different tests or messages at the same choice. In that case choose the observer’s rule together with the recipient’s. For each situation the observer can recognise, assign one next test or a decision to send a particular message. Use it on every visit. Require the assigned move to be feasible on every history that reaches it. Check that every course finishes within the allowance and succeeds with the same table ([C.32.LCA §4.4](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)).

#### MMP.16:4.6 - Use the result and reopen the implicated assumption

Return enough for the observation to be performed and interpreted: the selected conditions, records to retain, comparison rule, and the consequence of an unresolved or conflicting result. A design calculation remains a prediction about possible records; it is not an observation already obtained.

After observing, use the inference and comparison that match the actual procedure. If access, stopping or recording changed, revise the affected law before interpreting the result. Apply the new recording rule to each possible observation. Could the same record now stand for outcomes requiring different answers ([§5.1](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1651---the-largest-response-difference-disappears-in-the-readout))?

**Which answer does each record support?** Trace it through every model and parameter assignment still compatible with it. Evaluate each at the conditions the question concerns. The ordering of responses at the observation point can reverse there. If no possibility remains, reopen the assumptions. For a definite answer, check that all the remaining possibilities support it and that the recipient’s rule actually returns it. If the answers differ, check for an action that works across the remaining cases (§4.3) or apply the agreed statistical rule with its error limits (§4.4). If the requested result is still open, consider another observation or a narrower claim.

Model discrimination compares the alternatives supplied. If every alternative fails to explain an important record, MMP.14 returns to the relevant subject or observation assumption. Selecting the least poor alternative can support a limited approximation, but its winning score alone does not establish adequacy.

Where the intended use covers different conditions from the selected observations, carry that difference into the receiving prediction. Recent work on active learning under model misspecification shows why concentrating observations for parameter information can worsen prediction elsewhere. Compare alternative observation regions or model families when this vulnerability can change the design or receiving prediction.

### MMP.16:5 - Archetypal Grounding

The cases use stipulated models and costs so that the design can be reconstructed.

#### MMP.16:5.1 - The largest response difference disappears in the readout

A team has two candidate response laws for a calibrated device assumed valid over the input range 0 to 2:

- H1: y=x;
- H2: y=x^2.

Both agree at the previously inspected inputs 0 and 1. The team needs to know whether the modeled response at x=2 is below or above 3. The laws answer differently: 2 and 4. Their applicability across the range is an assumption supplied for this case.

With a numerical readout r=y+e and a known error bound -0.1 <= e <= 0.1, the design x=2 gives:

| Design | H1 records | H2 records | Consequence |
| --- | --- | --- | --- |
| x=2, numerical readout | [1.9,2.1] | [3.9,4.1] | Disjoint intervals separate the alternatives. |

Now recover a missed feature of the actual instrument: it saturates at 1. Its record is r=min(1,y+e). At x=2 both alternatives always record 1. The large latent response difference gives no distinction at all.

To separate the ranges below saturation, seek an input with `x − x² > 0.2`. On `[0,1]` the gap peaks at `x = 0.5`, where neither reading can reach 1. This gives

| Design | H1 records | H2 records | Consequence |
| --- | --- | --- | --- |
| x=0.5, saturating readout | [0.4,0.6] | [0.15,0.35] | Both ranges lie below saturation and are disjoint. |

This design separates the supplied alternatives without replacing the instrument. A record 0.27 retains H2; a record 0.52 retains H1. A record 0.37 fits neither under the given error bound, so it reopens the response or observing assumptions rather than forcing a label.

**What if only an alarm survives?** Suppose it sounds exactly when the reading exceeds a threshold. To distinguish the two ranges, keep it silent through 0.35 and make it sound by 0.4. Any threshold from 0.35 inclusive to 0.4 exclusive works. At 0.45 both laws allow silence. Even at 0.375, the alarm alone cannot flag the unexpected 0.37 as inconsistent with both laws ([§4.6](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1646---use-the-result-and-reopen-the-implicated-assumption)).

The result at x=0.5 supports the answer at x=2 through the supplied response families. If those families were justified only up to x=1, this design would not establish the requested extrapolation. The next work would concern that range extension or access to a suitable direct observation.

**Who sees the readout?** Suppose the observer tests at 0.5, can send only “tested” and the recipient has no other clue. Either range lets the observer answer. Follow each range back to its law ([§4.6](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1646---use-the-result-and-reopen-the-implicated-assumption)). The lower range identifies H2. At x=2 it gives 4, so “tested” would have to mean **above 3**. The higher range identifies H1. At x=2 it gives 2, so “tested” would have to mean **below 3**. The order reverses because x² is smaller than x between 0 and 1 and larger than x above 1. The two sets of rules have empty intersection (§4.5.1). Two messages suffice under the assumed alternatives. Now allow an unexpected reading and require the recipient to recognise when neither range fits. Reserve a third message. The three required answers now force three different messages.

If the only available inputs were 0 and 1 and the record error law were the same under both accounts, the available designs would not separate them. That conclusion concerns the stated access; it does not say the response question is unanswerable under every possible instrument.

**Could two inconclusive readings suffice?** Now use inputs 0 and 0.1 with the same instrument. Suppose the only error is one fixed calibration offset in [−0.1, 0.1]. Neither reading saturates. The first reading is the offset under both laws. The second alone leaves overlapping ranges, yet subtracting the first from it gives 0.1 under H1 and 0.01 under H2. If the offset can vary freely within those bounds between readings, the pair (0, 0.05) is possible under either law. Check which errors actually persist ([§4.2](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1642---construct-the-law-of-the-obtainable-records)).

#### MMP.16:5.2 - A useful signal is still too costly

A service team must choose one of two recovery procedures. It models two possible failure modes H0 and H1 with current probabilities 0.5 each. The loss is remaining recovery time, in hours:

| Procedure | H0 | H1 |
| --- | --- | --- |
| A | 0 | 10 |
| B | 4 | 0 |

With current information, expected losses are 5 for A and 2 for B. The team chooses B.

A proposed diagnostic produces either "+" or "-". Its supplied law is P(+ | H1)=0.8 and P(+ | H0)=0.2. Each signal has marginal probability 0.5. Bayes conditioning gives P(H1 | +)=0.8 and P(H1 | -)=0.2.

To **identify the failure mode**, try the threshold in [§4.4](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1644---construct-the-design-criterion-from-the-receiving-use) with c = 1. Only “+” favours H1. The chance of declaring H1 under H0 is 0.2. The chance of declaring H0 under H1 is also 0.2. Could we limit the first error to 0.15 and the second to 0.4? A strict threshold admitting “+” already gives at least 0.2 for the first error. Always selecting H0 makes the second error 1. At c = 4 the likelihood ratio for “+” equals the threshold. If a draw is allowed, choose H1 on “+” with probability 3/4 and always choose H0 on “−”. The errors are 0.2 × 3/4 = 0.15 and 1 − 0.8 × 3/4 = 0.4. To **choose a procedure**, return to the original signals. How does the time lost on a wrong choice affect that decision?

After "+", A has expected loss 8 and B has 0.8, so the team chooses B. After "-", A has expected loss 2 and B has 3.2, so it chooses A. Expected loss with the signal, excluding diagnostic cost, is therefore:

~~~
R(d) = 0.5*0.8 + 0.5*2 = 1.4 hours.
R0 - R(d) = 2 - 1.4 = 0.6 hours.
~~~

If obtaining, interpreting and waiting for the diagnostic adds 0.7 hours to recovery, its total expected loss is 2.1 hours. Using current information is better under these conditions. At an all-inclusive cost of 0.2 hours, the diagnostic gives 1.6 hours and improves the choice. The example assumes the diagnostic does not change the failure mode or the two procedures.

**What if the team receives only the verdict of the randomised test?** With equal prior chances, a verdict of H0 still leaves probability 0.4/(0.4 + 0.85) = 0.32 for H1. That makes A cost 3.2 hours on average against 4 × 0.68 = 2.72 for B. A verdict of H1 favours B even more. We would always use B. The test meets both error limits, but the loss of the original signal costs the whole 0.6 hours of potential saving ([§4.4](22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1644---construct-the-design-criterion-from-the-receiving-use)).

A different test might reveal a device identifier perfectly. If that identifier is independent of the failure mode and losses in this model, its information gain about the identifier does not reduce this recovery loss. Selecting all available uncertainty as the target would misdirect the design.

Now change the current probability of H1 to 0.95. The "-" posterior is 0.19/(0.19+0.04), approximately 0.826, and the "+" posterior is 0.76/(0.76+0.01), approximately 0.987. B remains the better procedure after either result. The diagnostic still changes beliefs about the mode, but its sample-information value for this choice is zero.

A later method-development investigation could use the same signal for another target, such as learning how failure modes arise. That research value needs its own question and horizon; the zero above applies to the specified recovery choice.

### MMP.16:6 - Bias-Annotation

The worked cases make the candidate models and observing conditions unusually explicit. In practice, deriving the record law can be the hardest contribution. The mathematical design must retain uncertainty about that law rather than quietly treating a convenient simulator as the subject.

A small named model set also favors choosing a winner. Keep the possibility that all proposed accounts fail the receiving use. Look for further alternatives when a discrepancy or consequential vulnerability makes that search useful.

### MMP.16:7 - Conformance Checklist

A constructed design supports its intended use when:

- The design states the agreed purpose of the observation and how the resulting records will serve it. For a question about distinguishing alternatives, it identifies the answer that could differ or establishes why the alternatives give the same answer.
- its predicted records follow from the alternatives and the actual selection and recording procedure;
- shared unknowns and adaptive choices retain their dependencies;
- when action depends on a report, the rule for acting uses only what the recipient can tell in time from the report and any other available evidence, and the plan for testing, reporting and acting achieves the claimed performance under the stated conditions;
- the claimed separation, error property or expected improvement follows from a reconstructible comparison;
- any criterion based on information names the unknown being learned and its receiving use;
- the proposed design is feasible within the required resources. For a decision about whether to observe, its burden and attainable benefit are compared with using present information;
- the result explains what could be learned from the design, including answers that would leave a choice unchanged, and when a record would challenge the assumptions. A claim about an observation actually obtained uses the corresponding performance or record.

These conditions concern the mathematical design and its stated assumptions. They do not establish that the observation was performed, that its subject assumptions hold, or that access is authorized. Stronger assurance belongs to the intended use.

### MMP.16:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Maximize a difference before deriving the record | Saturation, selection or aggregation can erase it | Apply the recording procedure to each possible response (§4.2). Compare the resulting sets or laws for the distinction at issue (§4.3). See :5.1 for a contrast lost on recording. |
| Demand disjoint supports for every useful test | Discards informative but uncertain observations | Where the same record can arise under different hypotheses, try alternative responses to it (§4.4). Trace each error or delay into the recipient’s work. Check the applicable limits for each kind of error, including separate rates where specified. Where expected loss guides the choice, compare the proposed rules by that loss, including the cost of obtaining and using the observation. Include acting without it when allowed. |
| Average away an unknown without a probability basis | Hides the assumption deciding which design looks best | Retain conditional cases or supply the probability law |
| Maximize information about every model parameter | Can favor learning that leaves the receiving question unchanged | What must the recipient establish or choose? Group the remaining cases by the answers or actions they allow (§4.1). Which observations could help the recipient tell when a different answer or action is needed (§§4.3–4.5)? |
| Treat the best candidate as an adequate account | A closed comparison can select a poor explanation of the subject | Check each candidate against the records that matter to the use (§4.6). If all fail, use MMP.14 to reexamine the subject or recording assumptions. |
| Require new data whenever models disagree | Spends effort even when the answer is already sufficient | Compare with the attainable use of current information |
| Interpret an adaptive sample as if it were fixed in advance | Can invalidate the claimed uncertainty or error property | Derive the law for the actual choices and stopping rule |

### MMP.16:9 - Consequences

The next observation becomes a constructed part of modeling: a specified change in available information with a stated consequence. A no-separation result can redirect effort from repeated measurement to a different readout, access route or question.

Good designs depend on assumptions about records and their use. A computed optimum can change when the observer, cost, model family or research horizon changes. For expensive searches, a sufficient feasible design may be more useful than a more precisely optimized proposal.

In methodology, the same construction helps compare alternative accounts of a working method. From the same starting information, derive what each account allows the performer to do and what would follow. Different prescriptions can settle a question about the accounts themselves. To find out what a performer actually does, look for existing records that would distinguish those possibilities before designing a new observation (§§4.1–4.5). The construction applies regardless of who performs the procedure. The subject method supplies what can be changed and observed.

### MMP.16:10 - Architectural Rationale

The general contribution is the construction of discriminating observations from models and their receiving use. It is separate from performing a physical test, deriving an estimator after observations, or choosing among all possible projects.

Separating the predicted response from its recording prevents a mathematical contrast from being mistaken for an observable one. Separating information from decision consequence lets exploratory research retain its own value while avoiding an automatic demand for more evidence in ordinary work.

The deterministic and probabilistic branches share that construction. Their guarantees differ, so the pattern does not reduce every use to one statistical test or one information metric. Existing FPF choice, resource and improvement methods receive the consequences produced here.

### MMP.16:11 - SoTA-Echoing

**Design according to its goal.** Huan, Jagalur and Marzouk, *Optimal experimental design: Formulations and computations* (Acta Numerica, 2024), §2.2 and the goal-oriented and model-discrimination formulations, distinguish information targets and decision utilities. The adopted contribution is the explicit selection of what an observation should improve in :4.4. A design maximizing information about every parameter is a reasonable starting point when that is the aim; it is replaced when the receiving target differs. Numerical optimization methods are delegated to the applicable computational construction. [Source](https://arxiv.org/html/2407.16212v1).

**Information that can change a decision.** Heath and colleagues, *Simulating Study Data to Support Expected Value of Sample Information Calculations: A Tutorial* (2022), “Background and Notation,” gives the pre-observation comparison of decisions after possible records. Its loss-form equivalent is used in :4.4 and the original recovery example in :5.2. The model's costs and consequences must describe the receiving work; the source's health-economic conventions are not generalized into mandatory monetary valuation. [Source](https://journals.sagepub.com/doi/10.1177/0272989X211026292). The [Neyman–Pearson test, §3.1](https://stat210a.berkeley.edu/fall-2024/reader/hypothesis-testing.html) allows randomisation at the likelihood-ratio threshold. For two simple hypotheses we use that option in §4.4 when a draw is admissible. A test meeting both error limits can still be costly for the decision in §5.2.

**An informative design can misdirect learning.** Tang, Sloman and Kaski, *Representative, Informative, and De-Amplifying: Requirements for Robust Bayesian Active Learning under Model Misspecification* (arXiv v2, 2026), §§2–4, studies prediction under a fixed, potentially inadequate model family. Its analysis separates approximation error, estimation error and their interaction under the intended input distribution. This motivates the explicit receiving conditions in :4.6. Before using their acquisition rule, establish its assumptions and justify the quantities it uses. The adopted general move is to compare consequential model inadequacy and observation placement, rather than assuming that higher information gain implies better prediction. [Read version](https://arxiv.org/html/2506.07805v2).

These sources develop statistical branches. The bounded-error construction in :5.1 is an elementary set-valued derivation; it needs no prior distribution. Reopen the selected design when the target, record law, feasible access, receiving population or substantive model alternatives change. A newer optimization technique matters when it improves that same construction at worthwhile effort.

**Deciding from someone else’s observations.** [Dave, Venkatesh and Malikopoulos, *On Decentralized Minimax Control with Nested Subsystems*, Definition 3](https://arxiv.org/pdf/2109.06328v4#page=5), use a prescription that maps one subsystem’s information to its action. In §4.5.1 a row plays this role. We let the observer select a row by sending a message. The argument for retaining whole tables uses the single report and the recipient’s one decision. It requires no assumption that the recipient sees the observer’s private readings.

### MMP.16:12 - Relations

- **MMP.7** constructs the law of what is recorded; **MMP.11** constructs the admitted model family.
- **MMP.12** exposes recovery ambiguities; **MMP.13** supplies inference and uncertainty claims that match the chosen observation procedure.
- **MMP.14** investigates failed predictions and returns to the implicated subject or observation assumption.
- **MMP.15** supplies causal identification when the target is an intervention effect. A new association does not by itself identify that effect.
- **MMP.8** formulates the receiving choice; **MMP.8.SD** constructs a longer observation-and-action sequence when continuation changes the design.
- **C.11.DUA** appraises an evidence demand and its attainable contribution; **C.11** and the applicable portfolio methods compare attainable gains with resources and other consequences.
- **C.16.IR** supports a sufficient answer despite unresolved distinctions. **B.5.TC** relates a test to the theoretical comparison it is meant to change.
- **PHY.9** constructs a physical readout and **PHY.10** a physical test. Other subject practices realize the corresponding access and observation.
- **Computational Thinking** supplies the selected search, sampling or approximation procedure. **MMP.17** consumes an informative-case design when constructing a surrogate.

### MMP.16:End
