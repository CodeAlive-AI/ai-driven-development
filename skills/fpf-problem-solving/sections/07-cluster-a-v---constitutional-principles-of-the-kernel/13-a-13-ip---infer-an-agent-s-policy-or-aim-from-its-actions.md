## A.13.IP - Infer an Agent’s Policy or Aim from Its Actions

**Type:** Method
**Status:** Stable

### A.13.IP:1 - Problem frame

You have seen an agent act. It may never have said what it was trying to do. You need to anticipate a response to changed circumstances, explain a past choice or decide what to offer.

### A.13.IP:2 - Problem

What can you infer about how the agent chooses or what it pursues? How could you distinguish explanations that predict the same conduct so far?

### A.13.IP:3 - Forces

Several aims can favour the same move. An option you can see may never have been open to the agent. The same aim can lead to opposite choices once the agent knows something new. A question about intentions can itself change what happens next.

### A.13.IP:4 - Solution

**What else could the agent have done?** Recover the choices from the agent’s position. Find different ways the observed action could have made sense, including ways that require no pursuit of the apparent aim. Change what those accounts depend on and work forward to the responses. Stop at the distinction your question actually needs.

#### A.13.IP:4.1 - Whose choice was visible?

Choose the occasion before the action became inevitable. [Who could change the course of events](12-a-13---the-agential-role-agency-spectrum.md#a1341---the-core-definition-agential-participation-through-an-exact-system-role-assignment)? Separate the agent’s proposal, another party’s selection, execution, the result and what you learnt about it. Follow the result back through possible substitutions. If the agent had no choice at that step, look earlier or elsewhere for the decision. You may still have learnt a constraint.

Use the rules, available resources and time to reconstruct what the agent could do. What could the agent observe directly, recall or learn from others by then? For a message, distinguish what was sent from what the agent could see. Look for an inquiry, a draft or a recorded comparison before the choice to find what it considered and what consequences it anticipated. If those traces are missing, keep alternative accounts of what it noticed and could foresee. Include continuing as before, asking, waiting and declining where possible. For a group, find the local choices and how they combined. Compare agents acting on different information before assuming the group pursued one aim. Distinguish what an agent was allowed to do from what it could actually do.

#### A.13.IP:4.2 - Construct rival accounts

Ask what the chosen course could have secured or prevented that a live alternative could not. Include later opportunities that would have disappeared. Use the differences to propose aims. Then try to explain the same choice without each proposed aim. Could a different end favour it? Could a familiar procedure, a binding constraint, a mistaken expectation, an unnoticed alternative or another agent’s intervention produce it? Look also for occasions on which the action was possible but absent. [Recover the actual contenders](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c40484---what-can-i-learn-from-the-winners-when-i-do-not-know-who-competed) rather than assigning a preference over everything on offer.

For each account predict forward from the information and means available at the time. An agent following a routine may pursue no further aim. A **policy** here is a rule for responding to what the agent can distinguish, possibly using memory or choosing with stated probabilities. Would the proposed policy generate the observed sequence? If you propose an aim, show how pursuing it would lead to this policy. [What outcomes does the agent expect and which does it prefer](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4347---recover-specialized-theories-without-flattening-their-differences)? How does it compare immediate and later effects? What evidence supports its planning ability, effort and willingness to bear a cost?

Keep the same rule across the occasions on which you claim it held. If it could change, find what could have prompted that change and compare with a fixed rule responding to changed conditions. Where different paths to the record remain possible, [carry them through the comparison](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases). If no account fits, reconsider the alternatives, the record and the assumed way of choosing. Do not select a motive by default.

#### A.13.IP:4.3 - How much does a choice reveal?

**If the agent takes a best option.** For each observed choice compare its anticipated consequences with those of each rival actually considered. What relative importance of the consequences would make the chosen course at least as good? Keep only comparisons supported by the same account of what the agent believed. Where several choices would tie, apply any known way of breaking ties.

For a common weighted sum of comparable scores, subtract each rival’s scores from the chosen scores. Weight the differences and require the sum to be nonnegative. Use the same weights in all those inequalities, with the restrictions warranted for that agent. If a rival would win a tie by a fixed priority, require a strictly positive sum against it. To find out whether a proposed new choice is possible, include its comparisons too. Solve the conditions together. For finitely many linear inequalities in finitely many real weights with known rational coefficients, you can eliminate one weight at a time. Isolate it in each inequality where it occurs, reversing the inequality when dividing by a negative number. Keep the other inequalities. Require every lower bound on this weight to be at most every upper bound, strictly less if either bound is strict. These comparisons suffice because, once the remaining weights are fixed, a value can then be chosen between the tightest bounds, at a shared inclusive endpoint, or on the permitted side if only one side is bounded. Repeat to check feasibility and recover a choice of weights in reverse order. To know what is forced, test the rival choices too. With uncertain consideration sets, repeat for each jointly possible history and keep each fit with the history that permits it. A set of weights remains possible if it fits at least one history. With one strict order and no numerical scores, [test the ranking directly](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c40484---what-can-i-learn-from-the-winners-when-i-do-not-know-who-competed).

**If actions have probabilities.** For each account find how likely it makes the observed record, including any selection. For a finite set of possibilities, divide the histories into mutually exclusive paths covering them all. For example, a route can be closed and a dispatcher can intervene on the same trip. Count that combination once. For each path multiply the successive probabilities conditional on what came before, including the probability of obtaining this record on that path. At a zero factor stop that path with contribution zero. For this calculation there is no need to assign further probabilities conditional on that zero-probability history. Add the products. For a comparison within the selected sample, use the conditional distribution of the record and prior weights appropriate to that sample. To obtain these weights from population weights, multiply each by its account’s probability of selection and normalise if the total is finite and positive. In the finite case divide the joint probability of selection and the record by the probability of selection under that account. An account giving selection zero probability supplies no such conditional distribution. If selection itself is evidence, calculate the joint probability of selection and the record, counting selection once. For continuous observations use ranges or comparable densities. To [update relative support](../../dpfs/foundational-thinking-dpf-suite/mmp/18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md#mmp134---solution), multiply each prior weight by its likelihood and divide by the sum of the products if finite and positive. Justify the initial weights and the model of observation. If two accounts assign the same probability to every observable event, including ranges of readings, those observations cannot change their relative support. For an evolving hidden condition, [predict the next state before updating on the next reading](../05-part-a---kernel-architecture-cluster/35-a-3-3-pi---retain-the-information-needed-for-prediction.md#a33pi44---construct-the-prediction-and-its-update) under the appropriate order of action and observation.

**If an action buys a later opportunity.** How much of the attraction lies in the immediate reward and how much in the situation the action brings about? Even a complete rule for choosing can leave that split open. Suppose the agent maximises the expected discounted sum of bounded rewards. Keep the same feasible policies, expectations about transitions and rule for breaking ties. Check that the agent can still make exactly the same distinctions before each choice. A reward observed along the way can itself reveal which action to take.

Let the discount factor be γ, between zero and one inclusive. Assign each situation s a bounded value h(s). On each move from s to t add h(s) − γh(t) to the immediate reward. In the discounted sum the intermediate terms cancel. After n steps the change is h(start) − γⁿh(end). Over an infinite future with γ < 1, the last term tends to zero. Then the same amount is added to every course from a common start. The best choices cannot tell these rewards apart. On a finite horizon, check whether the discounted final adjustment is the same across courses or compensate for it in the terminal value. Equal expected adjustments across policies suffice for comparison in expectation.

#### A.13.IP:4.4 - Find the next informative occasion

Look first for evidence already available. Where would the accounts predict different actions or assign different probabilities to what could be observed? Try changing the available alternative, what the agent can learn, the cost of acting or what can be obtained later. To distinguish what matters now from what matters later, look for a change in the later opportunity at the same immediate terms. Establish which other conditions, including the rule for valuing outcomes, could really stay fixed. Compute the possible responses again. If the same reassignment in §4.3 still works across all the proposed settings, optimal choices alone will not distinguish those rewards. Check what a change of reward would reveal both to the agent before the next move and to the observer interpreting the record. Will the difference survive substitution, selection and reporting? If [asking or intervening](../09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer) could change the policy, separate what you can learn about the old one from what you can now make possible.

When two accounts still allow a common response, observing it may leave both open. Work out which observations would exclude one, which would merely change their relative support and [which comparison is worth making](../09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua423---which-uncertainty-should-we-investigate-first).

#### A.13.IP:4.5 - How far can you go without knowing the aim?

Put each remaining account in the proposed circumstances, not just the old ones. Include different responses where the agent could choose either way. A prediction is settled within the supported possibilities if at least one fits and all imply it. A common forecast need not identify the policy elsewhere, still less an intention. If the accounts predict different responses, can you [act on terms that work with any of them](../06-cluster-a-iv-a---signature-stack-boundary-discipline/05-a-6-co---design-cooperation-between-autonomous-agents.md#a6co42---establish-both-sides-of-the-exchange)? Otherwise seek a discriminating observation, arrange a fallback or ask the agent for an undertaking.

If the aim itself matters, report which alternatives remain and what evidence would distinguish them. Repeated conduct is no declaration of intent. Establish [any commitment or duty](../05-part-a---kernel-architecture-cluster/16-a-2-8---u-commitment-individual-duties-to-act-or-refrain.md#a2842---when-the-relation-obtains) on its own grounds. An answer obtained now can create a new undertaking without establishing the earlier motive.

### A.13.IP:5 - Archetypal Grounding

#### A.13.IP:5.1 - Why did the transporter take the detour?

A transporter always takes the longer route. It avoids a rough stretch and ends near the charging point for the next run. The apparent preference for a smooth ride might also reflect the next assignment. Was the short route open to this vehicle? Did the planner know? A closure reported only to the planner could explain the entire record.

Suppose both routes were known to be open. Under either proposed rule the detour is still predicted for the same next run. To separate the rules, look for a run on which charging afterwards is unnecessary and the same load still benefits from a smooth ride. The charging rule alone now favours the shorter route if travel costs matter. The other rule still favours the detour if avoiding rough travel is worth that cost. A dispatch override could make the recorded routes identical again. Examine the planner’s proposal before the override. None of these observations establishes a promise to protect a load.

#### A.13.IP:5.2 - What does a choice of editions reveal?

An editor values one additional verified source at an unknown number w of minutes of extra work. Suppose these are the only differences that matter and the editor minimises total time less w times the number of verified sources. The editor chose an edition with one extra source at two extra minutes, then used the quicker edition when the extra source would have cost five minutes. Suppose both alternatives were considered each time. Allowing ties, 2 ≤ w ≤ 5. In a new choice with the same valuation and both options considered, an extra source costing one minute will be taken. At three minutes either choice is possible.

Now learn that the five-minute option was neither shown nor otherwise considered. The upper bound disappears. The one-minute prediction stands, but at six minutes either edition could now be chosen. Look for a comparison in which both editions really did compete under that same valuation. Choosing the quicker one when the extra source costs five minutes would rule out paying six. Taking the extra source at seven would imply taking it at six. A choice at six itself could be a tie.

### A.13.IP:6 - Bias-Annotation

A successful prediction can come from a mistaken account of what the agent knew. Look for a change in opportunity, not just more instances of the same response.

### A.13.IP:7 - Conformance Checklist

* Which alternatives were open to the agent? Which did it actually consider, and what consequences could it anticipate then? Keep competing accounts where the record leaves this open.
* What other rules, constraints or aims could generate the record, including how it was selected?
* What can still be predicted, and which difference would call for another observation or arrangement?

### A.13.IP:8 - Common Anti-Patterns and How to Avoid Them

**Mistake: infer an aim from the achieved result.** Recover the choice, the anticipated effects and any intervention between choice and result.

**Mistake: explain every departure by a change of mind.** First test the same policy on what the agent could then see and do.

### A.13.IP:9 - Consequences

You may be able to make a useful offer without knowing what motivates the recipient. An explanation that fits previous work can fail when an option appears for the first time.

### A.13.IP:10 - Rationale

Planning takes possible ends and available means to actions. Working backwards can give several combinations of ends and means. Their agreement about one action does not require agreement about the next.

### A.13.IP:11 - SoTA-Echoing

[Burgess, *Quantitative Promise Theory*, §§I and III.M–O](https://arxiv.org/html/2606.08552v1) asks what one can infer in the absence of a declared promise. We use the question without treating a fitted pattern of behaviour as evidence of a declaration. [Baker, Saxe and Tenenbaum, Fig. 1b and (1)](https://web.mit.edu/9.s915/www/classes/cognition2009.pdf#page=5) work back from actions to possible goals under probabilistic planning in a given environment. If the agent’s understanding of that environment is uncertain, it too needs grounds.

[Jabbari et al., known constraints](https://proceedings.neurips.cc/paper/2016/file/ca8155f4d27f205953f9d3d7974bdd70-Paper.pdf#page=8), use inequalities from optimal choices to constrain a linear objective. Section 4.3 needs the comparisons, not their assumptions for bounding prediction mistakes. [Ng, Harada and Russell, Theorem 1](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf) give the potential transformation used here with the sign of the potential reversed. [Xi-Ren Cao and Xianping Guo](https://doi.org/10.1109/TAC.2007.894520) show how observed rewards can inform choices when the agent cannot see the whole situation. Hence the check on information in §4.3.

[Cao, Cohen and Szpruch, Theorems 1–2](https://arxiv.org/pdf/2106.03498#page=6) show how even a full policy can leave rewards undetermined and under what conditions two settings identify a common reward up to a constant in an entropy-regularised model. [Skalse and Abate](https://arxiv.org/abs/2411.15951) examine what survives an incorrect account of how rewards affect behaviour. A good fit alone does not justify that account.

### A.13.IP:12 - Relations

[C.28.CM](../09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm43---propose-mechanisms-and-serious-alternatives) helps build alternative explanations. [MMP.16](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp164---solution) designs observations to distinguish models. [A.6.CO.RE](../06-cluster-a-iv-a---signature-stack-boundary-discipline/10-a-6-co-re---decide-what-to-rely-on-and-what-to-check.md#a6core4---solution) asks how much to rely on another contribution, allowing for the effect of that reliance.

### A.13.IP:End
