## CMP.9 - Construct a Randomized Estimator or Sampling Procedure

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.9:1 - Problem frame

**Use this when** a computation needs a sample from a specified law, or an estimate that would be expensive to obtain by enumeration, and the sampling or estimation procedure must be constructed or changed. Available random bits, a stream, a convenient proposal distribution or local transitions can supply the starting operations.

The algorithm must connect those operations to the requested distribution or statistic. A random-looking output is insufficient: it may sample records in proportion to their multiplicity, favor high-degree states, or omit a rare but consequential contribution.

The gain is an effective sampler or estimator with its target, bias and dependence understood sufficiently for the receiving use. The reader needs elementary probability, expectations and the stated computational access. The method applies to discrete choices, data streams, simulation and learned procedures; a physical noise source is one possible realization.

Use a direct deterministic computation or an already suitable sampler when it meets the need affordably. Choosing a probability model for observations is a separate modeling task, supplied by MMP.7 when applicable. The target can also be a mathematically specified set.

### CMP.9:2 - Problem

How can available random operations produce the desired law or an informative estimate under finite time and storage, and what conclusion remains warranted after changing the sampling or stopping procedure?

More samples reduce some variation but do not repair a wrong target or a missing region of support. Correct stationary probabilities do not establish rapid convergence from the chosen start. An interval valid for one fixed sample size may not remain valid when repeatedly inspected to decide when to stop.

### CMP.9:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Accessible randomness and target law | The easiest draws may have different probabilities from those the task needs. |
| Broad coverage and informative samples | Oversampling useful regions helps only with an appropriate correction and retained support. |
| Cheap transitions and useful information | Correlated steps may be inexpensive but add little information. |
| Unknown stream length and fixed storage | A representative sample must remain valid as unseen records arrive. |
| Adaptive effort and stated error | Stopping according to observed values changes some uncertainty guarantees. |
| Reproducibility and independent repetitions | Reusing a seed repeats a calculation; it does not create another independent draw. |

### CMP.9:4 - Solution

**Name the target law or quantity → choose obtainable random operations → derive the output law or correction → account for variation and dependence → choose effort and stopping → return and revise the qualified result.**

#### CMP.9:4.1 - Separate the target, access and output

State whether the result is a random object, a subset, an expectation, an event probability, or another statistic. For sampling, specify the target probabilities, item identity, replacement rule and any order requirement. For estimation, define the quantity, such as `μ=E_p[f(X)]`, before designing how X will be obtained.

Describe access: an indexed collection, a one-pass stream, evaluable weights, a generative operation, or neighbors of a current state. An evaluable probability density does not necessarily provide a cheap sampler. An unnormalized density does not supply its normalization constant.

For observations, choose the sampling unit from the intended use and show that the procedure gives it the promised probability. If each recorded event is to be equally likely, a uniform draw of rows works when every event has the same positive number of rows and the selected row identifies the event to return. With unequal multiplicities, a uniform row gives an event with three rows three times the probability of an event with one row. Grouping by a reliable event identity and drawing uniformly from the groups is one repair. If you must draw from the original rows, [divide each event’s probability among its rows](../mmp/12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md#mmp1043---derive-the-rules-for-assignments-and-express-the-constraints-on-the-objects) (MMP.10 §4.3). All events in a period form a different population if some can leave no record. MMP.7 supplies the recording and inclusion law when that connection matters. For several draws, construct their joint law too. Sending both recipients the outcome of the same uniform draw gives each a uniform result. With more than one possible outcome, it does not give them independent draws.

#### CMP.9:4.2 - Construct the random operation and its output law

Start with a random primitive whose assumptions are explicit, such as independent uniform bits or uniform integers in a bounded range. A finite generator supplies a particular implementation. Its period, correlations, state reuse or exposure to an adversary matter when the receiving claim depends on them.

For a finite list of rational probabilities, take a common denominator m. Assign each outcome as many consecutive integers as its numerator over m and draw uniformly from 0 to m−1. Counting those integers gives the required law. More generally, partition a unit interval into successive pieces of the required probabilities and locate a uniform draw, if those comparisons are available. When generating a uniform integer from b bits for a range of size m, simply taking the remainder can bias the result unless m divides `2^b`. One repair accepts only bit values below `floor(2^b/m)*m`, then takes their remainder; rejected draws are repeated. For `2^b≥m` the acceptance probability exceeds one half. With independent draws this procedure terminates almost surely, with fewer than two attempts on average. It gives no fixed upper bound on attempts when rejections are possible. For a hard deadline, a cap introduces an outcome with no draw. Account for that probability if the commission permits failure. If every execution has to return a uniform choice using at most B independent fair bits as its only random source, extend every shorter bit history to length B. The resulting `2^B` equally likely histories must divide evenly among the m outcomes. Equal allocation is possible exactly when m divides `2^B`.

**One uniform record from a stream.** After `t` arrivals each record must have probability `1/t` of being kept. Keep the first. On arrival `t>1` replace the retained record with the new one with probability `1/t` independently of the previous choice. Each earlier record then has probability `1/(t−1) * (t−1)/t = 1/t`. This establishes the law at each fixed prefix (§5.1). If the stopping decision uses the retained value, establish the law at that stopping time separately.

For a proposal law q different from p, first identify the output. For an expectation, can you establish the same mean and required accuracy directly? If necessary weight contributions. For samples from p establish the output law, for instance by an acceptance rule.

**Preserve a target law by pairing flows.** For finite states with positive target weights `π(x)` and proposal probabilities `q(y|x)`, the proposed flow from x to y under the target is `π(x)*q(y|x)`. For each distinct pair keep the smaller of the two opposing flows in both directions. Divide by the proposed flow to find the acceptance probability for a proposed move. On rejection stay put. For each state the accepted inflow now equals its outflow, so the target law is stationary. A move with no reverse proposal is always rejected. Check connectivity after this change. Stationarity alone gives neither convergence from the chosen start nor independent samples (§5.3). For one draw within a fixed number of steps, compute the distribution at each step from that start under the chosen transition rule. To get the next distribution, send the mass of each state to its successors in the transition proportions and add what each successor receives. Could you choose the readout time independently of the walk? Give each allowed time a nonnegative weight, with total weight one. Require the weighted sum of the probabilities of each state to equal its target probability. Sample a time with those weights if you can solve these equations and realise the draw with the available means. If no weights satisfy the equations, no independent choice among these times can give the target law. Other ways to sample remain open.

#### CMP.9:4.3 - Derive the estimator and its error sources

For independent draws from p, the mean of `f(X_i)` estimates `E_p[f(X)]`. Its expectation equals the target when the expectation exists. With finite variance σ², the mean's variance is `σ²/n`.

For independent draws from q, use contributions `Y_i=f(X_i)*p(X_i)/q(X_i)` when the ratio is computable and q is positive wherever `f*p` contributes. Then `E_q[Y_i]=E_p[f]`. To propose q, look for contributions that are large but rarely drawn. If you can sample p and an alternative that visits them more often, try a mixture with a positive share of p. Use the mixture probabilities in the correction and compare cost at the accuracy you need (§5.2). Inspect the second moment under q: a poor proposal can greatly increase variance. If an unknown normalizing constant leads to a self-normalized ratio of sums, its finite-sample bias and uncertainty require their own account.

For dependent draws, the variance of a mean includes covariance terms:

`Var(mean Y_i)=(sum_i Var(Y_i)+2*sum_(i<j) Cov(Y_i,Y_j))/n²`.

This identity does not require stationarity. A chain's approximate equilibrium, correlation and initial transient cannot be assessed just by counting iterations. Use an applicable mixing argument, a justified dependence-aware uncertainty method, or retain a weaker empirical conclusion.

Keep computational variation distinct from uncertainty in the target model. Sampling an assumed distribution accurately improves its computed consequences; it does not by itself validate that distribution for the subject.

#### CMP.9:4.4 - Choose sample effort and a compatible stopping rule

Choose the error statement the question requires. If the known bounds force each contribution to equal `a`, the mean is `a`. Equal observations alone cannot establish this. For independent, identically distributed contributions `Y_i` with `E[Y_i]=μ`, suppose `a ≤ Y_i ≤ b` with `a < b`. For `e > 0`, Hoeffding's bound gives

`P(|mean Y_i-μ|≥e)≤2*exp(-2*n*e²/(b-a)²)`

for any fixed positive sample count `n`. For `0 < δ < 1`, choosing `n≥(b-a)²*log(2/δ)/(2*e²)` suffices for error at most `e` with failure probability at most `δ`. If a random positive count is independent of the entire sequence of contributions, apply the bound conditional on each count. Meeting the threshold at every possible count then gives the same guarantee overall.

When the count can depend on the observations, justify the guarantee under that stopping rule. One option is to cover all possible inspection times together. At each `n ≥ 1`, give the fixed-count interval failure budget `δ_n=δ/(n*(n+1))`. For the bound above, center it at the sample mean with radius `(b-a)*sqrt(log(2/δ_n)/(2*n))`. The probability that any interval misses `μ` is at most the sum of the budgets, `δ`. Thus all intervals cover together with probability at least `1-δ`. Coverage conditional on stopping at a particular count needs its own argument. If the sampling plan permits early stopping, stop when the interval settles the question and all required observations are complete. At the observation limit report the interval and what remains unresolved. More efficient confidence-sequence methods can replace this construction under their stated hypotheses.

Generating more draws is one possible improvement. A better proposal, stratification, fewer redundant transitions or an affordable deterministic calculation can improve the answer more per unit work. Include the cost of drawing, evaluating, weighting and retaining the results. Use C.11.DUA §4.2 to decide whether optional computation is worthwhile. For exploration, obtain a formal interval when the intended claim or procedure calls for one.

#### CMP.9:4.5 - Return the useful result and identify what a change invalidates

Return the sample or estimate with the target and qualification its recipient needs. Distinguish samples without replacement, independent repeated draws, correlated states and weighted observations. A retained seed can support replay; for uncertainty across repetitions, use the joint law of the draws (§4.3). To count repetitions as independent, justify that independence under the generator model.

Check a finite case by deriving or enumerating its output probabilities. A frequency experiment can expose an implementation error, but agreement on a small run does not establish a claimed law for every input.

A changed inclusion rule, target statistic, proposal, random source or stopping rule can invalidate a different part of the construction. Revise that part. Reuse useful samples only with the correction and dependence account that their new use requires.

### CMP.9:5 - Archetypal Grounding

#### CMP.9:5.1 - Keep one uniform record from a stream of unknown length

Store the first record. At record t, use a fresh uniform integer in 1 through t to replace the stored record with probability `1/t`. The guarantee below concerns each fixed input prefix. It also applies conditional on a completed stream when the input and its endpoint are independent of the sampler's random choices.

After t records, the new record has probability `1/t`. Every earlier record had probability `1/(t-1)` before this step and survives with probability `(t-1)/t`, giving `1/t` as well. This establishes the invariant inductively for each fixed prefix. If a sender ends a stream of distinct records A, B immediately after the second record whenever A is retained, and otherwise sends C, every observed stream of length two ends with A retained. Uniformity at a fixed prefix alone cannot establish uniformity conditional on this stopping event. A different stopping policy can preserve uniformity if its effect is accounted for. The procedure needs one record, a counter and one update decision per arrival. Counter and record representation costs remain visible.

For the stream A, A, B, the resulting value is A with probability 2/3 and B with probability 1/3. This is correct uniform sampling of record positions. If the new request is uniform sampling of distinct values, the old invariant answers a different question. One construction keeps a set of already seen values and applies the same update only on a first occurrence. That requires storage for the distinct-value set or another algorithm with its own access and error assumptions.

#### CMP.9:5.2 - Concentrate draws without changing an expectation

The target is the mean of values 0,0,0,4 under the uniform law on four identifiable outcomes, so μ=1. Direct draws have variance 3 per contribution.

To give the nonzero contribution more draws without losing any outcome, mix the uniform draw equally with always selecting the fourth outcome. This gives `q=(1/8,1/8,1/8,5/8)`. The corrected value on outcome 4 is `4*(1/4)/(5/8)=8/5`; the other corrected values are zero. Its expectation is `(5/8)*(8/5)=1`, and its variance is `(5/8)*(8/5)²-1=3/5`. At the same number of independent draws, this construction reduces variance by a factor of five; the proposal and weighting cost decide the actual work benefit.

Using the unweighted sample mean instead has expectation `(5/8)*4=5/2`, the wrong target. Increasing the sample count would concentrate that wrong answer. If the required statistic changes to a different function on the four outcomes, retain the proposal only after recomputing its support, corrections and variation for that function.

#### CMP.9:5.3 - Correct a local walk before using it as a sampler

Sample uniformly from three states connected in a path, `0—1—2`. A walk that chooses an adjacent state uniformly spends stationary probabilities `(1/4,1/2,1/4)`: the middle state has twice as many incident choices. Uniform selection among neighbors does not imply uniform selection among visited states.

Correct a proposed move x to y by accepting it with probability

`min(1, π(y)*q(x|y)/(π(x)*q(y|x)))`,

where π is the target and q the proposal probability. A rejection retains x. For positive target weights on connected states, the probability flow on either direction of an edge becomes the same minimum of the two proposed flows, so detailed balance holds. Normalizing constants cancel in the ratio.

For this uniform target, accept an end-to-middle move with probability 1/2 and a middle-to-end move with probability 1. The transition matrix, in state order 0,1,2, is

```text
1/2  1/2   0
1/2   0   1/2
 0   1/2  1/2
```

Its rows and columns each sum to one, so the uniform law is stationary. The finite chain is connected and has self-transitions, hence converges from any start. Its other eigenvalues are 1/2 and -1/2; for this small matrix, powers give an explicit decreasing transient. For instance, starting at 0 gives `(1/2,1/2,0)` after one step and `(1/2,1/4,1/4)` after two, which is not uniform.

Now change the target weights to `(1,2,1)`. Their normalized law is `(1/4,1/2,1/4)`, which the uncorrected neighbor walk preserves. Starting at 0, however, that walk is at the middle state after every odd step and at an endpoint after every even step. No fixed number of steps from 0 gives the requested single draw. A walk initialized with the target law preserves it at every step.

For this three-state problem there is also an exact readout from the stated start. Independently choose step one or step two with equal probability. Step one gives the middle state. At step two the walk chooses either end with equal probability. The readout therefore gives the three states with probabilities `(1/4,1/2,1/4)`. Reusing observations from one trajectory for an estimate still requires accounting for their dependence.

### CMP.9:6 - Bias-Annotation

A large sample count is an easy proxy for quality. Derive what the available draws give you (§§4.1–4.3). For a sample, compare its law with the target, including any effect of the starting state. For an estimate, check what the contributions average to and how dependence and stopping affect the error (§4.4). In §5 you can follow the derivations for a stream, a weighted estimate and a local walk. A large state space may require stronger analysis or a narrower conclusion.

Randomness here is an algorithmic resource. Whether a physical source or pseudorandom generator adequately supplies it depends on the claim and environment, including adversarial use.

### CMP.9:7 - Conformance Checklist

- The target law or statistic, sampling unit and available access are explicit.
- Random primitives and the transformation, invariant or transition law determine the stated output.
- An estimator includes the needed correction and support condition.
- Bias, variance, dependence and target-model uncertainty are distinguished where they affect use.
- Sample effort and stopping support the stated error claim.
- A changed target or sampling condition has a local consequence for the procedure and its qualification.

### CMP.9:8 - Common Anti-Patterns and How to Avoid Them

| Tempting move | Failure | Useful repair |
| --- | --- | --- |
| Sample a convenient law and average without correction | The sampled mean targets the expectation under that law. Agreement for the chosen quantity needs grounds. | Establish agreement and error for the required estimate or derive a suitable correction. |
| Call repeated rows independent draws | Shared randomness or chain state can preserve dependence. | Model their joint generation and its error consequence. |
| Assume stationary means already equilibrated | The initial transient can remain large. | Establish sufficient mixing or qualify the finite result. |
| Inspect a fixed-n interval until it looks decisive | Its original coverage need not survive optional stopping. | Fix the sample size or use a compatible sequential bound. |
| Treat a uniform draw of records as a uniform draw of entities | On one uniform draw, each entity’s chance is proportional to its record count. | Check that each eligible record identifies one target entity. Keep the draw if every target entity has the same positive count. With unequal positive counts, draw uniformly over groups by entity or divide each entity’s probability among its records. If some entities are missing, obtain coverage or narrow the claim (§4.1). |

### CMP.9:9 - Consequences

An expensive enumeration can be replaced by a controlled random computation, and a sample can be maintained despite limited access or storage. The same derivation exposes a wrong target before more computation reinforces it.

A valid construction can still be inefficient. Support, weight variability, mixing and evaluation cost identify different routes to improvement; they do not all yield to a larger sample count.

### CMP.9:10 - Architectural Rationale

Sampling and estimation share the construction of an output law but return different things. An estimator can correct biased sampling without turning the retained draws into unweighted samples from the target. A transition can preserve a distribution without supplying independent draws. Distinguish these results when using the draws or estimate for learning, search or modeling.

The general method derives probability statements from effective operations. Probability modeling supplies a target where needed; algorithmics supplies how to obtain, transform and use finite draws under resource limits.

### CMP.9:11 - SoTA-Echoing

How can a stream yield a uniform sample without knowing its length? **Adopt** the invariant-based construction in [Vitter, *Random Sampling with a Reservoir*, §2](https://www.cs.umd.edu/~samir/498/vitter.pdf), specialized to one stored record in :5.1. A two-pass method is simpler when counting and revisiting the input are cheap; reservoir updating removes that access requirement. Vitter also derives alternatives that skip records between updates. Changed access costs, weighted sampling or a distinct-entity target reopen the choice.

When useful events are poorly represented by direct draws, **adopt** [Owen's importance-sampling construction, §§9.1–9.3](https://artowen.su.domains/mc/Ch-var-is.pdf), in :4.3 and :5.2: correct the contribution and compare variation together with drawing and weighting cost. Direct sampling remains preferable when a proposed correction costs more than the information it gains or produces unstable weights. A changed integrand, support, normalization or proposal can reverse the selection.

For local state exploration, **adopt** the separation of stationary-law construction and mixing developed in [Levin and Peres, *Markov Chains and Mixing Times*, second edition, chapters 3–4](https://pages.uoregon.edu/dlevin/MARKOV/). Sections :4.2–4.3 and :5.3 retain that distinction instead of treating every random walk as a suitable sampler. Direct draws avoid a transient when available at comparable cost; local transitions are useful when direct generation is expensive and their finite-time behavior is adequate. A changed target, proposal, connectivity or mixing bound reopens that comparison.

When the stopping time follows the observations, **adapt** [Howard, Ramdas, McAuliffe and Sekhon's confidence-sequence framework](https://arxiv.org/abs/1810.08240) in :4.4. A fixed-n bound remains the lighter choice for a fixed-n claim; a simultaneous bound pays extra interval width to retain the claim under repeated inspection. The elementary failure-budget construction gives one transparent implementation, while the paper supplies sharper alternatives under explicit assumptions. Changed dependence, contribution bounds or stopping use requires a new compatible comparison.

### CMP.9:12 - Relations

- **MMP.7:** constructs the law of recorded data when the sampling target comes from observations.
- **C.29.2:** supplies the computational result, access and resource conditions; **MATH.20** supplies bounds used in the probability argument.
- **CMP.7:** uses generated examples or estimated feedback in a learning procedure; **CMP.6** uses stochastic feedback in an update.
- **CMP.3:** supplies storage and recomputation choices; shared draws must retain their dependence when reused.
- **C.29.3:** connects a computational procedure to its physical realization.
- **C.11.DUA:** chooses worthwhile additional sampling or a conditional result at the available effort.

### CMP.9:End
