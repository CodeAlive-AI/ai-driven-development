## CMP.7 - Construct a Learner from Examples and Feedback

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.7:1 - Problem frame

**Use this when** the receiver needs a procedure that can turn specified kinds of examples or feedback into a rule for further cases. Design it from the intended use, the permitted evidence and how the learner will obtain that evidence. To fit a rule now, use the actual available examples or feedback. An existing procedure may need revision for a different target, kind of feedback or resource limit.

The situation occurs when learning a classifier, estimating a response, constructing a surrogate, discovering a program or updating a policy. The output may be a symbolic rule, a function represented by weights, a distribution or a retained set of candidate rules. Its required form follows from the intended use.

A receiver commissioning a learning procedure needs its inputs, selection or update operations, and grounds for what they produce under the stated conditions. When a trained rule is due, deliver a rule that fits the agreed inputs, restrictions and use. Use a suitable existing fit where the terms allow it. Carry out the specified training when a new run is commissioned or the required fit is still missing. The necessary mathematics depends on the selected rule family and how candidate rules will be compared. Probabilistic guarantees require the corresponding additional probability model.

Use an existing rule directly when it already serves the purpose. Use an established learner when its inputs, target, restrictions and costs fit. This pattern is needed when those choices or their connection to further use must be constructed or revised. Explaining a learned rule and teaching a person to apply it are distinct tasks, supplied by the explanation and development methods when required.

### CMP.7:2 - Problem

How can a computation turn examples and feedback into a useful rule for further cases, with a clear distinction between fitting the observed examples, obtaining the rule affordably and justifying its further use?

Many rules can agree on the available examples and disagree elsewhere. Faster optimization can obtain one of them more accurately while leaving that disagreement unresolved.

### CMP.7:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Expressive rules and learnability | A large rule family can represent more targets while requiring more information or search. |
| Available feedback and target use | Recorded labels or rewards may differ from the response the recipient needs. |
| Fit and generalization | Low loss on used examples leaves questions about unseen cases and changed conditions. |
| Statistical and computational efficiency | A class can be learnable in principle while obtaining its selected rule remains unaffordable. |
| Stability and adaptation | Retaining past information helps under stable conditions but can obstruct a changed target. |
| Point prediction and retained ambiguity | One chosen answer is convenient; unresolved alternatives can matter to the next action. |

### CMP.7:4 - Solution

**State the further use → identify available feedback → restrict the rule family → construct selection or update → establish what the procedure delivers → fit, apply or revise the rule as the receiving work requires.**

#### CMP.7:4.1 - State what a further application must obtain

If the task specifies what the learned rule should produce, identify the output and how it will be assessed. To choose a target for a practical use, work back from what the recipient wants to accomplish. Find a step that depends on information still missing, a solution to be devised or an action still to be chosen. For a prediction, vary an unknown quantity or event on which that step depends. See what the recipient could do or establish differently if they knew it in time. Try different prediction errors. For a rule that proposes a solution or selects an action, vary what it proposes or does and trace the consequences through the task. Where timing matters, try a late reply as well. Trace who would gain or lose and use those consequences to propose a measure of performance. Compare outcomes that score equally and ones the measure ranks differently. Would that treatment preserve what matters to those affected? Use their stated priorities. Consult them about unresolved differences or for any agreement required. Describe the inputs available to the rule when it must respond. Include the region, population, time or interaction conditions when they affect the interpretation of an input or a response. Predicting an observed label, estimating a latent property and predicting the consequence of an intervention answer different questions.

Separate the learning algorithm from the learned rule. In a batch setting, write `A(S)=h_S`: algorithm A consumes the examples S and returns rule `h_S`. A later application computes `h_S(x)` on a new input x. In an online setting, the learner also carries state and updates it as feedback arrives. The cost of obtaining a rule and the cost of applying it may favor different constructions.

Distinguish supplying one rule or several alternatives from supplying what a rule produces. Does the recipient need a prediction, an account of uncertainty, proposed solutions or a choice of action? The output type changes what the learner must retain. A rule can be useful under a qualified assumption without an unconditional guarantee over all possible inputs.

#### CMP.7:4.2 - Recover the examples and feedback actually available

Identify the supplied inputs, labels, rewards, demonstrations or other observations and how they were obtained. For missing labels, delayed feedback, selection effects or dependence between examples, state what the learning procedure can observe. Distinguish the information available when the rule must respond from feedback that can inform only later responses. If a probability model of the records is needed, use one that fits their actual selection and recording, or use MMP.7 to build it.

Choose the feedback regime before deriving the update. In supervised learning, the supplied target response can evaluate a candidate prediction directly. In bandit feedback, only the consequence of a chosen action is observed; an update requiring all unchosen consequences is unavailable. A self-produced label remains the output of another rule and can propagate its errors. When another model tries to reconstruct internal responses, which input and component does each position refer to after a change of order? Keep missing observations distinct from measured zeros (§4.9).

State which conditions are fixed during the learning claim. Independent examples from one distribution, an arbitrary sequence generated by one stable target rule, and a changing target support different arguments. Data rows alone do not supply any of these assumptions.

#### CMP.7:4.3 - Construct the rule family and inductive restriction

Which inputs ought to give the same response? Vary a feature that the subject account says is irrelevant. Try leaving it out of the rule. Could the remaining inputs then coincide where the required responses differ? Try combinations of omissions too. To build a first family on finitely many distinguishable inputs, give each group one entry for the response. Leave open the entries you want feedback to settle. Carry any conditions relating entries across the whole table. If there are too many entries or you must handle new inputs, look for a relation you can apply across inputs (MMP.11). Choose a family H of candidate rules and a representation in which they can be compared or updated. It may contain thresholds, programs, trees, parameterized functions or another suitable construction. Give the operations needed to apply a rule and obtain its response.

The restriction expresses which unobserved continuations the learner will consider plausible. It can come from subject structure, invariances, a simplicity preference, regularization or a previously learned representation. State the basis and the limit of the restriction. Choosing a rule family is an inference commitment, not merely a software parameter.

MMP.11 can supply a subject-grounded function family. For a surrogate, state the source responses and input region that the learned rule must serve. This pattern supplies the algorithmic way of obtaining a member or a supported collection of members from examples. If no candidate can serve the target, improve the family or representation rather than trying to optimize within it indefinitely.

#### CMP.7:4.4 - Give an effective selection or update procedure

Choose how data and feedback change the candidate:

| Construction | Effective operation | Principal condition |
| --- | --- | --- |
| Select from a finite family | Evaluate each rule on the relevant examples and select by the stated criterion, with an explicit treatment of ties. | The family and evaluations must be affordable. |
| Retain consistent candidates | Remove rules contradicted by newly observed feedback; use or combine the survivors. | Every observed label used for elimination must agree with one fixed target rule in the initial family. |
| Optimize a parameterized criterion | Construct updates or search using CMP.6 or CMP.4, including initialization, constraint handling and stopping. | Optimization progress and the meaning of the learning criterion both need their stated conditions. |

For empirical risk minimization, a typical criterion is the average loss `L_S(h)=(1/n)*sum loss(h(x_i),y_i)`. Regularization or another restriction can change the criterion. An argmin expression specifies the desired rule; the learner needs a procedure for obtaining it, including what it does when the minimum is not obtained or several rules tie.

Look for shared work and useful ordering. For thresholds, sorting examples once can let successive threshold scores be updated from counts rather than reevaluated on the whole dataset. CMP.3 supplies sharing when its identity conditions hold. For a parameterized learner, compare the work of one update, the updates needed and the later cost of applying the result.

#### CMP.7:4.5 - Establish the learning result at the strength available

Distinguish three results:

1. **Obtaining:** the algorithm returns the stated rule or collection under its inputs and computational limits.
2. **Fit or update performance:** the returned rule achieves the stated empirical criterion, or the online procedure has the stated behavior on feedback.
3. **Further-use performance:** a bound, comparison, assumption or observation supports the response on the receiving cases.

Prove or check only the result needed for the use, with additional work selected through C.11.DUA. For example, a finite fixed H with a realizable target and independent examples from the receiving distribution permits a sample-based generalization argument. A finite online candidate family can instead support a mistake bound for an arbitrary sequence under a stable realizable target with the correction available before the next prediction. For binary labels, if a majority prediction is allowed, predict by majority among the survivors, using an agreed rule for ties. Discard the rules inconsistent with each true label as it arrives. A mistaken majority prediction then removes at least half the survivors. See §5.2 for the update, proof and effect of a delayed label. Independent sampling is unnecessary for that bound.

In a statistical argument, retain the class, loss range, dependence and selection conditions used by the theorem. Repeatedly choosing rules against the same assessment examples changes what that assessment supports. In a changed environment, all historical observations need not have the same relevance to the future query.

When available examples leave candidates disagreeing at a consequential input, return that ambiguity or choose a rule under an explicit selection basis. To seek a useful response, look for an input on which the surviving rules would predict differently. Could you obtain the answer before the prediction is due, and which disagreements would it settle (§5.1)? Compare its likely effect with the cost of asking, delaying or acting under the remaining uncertainty.

#### CMP.7:4.6 - Apply the result and revise the part that fails

For a decision on a new case, use a suitable existing output or, when a new prediction is needed, apply the learned rule to the specified inputs available by the prediction cutoff (§4.2). What does the output say about the target? Apply any governing rule for acting on it. To devise a response, follow the work to where the predicted condition could affect the recipient’s goal (§4.1). Check the operating instructions or ask the performer which inputs, resources or steps the recipient can still choose or change in time. Use what is known about the operation or evidence from comparable interventions to assess the consequences of each option. Compare them with one another and with the goal. Include continuing as planned when feasible. At each choice, group cases by what the decision maker can tell in time. For a guarantee, seek an action for each group that lets the work succeed throughout it. Follow the possible consequences together. If the next agent cannot tell which earlier choice was made, its response must work across those earlier choices too. For a limit on the chance of failure, assess the rule for choosing actions using probabilities or bounds for the circumstances the limit covers (MMP.8 §§4.1–4.4). Leave unsupported effects open.

A commission to design a learning procedure or establish a generalization guarantee can be answered before the future use, given sufficient grounds for its assumptions. A discrepancy can come from the rule family, data law, target definition, optimization, representation or application. Trace a disputed case from the input through the fitted rule to its use and any available feedback (MMP.14 §4). At which step would changing the data, target or operation account for the discrepancy? Check what more examples or further optimization could remedy before requesting either. Test the proposed repair against the required result.

If the target changes over time, which earlier observations still bear on it? Where possible, assess the same cases against the earlier and current targets. Try retaining comparable observations, limiting the time window or changing the weights. Justify what the retained data and any adaptation support for the new use (§4.5). C.11.DUA helps decide whether a discrepancy warrants more examples or a changed procedure; the common portfolio methods can retain several useful rules. This pattern constructs the learning operation used in that arrangement.

Return the learning procedure and its assumptions when the receiver will use it to fit a rule. If a trained rule was commissioned, deliver that rule with its application method, the conditions material to its use and the reason to revisit it.

#### CMP.7:4.7 - Train a primer for a fixed responder

Use this when a capable responder can produce worthwhile alternatives, yet direct requests repeatedly elicit similar answers. Keep a direct request and an adequate hand-written prompt as baselines. The adjustable component is a policy that writes an additional prompt, the *primer*. The original task and primer go to the fixed responder. Its response is what the recipient uses.

For a first policy, compare several usual responses. Find a recurring choice the task leaves open, such as which operation supplies a needed result. Try asking for a solution without that choice or for one that uses a different source of the same effect. Use only variations that leave the task open. During training, sample several primers per task and several responses to each primer. When the aim is to obtain many distinct usable alternatives, fix the number of responses per primer. Count distinct answers in each group after applying the stated tests of quality and novelty. Give this count to the primer that elicited the group. To choose among a finite set of primer policies, compare the mean counts on the same training tasks and reference collection. Retain a maximizing policy (§4.4). This rewards a primer only once for repeated versions of one accepted answer. Keep the responder fixed during the comparison.

**What does one recipient need in one delivery?** Assess the groups the service would deliver. You can use that same criterion in training or check how well a cheaper training measure predicts it. If several primers serve one request, pool the answers to that request before counting distinct usable ones. If the recipient needs at least two, compare the share of requests meeting that condition. A higher mean count can come entirely from extra answers on requests that already had enough. To train directly for the threshold, reward each successful delivery once. For a joint delivery, a comparison of primers needs to account for the answers the other primers already supply. For a pair of replies, count a success only when both qualify and they differ in the required respect. The frequencies of individual answers across requests can leave open which answers arrived together.

To compare actual performance, use available responses on held-out tasks if they support the comparison. Where evidence is missing and the comparison warrants it, or a new run is required, apply the trained primer policy and the same responder to held-out tasks. For comparison with direct generation and the adequate hand-written prompt, give each task the same reference collection and acceptance criteria. Keep responses that meet both the quality criterion and the required difference from that collection, then count the semantically distinct responses among those retained. Report quality losses that matter to the recipient. Use comparable sampling budgets. Count policy training, responder samples, scoring and both calls at use. If an adequate supplied primer still fails, examine the responder's capability. A search over prompt text through an API is another implementation with its own update and cost.

[Albalak et al.](https://arxiv.org/html/2611.11740v1) used a reference set fixed before training. A distance from that set can reward repeated discoveries made after it was frozen. For a claim about continuing novelty, retain a common comparable set of tasks and update each practice’s own history under a stated rule. At each observation, establish how many different responses meet both its quality and novelty criteria. Compare those results and their costs under the same task conditions. Distances from different histories express different comparisons. Use a shared reference as well when the judgement requires novelty relative to the same prior collection. The extra cost of two-stage generation can make direct generation preferable for the intended use.

#### CMP.7:4.8 - Generate with restricted topic knowledge and refine with a knowledgeable model

Use this when familiar answers dominate and there is a way to assess proposals that depart from them. Specify which knowledge is restricted in the generator and how to check the restriction. Retain its ability to express a coherent proposal. In [D’Ambrosio et al.](https://arxiv.org/html/2611.11725v1), filtering topic material during training and continued training that induces partial forgetting were distinct interventions. Delaying access to documents or asking a knowledgeable model to simulate unfamiliarity makes a different intervention. Keep a knowledgeable generator as a comparator.

Give a knowledgeable reviser the original task and proposal. Trace a difference from familiar proposals to what the new one could do or explain. Ask the reviser to retain the distinctive operation or idea and what it contributes while correcting errors and supplying missing premises. For each restriction the reviser adds, trace it to the task, show why the proposed design depends on it or mark it as a new proposal. Keep both versions. Judge originality, fitness and feasibility separately. Revisit generation for an incoherent proposal and revision for a lost idea. A replacement can start a new branch. Compare the whole arrangement with direct expert generation and with knowledgeable generation at matched revision and assessment budgets. Count model preparation, generation, revision, judgement and testing.

**Which idea survived?** First check whether the revised conditions admit a design at all. Does the revision require the distinctive feature, exclude it or leave it open? Can we meet the revised conditions both with and without the original feature? Then the revision leaves it open. In [D’Ambrosio et al., Appendix G, Table 4](https://arxiv.org/pdf/2611.11725#page=29), AAS proposes changing network architecture during training. IL-AAS also evolves the rules for changing it.

Test the distinction on two proposed variants. First, require a unit to be added halfway through training under a fixed rule. The architecture must change even though the rule never evolves. Second, a proposal to evolve architectures between generations while changing only weights during training excludes the original operation. Neither proposal requires rules themselves to evolve.

What actually happened? Identify the operation that would realise the proposed feature. If two histories can end alike with that operation present in only one, look for evidence at the step where they differ. For the proposals above, trace the architecture during training. A unit added then removed can escape a final comparison. For evolution of the rules trace their variation, selection and inheritance. The benefit of either operation needs separate evidence.

The experiments used model judgements of proposals. A feasibility judgement can select a trial. Feasibility in the intended practice needs its own demonstration. The study found no scoring advantage in neuroevolution at 1B or backpropagation at 7B under the reported conditions. Check the intended domain and the generator's capacity before paying for training.

#### CMP.7:4.9 - Train a function while changing its internal representation

Use this when current predictions fit but later changes or generalization matter, and the learner's internal computation can be examined and changed. Define the next task and any earlier responses that must survive. Compare ordinary training and an adequate familiar regularizer under stated budgets. Decide whether you need generalization to new inputs, adaptation within the present family, retention through an update or learning a new family. For retention, follow each protected response through the proposed change. The same deterministic computation on the same inputs, parameters and state preserves that response. Where the computation changes, compare the resulting responses. For claims about success in training, use comparable runs already available before deciding what further evidence is needed.

A Unified Factored Organizer (UFO) is a low-capacity nonlinear autoencoder used during training. Choose the primary network's internal quantities, such as node activations or attention weights, and normalize them across the training batch by component. Specify the treatment of zero variation, for instance centring a constant component at zero without division. For intracomponent regularization, each vector records one component's responses at fixed input positions. Preserve those positions across batches. In the reported finite-domain experiment, absent inputs occupy zero-filled positions and contribute no reconstruction loss. Reordering a minibatch must preserve which input each position denotes. An intercomponent vector records one input's responses across a layer's fixed components. For attention, identify heads and query/key positions consistently. The reported fixed-length sequences preserve these roles; variable lengths require a further construction. Choose coordinates and storage that are feasible for the domain. Train the primary network on task loss plus a weighted reconstruction loss. Hold the organizer's parameters fixed in that update while passing the gradient through it. In a separate update, keep the primary network fixed. For the squared-error rule (C.40 §4.7), keep at least one input in each selection. Within each intracomponent vector, select the present inputs with the smallest squared errors. For intercomponent regularization, select complete vectors within each layer by the smallest sums of squared errors. The organizer receives the complete vectors; selection determines which reconstruction errors contribute to its update. Specify the selection rule and how the reconstruction weight increases from its initial value. The primary network can then perform the task without running the organizer.

Compare the ability to solve the declared next task, retention of protected responses, successful runs and total training cost, including the organizer, its activations and both updates. A reduction in steps to a threshold can still be costly per step. Reconstruction loss alone cannot establish the ability to learn a different family. [Sheppard et al.](https://arxiv.org/html/2611.11862v1) give the training construction and its experimental conditions. [Lehman and Stanley](https://arxiv.org/html/2611.11020v1) separately compare how compatible and incompatible changes and the size of an update affect retention. Use a change whose required effect you can identify to decide whether the next intervention belongs in the representation, the update or the new training task.

### CMP.7:5 - Archetypal Grounding

#### CMP.7:5.1 - Construct a batch selector and expose an unresolved continuation

On nonnegative integer inputs, consider the two rules `f(x)=x` and `g(x)=x mod 2`. The supplied examples are `(0,0)` and `(1,1)`. Both rules have zero squared loss on those examples.

A learner can evaluate both rules and return the minimizing set `{f,g}`. The returned set retains the ambiguity. It can also return one rule under a declared preference, but the zero training loss alone gives no reason to prefer f over g at input 2. Their predictions there are 2 and 0.

Suppose a prediction at 2 is due before its response is revealed. The two original examples leave both 2 and 0 possible. Give a point prediction under a stated selection rule, or return both if the recipient can use that answer. With a fixed noiseless target in {f, g}, look for an input you can try in time on which the rules differ. At 3 they give different answers. A response of 3 selects f and predicts 2 at input 2. A response of 1 selects g and predicts 0 there. Once the response at 2 arrives, it can answer a request for the observed value and update the rule for later inputs. To evaluate the prediction, compare the answer recorded before the deadline with the response subsequently observed at input 2.

**Changed response:** consider only the original two observations and a response of 1 at input 2. Each rule has mean squared loss 1/3 on these three observations. If an exact fit is required, revisit the two-rule family or the noiseless-target assumption.

#### CMP.7:5.2 - Construct an online learner and derive its mistake bound

Let H be a finite family of binary prediction rules and suppose one fixed rule in H gives every true label that will arrive. Retain the set V of rules consistent with all labels seen so far. On a new input, predict the majority label among rules in V, using a fixed tie rule. Obtain the true label and drop the mistaken rules before the next prediction. This needs permission to predict by majority, which can be a rule outside H.

On each mistaken prediction, at least half of V is removed. The true rule remains, so after M mistakes `1≤|H|/2^M`, giving `M≤log2|H|`. This establishes a bound on mistakes for an arbitrary input sequence under these assumptions. With delayed labels the same majority can be wrong repeatedly before any elimination. It does not require independent random examples. Evaluating all survivors on each input costs up to `|H|` rule evaluations; the mistake guarantee alone does not make an enormous family affordable.

For a concrete instance, let inputs be integers 0 through 4 and let H contain six threshold rules `h_t(x)=1 if x≥t else 0`, for `t=0,...,5`. Break ties by predicting 1. At input 2, three rules predict each label, so predict 1. If the true label is 0, retain thresholds 3, 4 and 5. At input 3, the majority now predicts 0; if the true label is 1, retain only threshold 3. The two mistakes are within `floor(log2 6)=2`; subsequent predictions follow `h_3` correctly as long as the assumed target remains `h_3`.

**Changed feedback:** a later example gives label 1 at input 2. It contradicts the previously received label at 2. Eliminating the last rule would leave an empty set. The stable noiseless-target premise has failed: retain the discrepancy and choose a treatment for noise or change, such as weighting errors or using a recent-data learner. The earlier mistake proof cannot be carried through that change unchanged.

### CMP.7:6 - Bias-Annotation

Training loss and benchmark performance are visible and easy to optimize. The recipient may instead need a response in a different region or after an intervention. Keep that target explicit so that improving the visible criterion does not silently replace it.

A broad function class or large pretrained model can hide a strong inductive restriction in its representation, training history and obtaining procedure. The relevant question is which continuations it favors and how that choice fits the receiving use.

### CMP.7:7 - Conformance Checklist

- The future application, output type and relevant loss or gain are recoverable.
- Available examples and feedback match the operations the learner performs.
- The candidate family or other inductive restriction has a stated basis and boundary.
- Selection or update is effective, with tie, failure and stopping behavior specified.
- Obtaining, fit and further-use claims retain their distinct conditions.
- Statistical or online guarantees use the sampling, target and class assumptions they require.
- A contradictory or changed case leads to the relevant data, family, target or update revision rather than automatic extra training.

### CMP.7:8 - Common Anti-Patterns and How to Avoid Them

| Misstep exposed by the method | Consequence and repair |
| --- | --- |
| Use zero training error as a prediction argument | Look for a future input on which two exact fits disagree (§5.1). Retain the ambiguity or supply the selection basis relevant to further use. |
| Treat an optimization formula as the learning algorithm | The chosen rule can remain unobtainable. For a small finite family, try scoring each rule and resolving ties. Otherwise construct an affordable search or update and account for its cost (§4.4). |
| Use feedback that the agent never receives | A bandit update can silently assume labels for unchosen actions. Match the operation to the actual observation regime. |
| Keep eliminating candidates after the fixed-target premise fails | Check whether any one candidate still agrees with all the feedback. Conflicting labels for one complete input rule out a fixed deterministic rule for both. Even consistent labels can rule out the entire chosen family. Check the family and the assumptions about the inputs, labels and target before revising the update and its guarantee (§§4.5–4.6, §5). |
| Assume more data or computation always resolves the failure | An inadequate family or wrong target can survive both. Locate the changed dependency before choosing more work. |

### CMP.7:9 - Consequences

Learning becomes an explicit algorithmic contribution: a reader can say what is supplied as feedback, how it changes a candidate, what rule is obtained and how that rule is used. The construction can be delegated or changed without leaving an unexplained “learn” step between modeling and computation.

The method can also expose a limit that further optimization cannot remove. New information, a better family, another target or a different receiving decision may be needed. The result remains useful when it identifies that choice without demanding unnecessary evidence.

### CMP.7:10 - Architectural Rationale

The learning algorithm and learned rule must remain distinct because their costs, inputs and failure modes differ. Inductive restriction belongs with the algorithm's construction: without it, agreement on examples leaves the future rule unspecified. Base the performance argument on the feedback and use in question.

MMP provides methods for modeling the subject and how the data were obtained. Obtain the observations from their source. Use CMP.4 or CMP.6 when a search or update procedure needs constructing, and combine the actual inputs and procedures into a learner under CMP.7. Further model assessment, explanation, development and portfolio choice use their existing methods.

### CMP.7:11 - SoTA-Echoing

[Shalev-Shwartz and Ben-David, *Understanding Machine Learning*](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf), chapters 2-5 and 21, supplies empirical selection, inductive restriction and online learning under different information assumptions. For a manageable finite family of rules, suppose one fixed member gives every true label. Start with all rules in the family. In the binary case (§§4.5, 5.2), predict by majority among the survivors with a fixed tie rule. Check that this is allowed even if the resulting predictor lies outside the family. Obtain the true label and discard every inconsistent rule before the next prediction. Had we followed an arbitrary survivor, a mistake might have eliminated only that rule. We can extend the halving guarantee to any number of labels if we may predict a most frequent label. After a mistake only rules predicting the true label survive. That group is no larger than the disjoint group predicting the chosen label, so at most half remain. Include the extra work of evaluating the surviving rules and counting their predictions. When enumeration is unaffordable or feedback is noisy, this finite-family construction requires replacement or qualification.

For a large parameterized family, [Bottou, Curtis and Nocedal](https://leon.bottou.org/publications/pdf/tr-optml-2016.pdf) supplies optimization procedures and separates their error from statistical error. Adopt an affordable update through CMP.6 when direct rule enumeration fails; retain the unclosed generalization question after numerical progress.

For changing environments, [Han, Huang and Wang, *Model Assessment and Selection under Temporal Distribution Shift*](https://proceedings.mlr.press/v235/han24b.html) develops adaptive recent-history comparison instead of treating all historical assessment data as equally representative. Adopt reconsideration of data relevance and the selected assessment window when time changes the target. The benefit trades reduced historical mismatch against fewer effective observations and depends on the paper's assessment conditions; it is not a guarantee under arbitrary unobserved change.

Revisit the learning construction when the assumed feedback ceases to be available, the target or admissible family changes, or another obtaining procedure improves the required result at comparable resources. Revisit only the affected selection, update or performance argument.

### CMP.7:12 - Relations

- **C.29.2:** supplies computational formulation and application conditions; **C.11.DUA** selects worthwhile additional information or computation.
- **MMP.7:** supplies the law of recorded data when probabilistic inference is used; **MMP.11** can supply the subject response family.
- **CMP.4, CMP.6 and CMP.3:** supply search, updates and reusable intermediate work for obtaining the rule.
- **C.2.8, EXD and the development DPFs:** address what a reader or learner must understand or acquire when using and explaining the resulting method.

### CMP.7:End
