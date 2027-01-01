## MMP.9 - Derive a Reduced Mathematical Model of State Evolution

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.9:1 - Problem frame

Use this pattern when a supplied model describes how a state changes, but predicting the quantities you need would be easier with less state, shorter memory or a simpler update. After removing detail, the proposed update still depends on something you removed. You need to derive what can replace that contribution while retaining a useful answer.

Start with the required output. Derive its change from the supplied model. Can two states with the same proposed summary and the same input give different changes? Express the next value or rate in terms of the summary and the input as far as possible. Try retaining the combination of hidden quantities that supplies the missing contribution and derive its own change (§4.3). Stop as soon as you can obtain the requested answer or a sufficient bound.

The result can be a smaller evolution law, a history-dependent rule, an approximation with a stated error, or bounds sufficient for the question. Keep the initial information, inputs and time range on which it depends. A model that is affordable and sufficient can be used directly. If the original change law is missing, recover or construct it in the subject practice before using this reduction method.

You need the mathematics used by the supplied law: substitution and recurrence for discrete changes; differentiation and integration for differential equations; expectations when reducing a probability distribution. A mathematical collaborator may perform those operations from your stated question and model. This is reduction within mathematical modeling. A.3.3.PI supplies the general test of which information a prediction needs; C.29.1 supplies the comparison that transfers the reduced result back to the source question.

### MMP.9:2 - Problem

A description can retain today's quantity while losing what determines tomorrow's. Differentiating a mean can introduce higher moments. Solving for an unobserved component can make its past influence explicit. Dropping a quickly decaying component can retain a lasting change it caused before decaying.

The missing contribution is often called an **unclosed term**: the proposed retained state does not determine it. A **closure** supplies a way to obtain or approximate that contribution from the information the reduced model carries. Its choice changes the resulting evolution.

Finding the unclosed term locates the difficulty. The remaining work is to derive a usable replacement and determine what that replacement permits the model to answer.

### MMP.9:3 - Forces

| Choice | Consequence for the construction |
| --- | --- |
| Smaller state and longer memory | Eliminating coordinates can replace present-state work with a history calculation. |
| Detailed trajectory and selected result | A bound on one output can be cheaper than a replacement for the whole trajectory. |
| Additional moments and finite closure | Deriving another moment can expose yet another missing moment. |
| Short-lived component and lasting effect | A small or fast component can make a consequential accumulated contribution. |
| Fit to supplied trajectories and use inside a new evolution | Once the replacement supplies the next state, its errors can change the states it later receives. |
| Several adequate replacements and available effort | An existing bound or larger model can cost less than developing a new closure. |

### MMP.9:4 - Solution

**Choose the retained result → derive its change → expose the unclosed contribution → construct a replacement or bound → use it over the required horizon → revise the part that changes the answer.**

The work may end at a useful bound. It may also show that the smaller description would cost more than continuing with the source model.

#### MMP.9:4.1 - Express the retained result and its change

Name the source state z, its initial possibilities and the admitted inputs u. Specify the answer and horizon. Can two histories reach the same z at the same time yet require different answers? If so, the current state alone cannot supply the answer. Write the requested result as a function of the path. Split the path at the current time. Which part of the past does the expression still need when the next segment is appended? Try retaining that quantity. Derive its initial value or allowed range from the starting information and its update by appending one more segment. If the update still distinguishes histories the summary merges, retain the missing difference or keep the required history. Add this memory to the source state before applying the formulas below, or evolve it separately alongside the retained quantities. Carry uncertainty in the initial memory into the prediction.

Use z below for the state including any such additions. Start the retained description `x=r(z)` with the quantities needed to read out the answer. [A.3.3.PI §§4.1–4.2](../../../sections/05-part-a---kernel-architecture-cluster/35-a-3-3-pi---retain-the-information-needed-for-prediction.md#a33pi41---specify-the-future-question-and-the-available-account) tests whether source states merged by the description can still give the required prediction. Use a sufficient result directly.

For a discrete source update z_next=F(z,u), substitute it into the retained description:

`x_next = r(F(z,u)).`

For a differentiable r and a differential law z_dot=F(z,u), the chain rule gives:

`x_dot = Dr(z) F(z,u).`

Dr is the derivative of r. If r also depends explicitly on time, include its time derivative. A discontinuous readout or event needs its own change relation rather than this differentiable formula. A.3.3.TR supplies composition of the relevant changes.

Rewrite the **whole** change using x and the inputs. Simplify it using the restrictions on admitted states. Terms containing hidden variables can cancel or have a known sum. Hold fixed the time, inputs and everything else the proposed rule can use, including any retained history. Vary the compatible source states. Different changes expose an unclosed contribution. Agreement throughout each group defines a change on the retained information. Find a way to compute it and to initialize and update that information.

For instance, subtract the part `f0(x,u)` you can already compute from the derived rate. The remainder `c(z,u)` in `x_dot=f0(x,u)+c(z,u)` shows what else you need. Different decompositions can make different combinations easy to recover.

For a closed update, check that it reproduces the required evolution from the admitted starts (A.3.3.PI, C.29.1). For a differential equation, check that solutions exist over the required horizon. Verify by substitution that each projected source solution satisfies the reduced equation. To predict a unique trajectory, establish uniqueness under the conditions of use. For a narrower question it can suffice to show that every permitted solution gives the required answer. A missing instantaneous rate can still leave a later decision settled by a bound.

#### MMP.9:4.2 - Derive the discarded contribution before approximating it

Try to express the discarded variables through their own evolution, initial conditions and the retained history. In a discrete law, iterate the discarded update and substitute each earlier term until the dependence has a usable form. In a differential law, solve or integrate the discarded equation under the supplied retained history, then substitute the result into the retained equation.

For constant compatible matrices and supplied initial values, consider:

`x_dot=A*x+B*y`, `y_dot=C*x+D*y`.

Solving the second equation while treating x(s) as its input gives:

`y(t)=exp(D*t)*y0 + integral_0^t exp(D*(t-s))*C*x(s) ds`.

Substitution gives the retained law:

`x_dot(t)=A*x(t)+B*exp(D*t)*y0 + integral_0^t B*exp(D*(t-s))*C*x(s) ds`.

The first added term carries the discarded initial condition. The integral carries the past influence of x through y. With a forcing term in the discarded equation, its propagated contribution also appears in the integral. These terms identify what a proposed memory approximation would replace. Unknown y0 remains an initial uncertainty; it cannot be set to zero solely because y is being removed.

Look for a less costly way to compute the derived expression. To sum convolutions of the same history over the same interval, try adding the kernels before computing the convolution. For several outputs from that same history, try expressing their kernels as linear combinations of a small set of kernels. Convolve the history once with each of these and combine the results with the corresponding weights for each output (§5.1). Equal decay modes can be combined. A sum of exponentials can be updated through auxiliary variables, one per distinct decay rate for a scalar input. For example, `v(t)=integral_0^t exp(-lambda*(t-s))*x(s) ds` satisfies `v_dot=x-lambda*v`, v(0)=0. This replaces storage of the whole history with an evolving value. Carry a nonzero initial contribution separately or incorporate its matching initial condition. Count the required auxiliary values and update work before claiming a computational saving.

For nonlinear discarded dynamics the same elimination question remains, but the response to retained history may require solving a nonlinear problem. Use the derived dependence to select an approximation, retained variable or bound; an implicit formula that still requires the original computation has not yet supplied a cheaper model.

#### MMP.9:4.3 - Choose and construct a useful replacement

Use the expression just derived to decide which information or calculation earns its cost.

**Find additional quantities to keep.** Compare source states that agree on what you already retain. If even one common input gives different next values or rates, an exact update for that input must distinguish the states. If the model must say which inputs are available, also compare the sets of allowed inputs.

For a common set of inputs, hold the state fixed and express the next value, rate or remainder from §4.1 as a function of the input. For a finite input set you can take the value of this function at each input as a candidate state quantity. If the expression is a sum of known functions of the input multiplied by state quantities, simplify on the allowed inputs. Express dependent functions in terms of independent ones and collect the coefficients. These coefficients determine the function. By linear independence, different coefficient vectors give different answers for at least one allowed input. Keep only what you cannot derive from the other retained quantities.

Derive the change of each added quantity by §4.1 and repeat the comparison. Check that you can obtain the required initial values or bound their effect. The iteration can close, recover the whole state or expose a growing hierarchy.

For a linear law `z_dot=A*z+B*u` with constant matrices, start R with independent rows spanning the requested linear outputs. One row r gives the quantity `r*z`. Its rate needs `(r*A)*z` in addition to the known input term. Express `r*A` as a combination of the rows already in R. If that fails, append `r*A` or its remainder after subtracting a linear combination of the retained rows. Examine each new row in turn. At most as many independent rows as state components can enter. When `R*A=H*R`, advance `x=R*z` by `x_dot=H*x+R*B*u` from `R*z(0)`. Recover each output by its row combination.

Why is this enough, and when is it necessary? The rate formula proves closure. With every initial state allowed and the same prescribed input, a row outside the retained span distinguishes two states that agree on the retained rows. Their difference can lie in the null space of the retained matrix and give a nonzero value on that row. Thus any constant linear description that recovers the outputs and determines its own rates for the same inputs must span the output rows and then every row generated above. This gives the least dimension **among such descriptions**. Restricted starts, a single forecast time or a tolerance can permit fewer quantities.

For a finite population with fixed nonnegative weights `w_i` summing to one and member rates `Z_i_dot=F_i`, start from a moment `q_j=sum_i w_i*Z_i^j` needed for the answer. For integer j ≥ 1 the chain rule gives

`q_j_dot=sum_i w_i*j*Z_i^(j−1)*F_i`.

For j=1 the factor preceding F_i is just w_i. Substitute the member laws and try to express the **whole sum** in the retained quantities and inputs. If it still differs between admitted populations that agree on those quantities and inputs, find which additional combination would determine it. Derive that combination’s update, approximate its contribution or seek an output bound (§5.2).

**Compute the effect through memory.** Use the history expression from §4.2. Write the lag as s. For a kernel K(s), suppose `||x(t-s)|| ≤ X` over the history in use. Discarding lags greater than `h ≥ 0` introduces an error of at most

`X * integral_h^t ||K(s)|| ds`

in the **rate** when t exceeds h. For `t ≤ h` this truncation introduces no error. This follows by bounding each contribution under the integral. Use a compatible matrix norm. For `||K(s)|| ≤ B*exp(-a*s)` with `a>0`, extending the upper limit to infinity gives `B*X*exp(-a*h)/a`. If you also approximate K on the retained interval, add X times the integral there of the norm of the kernel difference. Include the discarded state's initial effect and any forcing separately. Use §4.4 to choose h for the **output** tolerance. Compare the storage and work with updating a few auxiliary variables when an exact representation is available.

**Bound the requested output.** From the source law, express the output at the requested time in terms of the admitted starts and inputs. Find how far it can vary. For a population, solve or bound each member's response to its initial value. For a monotone response, its values at the ends of the permitted interval bound the response of each member. Combine the bounds using known ranges, moments or conservation laws. Use C.29.1 §4.5 to determine whether the range settles the question.

Suppose a finite group has equal weights and a common concave response function. Only the mean is prescribed, and each initial value can lie anywhere in the same closed bounded interval. By concavity the response at that mean bounds the mean response from above. Equal starting values attain it. To find the minimum, take any two interior values. Add a shift to one and subtract it from the other. Allow either sign while keeping both in the interval. The sum of their responses is concave in the shift, so one endpoint of the allowed shifts gives a sum no greater than the original one. At least one more member is then at a boundary. Repeat while two interior values remain. At most one value is now interior. For the given group size, the total fixes how many lie at each endpoint and the remaining value, if any. For a convex response reverse the bounds. Extra restrictions on the members may exclude these extremal groups.

**Can you omit a transient or keep just its lasting effect?** Identify the parameter and the class over which smallness is claimed: initial values, inputs, horizon and required error. Derive or bound the contribution integrated over that horizon. A small coefficient can multiply a large hidden value, and a fast transient can shift the later state. If the accumulated contribution settles to a finite shift, try adding that shift to the initial value. Compare the resulting trajectory with the source, since the retained dynamics may also respond to the adjustment. Bound the remaining error over the times of interest, including the effect of any uncertainty in the adjustment (§4.4). If the starting time is free, find a time from which the error bound stays within tolerance for the rest of the required horizon across the admitted starts and inputs. For a decreasing bound it suffices to check its value there (§5.3).

A learned closure is another possible approximation to the missing contribution. Specify what its inputs contain and how its output enters the retained update. Pairs of retained inputs and source contributions can support fitting, but different hidden states can give different contributions at the same retained input. A fitted conditional mean then answers a distribution-dependent question; it is not an all-cases replacement of those contributions. When probability is needed, MMP.7 helps construct the law of the sampled or recorded training cases. Use the resulting closure at its intended inputs and horizon before drawing the corresponding predictive conclusion.

Compare the candidates through the existing characterization and choice methods: the required output or bound, obtaining cost, initial information and conditions. There is no need to develop every alternative. Use C.11.DUA to weigh what further derivation, data or computation could add to the required answer or decision against the effort.

#### MMP.9:4.4 - Evaluate the replacement inside the retained evolution

Write the model that will be used, including its initial values, any auxiliary variables, input rule and observation interpretation. Construct the requested output from that model. Substituting the closure into known source trajectories tests a different computation from letting it generate successive retained states.

Compare the source and reduced results for the same admitted source start and prescribed external input. Initialize the reduced model using the information it will have about that start. Under feedback apply the same control rule to each model's **own observations**. The resulting commands can differ. For an identity, use the derivation to establish equality. For an approximation, propagate the discrepancy to the requested output and horizon (C.29.1 §4.5). Include numerical errors where they can change the answer. A.3.3.PI §4.5 gives the repeated-use and changed-condition questions.

**From a rate error to a forecast error.** Compare the retained variables along the two trajectories. Over an interval where their changes are integrals of their rates, write G for the approximate rate rule, including any feedback. Apply G to the history of the retained variables from each admitted source trajectory. Suppose the source rate of those variables differs from the result by at most b(t) in norm at time t. Now apply G to the reduced model's own history. Suppose that whenever these two histories differ by at most E in maximum norm, the two values of G at t differ by at most `L*E` in norm, with L nonnegative. Check this condition with the controller included. A switching rule can invalidate it.

Write x and x_red for the retained states along the source and reduced trajectories. Let E(t) be the supremum of `||x(s)-x_red(s)||` through time t, including the initial histories. Insert G on the source history between the two rates. The first difference in rates is bounded by b(t), the second by `L*E(t)`. Integrate and take the supremum up to t. The bounds on both contributions are nonnegative, so

`E(t) ≤ E(0) + integral_0^t [b(s)+L*E(s)] ds.`

Call the right side U(t). Since `U' ≤ b + L*U`, multiply by `exp(-L*t)` and integrate the derivative of `exp(-L*t)*U(t)`. For integrable b this yields

`E(t) ≤ E(0)*exp(L*t) + integral_0^t exp(L*(t-s))*b(s) ds.`

For an output with sensitivity at most C per unit of this state error, allow `C*E(t)` plus any direct output error. Apply the decision rule to the entire resulting range (§4.5). If the range touches a threshold, check which decision includes equality. If the outcome depends on reaching that endpoint, try to establish whether it is attainable. When the range leaves the decision open, identify the dominant error terms. Try a longer memory when truncation contributes too much. For a switch or a first crossing, check which events are still possible within the bounds or compare the separate regimes directly.

For a probabilistic model, choose the distributional feature the work needs. Agreement of a mean can coexist with different variance, correlations or event probabilities. A further observable is worth checking when it can change the planned use. State which result the comparison supports rather than extending one fitted statistic to the whole model.

When inputs are chosen from observations, retain the information the choice rule uses. If reduction removes that information, formulate the revised choice under MMP.8 before claiming that the same intervention or control method remains available. A changed intervention also requires the corresponding source law or mechanism under C.28.MR.

#### MMP.9:4.5 - Return the result and revise the construction when needed

Return the reduced law, sufficient bound or located obstacle with the assumptions that affect its use. An existing derivation and calculation can carry this information. Explain which discarded contribution was replaced, how to initialize and run the replacement, and which question it answers.

If a bound settles the working question, use it. If the result is too weak, locate why: uncertain initial influence, unresolved higher moment, long memory, error amplification, or information unavailable to an action. Improve that contribution or retain more of the source model. A mathematical construction can also show that the proposed simplification offers no saving.

Reopen the mathematical construction when the source law, initial class, inputs, observations, time horizon or required output changes. Keep conclusions whose conditions still hold. If a validated bound gives the same decision for every admissible value under the stated threshold rule, use it for that decision. If the bound allows both decisions, identify which missing quantity or estimate of error could settle the choice. Tighten the bound where the work warrants it, or report what remains open. A different way of displaying the same bound can make it easier to read without narrowing it.

If the reduction suggests a different way of working, use MMP.22 to construct the new rule. Use MMP.21 for a mathematical comparison of proposed arrangements. Use C.37 when a choice remains about which representation supports a needed reading or calculation and what information its use loses. For use in the field, check that the source law applies under the operating conditions and trace each required initial value and input to the readings, records or settings available in time. In §5.1 a single meter could supply the initial sum if it covers the same components at the same instant in matching units. Check any measurement error against the output tolerance.

### MMP.9:5 - Archetypal Grounding

**When must a summary remember the path?** The sampled paths (0,0,0) and (0,2,0) end at zero. Only the second has a recorded value above 1. To report the first such index, start with an empty entry before reading the first sample. At each sample, if the entry is empty and the value exceeds 1, store its index. Keep that index through later returns below the threshold. A continuous crossing between samples requires additional information. For a cumulative sum, the same construction in §4.1 starts from zero before the first contribution and adds each contribution once. Compare the cost of updating the memory with keeping the full history.

#### MMP.9:5.1 - Replace many response components by two evolving quantities

Suppose a dimensionless model has an observed x and n hidden response components:

`x_dot=-x+sum_i y_i+u(t)`, `y_i_dot=c_i*x-2*y_i`,

where the nonnegative c_i sum to one. Initial values and a prescribed input u(t) are supplied. The question asks for x over a finite horizon; each y_i separately is irrelevant to that result.

The first retained row selects x. Subtract the known terms `-x+u(t)` from its rate. The remaining row selects `sum_i y_i`, so §4.3 tells us which combination to try next. We can also recover its effect through memory (§4.2). Solve each hidden equation and sum:

`sum_i y_i(t)=exp(-2*t)*sum_i y_i(0)+integral_0^t exp(-2*(t-s))*x(s) ds`.

All hidden contributions have the same decay kernel. Define v=sum_i y_i. Differentiating the sum gives the two-variable model:

`x_dot=-x+v+u(t)`, `v_dot=x-2*v`, `v(0)=sum_i y_i(0)`.

The derived equations and initial sum preserve x for every supplied input for which these linear equations have their solution. For n>1 this uses two evolving quantities instead of n+1. The required hidden initial information is their sum. Arbitrarily setting v(0)=0 would change x_dot(0) when the initial sum is nonzero.

The initial sum requires n terms once. Each subsequent evaluation of the reduced right-hand side uses x, v and u(t); it no longer recomputes n component contributions. This saves repeated arithmetic when those components would otherwise be advanced separately.

Now component 1 decays at rate 3 instead of 2. Summing gives `v_dot=x-2*v-y_1`. When the same x and v allow different values of y_1, this rate distinguishes them. Retain y_1 and use `y_1_dot=c_1*x-3*y_1`, initialized with its own starting value. Equivalently, keep the two decay groups. If n=1, v already gives y_1. If both c_1 and y_1(0) vanish, y_1 stays zero.

Different kernels can also share an exact calculation. If several kernels act on the same input, convolution with their sum gives the sum of their convolutions. Seek a small set spanning the required kernels and account separately for any initial contributions.

#### MMP.9:5.2 - Answer about a nonlinear population without a closed mean equation

Each member of a finite population has a value `X_i` that changes according to `X_i_dot=-X_i^2`. All members have equal weight. We know `0 ≤ X_i(0) ≤ M` and the initial mean m0. What can we infer about the mean m(t)?

For the moments `q_j=mean(X_i^j)`, substitution in §4.3 gives `q_j_dot=−j*q_(j+1)`. Each higher moment enters through the quadratic rate. For a linear decay `X_i_dot=−X_i` the same substitution would give `q_j_dot=−j*q_j`. With the given quadratic decay the mean satisfies

`m_dot=-mean(X_i^2)=-m^2-Var(X_i)`.

Replacing this by m_dot=-m^2 sets the variance contribution to zero. Populations with the same mean can have different variance, so the initial mean alone need not determine the later one. Derive what it does determine before proposing a different output. With two equally weighted members `m±d`, keeping `q=mean(X_i^2)` would close the equations. Expanding the cubes gives `mean(X_i^3)=m^3+3*m*d^2=3*m*q−2*m^3`. But the initial mean and bounds need not supply the initial value of q.

Each member has `X_i(t)=X_i(0)/(1+t*X_i(0))` for t>=0. Since X_i(0)<=M, averaging gives the lower bound `m0/(1+M*t)`. The response `a/(1+t*a)` is concave for nonnegative a and t>=0; the mean of the responses is at most the response of the mean. Thus:

`m0/(1+M*t) <= m(t) <= m0/(1+m0*t)`.

With M=2, m0=1 and t=1, the bounds are 1/3 and 1/2. Starting every member at 1 attains 1/2. If the group can split evenly between 0 and 2, it attains 1/3. Thus these bounds alone cannot supply the exact mean. They do establish that m(1) is at most 0.55.

**What if we know the size?** For three equally weighted members the extreme group from §4.3 starts at 0, 1 and 2. After one time unit the smallest possible mean is `(0+1/2+2/3)/3=7/18`. So it must exceed 0.35. The equal split in an even group would defeat this conclusion. Does the mean exceed 0.4? The group starting at 0, 1 and 2 falls below it. One starting at 1, 1 and 1 exceeds it. Replacing every initial value by the mean predicts 1/2 in both cases. With just one member the initial mean already fixes its entire trajectory.

#### MMP.9:5.3 - Decide whether a fast transient can be omitted

For a dimensionless model with epsilon>0,

`x_dot=y`, `epsilon*y_dot=-y`,

the solutions for t>=0 are `y(t)=y0*exp(-t/epsilon)` and `x(t)=x0+epsilon*y0*(1-exp(-t/epsilon))`.

If `|y0| ≤ Y`, the approximation `x(t) ≈ x0` has absolute error at most `epsilon*Y*(1-exp(-t/epsilon))` at time t and at most `epsilon*Y` at any time. With epsilon=0.01 and Y=1 this meets tolerance 0.02. At y0=1 the error eventually exceeds 0.001. The initial class matters. Allowing `y0=1/epsilon` would leave a later change approaching one.

When y0 is known and the use concerns only later times, a different approximation is constant `x0+epsilon*y0`. Its error is at most `epsilon*Y*exp(-t/epsilon)`. For tolerance `0<eta<epsilon*Y`, it meets that tolerance at all times starting from `t_start=epsilon*log(epsilon*Y/eta)`. With epsilon=0.01, Y=1 and eta=0.001, starting at 0.0231 suffices. The adjusted value captures the lasting change at the price of an initial error of `epsilon*|y0|`.

If both y0=1 and y0=−1 are still possible with the same x0, then at 0.0231 the two possible values of x differ by more than 0.018. No single prediction using only x0 can be within 0.001 of both. Use the interval from the full range of y0 if it suffices. If you can instead estimate y0 with absolute error at most D, add `epsilon*D` to the error bound for the adjusted value and check the tolerance again.

### MMP.9:6 - Bias-Annotation

Compact equations can conceal transferred effort. Removing variables may require a history integral, extra initial information or an expensive closure. Compare the work needed to obtain the requested result. A familiar equilibrium substitution or learned fit is a candidate construction whose lost contribution must remain visible in that comparison.

### MMP.9:7 - Conformance Checklist

- Which starts must the source model cover? How do the available data determine or bound the initial state of the reduced model, including retained history or a changed starting value?
- What change does the full law give? Could the same retained information and input give different changes once all restrictions and cancellations are included?
- Which contribution is unavailable from the proposed retained information, and how does the replacement obtain, approximate or bound it?
- Does an added variable have its own usable update and initialization? If a hierarchy remains, where is the closing assumption?
- For a memory or small-parameter approximation, what bounds the omitted effect on the requested output over the stated horizon?
- Does each model advance from its own successive states over the entire required horizon? Do both models receive the same prescribed external inputs? Under feedback, does each apply the same rule to its own observations to generate the next command? Does the comparison include numerical errors and changes in how the output is observed?
- Does the resulting law or bound settle the working question? If not, which changed contribution could do so at worthwhile cost?

### MMP.9:8 - Common Anti-Patterns and How to Avoid Them

| Observed difficulty in the construction | Repair |
| --- | --- |
| Using the response at the mean without checking the mean response. | Derive their difference on the admitted family. It can vanish or already follow from the mean. Otherwise retain, model or bound its effect. In §5.2 an upper bound settles one threshold question. |
| Hidden state is eliminated together with its initial effect. | Carry the initial-condition term in the memory formula or initialize the corresponding auxiliary value. |
| A small coefficient is used as the entire error argument. | Bound the multiplied state, accumulated contribution and admitted initial class, as in :5.3. |
| A closure for repeated use is judged only on source trajectories or on recorded control commands. | Advance the reduced model from its own successive states. Under feedback, feed its observations into the control rule. Compare the requested result at the intended horizon under the same external conditions. |
| Adding a moment is presented as completing a model although its equation needs another moment. | Continue the derivation until a usable closure or sufficient bound is obtained; otherwise retain the unresolved contribution. |

### MMP.9:9 - Consequences

A reduced model can expose which information determines the answer and make repeated calculation cheaper. Bounds can support a decision before a full reduced trajectory is available. Derivation also identifies a reusable limitation: which initial conditions, inputs or new questions require restoring discarded content.

The cost can move into initialization, memory, closure construction or verification at the required horizon. Where that cost exceeds using the source model, the larger account remains a useful option.

### MMP.9:10 - Architectural Rationale

Reduction is organized around the requested result and the source law's unclosed contribution. This makes the choice between retained state, memory, approximation and bounds depend on what each construction obtains. Beginning with one favored approximation would select what to discard before establishing its effect.

A.3.3.PI supplies the question-relative information test. This method develops the subsequent mathematical construction of a replacement contribution. C.29.1 supplies the common exact-or-bounded transfer and error propagation; those rules also apply to constructions outside model reduction.

Linear response, nonlinear aggregation and fast transients require different constructions. For a new source law, derive its discarded contribution. If the derivation needs another subject method, account for the mathematical contribution it must supply.

### MMP.9:11 - SoTA-Echoing

The practice question is how to replace unresolved dynamics economically while retaining the needed result. **Adopt** construction from the source law and evaluation within the reduced evolution, including memory, initial information and question-relative outputs. Fitting an instantaneous term on source trajectories can suffice when only those inputs matter. In repeated use the closure can change its own future inputs.

[Ovchinnikov and colleagues, *CLUE*, Algorithms 1–2](https://arxiv.org/pdf/2004.11961#page=5) construct a smallest invariant row space for exact linear combinations in polynomial differential systems. **Adapt** the row construction in §4.3 to a constant linear law with a prescribed additive input. When every start is admitted, this gives the minimum dimension for a closed linear description retaining the requested linear outputs. A history calculation or an output bound may cost less for a narrower question.

[Sanderse, Stinis, Maulik and Ahmed, Scientific machine learning for closure models in multiscale problems, version 2 (2024), sections 2.1-2.2, 3.2 and 7.1](https://arxiv.org/html/2403.02913v2), is a comparative synthesis of closure constructions. It distinguishes an unclosed term from its replacement, and fitting the term from testing the evolving reduced model. **Adapt** these distinctions in :4.1-4.4. Its memory discussion supports preserving initial and historical effects during elimination. An exact elimination identity still needs an affordable way of obtaining its result; :4.2 makes that cost question explicit. The linear elimination, population bounds and transient estimates above are elementary derivations developed here.

[Freitas, Um, Desbrun, Buzzicotti and Biferale, A posteriori closure of turbulence models: are symmetries preserved? (2026 preprint), sections 3-5](https://www.geometry.caltech.edu/pubs/FUDBB26.pdf), provides a current countercase. A learned shell-model closure reproduces selected statistics while missing other correlations and scale-invariance properties. **Adopt** its consequence in :4.4: select the observables that the receiving use needs instead of extending fit of one statistic to all requested behavior. The authors propose missing memory as an explanation for that case.

The selected method spends effort on the omitted contribution and the use it can change; it need not reproduce every property of the detailed model. A sufficient analytic bound can be cheaper than training or testing another closure. Reopen the comparison when changed inputs, initial conditions, horizon or requested observables expose a consequential error, or when another construction obtains the same needed result at lower cost.

### MMP.9:12 - Relations

- **A.3.3.TR and A.3.3.PI:** compose source changes, determine the information needed for the future question and update the retained account. MMP.9 constructs a remaining closure or bound after those operations expose the gap.
- **C.29.1 and MATH.2:** compare the retained construction with the source and determine which answers survive identification; use their exact or bounded transfer where applicable.
- **MMP.7 and MMP.8:** construct observation laws and information-limited choices when a learned or controlled reduced model uses them. Their conditions determine which data law or action rule is being compared.
- **C.28.MR and B.5.MPC.R:** reconsider the relevant mechanism or connected accounts when an intervention or model change alters the source law.
- **C.11.DUA:** decide whether further derivation, observation or comparison is worth its cost for the prediction, explanation or decision at hand.
- **E.22 and E.23:** frame the question for evaluating a candidate, then organize repeated improvement under that evaluation when needed.
- **EXD and C.2.8:** EXD develops an explanation for the recipient's question; C.2.8 compares what structure that recipient can recover from its expression under stated conditions. Prediction and explanation can require different retained results.
- **MMP.22:** use the mathematical result to construct a changed working rule; return its practical arrangement to C.32.MWA.PP.

### MMP.9:End
