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

Establish each link required by the explanation. Which exchanges become possible or cease? Which activities actually draw on the same means? A change in opportunities to exchange can matter even if the participants share no operating capacity. Check capacity separately when the work and its review draw on the same people (§5.4).

#### DTM.9:4.4 - Account for response costs and restoration

Name each material consequence and its recipient. Direct effort, delayed useful work, inappropriate restrictions and external harm need not share a unit or a scalar total. A.6.P.RI and the existing evaluation methods retain those distinctions.

If a local consequence accumulates and can be repaired, represent both its source and restoration. DTM.8 distinguishes changing the source from repairing its result. State which other participants' consequences remain outside that local measure.

For a response that must operate during the work, determine which contributions it needs and when the result of each will be available. Where observation, decision, action or restoration have to operate together, check their compatibility with the work they support. A proposed response that consumes the only capacity needed for that work may be infeasible even if its isolated mechanism succeeds.

#### DTM.9:4.5 - Compare regimes, transients and changed variants

Compare the unchanged arrangement with the feasible response changes. Use DTM.4 for persistence and return, and the appropriate mathematical and computational methods for the calculation.

Where variants can change, trace a step that the response disrupts or leaves untouched. How else could participants perform or pass on that part of the work with the means still available? Check whether the change alters how the variant responds or continues. Separate a possible variant from evidence that it will arise. DTM.2 supplies reconstruction or change; DTM.5/.6 explain differential continuation. Reuse the existing improvement and model-revision methods rather than adding an automatic escalation rule.

**Could this restriction prevent its own revision?** Work back from the finding that would justify a change. Who could still obtain the evidence, report it and act on it under the proposed restriction? If it rules out the only trial that could give that evidence, compare a separate permitted trial or another source of evidence. Silence under the restriction can persist even after the original difficulty has disappeared.

**Could the evidence arrive in time?** Begin with the rule for revising the decision. Recover the present assessment and work back to a sequence of admissible findings that could change it. Count only observations that the restriction still permits and that can reach the responsible person in time. For a finite sequence of review opportunities, start with the present assessment and apply every still possible update at the first opportunity. Carry each resulting assessment and its remaining permissions forward to the next. Include missed opportunities where allowed. Use the actual dependencies among findings, permissions and schedules. With all feasible extensions and only those extensions retained at each step, the resulting histories are exactly the possible ones. Merge histories only when they give the same options, information and consequences for the remaining decision.

If no history can reach reconsideration by the deadline, new evidence through this route cannot change the decision in time. One favourable history gives a possibility. To promise a timely decision, seek one review procedure that works for every continuation it allows. Try one set of instructions at a time. Follow all possible responses to the choices those instructions prescribe, including any permitted omissions. For each decision, including whether to wait, group the histories still reachable under those instructions by what the reviewer can tell when that decision is due. Keep a decision only if it is justified throughout its group. Work back through the review slots. Keep an earlier choice only if it is possible throughout the cases the reviewer still cannot tell apart and leaves a way to finish after every possible report or missed report. If reviewers work separately, try their instructions together, giving each the same instruction wherever their own information is the same. Distinguish the promise to review from a promise to lift the restriction. Where the rule itself changes whose results can be observed, compare the covered and excluded work before generalising from recorded outcomes (§5.4).

Return the condition under which the response helps, its adverse effects, sensitivity to uncertain relations and the observation that would change the choice. “Protection works” is too broad when the result holds only for one variant or one recipient.

### DTM.9:5 - Archetypal Grounding

#### DTM.9:5.1 - A broad response releases the variant it was meant to limit

Continue the illustrative activity model of DTM.6. A is useful execution and B is execution producing specified errors inside a group. Both occupy limited execution capacity. Suppose the checking response is generated more strongly by visible A activity and also by B:

~~~text
a = 2A + 0.5B + u
A' = A[2(1−A−B) − 0.2 − a]
B' = B[(1−A−B) − 0.3 − 0.2a − v].
~~~

Here u is additional broad checking and v selectively stops established B activity. A, B and remaining capacity are nonnegative. Time and activity are normalized; coefficients are chosen for this example. The equation for a assumes fast adjustment with no consequential memory.

To find a stationary regime set each activity or its growth rate to zero. Check local stability. At coexistence the two diagonal entries of the linearisation are −4A and −1.1B. Its determinant is (4×1.1−2.5×1.4)AB = 0.9AB, so small disturbances decay. For one surviving activity its own growth rate falls with its amount. The missing activity would decline from rarity (A at about −0.0091 per unit time with broad checking, B at −0.23 with selective action). This gives the following locally stable stationary regimes.

| Condition | A | B | a |
| --- | ---: | ---: | ---: |
| No additional response: u=v=0 | 0.25556 | 0.31111 | 0.66667 |
| Broad response: u=0.4, v=0 | 0 | 0.56364 | 0.68182 |
| Selective action: u=0, v=0.3 | 0.45 | 0 | 0.90 |

Increasing broad checking can drive the more sensitive A towards zero and release capacity for B. At the two stationary regimes with v=0, increasing u from 0 to 0.4 leaves more B. This conclusion follows from the stipulated resource and sensitivity relations; it is not an empirical claim about procedure catalogues or a general argument against checking.

Selective action succeeds here only if B can actually be distinguished and stopped at the assumed cost. It cannot be presented as an available improvement before that capability is established.

#### DTM.9:5.2 - A local consequence and further spread can move differently

Add an illustrative local consequence stock:

~~~text
L' = hB + 0.1a + 0.05v − rL.
~~~

L measures a specified local impairment in normalized units; h is its rate per unit B activity and r its restoration rate. The other terms represent local costs of response and selective checking. Useful A remains a separate result, and harm to outside recipients is not included.

With h=r=1, the three rows above give stationary L of approximately 0.37778, 0.63182 and 0.105. Broad checking worsens both useful activity and this local consequence. These results do not collapse all affected interests into L.

If groups with established B share the same settled internal regime and between-group spread is slower, an illustrative coupling is z'=βBz(1−z)−γz, with z the fraction of groups in which B is established. At β=2 and γ=0.5, the positive stationary fractions are approximately 0.19643 for the baseline and 0.55645 for broad checking. The zero state remains invariant without an introduction.

Reducing h or increasing r can improve the local consequence without changing B and therefore without changing this spread law. Conversely, for γ positive and βB below γ the fraction of established groups declines, even with new uses elsewhere. Explain why groups leave at rate γ. A change in β alone leaves internal activity in remaining groups untouched. DTM.8 explains the distinct intervention targets. If affected groups differ materially or are still learning, use DTM.3 to repair the coupling instead of inserting an unsupported average B.

#### DTM.9:5.3 - A successful restriction may leave another continuation route

In the selective-action regime, A=0.45 and a=0.9. Consider a hypothetical rare alternative B* that is unaffected by v and has response sensitivity 0.1 instead of 0.2. Its initial growth rate under the same resource account is:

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

Suppose three authorised test slots remain before the purchasing decision and no other update is possible. Starting from the same score, a success gives the lowest next score and the update increases with the previous score. Thus even the lowest reachable score after three tests is 0.4096. A fourth appointment with the reviewer could let the team cross the threshold if all four tests succeed. It must leave time to check the result and notify the buyer. Reserving it can displace other work. It cannot ensure approval. With only the original three slots, the buyer can already plan on the hold remaining.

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
- The result states conditions and return observations, rather than recommending indiscriminate escalation.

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
