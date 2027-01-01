## MMP.8 - Formulate Information-Dependent Choices Mathematically

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.8:1 - Problem frame

Use this pattern when a mathematical problem mixes quantities you may choose with quantities you do not control, or when a proposed solution depends on information that arrives too late. A solver can find a configuration for each possible circumstance while leaving you unable to select one in advance. A simulation can show a successful continuation because it chose an environmental value that the acting system cannot choose.

Start with the result the working arrangement must achieve. When the choice is yours to model, identify the participants who can act, the choices available to each, and what each can know in time. A proposal for one action can then be checked directly. For a proposed rule, check whether its prescribed choice can be made from the information available at the time. The rule may assign different actions in circumstances the chooser cannot distinguish. For one chooser who must guarantee success in every case, find which actions work in all circumstances compatible with each possible report. Check that one allowed rule can make these choices together (§4.4). For a probability or expected-loss requirement, evaluate the outcomes of a rule using the timely information and any permitted randomization under that criterion. For joint action, establish that the participants’ own choices can produce the required result together. A conflict can require a different policy, information or decision time. A rule that already meets the requirement can be used as it stands.

The result is a mathematical formulation of the available choices and the requirement they must satisfy, including their dependence on information. It can establish a feasible fixed choice, a policy, a counterexample to the proposal or the missing contribution. This is a general modeling method for design, prediction and control questions. Use it to formulate the question before selecting a solver or a control algorithm.

The finite examples need elementary sets, inequalities and the meanings of 'there exists' and 'for every'. More demanding cases can require optimization, stochastic processes or control theory. If the answer condition and available information are already correctly formulated, use C.29.2 or the applicable computational method to obtain the result.

### MMP.8:2 - Problem

A mathematical unknown can represent a decision, an unobserved state, an external input or a quantity constrained by other relations. Treating every unknown as a free decision lets the solution change the problem's circumstances to make the requested result possible.

Timing introduces another error. A family of solutions indexed by the true circumstance can be mathematically valid while requiring an observation that the acting system never receives. Separately optimizing every future case then grants foresight that the described method lacks.

Which quantities can be chosen, on what information, and what result must the choice achieve? The quantifiers in the formulation must express those dependencies.

### MMP.8:3 - Forces

| Choice | Consequence |
| --- | --- |
| One decision or an adaptive rule | An adaptive rule can use later observations but needs a realizable way to receive and act on them. |
| Possible success or required success | A successful case can support possibility while leaving a guarantee unresolved. |
| Unknown state and random state | An uncertainty set permits several values; probabilities require an additional model. |
| Strong requirement and useful feasibility | A guarantee across an oversized circumstance set can reject useful choices; changing the set changes the claim. |
| Mathematical existence and an obtainable rule | A policy's existence can matter before an affordable construction is known. |

### MMP.8:4 - Solution

*Who can choose what, on which information? What else can happen? What do we have to secure in each circumstance? What may we average? Can one rule meet all the requirements? If it fails, which change would help?*

Separate choices from circumstances, express the relations that must hold and state what information each chooser may use. Construct the policy or establish the requested consequence for the range in the commission. A pair of circumstances that requires conflicting responses can reveal a failure. A common permitted action or a general argument can settle the question directly.

#### MMP.8:4.1 - Name choices, circumstances and consequences

Start from the question in the work. Trace the consequences of a successful and a failed response for each participant. Find out whose losses could be offset by gains elsewhere and which outcomes matter in their own right. Check separately what was promised to each participant. Trace the result sought back to an input or operation that could affect it. Check the instructions or ask the performer which settings they can actually change by the deadline. Distinguish other participants’ choices from environmental conditions and consequences. Let a denote the choice and w the circumstance. Give both their domains and meanings. A choice can be an arrangement, an input, a rule for later actions or another object the work can construct.

Use the subject relations to connect them to a result. For a deterministic model, a consequence may be written y=f(a,w). An implicit relation R(a,w,y) can retain several possible consequences. Additional unknowns can describe forces, flows, internal states or other quantities jointly constrained by the model. Acausal equations can constrain these quantities without making them free controls.

State what the question requires of the result. For a required action, check that at least one outcome exists under each circumstance where it must work. A missing outcome calls for checking the model or rejecting the action. If the question asks whether every permitted behavior meets a condition, a solver's ability to find one favorable y does not settle it. If the work can select among the permitted consequences, represent the mechanism that gives it that choice. A.3.3.TR supplies the relevant state-change or interaction rule.

#### MMP.8:4.2 - Recover the order and availability of information

For each decision, trace the observation from its source to the chooser. Compare the time of receipt and interpretation with the times at which action is still possible. Include missing or late reports among the possibilities when the decision cannot wait. Express the available observation as h(w) when it is a deterministic description of the circumstance. It may reveal only part of w. For a guarantee with a noisy observation, the possible observations at each w may suffice. If risk, expectation or another probability is required, use the relevant conditional law or enough bounds on it to decide the question. An unknown fixed w can index a family P_w of observation laws without having a probability distribution itself. A population average refers to a joint distribution of circumstances and records. Determine which features of that distribution can change the answer. If the conditional risk is at most the same bound in every admitted circumstance, any population average of those risks satisfies the bound too. To claim that protection for every mixture including populations concentrated on a single circumstance, test each circumstance separately (§5.2). MMP.7 constructs the recording law when it is needed.

A deterministic policy pi selects an action from the information available: `a=pi(h(w))`. Two circumstances with the same h(w) must therefore receive the same action. Under a randomized policy based on that information alone they receive the same distribution of actions. This uses MATH.2's condition that an answer remains constant on cases identified by a description. Here the observation determines those groups. The information restriction is often called nonanticipativity: the policy does not use distinctions the decision-maker has yet to observe.

If different participants control parts of the action, first identify the decisions you may prescribe. For those decisions choose a policy for each participant using the observations that participant can receive in time. For two such decisions with local reports h1(w) and h2(w), the joint action has the form (p1(h1(w)), p2(h2(w))) unless timely coordination gives them more information. An action selected from both reports may be possible for a coordinator and impossible for the two local choosers. Which choices must remain open to the same participant or to another? Check that each promised option remains available. Where success is due for any permitted choice, keep the policies fixed and follow every permitted combination. A response can depend only on what the responder can learn about the choice in time.

For repeated interaction, use the observation history available at each decision. A policy may remember earlier observations or actions. Omitting that memory is a substantive model choice. Global termination is unnecessary when the question concerns a continuing response; specify the response or progress condition that matters under the admitted inputs.

If an earlier action changes what can be observed, make h depend on that action and describe the cost and timing of observation. If action also changes the circumstance distribution or evolution, include that relation. C.28 supplies the causal-use question and the policy's permitted pre-action information; C.28.MR constructs the mechanism replacement. A changed distribution cannot be inferred from a favorable selection of historical cases alone.

#### MMP.8:4.3 - State the required quantifiers and performance criterion

For a deterministic success condition G(a,w), these are different questions:

| Working question | Mathematical statement |
| --- | --- |
| Is there some successful combination? | There exist a and w with G(a,w). |
| Does every circumstance have a successful action, if it were known? | For every w, there exists a with G(a,w). |
| Can one action be selected now that succeeds throughout the admitted circumstances? | There exists a such that, for every w, G(a,w). |
| Can an observation-dependent rule succeed throughout those circumstances? | There exists an allowed policy pi such that, for every w, G(pi(h(w)),w). |

Check what was asked or promised. To assess feasibility with the circumstance known, allow the action to vary with it. For a promise made in advance, find out when the action becomes binding and which reports can still reach the chooser by then. Use the first two rows to investigate possibilities or limits even if you cannot justify either of the guarantees in the last two. A stronger claim can require a different action or information source.

When the receiving use permits failures with a stated probability, name the event and the randomness over which that probability is calculated. For unknown fixed w and random observation O, the question may require `P_w(failure of pi(O)) <= epsilon` for every admitted w. If w itself is modeled as random and the question concerns performance averaged over circumstances, the average is taken over w and O together. If the available conditional results already establish the requested value or bound for every admissible mixture, use them. Otherwise obtain the features of the joint law, such as mixture weights, that affect that answer. An expected cost needs the same choice of what is averaged. Listing possible circumstances specifies neither their probabilities nor the objective. Feasibility, expected performance, tail risk and worst-case performance are alternative questions with different consequences. Use the common choice and characterization methods to decide which matters to the work.

Preserve dependence within the circumstance set. Independently combining several ranges can create impossible circumstances and overstate a requirement. Conversely, excluding an inconvenient circumstance changes the range of the conclusion and needs a subject reason or an agreed narrower use.

#### MMP.8:4.4 - Construct or refute a usable choice

For each circumstance w, let A(w) contain the feasible actions meeting the requirement. For a guaranteed result in R, keep a only if some y satisfies R(a,w,y) and all such y meet the goal. For a fixed robust choice, seek an action in the intersection of A(w) over the admitted circumstances. An empty intersection refutes that fixed-choice requirement.

For an observation-dependent guarantee, group circumstances by the observation they produce. For each obtainable observation o, intersect A(w) over the circumstances with h(w)=o. An action in this intersection works throughout that observationally indistinguishable group. For a prescription in a finite problem with no constraints linking the choices, pick one action from each intersection. If the chooser must retain particular actions and success is due whichever they take, each must belong to the intersection for that observation. Solve linked choices together. One empty intersection proves that this observation cannot support the required policy. This construction assumes that the chooser sees the observation defining the group and can carry out the action. For several local choosers, prescriptions for different joint reports must agree in each prescribed component wherever its owner receives the same local report.

For a noisy observation and an all-cases guarantee, construct the pairs (w,o) from the realizations the observation mechanism admits. An admitted error can have probability zero. Keep its consequences in a guarantee covering every permitted occurrence (§5.1). An almost-sure requirement allows a set of failures of probability zero under the specified law.

For a received report o, first check that at least one circumstance is compatible with it. If none is compatible, return the conflict between the report and the observation model under C.16.IR:4.4. A universal statement over an empty set supplies no guarantee for the situation that produced the report. For a guarantee covering every admitted outcome, intersect A(w) over all members of the nonempty compatible set. For a probability-of-success requirement, use the conditional family or joint law chosen in §4.3. The set of allowed pairs alone supplies no probability weights.

**Can we keep a promise to each participant and improve the average?** Suppose a finite set of circumstances, reports and actions, with one decision based only on the report. Try a rule. Hold one circumstance fixed. Consider each report it could generate. Multiply the probability of that report in that circumstance by the chance of success there under the prescribed response. Sum over those reports. Check the required minimum for that circumstance. Use the same rule throughout. A response to one report contributes to every circumstance that can generate it.

With fixed instructions, try one action per report. Where an independent draw is permitted, use a distribution of actions for each report and weight their success probabilities by their shares of the draw. Require the same distribution wherever that report is received. If the aim is also to maximize average success, weight each circumstance by its probability and compare the resulting averages across qualifying rules. To find out whether a distinction in the report is needed, repeat with the same response required wherever the distinction is lost ([C.11 §4.2.2](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c11422---probe-worthiness-rule)).

**How can we find the best draw with two possible circumstances?** Suppose each calls for its own action and only that action succeeds. Both actions are always available. Use a finite set of reports with known probabilities `u` in the first circumstance and `v` in the second. For each report let `x` be the probability of choosing the first action. Assume we can set each probability independently anywhere from 0 to 1 and the draw affects only this choice. To secure chances of success of at least `a` and `b` respectively, we need

$$
\sum u x \geq a, \qquad \sum v x \leq 1-b.
$$

The first sum is success in the first circumstance. The second is failure in the second. How much of that failure allowance should we spend? Take all gains with `v = 0` first. For positive `v`, increase each `x` from 0 to 1 in decreasing order of `u/v`, breaking ties arbitrarily. Stop at the allowance, using a fraction of the last report if needed. This gives the largest possible first sum. If it falls short of `a`, the promises are incompatible.

Why this order? At any fixed expenditure, moving a share of the allowance from a lower ratio to a higher one raises the first sum. Fill the highest ratio first by such transfers, then the next. Equal ratios allow the same transfers without loss. So at every expenditure the ordered construction gives at least as much success in the first circumstance as any rival, with exactly the same success in the second.

To maximize average success, keep the part of this construction satisfying both promises. Weight the two success rates by the frequencies of the circumstances. Between successive full reports, both rates and their weighted average vary linearly with the expenditure. Compare the average at the two ends of the feasible range and at every change of report in between. If the draw is restricted, return to the permitted rules. Rounding the fractions can break a promise (§5.2).

For infinite spaces or long-running interaction, these relations still specify the question, but a usable policy requires the corresponding mathematical and computational construction. A pointwise existence argument does not automatically provide an effective rule. C.29.2 addresses that obtaining work; the present method retains the information restrictions in what it asks the computation to produce.

To refute a given policy’s guarantee for every allowed outcome, show either that the required action cannot be performed or that an allowed outcome violates the requirement. If the work needs control over which outcome occurs, establish the selection mechanism or keep the conclusion conditional.

#### MMP.8:4.5 - Interpret the result and change the working method

Return the action, policy or obstruction to the original requirement. Trace a case or changed condition when its interpretation remains in doubt. A proof covering the permitted information and actions can settle the original order directly. If a planned response depends on a distinction absent from the available observation, revise the observation, defer the decision, choose a more tolerant action or change the stated goal with the responsible party.

Compare these options by what they change and cost. A more informative observation can enlarge the feasible policy set, but it may arrive too late or cost more than a sufficient fixed choice. C.11.DUA supplies that comparison. An infeasible guarantee can still leave a useful bounded, conditional or risk-qualified proposal.

For a working-method change, explain who or what supplies the observation, what result it provides, when it becomes available and what the receiving action does with it. B.1.5.CM constructs the proposed Method whole; C.32.MWA.PP connects its execution with the available performers and provision. These connections show how the participants can obtain the observation and act on it.

### MMP.8:5 - Archetypal Grounding

#### MMP.8:5.1 - Choose a preload before or after learning an external load

An ideal static arrangement has a downward load w, an adjustable upward preload a and a residual y=w-a. A later use requires `abs(y)<=1/4`. The load is either 1 or 2, and a can be any value from 0 to 2. The relation is a supplied illustrative mechanical model; use it here to formulate the choice and the information available before it.

If w=1, acceptable choices form `[3/4,5/4]`; if w=2, they form `[7/4,2]` after the actuator limit is applied. Both sets are nonempty, so each known load has a feasible choice. Their intersection is empty. No one preload chosen before distinguishing the loads can meet the requirement for both.

Suppose a reading available before adjustment reports which of the two loads is present. The policy `a=w` then meets the requirement. A reading received only after the preload is locked cannot support that policy at the relevant decision.

Now the tolerance is relaxed to 3/5. The acceptable intervals overlap from 7/5 to 8/5, so `a=3/2` works before any reading. Additional measurement is unnecessary for this revised requirement.

**Can we ignore an error of probability zero?** Keep the relaxed tolerance. Let the reading be `O=w+E`, with E uniform on [−1,1] and both endpoints admitted. Suppose the controller sets the preload to 2 on a reading of 0 and to 3/2 otherwise. For load 1 and error −1 the residual is −1. That failure has probability zero. For load 2 the reading cannot be 0. The rule succeeds almost surely for each load but fails the requirement covering every admitted error (§4.4). Keeping 3/2 even on a reading of 0 restores the guarantee.

#### MMP.8:5.2 - Decide which participant gets a scarce resource

Two work requests, L and R, may need the only available resource. Exactly one needs it. Allocation succeeds when the resource goes to that request. The instruction must choose L or R deterministically from one report received before allocation.

With no distinguishing report, there are two constant instructions: always allocate to L or always allocate to R. Each fails in one circumstance. A truthful timely report permits an instruction that follows it and succeeds in both. A report arriving after allocation cannot supply that choice.

Now the timely report is noisy. The observing procedure independently chooses one of two channels with equal probability, then sends its L/R report without naming the channel. The model supplies these conditional reporting probabilities; the remaining probability in each row produces the opposite report:

| Channel | Actual request needing the resource | Probability of a correct report |
| --- | --- | ---: |
| 1 | L | 0.9 |
| 1 | R | 0.5 |
| 2 | L | 0.7 |
| 2 | R | 0.9 |

Use MMP.7 to remove the unrecorded channel by summing over it. For fixed circumstance L, `P(report L)=0.5*0.9+0.5*0.7=0.8`. For fixed R, `P(report R)=0.5*0.5+0.5*0.9=0.7`. These conditional probabilities require no assumption about how often L or R needs the resource.

There are four deterministic instructions from one two-valued report:

| Instruction | Success probability in fixed L | Success probability in fixed R |
| --- | ---: | ---: |
| Always allocate to L | 1 | 0 |
| Always allocate to R | 0 | 1 |
| Follow the report | 0.8 | 0.7 |
| Choose opposite to the report | 0.2 | 0.3 |

Suppose we ask for at least a 0.65 chance of successful allocation both when L needs the resource and when R needs it. Following the report achieves this. None of these instructions gives a zero-failure guarantee. The conditional laws are sufficient to make both statements while the circumstance remains unknown and fixed.

Change the question to average success in a stream of requests modeled as L with probability 0.95 and R with probability 0.05, retaining the channel procedure. Following the report gives `0.95*0.8+0.05*0.7=0.795`. Always allocating to L gives 0.95; always allocating to R gives 0.05, and choosing opposite to the report gives 0.205. The instruction with greatest average success among the four is now always L. It still fails in fixed R.

Before adopting an instruction, check whether a gain on frequent requests can offset a loss on rare ones. Look for a separate promise to each recipient before choosing by the average.

**How high can average success be if the dispatcher promises each side at least a 0.65 chance of receiving the resource when that side needs it?** Of the four instructions, only following the report meets the minimum for each request. Its average of 0.795 is then the best we can do with a deterministic instruction on this report. Could we withhold the report and let the dispatcher draw lots? Let `p` be the chance of choosing L with no information about which request needs the resource. We would need both `p ≥ 0.65` and `1 − p ≥ 0.65`. Even this extra freedom cannot meet the promises without some information. The report can thus make service on the agreed terms possible even when it adds nothing to the best average attainable without those terms.

Either report can arise when L needs the resource and also when R needs it. Neither report leaves an action that is certain to work. The promise concerns the chance in each circumstance over the reports it generates (§4.4).

**What could the dispatcher gain by drawing after the report?** Permit an independent draw while keeping the same reporting procedure. For a report of L the two probabilities in §4.4 are `u = 0.8` and `v = 0.3`. For a report of R they are 0.2 and 0.7. Give L priority on reports of L first, since `0.8/0.3 > 0.2/0.7`. Always serving L on that report uses 0.3 of the 0.35 failure allowance in circumstance R. This leaves 0.05. On a report of R, serve L with probability `0.05/0.7 = 1/14` and R otherwise.

Why spend the rest? For each increase in the chance of choosing L on a report of R, the average changes at the rate `0.95 × 0.2 − 0.05 × 0.7 = 0.155`. It increases on reports of L as well. The best permitted rule therefore uses the full allowance. It gives L a success probability of `0.8 + 0.2/14 = 57/70` and R exactly 0.65. Average success rises from 0.795 to about 0.8061. If only the average mattered, both increases would still pay and the dispatcher would always choose L.

For guaranteed success, seek a way to obtain a truthful report in time. If the job allows both requests to be served, consider providing enough resource for both. Compare the cost of those changes with the consequences of accepting a mistaken allocation, using C.11.DUA. A changed channel, recorded channel identity or permission to randomize the instruction changes the information or choice set; formulate the revised question accordingly.

#### MMP.8:5.3 - Find a strategy, rather than an answer chosen with future knowledge

A program repeatedly receives a bit b and emits a bit a. The task is to match the input on every round. If receipt precedes emission, the rule `a=b` works on every round. If emission must precede receipt, each possible future bit has a matching answer, but no deterministic rule using only the earlier history can guarantee a match against every admitted next bit.

To see the failure, hold the earlier history fixed. The rule chooses either 0 or 1. Both next input bits are still admitted, including the opposite one. That continuation refutes the guarantee for this history. Inspecting more successful traces cannot remove it.

Now ask how often the bits match if successive inputs are independent fair bits and the program has no advance information about the next one. Any earlier choice then matches with probability 1/2 in one round, including a randomized earlier choice independent of the next bit. If the next bit remains fair given the full past and the current choice at each round, even after every earlier match, the chance of matching all N is `2^(-N)` by multiplying those conditional chances. These probabilistic claims use the new input assumption. They do not establish success against every input stream.

This is a continuing computational interaction. The same timing constraint applies to a team or controller: a response can use only information available before it acts.

### MMP.8:6 - Bias-Annotation

Optimization tools encourage viewing every variable they can assign as an available choice. Recover the subject meaning of each unknown before interpreting a solution. A second bias is to make robustness the default goal. State the receiving requirement first; a conditional answer or an explicitly accepted risk may be more useful than an infeasible all-circumstances guarantee.

### MMP.8:7 - Conformance Checklist

- Are choices, circumstances and consequences distinguished by what the acting system can change?
- Is each decision assigned to a participant who can take it using the information available there in time? Where choices are distributed, do the local rules work together under the allowed combinations?
- Do the quantifiers express the intended possibility, guarantee, policy or probabilistic question?
- Are dependent circumstances and remaining possible outcomes preserved in the formulation?
- Does a witness, empty intersection, policy or bound have the claimed meaning?
- Does the result answer the question about the choice, support the requested action or change of method, or identify what is still missing?

### MMP.8:8 - Common Anti-Patterns and How to Avoid Them

| Failure in this work | Repair |
| --- | --- |
| A solver picks a favourable circumstance and treats it as the performer’s choice. | Trace what the performer can change by the deadline. One favourable circumstance may settle possibility. For a guarantee, cover every circumstance in scope. For a risk limit, identify the event and which uncertainties the probability covers (§§4.1–4.3). |
| A separately optimal action for every future is presented as one available strategy. | For each chooser, group histories by what that chooser can tell in time. Use one choice per group for a deterministic rule. For a randomised rule, use the same distribution within each group and only draws the choosers can actually use or share. Test the resulting choices together under the promised criterion (§§4.2–4.4). |
| A favourable outcome or an empty set of outcomes passes for guaranteed performance. | Establish feasibility and check the goal over all allowed outcomes. |
| A larger uncertainty set is called safer without examining its subject meaning or cost. | Check which circumstances can occur together. Trace the effects of a failure in each case and check what protection the work calls for and which cases any agreement covers. |
| The team insists on a better observation just to choose an action even though one action already works in every case. | Use the common action if it suffices. Meet any separate observation requirement. Weigh what an optional observation could add against its cost. |

### MMP.8:9 - Consequences

The formulation prevents computation from supplying unavailable control or foresight. It can expose a useful change to observation, timing or the requirement before optimization begins. It can also be harder to solve than its scenario-wise surrogate; that extra difficulty reflects the work’s requirement.

### MMP.8:10 - Architectural Rationale

Quantifier order and permitted dependence express different aspects of the working problem. 'For each circumstance there is an action' concerns a family of possible solutions. An executable policy also needs a way to select its action from obtainable information. For a finite deterministic rule, try one response per distinguishable report for each decision the rule may settle. Keep the response fixed wherever its performer has the same information. Who must remain free to choose? Check that they can still exercise each promised option, even if they made the preparation themselves. For a guarantee, test the combined responses in every admitted circumstance and for every combination of those choices the promise covers (§4.4). If randomisation is permitted, establish which draws the participants can use and how they affect the required probabilities.

This mathematical formulation can describe physical adjustment, resource allocation or computational interaction. Its source premises and available actions differ across those practices. The method keeps those differences explicit while reusing the same reasoning about choices and information. It complements FPF's continuation and computation methods by constructing the mathematical answer condition they consume.

### MMP.8:11 - SoTA-Echoing

[Boyd and Vandenberghe, Convex Optimization, section 4.1](https://www.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), distinguish the feasible set from the objective and transformations of a problem. Adopt that separation in :4.1 and :4.3. The present finite constructions do not require convexity; the book's convex solution guarantees apply only under their conditions.

[Ben-Tal, Goryashko, Guslitzer and Nemirovski, Adjustable robust solutions of uncertain linear programs (2004)](https://doi.org/10.1007/s10107-003-0454-y), develop adjustable decisions alongside choices fixed before uncertainty is revealed. Use this distinction when formulating information-dependent choices. Their tractability results concern restricted adjustable decisions under the paper’s assumptions. They do not extend to unrestricted policies in general.

[Duchi, Optimization with uncertain data (2018), sections 1 and 6](https://web.stanford.edu/class/ee364b/lectures/robust_notes.pdf), compares uncertainty-set requirements with probabilistic ones and makes choosing the uncertainty set a modeling question. Adopt that choice explicitly; no worst-case objective is imposed by this pattern.

[Vayanos, Georghiou and Yu, Robust Optimization with Decision-Dependent Information Discovery, version 3 (2022)](https://arxiv.org/abs/2004.08490v3), treats actions that affect when uncertainty can be observed. Carry that extension into :4.2 and the return to method design. Its algorithms address the robust optimization problems studied there.

The interval, allocation and bit-response examples are constructed demonstrations of the method under their stated assumptions.

### MMP.8:12 - Relations

B.5.FM and C.29 connect the work's question to its mathematical formulation. A.22.CGUS exposes allowed continuations; A.3.3.TR constructs the behavior relation. MMP.7 supplies a missing observation law for probabilistic uses. MATH.2 explains the identification of cases that preserve a requested answer; here grouping by available information determines which actions a policy can distinguish. C.29.2 obtains a computation for the formulated question and C.29.3 examines realization. C.28 governs causal claims when acting changes the represented world. B.1.5.CM uses the result to construct the composition of observing, deciding and acting Methods; C.32.MWA.PP compares the needed contributions, timing and provision.

MMP.8.SD refines this formulation for continuing decisions. It constructs a decision-sufficient state or belief, transitions and observations, and the relation between a present choice and its later consequences. Use that refinement when the one-step formulation leaves a consequential continuation unresolved.

### MMP.8:End
