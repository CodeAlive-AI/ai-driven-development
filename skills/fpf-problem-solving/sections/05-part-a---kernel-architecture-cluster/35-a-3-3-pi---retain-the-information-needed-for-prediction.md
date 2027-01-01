## A.3.3.PI - Retain the Information Needed for Prediction

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### A.3.3.PI:1 - Problem frame

Use this pattern when a description of the present leaves a future result unresolved, or when you want to simplify a predictive account without losing an answer that matters. A total can hide components that change at different rates. A current readout can merge situations whose next outcomes have different probabilities. A summary adequate for the next output can lose information needed two steps later.

**First useful move.** Fix the future question, the horizon and how the inputs are supplied. If an action depends on a later report, use the rule for responding to that report (§4.2.1). Try to derive the requested result or a sufficient bound from the retained information. To challenge an exact prediction, look for admissible situations with the same description but different answers. For an estimate, ask whether one answer can meet the tolerance throughout. For example, suppose a treatment leaves half the mass of A and a quarter of B. Of one kilogram to be treated, any fraction from zero to one can be A and the rest is B. The total alone lets us predict a range from a quarter to half a kilogram after treatment.

The Method constructs information sufficient for a stated prediction: additional state values, a usable history, a distribution over possible states or a bound that settles the question. Its result can also identify which missing distinction would change the answer. It connects the state, transition and observation contributions recognized by A.3.3.

The elementary cases require arithmetic, equations and conditional probabilities. More demanding models need their subject-specific estimation, reduction or computational Methods. The common task is to choose and use the retained information with the prediction it supports.

When an available prediction or bound already settles the working question, use it. When the missing contribution is a rule of change, A.3.3.TR helps construct that rule. The present Method applies when the retained information and the desired prediction need to be reconciled.

### A.3.3.PI:2 - Problem

A description can correctly report the present while omitting what determines its continuation. Recovering every underlying detail is often impractical, and a useful future distinction may require only a small part of that detail.

Adding observations does not automatically solve the problem. Their timing, the actions taken between them, measurement error and the assumed law determine what can be inferred. A fitted predictor can also work for one interval and accumulate consequential error when repeatedly applied.

The practical problem is to retain enough information for the future question, and to know what result remains obtainable when the available information supports only a range, a conditional probability or a shorter horizon.

### A.3.3.PI:3 - Forces

| Force | Tension |
| --- | --- |
| Compact description and predictive distinctions | Aggregation simplifies a model but can merge states that evolve differently. |
| Observation and model state | A reading reports some aspect of the situation; a prediction may need an unobserved quantity or a distribution over possible values. |
| Present values and history | A past observation can recover a missing distinction, while a long history can make computation expensive. |
| One result and repeated prediction | Information can determine one requested output without supplying a state that can be updated indefinitely. |
| Ideal recovery and measurement error | Algebra can reconstruct hidden values while amplifying errors in the readings used. |
| Additional information and usable uncertainty | A bound can settle a decision before identifying the actual underlying state. |

### A.3.3.PI:4 - Solution

Begin with the future distinction needed in the work. Compare the situations merged by the proposed description, construct a description or uncertainty account that retains the consequential differences, and use it at the required horizon.

#### A.3.3.PI:4.1 - Specify the future question and the available account

Name the quantity, event or choice being predicted, the horizon and the inputs over that horizon. Specify the accuracy or decision boundary when it changes what information is needed. Predicting a total after one treatment cycle, determining whether it will be below a limit, and estimating a long-run average can require different information.

Recover the rule of change, observation meanings, sampling times and available initial information. Separate uncertainty about the state from uncertainty about the rule or future input. A longer observation history cannot replace an unspecified intervention.

State what the proposed description retains: present readings, model coordinates, past inputs and outputs, derived features or weights over possible states. When a controller will choose an action, identify the rule or family of rules the prediction must cover. Which reports can reach the controller by the time it commits? Include a missing report if that can happen.

#### A.3.3.PI:4.2 - Compare situations merged by the description

If you have yet to choose a summary, try retaining just the quantities or readings the immediate question names. Trace how those values are obtained, timed and combined in this or any proposed summary. Trace the requested result back through the rule of change. Try varying a quantity used in that calculation whose value the summary leaves open, keeping the summary and all known conditions fixed. Look for two admitted states or histories with the same retained description. Keep the rule, input conditions and future question fixed. Derive their relevant continuations. Different answers defeat exact recovery. If the law itself is in doubt, compare the predictions of the admissible models separately. They can agree on the frequency of every report but differ on what happens when a controller responds to it (§4.2.1, §5.4). With absolute error at most ε, intersect the intervals from each possible answer minus ε to that answer plus ε. Any admissible estimate in the intersection works throughout. For a real quantity take the supremum of the lower endpoints and the infimum of the upper ones, or use bounds that settle the choice.

For a deterministic discrete model, let x be its state, u its input, F(x,u) the next state and z = r(x) the retained description. For a given z and u, take the admitted states x with r(x) = z that allow u. With none, the model has no such transition. Otherwise the update z' = G(z,u) is well-defined if r(F(x,u)) has the same value for every state in that group. Before choosing that input from z alone, check that it is available in every case still possible. To compute G, recover any compatible x that admits u, apply F and retain r of the result, or derive the update directly in z and u. Check whether the available inputs and resources permit that calculation. C.29.1 supplies the general comparison of operations under a representation change.

A prediction of one selected output at a fixed horizon may need less information than an update of the entire retained state. Compare the output that the question asks for. If the result will be used repeatedly, also determine how to update the information from which the next prediction is made.

For a probabilistic model, compare the distributions of the relevant future result under the merged states or histories. The current readout can conceal different next-event probabilities even when the full model is Markov, as :5.2 shows.

For a guarantee, one retained description with incompatible answers suffices to refute it. To establish sufficiency, cover the stated range of situations.

##### A.3.3.PI:4.2.1 - Will the forecast survive a change in how we respond?

Suppose you know how often each action would succeed if chosen in advance. You also know how often each signal arrives. Could two models agree on all these figures yet give different forecasts for a controller that acts on the signal? Start with a response you might change. In which cases would the controller act differently? What would it gain or lose in those cases?

**Predict the result for one rule.** Group the possible histories by what the controller can distinguish when it has to choose. If one state can produce different readings, keep each possible combination with the state (A.3.3.CC §4.3.1). If the subject can change between readings, use A.3.3.TR §4.3.2. In each group, apply the prescribed action to the situations still possible there. Derive the consequences under the model (A.3.3.TR §4). If there is a later choice, form the next groups using the observations that can follow those actions.

For a finite expected result with finitely many groups, take each group of positive probability, multiply its conditional mean by that probability and add the products. Include cases with no signal. Groups of probability zero contribute nothing to this mean. For a guarantee, include every possible case. Ask whether the action works for the entire group and leaves a way to finish in time (C.43 §§4.2–4.3).

**How much must we keep to predict the effects of other rules?** Consider one decision with finitely many possible reports and actions. The controller chooses an action on the basis of a single report. Treat silence by the deadline as a possible report when it can occur. The developer wants to forecast the mean outcome for any new assignment of actions to those reports.

1. Choose a reference rule. Calculate its expected result over all cases.
2. Change the response to just one report. Calculate the gain or loss in the overall expectation. If you start from the difference in means within the group, multiply by the probability of the report. Keep this change, with its sign, for each alternative at each report.
3. To evaluate another rule, start with the reference result. For each response that differs, add its signed change.

Why can we add the changes? Each case contributes through just one report. Changing the rule must leave the distribution of circumstances and reports up to the decision unchanged. Given the circumstances, report and selected action, the outcome distribution must be the same whatever actions the rule specifies for other reports. Under these conditions, one reference calculation and three single changes suffice for all eight rules with three reports and two actions each (§5.4).

**How far could two forecasts differ?** Use the same reference rule, reports, available responses, outcome measure and horizon in both models. Subtract the first model’s reference result from the second’s. For each alternative response to a report, take the difference between the two signed changes in the same order. Include zero for keeping the reference response. Add the largest difference at each report to the reference difference. If responses can be chosen separately, these choices define a rule that maximizes the second forecast minus the first. Choosing the smallest differences gives the other extreme. Each report contributes its own term. If both extremes lie within the allowed discrepancy, so does the forecast difference for every rule in this family. For exact agreement both extremes must be zero.

If only some combinations are allowed, these extremes still bound the difference whenever the individual effects are defined and add as above. Check that a rule attaining an extreme is allowed before claiming it can occur. When several responses must share a resource, their combination can change the effects themselves. In that case evaluate the combined arrangement.

**What if the controller can no longer tell some reports apart?** Suppose a new display merges reports and changes nothing else. A controller using only that display must respond alike throughout each merged group. Start with a reference rule it can still use. For each available alternative, add its signed changes over the old reports in the group before comparing alternatives. Taking the best response for each old report separately can give a rule the controller can no longer use.

**When should we return to the observations?** A new rule may change which observations the controller requests, when it commits or which cases reach it. Rebuild the affected histories. Even at the same frequency, a signal can now arrive in different circumstances. Reconsider what you can predict when a new action becomes available. The old calculation covers only the responses whose effects it includes.

Use consequences justified by the model or a suitable comparison. A recorded success rate can reflect which cases were selected for an action (C.28.CM §§4.5–4.6). If a needed effect is unknown, bound it or identify the comparison that could establish it. To check what happened, start from all occasions when a choice fell due. A log triggered by incoming signals can omit every occasion when the controller had to act on silence. Trace what reached the controller in time, what it chose and who, if anyone, changed that choice before execution (A.3.3 §5.1).

#### A.3.3.PI:4.3 - Choose a useful repair by its contribution and cost

Use the missing distinction to choose a repair.

- **Retain additional state values.** Keep component amounts, velocity, operating mode, pending input or another variable whose difference changes the result. Include a way to obtain or estimate it in the intended use.
- **Retain relevant history.** Use observations and intervening actions to infer the missing state or construct a direct recurrence. Derive the needed history length from the rule and observation account where possible.
- **Retain an uncertainty account.** Carry the admitted state set or a distribution over possible states and propagate it through the rule. Use probability weights when a probability model is supplied.
- **Answer a weaker question that still serves the work.** A range, threshold decision or shorter-horizon result can be sufficient even when a unique future value remains unresolved.

Compare the available repairs by what they change in the decision and by their cost. C.11.DUA helps decide whether another measurement or calculation is worth obtaining. Use an already adequate bound directly.

A finite history can close some models, including the two-substance example. Other projections need a longer history, an approximate memory account or retained uncertainty. Choose the repair from the dynamics and the intended error, rather than assuming a fixed number of observations always reconstructs the state.

#### A.3.3.PI:4.4 - Construct the prediction and its update

For an algebraic reconstruction, combine the observations with the change equations. Check that they admit at least one solution in the domain. Can you eliminate the hidden values from the forecast itself? For a finite system of linear equations in finitely many real unknowns, solve for one unknown from an equation with a nonzero coefficient. Substitute in the other equations and in the forecast. Repeat until the equations leave only free values. If these too drop out of the forecast, you can calculate it directly. If a free value remains with a nonzero coefficient in a linear forecast, try changing it and recovering the other values by substitution. Two permitted solutions giving different forecasts rule out exact recovery. Check all other restrictions before using the pair. Recover the hidden values themselves if the question calls for them. Derive a recurrence if the next prediction will use a rolling history. Include how to discard old information and incorporate the next reading.

For a set of possible states, apply the change rule to that set under the admitted inputs, then use the observation relation to obtain possible outputs. A simpler enclosing interval can be enough for a threshold question. Keep the direction of the bound that makes the decision valid.

For a finite hidden state, suppose the present state and action determine the transition probabilities `Pij` independently of earlier history. Given the new state and relevant action, let the observation likelihood also be independent of the previous state and history. If observing the action itself reveals state information, include that evidence in the current weights `pi` along with the previous observations and actions. Predict

    predicted_pj = sum_i(pi * Pij)

For the action taken, multiply each predicted weight by `Lj(y)`, the probability of the new report y in state j (or its density for a continuous observation). Divide by the sum of the products. For a specified next action the updated weights suffice to predict the next state distribution. For a response rule retain also the history it uses to choose that action.

Supply the initial weights and observation likelihoods from the selected model. If the normalizing sum is zero, this update cannot supply posterior weights. Check the observation account, initial possibilities and numerical calculation before proceeding. The weights describe the current uncertainty about the modeled state.

For example, two equally weighted hidden states have Gaussian observation densities with means 0 and 1 and variance 1. An observation y=0 gives likelihoods proportional to 1 and exp(-1/2), so the first state's updated probability is 1/(1+exp(-1/2)), about 0.622. Using the probability of a single value would give zero for both continuous distributions and prevent this valid update.
A learned predictor offers another construction. Train or select it for the output, horizon, inputs and error that matter. A direct prediction several steps ahead and repeated application of an approximate one-step model can behave differently. Evaluate the intended use, including how the predictor receives the information available at each step.

#### A.3.3.PI:4.5 - Test the horizon, error and changing conditions

Work a case through to the requested future result. Include a pair merged by the simpler description when one motivated the repair. Identify which retained information now changes the calculation.

When readings are imperfect, propagate their stated uncertainty far enough to determine whether it changes the result. For bounded errors, keep the values jointly compatible with the readings, error limits and law. Bound the requested output over those possibilities (§4.4). Even if the hidden values vary widely, the output may be precise enough (§5.1). A reconstruction can amplify observation error even when the underlying equations have a unique solution. Parameter and input uncertainty require their own treatment; changing a sampling interval can change the update rule.

Check repeated use at its claimed horizon. A universally valid closed update can be iterated while its domain and input assumptions hold. A good fit over one observed step does not provide that result for an approximate predictor. Check the errors or bounds relevant to its use and shorten the horizon or change the account when needed.

Keep forecast performance and aggregate statistics tied to their questions. A model can reproduce a long-run average yet lose the history that changes the next-event probability. Conversely, a useful short-horizon predictor may not reproduce long-run behavior.

#### A.3.3.PI:4.6 - Return the prediction with the information needed to reuse it

Return the prediction, bound or unresolved distinction in the work where it is needed. Keep its observation meanings, inputs, horizon and consequential assumptions available in the calculation or explanation.

If additional information is worthwhile, identify the measurement, state distinction or model contribution that would change the answer. A result can be useful while the actual hidden state remains unknown. Reopen the affected comparison when the input policy, law, observation scheme or question changes, using B.5.MPC.R where several accounts must change together.

### A.3.3.PI:5 - Archetypal Grounding

#### A.3.3.PI:5.1 - Recover a treatment forecast from component masses or a short history

Let a_n and b_n be nonnegative masses in kilograms after n treatment cycles. Each cycle leaves half of the first substance and a quarter of the second, with no new material:

    a_(n+1) = a_n/2
    b_(n+1) = b_n/4
    y_n = a_n + b_n

The instrument reports only y_n. States (a_0,b_0) = (1,0) and (0,1) both report y_0 = 1 kg but give next totals 1/2 kg and 1/4 kg. The aggregate has lost the composition needed for a unique next total.

One repair retains the two masses and updates them separately. Another uses two successive readings without measurement error. From y_0 = a_0 + b_0 and y_1 = a_0/2 + b_0/4,

    a_0 = 4*y_1 - y_0
    b_0 = 2*y_0 - 4*y_1
    y_2 = (3/4)*y_1 - (1/8)*y_0

The recovered masses must be nonnegative, requiring y_0/4 <= y_1 <= y_0/2. For y_0 = 1 kg and y_1 = 0.35 kg, the masses are 0.4 kg and 0.6 kg, and y_2 = 0.1375 kg.

The recurrence applies at later cycles under the same law. A rolling pair (previous total, current total) can replace the hidden component values for predicting future totals. On receiving a new total, retain it and the former current total. If no new measurement arrives, the recurrence can propagate the pair as a conditional model prediction.

With only y_0, nonnegativity yields the bound

    y_0/4^n <= y_n <= y_0/2^n, for integer n >= 0.

For y_0 = 1 kg, the next total is at most 0.5 kg. This settles compliance with a limit of 0.6 kg even if we do not know the composition. A limit of 0.4 kg remains unresolved by that bound.

Now suppose the two readings each have absolute error at most epsilon kilograms while the retention law is fixed. The reconstructed a_0 can err by at most 5\*epsilon, and b_0 by at most 6\*epsilon. The formula for y_2 has error at most (7/8)\*epsilon from those two reading errors: add the absolute contributions (3/4)\*epsilon and (1/8)\*epsilon. At epsilon = 0.01 kg this gives 0.00875 kg. A marginal threshold decision must account for that interval; a recovered negative mass calls for checking the measurement uncertainty and the model assumptions.

If both substances instead have the same fixed retention factor r, the total obeys y_(n+1) = r\*y_n. Composition is then unnecessary for predicting totals under that law. The needed information changes with the operations and the question.

#### A.3.3.PI:5.2 - Preserve predictive memory under a coarse readout

A modeled device has hidden states A, B and C, with fixed transition probabilities:

| Present state | Next A | Next B | Next C |
| --- | --- | --- | --- |
| A | 0.7 | 0.2 | 0.1 |
| B | 0.1 | 0.2 | 0.7 |
| C | 0.2 | 0.3 | 0.5 |

The readout is 0 in A or B and 1 in C. Given a current 0, state A predicts 0.1 for the next 1 and state B predicts 0.7. A weighted mixture can give any value in between if the corresponding weights are possible. A single value such as their unweighted mean would add an unsupported assumption about which state is present.

For this calculation, take the initial distribution to be the stationary distribution (19/54,13/54,22/54). After observing 1, the current state is C. Its next-state weights are (0.2,0.3,0.5). Observing 0 next removes C and gives current A/B weights (2/5,3/5). The probability of the following 1 is

    (2/5)*0.1 + (3/5)*0.7 = 23/50 = 0.46.

For the history 0,0, the first 0 gives weights (19/32,13/32,0). Apply the matrix, retain A and B after the next 0, and normalize. Their weights become (73/105,32/105), giving

    (73/105)*0.1 + (32/105)*0.7 = 99/350, about 0.283.

A decision that changes when next-1 probability exceeds 0.4 takes different actions after those histories. Keeping only the latest 0 with the stationary A/B mixture would give 11/32, about 0.344, and lose the relevant difference. The distribution conditioned on history is the useful retained information.

The same matrix also gives a long-run fraction of readout 1 equal to 22/54. This finite positive chain has the conditions for that ergodic average. The average answers an aggregate question; the conditional probabilities answer the next-event question.

Initial weights other than the stationary distribution can give different finite-history predictions. If only a current 0 is known and no mixture is justified, the range [0.1,0.7] remains available. A probabilistic estimate requires its initial and transition account.

#### A.3.3.PI:5.3 - Distinguish a next output from an updatable state

A processor emits and removes the head bit of a pending finite queue once per step. Two possible queues are (0,1) and (0,0). In both cases the next output is 0, so retaining the next bit answers the immediate output question.

After emitting that bit, the next outputs are respectively 1 and 0. The retained next bit cannot update itself without information about the remaining queue. To predict the next two outputs, retain both pending bits. To keep predicting after later steps and arrivals, retain the relevant queue and arrival account, or a summary proved adequate for the selected output question.

The difference is between knowing one output and carrying information that can be updated for further prediction. A description can be economical and sufficient for a short task. Increasing the horizon changes the information it must supply.

#### A.3.3.PI:5.4 - Example of a rule that uses arrival time

A dispatcher gets one chance to collect a parcel. Two trains arrive at the same time, one at the east station and one at the west station. The van can reach either station in time. It succeeds if it meets the train carrying the parcel. A receiver can report an early pulse, a late pulse or no pulse by dispatch time. Even the late pulse arrives in time for the choice. The dispatcher has only this report to go on. In each of two models the three reports are equally likely. The dispatch rule affects neither the train carrying the parcel nor the signal.

| What the dispatcher knows at dispatch | Station where the parcel arrives in model A | Station where the parcel arrives in model B |
| --- | --- | --- |
| Early pulse | West | East |
| Late pulse | East | West |
| No pulse by dispatch | East | East |

**Would the old tests expose the difference?** In both models, always sending the van east succeeds on 2/3 of trips and always sending it west succeeds on 1/3. The old rule sends it west on either pulse and east otherwise. It succeeds on 2/3 in both. Each model even permits a perfect rule if you know which model applies.

**Try one change at a time.** Take “always east” as the reference. Switching to west on an early pulse alone adds 1/3 in A and loses 1/3 in B. Switching on a late pulse alone reverses those gains and losses. Switching on silence loses 1/3 in either. We can now see why the old rule concealed the difference. The two changes the old rule makes cancel in both models.

**Which rule shows the largest difference?** Subtract the forecast in A from the forecast in B. The reference difference is zero. Switching to west on the early pulse contributes −2/3, on the late pulse +2/3 and on silence zero. Send the van west on a late pulse and east otherwise. The rule succeeds on every trip in B and on 1/3 of trips in A. Switching on the early pulse alone gives the opposite extreme.

**What could settle the comparison?** Before replacing the receiver, check whether its records link the pulse time to the parcel’s destination on the same trip. A verified early pulse with the parcel arriving at the east station rules out A under the stated assumptions. The count of early pulses alone leaves both models possible.

**Back to choosing what to retain.** Suppose a replacement receiver gives just one reading at dispatch time, “pulse” or “no pulse”, with no other timing clues. The dispatcher must give both pulses the same response. Add the two changes for sending the van west on a pulse. They sum to zero in each model. The forecasts now agree for all four rules the dispatcher can still use. A developer considering a return to timed dispatch will need the separate changes again.

### A.3.3.PI:6 - Bias-Annotation

The elementary cases use known change rules and small descriptions. A learned or partially known model can require a separate account of law uncertainty, data coverage and approximation error. A small hidden-state example makes probability updating easy to inspect; larger state spaces can require approximate filtering or bounds.

Observability and useful predictability can also diverge. Identifying every hidden quantity may be difficult while a required output remains tightly bounded. Choose the result from the working question and the information that can economically affect it.

### A.3.3.PI:7 - Conformance Checklist

- **CC-A3.3.PI-1 - Future question.** The output, event or decision, horizon and consequential input assumptions are recoverable.
- **CC-A3.3.PI-2 - Retained information.** The description identifies the state values, observations, history, features or weights used in the prediction.
- **CC-A3.3.PI-3 - Lost distinction.** Compare merged situations under the same change law and input conditions. For a response rule, keep the rule fixed and derive its actions from each history. When claiming that the description supports a family of rules, cover the changes the family allows.
- **CC-A3.3.PI-4 - Usable construction.** The additional state, recurrence, uncertainty propagation or weaker answer supplies the claimed prediction or identifies what remains unresolved.
- **CC-A3.3.PI-5 - Probabilistic account.** A probability claim supplies the initial, transition and observation assumptions it uses.
- **CC-A3.3.PI-6 - Scope and error.** A sufficiency or performance claim is supported over its stated cases and horizon, with consequential observation and approximation error accounted for.
- **CC-A3.3.PI-7 - Repeated use.** Repeated prediction supplies an update of the retained information or a predictor covering the intended horizon.
- **CC-A3.3.PI-8 - Worthwhile return.** The result supplies the information needed for the calculation or decision; further information is sought when its expected contribution warrants the work.

### A.3.3.PI:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Why it matters | Repair |
| --- | --- | --- |
| Use an aggregate as a predictive state without comparing its merged cases | Components or hidden modes can produce different continuations. | Compare those cases and retain their relevant distinction or output range. |
| Substitute a long-run average for a history-conditioned forecast | A decision about the next event can depend on recent observations. | Condition on the available history or retain its predictive distribution. |
| Turn a recovered value into a measurement without carrying its assumptions | Algebraic reconstruction can amplify errors and depends on the supplied law. | Propagate the reading uncertainty and inspect the admitted domain. |
| Repeat a one-step predictor beyond its supported use | Prediction error can accumulate, or the retained output may lack its own update. | Construct an adequate state update or a predictor for the required horizon. |
| Keep a longer history without the intervening inputs | Similar observations can follow different actions and call for different forecasts. | Retain the actions that enter the transition account. |
| Seek a full state estimate when a bound settles the choice | Extra work now may have no further use. | Use the bound for that choice. Honour a separate request for the state itself. Before discarding the evidence check whether later predictions or explanations will need it and whether it can be recovered then. |

### A.3.3.PI:9 - Consequences

The reader can simplify a predictive account while preserving the relevant future distinction, recover missing information from history, or act using a useful bound. The construction also makes visible why a changed horizon, law or observation scheme can require a different description.

The result is relative to its supplied model, observations and use. More retained information can increase storage, estimation and computational cost, and reconstructed quantities can be sensitive to measurement error.

### A.3.3.PI:10 - Architectural Rationale

The independently useful result is a description or uncertainty account that supports a prediction. Configuration construction determines compatible values; rule construction relates their changes. Prediction-information work asks which distinctions from those accounts must remain available for the future question.

That question is shared by physical measurement, mathematical reduction and computational state design. The common construction compares merged cases and repairs a consequential loss. Subject Methods supply physical laws, observability results, estimation techniques and efficient approximations.

A present model state, an observed value, a history and a distribution conditioned on observations carry different information. Keeping their roles explicit permits a compact predictor without claiming that its retained values identify every physical detail. A short-horizon output and an iteratively updated predictive state are also different useful results.

### A.3.3.PI:11 - SoTA-Echoing

The working question is to obtain a useful future result from the available observations and change law. Retain the distinctions needed by that result, together with their update or uncertainty. An alternative is to reconstruct and carry the full model state. Full-state recovery supports a broader range of subsequent questions and is convenient when those values are already available. It can require extra measurement, estimation or storage when only an aggregate is observed.

Compare the alternatives for the same law, observations, inputs, horizon and decision, including the preparation needed to use each. In :5.1, a one-total upper bound already settles the 0.6 kg limit; reconstructing composition would require information that cannot improve that decision. For a unique forecast, two available totals support a rolling recurrence. In :5.2, a distribution over hidden states supports the history-dependent forecast without identifying the actual hidden state. That filter costs more than retaining the current readout alone, whose merged histories lose the decision-changing probability.

**Reduction and memory.** Lin and Lu's [Data-driven model reduction, Wiener projections, and the Koopman-Mori-Zwanzig formalism, §§2.1-2.3](https://arxiv.org/html/1908.07725v5) separates forecasting from long-time statistics and exposes memory after projection. Sections :4.1-:4.3 fix the output and horizon, compare merged states, and choose retained state, history or uncertainty. The projection identity needs a closure construction to become an economical predictor; the elementary mixture and its bounds in :5.1 are authored.

**Filtering a hidden state.** Poole and Mackworth's [Artificial Intelligence: Foundations of Computational Agents, third edition, §§9.6.2-9.6.3](https://artint.info/3e/html/ArtInt3e.Ch9.S6.html) derives filtering under Markov transition and observation assumptions. Sections :4.4 and :5.2 propagate state weights, incorporate the observation likelihood and normalize. [Section 9.1.1](https://artint.info/3e/html/ArtInt3e.Ch9.S1.html) distinguishes probability masses and densities; :4.4 keeps that distinction for discrete and continuous readouts. The resulting distribution summarizes the history for the supplied model. Learning the model or approximating a larger state space requires further Methods.

**Finite-chain forecasts and averages.** [Cambridge's Markov Chains notes, §§9-10](https://www.statslab.cam.ac.uk/~rrw1/markov/M.pdf) distinguish distribution convergence and ergodic averages. Sections :4.5 and :5.2 preserve their different questions. The three-state matrix, histories and threshold comparison are authored. Stationary initial weights are used only where stated; the positive finite chain supports the illustrated long-run average.

**Prediction at the intended horizon.** De Jong, Breschi, Schoukens and Lazar's [Koopman Data-Driven Predictive Control with Robust Stability and Recursive Feasibility Guarantees](https://arxiv.org/html/2405.01292v1) constructs multi-step predictors from past inputs and outputs and addresses errors from iterated approximate one-step dynamics. Sections :4.4-:4.5 compare the predictor at its intended horizon and input policy. The paper's controller guarantees require its specialized construction; the present Method adopts the comparison question.

**Which changes of policy matter?** In [*The Value Equivalence Principle for Model-Based Reinforcement Learning*, Definition 1 and Proposition 1](https://arxiv.org/pdf/2011.03506#page=3), Grimm and colleagues compare models by their updates at each state for specified policies and value functions. In [*Proper Value Equivalence*, Definition 1](https://arxiv.org/pdf/2106.10316#page=3), they compare the values of policies at each state. Agreement on an average over trips for each fixed action in §5.4 is weaker. It can conceal the differences between reports that guide the choice. In [*Policy Learning with Observational Data*, equation (5)](https://arxiv.org/pdf/1702.02896#page=6), Athey and Wager compare a binary assignment policy with a fixed alternative using expected differences in outcomes. Section 4.2.1 uses that comparison to find both extreme differences between two forecasts for a single decision with given effects. It leaves estimation from past work to a separate causal and statistical analysis.

Reconsider the construction when another description or estimator answers the same question under the same available observations, reader preparation and acceptable error at lower cost, or when a changed law, input policy or consequential prediction failure exposes a distinction it lost. Delay reconstruction, observability, filtering, system identification and model reduction then supply alternative constructions.

### A.3.3.PI:12 - Relations

- **A.3.3 - U.Dynamics** distinguishes the state, transition and observation contributions used in this prediction.
- **A.3.3.CC** constructs compatible configurations; **A.3.3.TR** constructs the rule of change used to compare their continuations.
- **C.29.1** compares operations across mathematical representations; **C.29.2** constructs and judges computations at their intended use.
- **C.16** supplies the observation relation and consequential measurement uncertainty.
- **B.5.MPC** connects physical, mathematical and computational contributions; **B.5.MPC.R** revises them when the question changes.
- **C.11.DUA** selects additional information by what it can improve in the working decision.

### A.3.3.PI:End
