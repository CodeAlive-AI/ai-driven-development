## MMP.12 - Formulate an Inverse Problem and Choose Whether and How to Use Regularization

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative within the stated use

### MMP.12:1 - Problem frame

Use this pattern when you can predict records from a proposed state or model, but recovering the needed unknown from the records is ambiguous or too sensitive to their errors. A mixture can reveal its total while scarcely distinguishing its components. Accumulated activity can be known much more reliably than its instantaneous rate. You need to decide what can be recovered and what additional structure a usable reconstruction would impose.

Begin with the quantity the next use needs. Write how the proposed unknowns and other influences produce a record under the observation plan. Vary them together within the allowed conditions so that the target changes. In a deterministic model, can the ideal record stay the same? In a probability model, can the **law** of the records stay the same? If the answer for your model is yes, the observations cannot identify the distinction. A particular report may fit several candidates even when their laws differ. Look also for substantial target changes that produce only small differences in the data. Determine what the actual report and its uncertainty allow you to recover. Introduce regularization only when the remaining task warrants its extra assumptions.

**Regularization** constructs a controlled reconstruction by restricting candidates or discouraging selected variations. Its practical gain is a usable answer whose dependence on that restriction is visible. It can suppress error amplification while also suppressing real detail. The result may be a conditional estimate, a sufficient target bound, or a reason the requested reconstruction needs another contribution.

This is the inverse-formulation branch of mathematical modeling. It constructs the reconstruction problem and the added structure that shapes its answer. Statistical inference supplies probability claims when needed; computational methods obtain solutions to the stated problem. The examples use linear equations, norms and elementary differentiation. More difficult operators require suitable mathematical preparation or a collaborator who can supply their inverse and stability analysis. A conclusion about the subject requires grounds for the forward relation and for any restriction attributed to that subject. A restriction chosen to construct a nominal input instead needs its selection purpose.

Use an adequate direct inverse when its propagated error is acceptable. If an available range or comparison settles the receiving question, return it through C.16.IR without reconstructing every unknown. Solver implementation alone calls for the corresponding computational method.

### MMP.12:2 - Problem

Matching the data can select the wrong kind of answer. Several unknowns may produce the same records, or the best fit may follow noise in a direction the observations barely constrain. More accurate solution of those fitting equations can make the reconstruction more extreme.

Additional structure can help, but it changes the grounds of the answer. A small norm favors small unknowns in a chosen representation. A smoothness penalty favors slow variation. A learned penalty favors features represented by its training and construction. Each can remove a feature the receiving question needs.

The problem is to formulate recovery so that the required target, observation relation, error account and added selection are distinguishable, and then to determine which improvement and loss the regularization produces.

### MMP.12:3 - Forces

| Force | Tension |
| --- | --- |
| Needed target and full reconstruction | A stable total or comparison can be sufficient even when individual components are unresolved. |
| Fit and sensitivity | Exact fitting retains recorded detail, including errors amplified by inversion. |
| Additional structure and lost alternatives | A restriction can make recovery usable while excluding a consequential subject case. |
| Strong regularization and bias | Suppressing weakly observed variation reduces sensitivity but can systematically displace the target. |
| Mathematical recovery and computation | Solving the selected objective accurately does not establish that it recovers the subject quantity accurately. |

### MMP.12:4 - Solution

Construct the forward relation for the requested target and determine what the existing information can settle. Where the target remains unstable or ambiguous and a reconstruction is wanted, choose and justify the additional restriction or preference and its strength. Return the consequence and explain how it depends on that choice.

#### MMP.12:4.1 - Construct the forward relation from the modeled situation

Name the unknown x, the target q=T(x), and the records y. The unknown may be a parameter vector, a function or a collection of relations. State its domain and the units and scales used to compare changes. A target can be a total, a value at one time or a threshold; it need not be x itself.

Follow a candidate x through the modeled process and recording operation. Write the resulting ideal record as F(x,z), where z contains influential unknowns that are not the target. Keep known inputs fixed and retain shared unknowns across records. MMP.11 constructs a missing model family; C.16.MR supplies a missing measurement relation. If probabilities matter, MMP.7 constructs the recording law.

For an additive bounded-error account, one possible formulation is

`y_delta = F(x,z) + e, with ||e||_Y <= delta.`

Here delta bounds error in the chosen record norm. Use this form only when the recording procedure supports additive error. For an implicit forward relation, retain its equations and jointly unknown outputs rather than forcing it into a single-valued map. A likelihood from MMP.7 can instead supply the data discrepancy appropriate to a probabilistic account.

Include consequential uncertainty in calibration and in the forward approximation. A fixed but unknown offset remains an unknown; setting it to zero can make recovery appear better determined. A noise bound and a standard deviation have different meanings and support different conclusions.

#### MMP.12:4.2 - Locate the part that needs regularization

Use C.16.IR to establish what the available records resolve. For a given report, retain all admissible candidates that could produce it under the stated error account. If an enclosing interval straddles a decision limit, seek feasible cases giving different decisions. A tighter calculation can settle the question if the enclosure included impossible values.

Separate that compatibility question from **identifiability**. Hold the observation plan fixed. Can two admissible candidates with different targets give the same ideal record or, in a probability model, the same law for all possible reports? Vary the unknowns and nuisance quantities together, respecting any values they share across observations. Such a pair rules out identification. One shared possibility does not establish equality of the laws (§5). For probabilistic conclusions about a finite sample use MMP.7 and MMP.13.

For a linear relation `y=A*x`, a change h with `A*h=0` is invisible. If both x and x+h are admitted and T differs between them, recovering that target needs another premise. To show that an invisible direction cannot affect the answer, check T over all the relevant pairs.

**Can we recover just the target?** In finite real coordinates, for a scalar target `c^T*x`, try weighting the observations. Solve `A^T*w=c` as in [C.16.RM §4.3](../../../sections/09-part-c---kernel-extension-specifications/30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution). Then `w^T*y=c^T*x`. For unrestricted x the condition is necessary too. If c lies outside the row space of A, its component h perpendicular to that space satisfies `A*h=0` and `c^T*h≠0`. On a restricted domain this change may be unavailable.

With `y_delta=A*x+e`, subtract the required target from the weighted observation:

`w^T*y_delta - c^T*x = w^T*e + (A^T*w-c)^T*x.`

For fixed w, bound the first term over the admitted errors. On a norm ball of radius delta its largest absolute value is `delta*||w||_*`, where the dual norm is the largest absolute weighted error on the unit ball. To minimize worst-case error on this ball among solutions of `A^T*w=c`, choose one with smallest dual norm. For other weights also bound the second term over the admitted x. If errors and states are linked, their separate worst cases may be incompatible. Before rejecting a reconstruction on that sum of bounds, check the error over jointly possible pairs.

Next examine changes that are visible but weak. In finite dimensions, after meaningful scaling, singular values of A describe the response to orthogonal input directions. A small nonzero singular value sigma means that direct inversion multiplies the corresponding record error by 1/sigma. Estimate the effect on T, not merely on an unnecessarily detailed reconstruction. For nonlinear models, a derivative can reveal local weak directions; it does not establish global uniqueness or exclude another branch.

Distinguish poor conditioning from a discontinuous inverse. An invertible finite matrix has a continuous inverse, although its error amplification may be unacceptable. In a function-space problem, data changes tending to zero can produce target changes that do not tend to zero. The spaces and norms determine this claim; :5.3 gives an example. Refining a finite discretization can expose progressively larger amplification.

If the supported target bound is sufficient, stop. If the premises are inconsistent, return to their diagnosis through C.16.IR. A penalty cannot make an incompatible observation account true.

#### MMP.12:4.3 - Turn the added structure into a reconstruction problem

Take a change that the observations miss or barely register (§4.2). Trace what would have to happen to produce it. Check whether the process rules it out or gives grounds to expect a smaller change. For a nominal input, use the simulation or other intended use to decide which departures to discourage. A known nonnegative quantity can justify a hard domain restriction. A supported slowly varying response can justify discouraging rapid changes. A reference state can justify penalizing departure from it. When the structure is only a preference for selecting one nominal model, say so; the selected model then remains one conditional representative.

A useful variational formulation is

`(x_lambda,z_lambda) in argmin over (x,z) in C of D(F(x,z),y_delta) + lambda*R(x,z).`

In C keep the pairs (x,z) admitted by the domain restrictions and any additional limits imposed on the reconstruction. Identify which limits follow from the process and which you chose for this use. D measures discrepancy in records. R is the regularizer. A larger value makes the candidate less attractive at positive weight. Choose `lambda ≥ 0`. At zero weight minimize D alone on C. Explain each term's subject meaning and scaling. Adding squared errors with different units, or changing units without changing the weights, changes the problem.

Choose R by deriving which variations it penalizes. For a quadratic penalty on transformed deviations from a reference, write

`R(x) = ||L*(x-x0)||^2.`

The reference x0 and operator L determine the preference. L=I penalizes distance from x0; a difference operator penalizes changes between neighboring values. The latter permits constant shifts unless another condition fixes them. A sparsity penalty is appropriate only when concentrating the unknown in relatively few components fits the intended representation and subject question.

For a finite, unconstrained real linear problem with scaled squared discrepancy, differentiating the quadratic objective gives

`(A^T*A + lambda*L^T*L)*x = A^T*y_delta + lambda*L^T*L*x0.`

For lambda>0 this has a unique minimizer when the null spaces of A and L intersect only at zero. Thus adding a penalty does not by itself guarantee unique recovery. Constraints and nonlinear or nonconvex choices require their own existence, uniqueness and obtaining arguments.

An alternative is to minimize R subject to a justified discrepancy ceiling. This makes the acceptable fit explicit. It can agree with a penalized formulation for suitable parameters, but the correspondence must be established for the problem being used.

A learned regularizer is another way to construct R. Its training examples and training objective supply additional structure, whose relevance to the current subject and observation conditions must be justified. Compare it with the simpler available restriction on the same required target and with its training and obtaining costs included. A visually plausible or numerically precise reconstruction can still lose the feature the target asks for.

#### MMP.12:4.4 - Select strength from the required sensitivity and tolerated loss

Work out how the added structure changes recovery before choosing its numerical strength. For the unconstrained linear problem of §4.3 with L=I, x0=0 and a singular value sigma>0, quadratic regularization replaces division by sigma with multiplication by

`sigma/(sigma^2 + lambda).`

At zero weight the multiplier is `1/sigma`. The data leave components in the null space of A free. For positive weight the multiplier is smaller, reducing noise amplification in this direction. With exact data, the recovered component is `sigma^2/(sigma^2+lambda)` times the true one. The penalty also selects zero for each component invisible to A.

Choose the strength for the required target. For each candidate strength, bound how much the data error can change the reconstructed target. Then apply the reconstruction to exact data from the admitted unknowns. How much of the required detail can it lose? If these contributions have separate limits, retain the strengths meeting both. If several survive, use the stated preference among them. A change in the error allowance can admit direct inversion (§5.1).

**Searching by discrepancy.** Keep the data, domain, discrepancy D and regularizer R fixed. Compare two nonnegative strengths `a<b`. Let `D_a, R_a` and `D_b, R_b` be the finite values at their respective global minima of §4.3. Trying each solution in the other problem gives

`D_a+a*R_a ≤ D_b+a*R_b` and `D_b+b*R_b ≤ D_a+b*R_a`.

Adding yields `(b-a)*(R_b-R_a) ≤ 0`, so `R_b ≤ R_a`. The first inequality then gives `D_a ≤ D_b`. Thus a larger strength can reduce the penalty value at the expense of fit. This argument need not hold for two local solver returns.

Different global minimizers at one weight can yield different discrepancies. Decide which must meet the ceiling. You may need one attainable solution, the solution selected by a specified rule, or all permitted solutions. To use this ordering, establish existence across the candidate weights and finiteness of D and R at the relevant minima. At each weight tested, resolve the question you chose. The ordering above holds between **any** such minimizers at different weights, so a pass at a larger weight implies a pass at each smaller one under any of these criteria.

If you want the largest weight lambda that meets a discrepancy ceiling, sort the distinct candidate weights in increasing order. For a finite list you can use the order proved above when the ceiling applies to D or D is a strictly increasing function of the residual being tested. For a nonempty list, check the ends first. None passes if the smallest already fails. All pass if the largest does. Otherwise keep the passing and failing endpoints. While they are separated by other weights, test a middle weight and replace the endpoint with the same outcome. Once the endpoints are adjacent the lower weight is the last that passes. If the aim is to minimize a bound on target error, compare those bounds separately. If you cannot establish whether a weight passes, keep the unresolved range open. A residual threshold used to select a weight can exceed the observation error allowance. Check compatibility under §4.6 before claiming it.

For a smoothing scale or a stopping time, derive how the scale affects both contributions. If a bound on total error is the criterion, compare it across feasible choices. Check interior candidates and what happens as you approach each boundary. Can you use a setting that attains the least bound? If the limit is out of reach, look for an available setting that meets the required accuracy and report how close it comes when that matters. On a grid compare the available values on both sides of a continuous minimum when the bound decreases up to that minimum and increases thereafter. A smaller upper bound need not mean a smaller actual error. To establish optimality among estimators, look for one record compatible with targets so far apart that no estimate can improve the guarantee. See §5.3 for choosing a time gap and §11 for a matching lower bound under the stated signal and sampling assumptions.

Repeat the comparison when the reference, penalty or observations change. An empirical selection rule needs evidence for the intended use. A few numerical trials can reveal a failure. A guarantee needs an argument covering the stated variation.

If no supported strength gives the needed sensitivity and tolerable loss, check whether a less sensitive quantity would serve and obtain agreement to any change of the promised result (§4.6), or identify what is missing. A stronger penalty can make outputs nearly constant while leaving them useless for the question.

#### MMP.12:4.5 - Separate recovery error from solving error

For a linear reconstruction rule H_lambda and exact data y, the triangle inequality separates two contributions:

`||H_lambda*y_delta - x_target|| <= ||H_lambda*(y_delta-y)|| + ||H_lambda*y - x_target||.`

The first term bounds propagated data error. The second measures displacement even with exact data. Choose the target explicitly. Recovery of the true unknown, a specified minimum-norm solution and a particular feature have different error claims. For a linear feature of a linear reconstruction, combine their weights as in §4.2. Count numerical error in the computed result separately (MATH.20, CMP.8).

**What if you choose the strength from the data?** Let Q(y) denote the entire procedure, including selection of the strength and recovery of the target. At a fixed error allowance, add and subtract Q(y), where y is the exact record. Bound `||Q(y_delta)-Q(y)||` and `||Q(y)-x_target||`. Apply the same rule to each record, allowing the selected strength to change. The gain at a fixed strength omits the effect of switching. Include all permitted ties or specify how the rule resolves them. If numerical error can change which strength passes a test, account for the possible change of choice as well.

For a fixed regularization strength, establish only the stability supported by the formulation. A unique minimizer in a general nonlinear problem is not automatically a quantitative stability bound. If the claim concerns recovery as noise tends to zero, specify how strength and any discretization change with that noise. Fixed-strength bias may persist. Classical regularization analysis supplies conditions for this limit.

Keep that limit separate from iterations of a solver converging at fixed data and strength. The solver can converge to the exact minimizer of a biased problem. Conversely, early stopping can itself be a regularization choice when its stopping rule has an appropriate noise-dependent justification. Additional iterations then need not improve the subject reconstruction.

For ordinary finite use, obtain only the error or settled distinction the receiver needs. A limiting theorem need not be proved anew when an applicable result and a sufficient finite bound are available.

#### MMP.12:4.6 - Return the useful target and the choice it depends on

Return T(x_lambda) with the forward relation, consequential error assumptions and added restriction needed to interpret it. State what remains unresolved and how much the target changes under the relevant data and regularization variations. Before calling the reconstruction compatible, check its forward residual against the observation error and all other restrictions. Preserve a compatible range when it is needed alongside a nominal reconstruction. A penalty-selected point alone supplies neither a confidence interval nor a posterior distribution.

Regularization changes the grounds for selecting an answer; it creates no new observation from the old records. When a different premise, observation relation or target would remove the difficulty, name that contribution. Further computation helps only if the remaining problem is computational.

You can propose a formulation, calculate its consequences and compare alternatives under stated assumptions. For the intended use, establish the needed subject relation and mathematical argument yourself or obtain them from a qualified source. If a premise remains open, state which conclusion depends on it and what would settle it. B.5.RR carries a changed premise through the reasoning; B.5.MPC.R helps coordinate a revision spanning subject, mathematical and computational contributions.

For two cases that the records fail to distinguish, trace a difference to something you can observe, directly or through its effects (MMP.16). For instance, count the units dispatched from a store even when its stock is unchanged (§5.2). Check the proposed recording rule on both cases and then over the required range. If recovery is unstable, follow the next calculation to see whether it uses only a total, difference or other less sensitive quantity (§5.3). Check that the receiving work can use the proposed answer. If a different result was promised, seek agreement before changing it.

### MMP.12:5 - Archetypal Grounding

**Can one report distinguish the laws?** A single Bernoulli trial produced a success. Any success probability greater than zero admits this report. Two distinct probabilities assign different chances to it, so the law identifies the probability even though this one report leaves its value open (§4.2).

#### MMP.12:5.1 - Recover a split whose contrast is weakly observed

Suppose two nonnegative loads x1 and x2 have exactly known total s=3. A second channel measures a small contrast:

`d=x1-x2; z=0.01*d+e; |e|<=0.02.`

All values are expressed in fixed normalized units. The recorded z is 0.03. The inverse relations are `x1=(3+d)/2` and `x2=(3-d)/2`, so nonnegativity gives -3<=d<=3. The error account gives 1<=d<=5; jointly, the compatible contrasts are 1<=d<=3.

If the question concerns the total or whether d is positive, the known total and the compatible contrast range answer it. A simulation that needs one nominal split must introduce a selection. Suppose its stated reconstruction requirement is to limit the contribution of channel error to at most 1 contrast unit, while accepting at most one-half shrinkage toward balanced loads. This is a modeling preference for the nominal input, not additional evidence that the loads are equal.

Use the objective

`J_lambda(d)=(0.01*d-0.03)^2 + lambda*d^2; -3<=d<=3.`

Its unconstrained minimizer, whenever it lies in that interval, is

`d_lambda=0.01*z/(0.0001+lambda).`

The data-error contribution is bounded by `0.01*0.02/(0.0001+lambda)`. The bound is attained at d=1 and e=0.02 for any nonnegative strength, since both estimates with and without error lie in the admitted interval. Limiting this contribution to 1 therefore requires lambda>=0.0001. The exact-data shrinkage fraction is `lambda/(0.0001+lambda)`; making it at most one-half requires lambda<=0.0001. These two declared requirements select lambda=0.0001.

The nominal result is d_lambda=1.5, hence (x1,x2)=(2.25,0.75). Its predicted contrast record is 0.015, leaving residual 0.015 within the supplied error bound. For this fixed strength, the interior reconstruction gain is 50, compared with 100 for direct inversion. Projection onto the admitted interval cannot increase that gain.

Could we increase the weight lambda until the residual reaches 0.02? At `lambda=0.0002` the reconstructed contrast is 1 and the residual is 0.02. This fits the measurement, yet loses two thirds of an exact contrast. It violates the nominal input requirement.

Return to the selected weight `lambda=0.0001` and examine its bias. If the underlying contrast were d=1 and the error e=0.02, direct inversion would return 3 and this regularized rule would return 1.5. If the underlying contrast were d=3 with e=0, the same observed record would make direct inversion correct and the regularized rule would understate the contrast by 1.5. These are two constructed compatible cases.

What if you may report any real number and want the smallest worst-case absolute error for this record? The compatible interval is [1,3], and both ends are attainable. Any number lies at least half the interval length from one of the ends, since the distances to the two ends sum to at least that length. The midpoint 2 reaches this lower bound. Its maximum error is 1, compared with 1.5 for the nominal value 1.5. The earlier choice answered the separate requirements on channel error and shrinkage.

**Changed condition.** A new acquisition reports the same z=0.03 with supported error bound 0.002. The compatible interval is now [2.8,3]. Direct inversion has data-error contribution at most 0.2, already below the allowed 1. Among weights meeting the error limit, choose lambda=0 if you want the least shrinkage. Direct inversion then returns d=3. Report the compatible interval [2.8,3] alongside it. To minimize worst-case absolute error over that interval, use its midpoint 2.9, with maximum error 0.1.

Keeping the old strength `lambda=0.0001` would return d=1.5 and residual 0.015, incompatible with the new error bound. The smaller measurement error changes which rule can serve the original use.

#### MMP.12:5.2 - A circulation selected away by minimum norm

Three stores exchange material around a directed cycle. Let the nonnegative transfers be a from the first to the second, b from the second to the third, and c from the third to the first. Their stock changes are

`F(a,b,c)=(c-a, a-b, b-c).`

Observed zero stock changes allow every (a,b,c)=(t,t,t) with t>=0. Minimizing a^2+b^2+c^2 selects t=0. The minimizer is unique, yet a circulation of one unit gives exactly the same records. Minimum norm has supplied a nominal no-circulation choice, not evidence that no transfer occurred.

A question about net stock change is already settled. A question about gross transported amount 3\*t remains unresolved unless the subject account supplies another restriction or observation. If the stores can circulate material during unchanged stocks, using the minimum-norm answer as measured throughput would erase the quantity being sought.

#### MMP.12:5.3 - An accumulated quantity with an unstable derivative

In a continuous model on the normalized time interval [0,2\*pi], accumulated activity is N(t), and its rate is r(t)=N'(t). Consider

`N(t)=2*t; N_k(t)=2*t + sin(k*t)/k`

for positive integers k. Their maximum difference is 1/k, tending to zero. Their rates are 2 and `2+cos(k*t)`, whose maximum difference remains 1. Both accumulated curves are nondecreasing. Thus nonnegativity of the rate does not remove this instability in the maximum norm.

A justified bound on rapid rate variation, or a penalty on changes in the rate, can suppress the oscillatory alternative. It also risks suppressing a real short surge. Specify which temporal detail the receiving use needs before selecting that structure.

If the use needs only the total over this interval, both curves give 4\*pi. Recover that target from the endpoints without differentiating. For a fixed sampling interval a finite-difference inverse is continuous, but its error amplification grows as the interval shrinks; this differs from the discontinuity of the function-space inverse just exhibited.

**If the current rate is needed, how far back should we look?** Suppose the errors in the readings of N are each bounded in magnitude by delta. Suppose also that `|r(t)-r(s)| ≤ M*|t-s|` over the interval in use. If you have a reading at t and another at t−h with h positive, estimate r(t) by

`[N_delta(t)-N_delta(t-h)]/h`.

The reading errors contribute at most `2*delta/h`. A common additive offset cancels. With exact endpoints the quotient is the average rate. The difference from the rate at t is bounded by the average of `M*(t-s)` from t−h to t, which is `M*h/2`. Add these two contributions to bound the error in the current rate (§4.4).

For fixed positive delta and M the derivative of `2*delta/h + M*h/2` with respect to h is `-2*delta/h^2 + M/2`. The bound falls up to `h=2*sqrt(delta/M)` and rises thereafter. In a finite set of available gaps, take that gap if present. Otherwise compare the bound at the nearest smaller and larger available gaps, using the one available side if necessary. With zero reading error and M positive, take the shortest gap. With M=0 a longest gap suffices. If the bound is too large, try tighter joint information about errors or rates. The bound alone does not establish that every estimator would fail. Section 11 gives conditions under which the optimal gap also attains a lower bound for the entire signal class.

### MMP.12:6 - Bias-Annotation

The quadratic case makes sensitivity and shrinkage calculable. A smoothness preference can remove discontinuities; a sparsity preference depends on the representation; a learned preference can lose features absent from its construction cases.

The derivations in §5 establish consequences of stated premises. For a claim about a physical or organizational situation, establish those premises in the field. A consequential use may require stronger evidence or a validated bound on the target.

### MMP.12:7 - Conformance Checklist

- The target and forward relation are recoverable, including consequential unknown influences, units and record-error assumptions.
- Compatibility with one report is distinguished from equality of ideal records or record laws. Which changes in the unknowns leave the target unresolved even with ideal data? Which change the data so little that uncertainty can mask a consequential target difference? If a target can be recovered directly or bounded closely enough, the remaining unknowns need not be reconstructed.
- Each hard restriction or penalty has a subject justification or an explicit nominal-selection purpose. Its excluded or discouraged variation is identifiable.
- The strength choice exposes both sensitivity reduction and target loss. A changed observation condition is carried through that choice.
- Existence, uniqueness, stability, vanishing-noise recovery and solver convergence are claimed only at the scope established for the formulation.
- For a claim of compatibility, the forward residual meets the measurement and model error conditions and all other restrictions hold. Report what remains uncertain and which features depend on the chosen regularization.

### MMP.12:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| A unique penalized minimizer is reported as an identified subject value. | Check what the records identify and whether the minimizer fits the observation limits. Show what the penalty favours, which alternatives remain possible and what the choice assumes. |
| A smaller residual is treated as a better reconstruction. | Compare propagated error and regularization bias for the required target, as in :5.1. |
| An old penalty is retained after the noise or forward relation changes. | Recalculate its discrepancy, sensitivity and lost target detail under the changed condition. |
| A smooth or learned reconstruction is used for a feature its construction suppresses. | Change the restriction or return the feature as unresolved. Section 5.3 proves instability and explains why smoothing could hide a surge. |
| A solver's convergence is offered as stability of recovery. | State the fixed computational problem solved and separately establish sensitivity or the noise-dependent limit. |

### MMP.12:9 - Consequences

The practitioner obtains a reconstruction problem with visible reasons for its additional structure. Some questions become cheaper because a stable total or bound replaces full reconstruction. Others gain a useful nominal estimate at the cost of explicitly accepted bias.

The formulation also locates a failed use: unsupported regularity, an unresolved invisible direction, an inadequate forward relation or insufficient numerical control call for different contributions.

### MMP.12:10 - Architectural Rationale

The forward relation determines what the records respond to. The target determines which unresolved variations matter. Regularization determines which remaining variations the reconstruction discourages. Keeping these three contributions separate explains why one fitted answer can be useful for a nominal simulation yet inadequate as evidence about the subject.

This method extends compatible-case interpretation by constructing the recovery rule, choosing its strength and analyzing its induced loss. The distinction from computational approximation preserves the ability to solve the chosen equations accurately while still revising their recovery assumptions.

### MMP.12:11 - SoTA-Echoing

**How should a needed reconstruction be stabilized at the available accuracy?** Compare direct inversion or least squares, a sufficient bound (C.16.IR) and regularization. Start with the quantity the recipient will use. If a bound settles the question, stop there. Otherwise compare how much each rule amplifies the admitted errors and what it loses even on exact records (§§4.2–4.5). In §5.1 a bound settles the sign without selecting a split. Direct inversion has gain 100. When the measurement error bound drops to 0.002, its contribution to the contrast error is at most 0.2, within the unchanged limit of 1. We can then obtain a nominal split without shrinkage. To minimise worst-case absolute error for a given record, compare estimates over all compatible target values. For a closed bounded interval of real values, its midpoint attains that minimum when any real estimate is permitted.

**Adopt** the separation of propagated error and bias in [Clason, *Regularization of Inverse Problems*, Chapter 4, (4.2) and (4.4), Chapters 6–7](https://arxiv.org/pdf/2001.00617v4#page=35). A discrepancy rule with threshold `tau*delta` for `tau>1` can accept a residual larger than delta. This is why §§4.4–4.6 distinguish selection, compatibility and the target criterion. Check the assumptions on the forward operator for the result you use. Justify the penalty by properties of the subject or by the stated purpose of a nominal selection. Reopen the choice when a simpler recovery suffices or a change in errors or model defeats the selected strength.

**When can a learned regularizer change that choice?** **Adapt** the distinction between reconstruction fit and recovery guarantees from [Bednarski and Roith, *Introduction to Regularization and Learning Methods for Inverse Problems*, arXiv:2508.18178v1, §§1.3–1.4, 2.3 and 3.2–3.3](https://arxiv.org/html/2508.18178v1). Its comparison of classical and data-dependent regularization shows how the training distribution and parameter rule affect the resulting guarantee. In §§4.3–4.5 check those conditions for the data used to learn R and the observations on which you plan to use it. If a simple penalty loses a required feature, compare a learned alternative on that feature and include its preparation cost.

[Haimovich et al., *Differentiator for Noisy Sampled Signals with Best Worst-Case Accuracy*, Algorithm 1 and Theorem 1](https://arxiv.org/pdf/2106.05320#page=3) consider measurements at times `0,T,...,kT` with positive T and integer k ≥ 1. **Compare** their worst-case guarantee with §5.3. Use their full class of differentiable signals whose derivatives have global Lipschitz constant at most M and arbitrary errors of magnitude at most delta at each sample. Here M and delta are positive. Additional restrictions on the initial value, the sign of the rate or the joint errors can change the conclusion.

Let K be the smallest positive integer satisfying `K(K+1) ≥ 4*delta/(M*T^2)`. This is where the bound in §5.3 first stops decreasing. Increasing the gap from `j*T` to `(j+1)*T` changes it by `M*T/2 - 2*delta/(T*j*(j+1))`. With `h = min(k,K)*T`, write `B = M*h/2 + 2*delta/h`. Theorem 1(a,c,d) gives width `2B` for the possible current derivatives when all readings are zero. A point estimate using only readings up to the present cannot guarantee absolute error smaller than B over this class. On that record, an interval of smaller radius around the estimate would fail to cover all possibilities. Applying the difference quotient in §5.3 to the current reading and the one h earlier already guarantees error at most B. To repeat the estimate at each tick, keep access to the reading the required number of steps back.

For a **particular history**, additional readings can narrow the interval. You can intersect the bounds from several gaps ending at the current sample. Algorithm 1 uses constraints across the sample history to enclose the current derivative. For a compatible history use the midpoint for an error bound of half the enclosure width. The theorem gives a worst-case guarantee, while a claim of the tightest interval for these particular readings needs its own justification.

[Hertrich et al., *Learning Regularization Functionals for Inverse Problems: A Comparative Study*, arXiv:2510.01755v2, §§5.1–5.5, especially Figure 3](https://arxiv.org/pdf/2510.01755v2#page=21) compare reconstructions across imaging tasks and training conditions. They report evaluation times for their first experiment. In Figure 3, reconstructed geometry can look plausible and differ from ground truth. **Reject** using the ranking on these images to select a regularizer for a different task. In §4.3 compare recovery of the required feature under your observation conditions. Reconsider the choice if a learned alternative preserves that feature better at an acceptable total cost or if the observation model or subject domain changes.

### MMP.12:12 - Relations

- **Uses MMP.11** to construct the model family from which the forward relation is assembled, and **MMP.7** when a probability law of records is needed.
- **Uses C.16.MR** for a missing measurement relation and **C.16.IR** for compatible alternatives and sufficient target bounds. Adds regularized formulation, strength selection and analysis of induced sensitivity and loss.
- **Uses MATH.20** for error and target bounds. **CMP.6 and CMP.8** supply an iterative obtaining method or controlled approximate computation for the selected problem.
- **Supplies statistical inference** with the target, observation account and unresolved dependence on added assumptions when an estimate's probability or uncertainty is needed. **Supplies observation design** with the distinctions an additional observation would need to resolve.
- **Returns to B.5.RR and B.5.MPC.R** when the required result changes the mathematical, subject or computational contribution. C.39 can use that result to construct a missing contribution to obtaining or using observations; C.32.MWA.PP compares its working arrangement.

### MMP.12:End
