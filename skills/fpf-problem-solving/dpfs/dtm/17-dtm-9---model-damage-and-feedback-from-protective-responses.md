## DTM.9 - Model Damage and Feedback from Protective Responses to Continuing or Spreading Activity

**Type:** Method
**Status:** Stable

### DTM.9:1 - Problem frame

**Use this when** a protective response depends on the activity it encounters and, in turn, changes that activity, useful work or subsequent transmission.

A checking process may consume the capacity it protects. A rule triggered by visible use may restrict an easily recognized useful method more than a less visible faulty one. A learned warning may persist after conditions change. In each case, treating protection as a fixed beneficial reduction can reverse the predicted result.

Start by making the response itself part of the causal account. The first result is a conditional model of its formation, persistence, costs and differentiated effects, sufficient to compare the proposed change with a plausible alternative.

If a fixed external constraint has adequate subject evidence and its response dynamics cannot change the required explanation, prediction, comparison or decision, retain that simpler model.

### DTM.9:2 - Problem

Protection is often represented only by how much it removes. That omits the process that produces the response, what it costs, which useful activity it restricts and how the remaining variants change its future conditions.

An immediate decrease can therefore coexist with later release of another variant, loss of useful work or persistent restriction after the initiating condition has disappeared. The protective action can become part of the problem without ceasing to have a protective effect.

### DTM.9:3 - Forces

| Force | Tension |
| --- | --- |
| Fast response limits consequences | Low-latency recognition may be less selective. |
| Memory avoids relearning | It can preserve an inappropriate response after conditions change. |
| Stronger restriction suppresses activity | It also changes resources and competition among remaining variants. |
| A compact model helps decisions | Eliminating response dynamics can hide delay, cost or hysteresis. |

### DTM.9:4 - Solution

*What prompts the response? → What does it change now? → Whose work can still continue? → What can those responsible learn afterwards? → How would they recognise the need to revise it in time?*

#### DTM.9:4.1 - Identify the response and its information

Use DTM.8 to name the protected function and target. Recover what generates the response: an observed event, accumulated evidence, a prediction, a standing rule or a participant's judgement. Distinguish the actual condition from the signal used to recognize it.

Specify the operation that follows and the means needed to perform it. C.30.LCA supplies the relevant control relations; the technical or organizational practice supplies the detection and action method.

If recognition is uncertain, retain the consequential errors. Follow what the decision maker could tell under the rule then in force. A condition distinguished in the model may have been unobservable in time to act ([DTM.8 §4.4](16-dtm-8---compare-protective-actions-against-continuing-or-spr.md#dtm844---which-operations-belong-to-the-current-job-and-which-results-can-it-reuse)).

#### DTM.9:4.2 - Choose the response state and time description

Represent formation, decay, persistence and capacity limits at the resolution needed by the question. A response may depend on current activity, past experience or prediction. Use a state or history sufficient to represent that dependence.

Distinguish when an obligation or permission takes effect from when its holder can or does act. If the present conditions alone determine the current response, write it as `a = F(x,u)` for relevant activity x and proposed change u. When earlier experience still affects the response, compare histories with the same present inputs. If the rate of adjustment is proportional to the difference from the currently indicated response, with constant time scale τ, the relation is

~~~text
τa' = F(x,u) − a, with τ > 0.
~~~

At a fixed indicated response, a longer time scale gives a smaller initial adjustment for the same gap. If the gap is already zero the response stays there while the indication stays fixed. Check the proportionality and time scale before using this simplification. Learning, limited capacity or retained evidence can require a different model (§5.4). Use MMP.11 to construct a missing response law, MMP.9 to test what a simpler state or update would preserve and MMP.18 to connect the response to another model.

Test the simplification against the question at hand. A stationary comparison can tolerate a reduction that would be unsuitable for startup, short disturbances or a deadline. Even a fast response can matter when a brief transient crosses an irreversible boundary.

#### DTM.9:4.3 - Follow effects on useful work, unwanted activity and transmission

For every variant that can change the conclusion, recover how the response changes execution, continuation or uptake. Use the different sensitivities or action conditions supplied by the subject account.

Then follow indirect effects through the relations identified in DTM.6: released capacity, lost prerequisite capability, changed compatibility or a changed audience. Connect resulting participant states to transmission with DTM.3.

Establish each link required by the explanation. Which exchanges become possible or cease? Which activities actually draw on the same means? A change in opportunities to exchange can matter even if the participants share no operating capacity. Check capacity separately when the work and its review draw on the same people, services or equipment (§5.4).

**Which exchanges will still serve all three purposes?** When today’s work must also teach others and allow a restriction to be reconsidered, start with the permitted assignments of work, help and time to the participants (DTM.6 §4.3, DTM.8 §4.5). For each assignment, which exchanges would supply the result due? Which would let the next group learn an operation they need? Which would provide a finding that counts under the review rule (§4.5)? Mark each exchange for every purpose it could serve. Count a shared exchange once against capacity. Allow for any extra work needed to show the method or verify the finding. If you need all three results, try obtaining them under the same arrangement. If even the largest possible number of qualifying exchanges falls short for one purpose, change the arrangement or the promise. Recheck what the next group would do after help ends, including who could now learn from whom (DTM.2 §4.4).

#### DTM.9:4.4 - Account for response costs and restoration

Name each material consequence and its recipient. Direct effort, delayed useful work, inappropriate restrictions and external harm need not share a unit or a scalar total. A.6.P.RI and the existing evaluation methods retain those distinctions.

If a local consequence accumulates and can be repaired, represent both its source and restoration. DTM.8 distinguishes changing the source from repairing its result. State which other participants' consequences remain outside that local measure.

For a response that must operate during the work, determine which contributions it needs and when the result of each will be available. Where observation, decision, action or restoration have to operate together, check their compatibility with the work they support. A proposed response that consumes the only capacity needed for that work may be infeasible even if its isolated mechanism succeeds.

#### DTM.9:4.5 - Compare regimes, transients and changed variants

Compare the unchanged arrangement with the feasible response changes. Use DTM.4 for persistence and return, and the appropriate mathematical and computational methods for the calculation.

To compare sustained activity after a change, derive the new rates with the response in place. Could a reduction in one activity free capacity for another? Include the effects of that extra activity on the response itself. Check whether the proposed regimes describe the long-run outcome from the old arrangement. For an immediate response with two competing activities, [DTM.6 §4.4](14-dtm-6---model-competition-and-facilitation-between-variants.md#dtm644---compare-independent-and-coupled-results) gives a sufficient condition for a common limit. If an activity has already disappeared, how could it start again?

**How much checking would suffice?** Start from what must remain possible. Is there a minimum amount of useful work, a ceiling on errors or a limit on local harm? Take only the conditions the job requires. For the two activities in DTM.6 §4.4, suppose both start positive and `bc < ad`. Try each possible set of activities that persist. Give each of these a positive limiting amount and set its growth rate per unit to zero. For the others set the amount to zero and require a nonpositive rate per unit. Substitute these relations into the required limits. When they give linear inequalities in the strength of one check, each gives an upper bound, a lower bound or a test independent of that strength. Take the common range within each choice of surviving activities. Then combine the ranges as alternatives. Keep track of which endpoints qualify. What can the team or system setting the check tell when it must choose? Keep only strengths that work throughout the circumstances still possible. For a limit alone one feasible choice can suffice. To justify a least cost, give a lower bound over the feasible choices and an allowed choice that attains it (§5.2). If feasible costs approach their greatest lower bound but none equals it, there is no cheapest choice. Check that whoever or whatever applies the check can recognise what to stop and act in time (DTM.8 §4.4). For a deadline, establish how far the work can get in time.

Where variants can change, trace a step that the response disrupts or leaves untouched. How else could participants perform or pass on that part of the work with the means still available? Check whether the change alters how the variant responds or continues. Separate a possible variant from evidence that it will arise. DTM.2 supplies reconstruction or change; DTM.5/.6 explain differential continuation. Reuse the existing improvement and model-revision methods rather than adding an automatic escalation rule.

**Could this restriction prevent its own revision?** Work back from the finding that would justify a change. Who could still obtain the evidence, report it and act on it under the proposed restriction? If it rules out the only trial that could give that evidence, compare a separate permitted trial or another source of evidence. Silence under the restriction can persist even after the original difficulty has disappeared.

**Could the evidence arrive in time?** Begin with the rule for revising the decision. Recover the present assessment and work back to a sequence of admissible findings that could change it. Count only observations that the restriction still permits and that can reach the reviewer or the system applying the rule in time. For a finite sequence of review opportunities, start with the present assessment and apply every still possible update at the first opportunity. Carry each resulting assessment and its remaining permissions forward to the next. Include missed opportunities where allowed. Use the actual dependencies among findings, permissions and schedules. With all feasible extensions and only those extensions retained at each step, the resulting histories are exactly the possible ones. Merge histories only when they give the same options, information and consequences for the remaining decision.

For a scalar assessment a bound may settle the question sooner. Suppose every possible update at a review opportunity is nondecreasing in the prior score over a common range. Start at the present score. At each opportunity take the infimum of the results of applying those updates to the previous lower bound, including a missed review where allowed. Provided the bounds remain in that range, monotonicity makes this a lower bound for every reachable score even when some update sequences are impossible. To claim attainment, exhibit an admissible history (§5.4).

If no history can reach reconsideration by the deadline, new evidence through this route cannot change the decision in time. One favourable history gives a possibility. To promise a timely decision, seek one review procedure that works for every continuation it allows. Try one set of instructions at a time. Follow all possible responses to the choices those instructions prescribe, including any permitted omissions. For each decision, including whether to wait, group the histories still reachable under those instructions by what the reviewer can tell when that decision is due. Keep a decision only if it is justified throughout its group. Work back through the review slots. Keep an earlier choice only if it is possible throughout the cases the reviewer still cannot tell apart and leaves a way to finish after every possible report or missed report. If reviewers work separately, try their instructions together, giving each the same instruction wherever their own information is the same. Distinguish the promise to review from a promise to lift the restriction. Where the rule itself changes whose results can be observed, compare the covered and excluded work before generalising from recorded outcomes (§5.4).

Return the condition under which the response helps, its adverse effects, sensitivity to uncertain relations and what evidence, if any, could change the choice in time. If none can do so, give the limiting argument. “Protection works” is too broad when the result holds only for one variant or one recipient.

### DTM.9:5 - Archetypal Grounding

#### DTM.9:5.1 - A broad response releases the variant it was meant to limit

Continue the illustrative activity model of DTM.6. A is useful execution and B is execution producing specified errors inside a group. Both occupy limited execution capacity. Suppose the checking response is generated more strongly by visible A activity and also by B:

~~~text
a = 2A + 0.5B + u
A' = A[2(1−A−B) − 0.2 − a]
B' = B[(1−A−B) − 0.3 − 0.2a − v].
~~~

Here u is additional broad checking and v selectively stops established B activity. A, B and remaining capacity are nonnegative. Time and activity are normalized; coefficients are chosen for this example. The equation for a assumes fast adjustment with no consequential memory.

To find a stationary regime set each activity or the bracket giving its per-unit growth rate to zero. Check local stability. At coexistence the two diagonal entries of the linearisation are −4A and −1.1B. Its determinant is (4×1.1−2.5×1.4)AB = 0.9AB, which is positive. The trace is negative, so both eigenvalues have negative real part and small disturbances decay. For one surviving activity its own per-unit growth rate falls as its amount increases. The missing activity would decline from rarity at the indicated per-unit rates (A at about −0.0091 per unit time with broad checking, B at −0.23 with selective action). This gives the following locally stable stationary regimes.

| Condition | A | B | a |
| --- | ---: | ---: | ---: |
| No additional response: u=v=0 | 0.25556 | 0.31111 | 0.66667 |
| Broad response: u=0.4, v=0 | 0 | 0.56364 | 0.68182 |
| Selective action: u=0, v=0.3 | 0.45 | 0 | 0.90 |

Increasing broad checking can drive the more sensitive A towards zero and release capacity for B. At the two stationary regimes with v=0, increasing u from 0 to 0.4 leaves more B. This conclusion follows from the stipulated resource and sensitivity relations; it is not an empirical claim about procedure catalogues or a general argument against checking.

**Which groups would reach those regimes?** Substitute the expression for the checking response in both equations. The two rates per unit are `1.8 − u − 4A − 2.5B` and `0.7 − 0.2u − v − 1.4A − 1.1B`. At total activity one, both rates are negative for any constant `u,v ≥ 0`. Neither activity can cross zero. Thus a start within capacity keeps both bounded. For a group using both methods, the width factor for a round of [bounds](14-dtm-6---model-competition-and-facilitation-between-variants.md#dtm644---compare-independent-and-coupled-results) is `(2.5 × 1.4)/(4 × 1.1) = 35/44`. For a positive limiting activity set its rate per unit to zero. For an activity with limit zero check that its rate per unit there is nonpositive. The exact pairs behind the table, `(23/90,14/45)`, `(0,31/55)` and `(0.45,0)`, satisfy those conditions and so give the limits for all such starts. A group without B would keep B at zero even under broad checking. To predict a rise there we would need an introduction and grounds for its success. If only B is present at the start, selective checking at `v = 0.3` with `u = 0` leaves B at a positive limit of `(0.7 − 0.3)/1.1 = 4/11`.

**Where does broad checking leave most B?** Start with both methods and hold `v = 0`. While both persist, their zero rates per unit give `2R − a = 0.2` and `R − 0.2a = 0.3` for remaining capacity `R = 1 − A − B`. Thus `R = 13/30` and `a = 2/3`. Extra checks replace some of the response the work itself would have prompted. The limiting total activity stays at `17/30`. Substitution in the response rule gives `A = 23/90 − 2u/3` and `B = 14/45 + 2u/3`. At `u = 23/60` the limit of A reaches zero. From there, `A = 0` and `B = max(0,(7 − 2u)/11)` satisfy the limit conditions. B peaks just as A is lost.

Selective action succeeds here only if B can actually be distinguished and stopped at the assumed cost. It cannot be presented as an available improvement before that capability is established.

#### DTM.9:5.2 - A local consequence and further spread can move differently

Add an illustrative local consequence stock:

~~~text
L' = hB + 0.1a + 0.05v − rL.
~~~

L measures a specified local impairment in normalized units; h is its rate per unit B activity and r its restoration rate. The other terms represent local costs of response and selective checking. Useful A remains a separate result, and harm to outside recipients is not included. Why does L approach its stationary value here? With constant checks and the starts in §5.1, A and B converge. So the input `hB + 0.1a + 0.05v` tends to a limit, say `q`. Take `r > 0` and any margin `e > 0`. Eventually the input stays within `r × e / 2` of `q`. Above `q/r + e`, L then falls at least `r × e / 2` per unit time. Below `q/r − e`, it rises at least as fast. At either boundary the change points inwards. So L enters that band and stays there, however small the chosen margin.

With h=r=1, the three rows above give stationary L of approximately 0.37778, 0.63182 and 0.105. At `u = 0.4`, broad checking worsens both useful activity and this local consequence. These results do not collapse all affected interests into L.

Between `u = 23/60` and `u = 7/2` with `v = 0`, stronger broad checking reduces the limiting B. Does that help? The limiting B now falls by `2/11` per unit increase in `u`, while `a` rises by `10/11`. With `r > 0`, the limiting L therefore changes by `(1 − 2h)/(11r)` per unit. At `h ≤ 0.5` even the local impairment no longer falls. Any requirement for a positive limiting amount of A already rules out that range of checking.

**How small could we make the sustained local impairment?** Suppose any constant `u,v ≥ 0` are feasible at the stated costs, both activities start positive, and `h = r = 1`. At a limit with `A = 0` we need `u ≥ 1.8 − 2.5B`, giving `L ≥ 0.18 + 0.8B + 0.05v`. With `A > 0`, its zero rate gives `A = 0.45 − 0.25u − 0.625B`, hence `L = 0.09 + 0.05u + 0.925B + 0.05v`. The nonpositive rate per unit of B requires `v ≥ 0.07 + 0.15u − 0.225B`. Substitution gives `L ≥ 0.0935 + 0.0575u + 0.91375B`. The least possible value, `0.0935`, is attained at `u = 0, v = 0.07`. The limit conditions give `A = 0.45, B = 0`, as at `v = 0.3` but with a lower sustained cost. At the cheaper choice the growth rate per unit for B is zero at the limit. The bounds establish convergence even there. Starting positive, B remains positive at every finite time. Could we at least promise a common date by which B would fall below a small tolerance? With A absent, B could stay at `0.63/1.1`. For any proposed date we can start A sufficiently close to zero to keep B near that level up to that date, by continuous dependence on the start. A dated promise below that level therefore needs a restriction on the starts or another policy.

If groups with established B share the same settled internal regime and between-group spread is slower, an illustrative coupling is z'=βBz(1−z)−γz, with z the fraction of groups in which B is established. At β=2 and γ=0.5, the positive stationary fractions are approximately 0.19643 for the baseline and 0.55645 for broad checking at `u = 0.4, v = 0`. The zero state remains invariant without an introduction.

Reducing h or increasing r can improve the local consequence without changing B and therefore without changing this spread law. Conversely, for constant B and positive γ, any positive z tends to zero if βB is at most γ. At equality the rate is `−γz²` and the only possible limit is zero (DTM.4 §4.3). Even the new establishments counted by βBz(1−z) cannot offset departures at rate γz. Explain why groups leave at rate γ. A change in β alone leaves internal activity in remaining groups untouched. DTM.8 explains the distinct intervention targets. If affected groups differ materially or are still learning, use DTM.3 to repair the coupling instead of inserting an unsupported average B.

#### DTM.9:5.3 - A successful restriction may leave another continuation route

In the selective-action regime, A=0.45 and a=0.9. Consider a hypothetical rare alternative B* that is unaffected by v and has response sensitivity 0.1 instead of 0.2. Its limiting per-unit growth rate as it enters at low activity under the same resource account is:

~~~text
(1−0.45) − 0.3 − 0.1×0.9 = 0.16.
~~~

The positive value establishes a possible weakness of this intervention under those assumptions. It does not predict the appearance of B*, its frequency or an adversary's intention. The next question is whether that alternative has a plausible construction and whether a feasible observation or action addresses it.

A changed variant may also be more useful rather than more harmful. DTM.1 must establish its consequences afresh; inherited suspicion is not an evaluation.

#### DTM.9:5.4 - Memory can outlast the condition that formed it

Suppose a receiving team keeps restricting an exchange format because earlier versions caused failures. The present format and conversion method have changed, but the restriction uses accumulated historical evidence.

The response state must then distinguish current compatibility from retained evidence. A comparison of current verified exchange and the rule's update behavior can reveal whether the restriction still protects the intended work. A memory-free relation to current usage would miss that question.

For a small constructed case, let m be a retained warning score. The rule holds the format when m≥0.4, starts at m_0=0.8, and updates after an authorized exchange test by m_next=0.8m+0.2e, where e=1 for a failed test and 0 for a successful one. Four successful tests give scores 0.64, 0.512, 0.4096 and 0.32768. The rule therefore still holds the format after the first three tests and releases it after the fourth, although the latest observed outcome is the same throughout.

A rule based only on the latest outcome would release the format after the first success. Neither rule is justified by this arithmetic alone. Establish which exchanges were tested and what evidence warrants admission. If the restriction prevents every new test and the score has no other update, m remains 0.8 and the restriction sustains its own lack of new evidence (§4.5).

Suppose three authorised test slots remain before the purchasing decision and no other update is possible. Starting from the same score, a success gives the lowest next score and the update increases with the previous score. After at most three tests the score is therefore at least 0.4096. Equality requires three successive successes. Even if they cannot occur together, the bound suffices. A fourth appointment with the reviewer could let the team cross the threshold if all four tests succeed. It must leave time to check the result and notify the buyer. Reserving it can displace other work. It cannot ensure approval. With only the original three slots, the buyer can already plan on the hold remaining.

Suppose some teams now obtain approval. Their successful exchanges leave open what would have happened to excluded teams. Compare what each team needed to send and which conversions were tested. Before applying their results to the excluded teams, compare the required fields, units and reading software with the ones actually tried. Show that the tested conversions cover the needed uses or obtain separate permitted evidence. The subject control and learning methods determine how the evidence changes the next decision.

### DTM.9:6 - Bias-Annotation

A protective label can hide the response's own consequences. Include useful work and affected recipients alongside the suppressed activity.

The opposite bias treats any costly response as unjustified. A response may remain preferable to the consequences it prevents; the comparison, conditions and alternatives determine that judgement.

### DTM.9:7 - Conformance Checklist

- The response's initiating information and performed operation are identified.
- Formation, decay, memory and time reduction match the receiving question.
- Consequential recognition errors and different effects on variants remain visible.
- Direct costs and indirect effects on capacity, useful work and transmission are traced.
- Local consequence measures do not silently stand for every recipient's welfare.
- A selective action has an implementable distinction or remains a conditional alternative.
- Possible variant change is not reported as observed or inevitable change.
- What evidence could prompt reconsideration, or what prevents it from doing so in time? State when the response helps and what it costs.

### DTM.9:8 - Common Anti-Patterns and How to Avoid Them

**A stronger response is a stronger solution.** Follow useful work and indirect release of other variants.

**The equilibrium settles a deadline question.** Restore response time and the relevant transient.

**A perfect classifier is a harmless simplifying assumption.** Test whether its errors and implementation cost could reverse the chosen action.

**The first successful restriction is permanent.** Revisit the continuation mechanism when conditions or variants change.

### DTM.9:9 - Consequences

The model can expose protective actions that worsen the stated outcome and identify when a narrower or differently timed response could help. It also makes uncertainty costly in a visible way: lacking a reliable distinction may rule out the apparently best action. Retain response dynamics where the explanation, prediction, comparison or decision depends on them.

### DTM.9:10 - Rationale

A response belongs inside the model when it is produced by, and changes, the modeled activity. This closes a feedback relation that fixed suppression misses. Treating the response as an ordinary process with state, limits and consequences also prevents its protective purpose from being mistaken for proof of its effect.

### DTM.9:11 - SoTA-Echoing

[Ramesh and Hall (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12203456/) examine competition with shared resources and responses in a biological setting. Their distinction between a variant's effect on a limiting factor and its sensitivity to that factor informs :4.3 and :5.1: the same response can restrict the variants differently while their activity changes its formation. The engineering example uses stipulated coefficients; it does not reproduce the biological model.

[Zilio et al. (2026)](https://doi.org/10.1016/j.tree.2025.12.002) reinforce the need to distinguish interaction routes across scales. A changed local interaction therefore needs a stated connection to transmission, rather than an assumed population benefit.

**Can the restriction obscure its own effects?** We **adapt** [Lakkaraju et al., *The Selective Labels Problem* (2017), Fig. 1](https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf#page=4). Earlier decisions can determine which outcomes become observable. Their comparison of predictors has its own assumptions. In §4.5 we also ask whether the observations still allowed could change this decision in time (§5.4). Reopen that comparison when another source of evidence becomes available or the admission rule changes.

A fixed response can suffice when variations in its cost, memory or dependence on the work cannot change the required explanation, prediction, comparison or choice. Otherwise trace those dependencies. Test the reduction with MMP.9, check exchanges between models with MMP.18 and recover the control relations with C.30.LCA. The subject practice establishes which actions are feasible.

### DTM.9:12 - Relations

- **DTM.6** supplies the interaction relation; **DTM.7** supplies a possible diversion point.
- **DTM.8** distinguishes action targets before their response dynamics are compared.
- **DTM.2/.3/.4** connect change, spread and persistence; **DTM.5** distinguishes changes within groups, differences in their contributions and the formation of successor groups.
- **MMP.11** helps construct the response law, **MMP.16** designs distinguishing observations, **MMP.18** connects the models and **MMP.9** checks what a reduced model can predict.
- **C.30.LCA**, **C.32.MWA** and **A.6.P.RI** retain control, simultaneous method support and reference distinctions.

### DTM.9:End
