## C.29.2 - Computational Formulation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative when this Method is selected; worked cases retain their stated assumptions.

### C.29.2:1 - Problem frame

**Use this when.** You know what a mathematical answer would mean, but the available expression, data and operations do not yet explain how to obtain it. An equation may characterize a solution without giving a procedure; a proposed procedure may need information its stored state has discarded; or a short calculation may expand into an unaffordable representation.

Try a permitted change in the input. If that calls for a different result, find how the computation can tell the two inputs apart. For example, if an executor must accept either “increment, then double” or “double, then increment”, storing only the two operation names loses a distinction: on input 3 the required answers are 8 and 7. Ordered instructions and a current position make that distinction operable.

**The object being developed** is a computational construction for a stated question: represented quantities or state, computational rules, and a way of obtaining and interpreting the requested result. *Computational formulation* names this work. The construction may leave evaluation order to a solver or describe a stochastic or continuing process. Its account can be a short derivation, pseudocode or a program with an explanation; these are ways to communicate the construction, not additional required records.

**Intended reader.** A practitioner who can state the working question and read its subject mathematics, and who needs to recover, construct or commission the computation. Elementary arithmetic and following a sequence of instructions suffice for the first case. A numerical or quantum-modeling case additionally supplies its mathematical assumptions locally; developing a production solver still needs that discipline's preparation.

Computational thinking is the wider practice. This pattern covers formulation: represented inputs and state, computational rules, a way to obtain and interpret the output, and the argument and resource account needed for its use. Algorithm design, numerical analysis, programming-language design, learning and distributed computation supply deeper construction methods.

**Family relation.** C.29 groups methods for constructing, transferring and realizing interpretable mathematical accounts. C.29.2 contributes a computational formulation by composition and result use; it does not inherit every step or recording option of C.29. C.29.1 supplies a needed result-transfer argument. C.29.3 connects a computation with a system that prepares, performs and exposes its result. Enter this pattern directly when the working question is already available.

**First useful result.** Return a formulation with an applicable way to obtain and interpret the requested result under stated conditions, or a demonstrated obstruction and the construction still needed. A justified restriction, error bound or resource rejection may finish the current question.

**Ordinary non-use.** Use an already adequate local calculation or implementation directly when its inputs, operations and result are understood. Open C.29.1 for an unsettled transfer between accounts, C.29.3 for an unsettled execution correspondence, or the subject method when that is the only missing contribution.

### C.29.2:2 - Problem

Knowing a condition that the answer satisfies does not always tell a practitioner how to get that answer. Writing `y = argmin f(x)` specifies a selection problem; it supplies a computation only together with a way to represent and search or otherwise solve the admitted problem. Conversely, a running procedure may return a value without establishing that it satisfies the requested condition.

Three failures make this gap expensive:

- A representation gives the same value to inputs that need different answers. No later procedure using only that representation can recover the missing distinction without another input.
- An operation such as “solve”, “update” or “sample” hides the construction that is unavailable. Giving it a name does not make it elementary or obtainable.
- A procedure is assessed under the wrong semantics or cost model. Exact integers, fixed-width words and rounded values have different operations; a single arithmetic instruction may manipulate a growing number of bits.

The repair is to connect the requested answer to a construction, then follow the construction's meaning and costs. It need not start by writing software. A hand calculation, an invariant or a storage count can locate the decisive obstacle first.

### C.29.2:3 - Forces

| Force | Choice the practitioner must make |
| --- | --- |
| Answer specification and obtaining a result | Work back from the requested answer and its tolerance to operations the performer can use (§4.1). Check what they produce. |
| Sufficient state and affordable representation | Retain distinctions needed by later steps without storing the whole history by default. |
| Familiar algorithm and problem-specific structure | Reuse an understood construction when applicable; exploit special structure when its gain warrants another argument. |
| Exactness and useful approximation | Match error to the receiving question instead of treating every real number as exactly available or every approximation as adequate. |
| Transparent procedure and resource efficiency | A simple construction can be a good first answer or reference calculation even when a different implementation is needed at scale. |
| Abstract operations and executing capabilities | Let available system operations inform formulation while keeping their physical correspondence separately established. |

### C.29.2:4 - Solution

Establish how the computation obtains the requested result and why that result has the required meaning. Read the following steps as connected work with returns: an unaffordable state, an unavailable operation or a failed argument can change an earlier choice. Begin with any contribution already available.

#### C.29.2:4.1 - Specify the answer before selecting its representation

Locate the step that needs the answer, starting from the request if there is one. Work back from that step and any applicable acceptance rule to the properties the output needs. Where possible, try varying one output value. If the recipient can use one but must reject the other, express the reason in terms of the inputs and output. Check the task for the full range of inputs, the operations it permits and what else the recipient must receive, such as grounds for rejecting a candidate. This gives you a test for a proposed answer. You still need a way to obtain one.

* **Value, bound or witness.** Work back from a result you could recognise to an operation that could produce it (§4.3). For a finite search, establish that the candidates cover the allowed possibilities and test each as needed (§4.5). If you also owe a negative verdict, show how to rule out all candidates. A search can find a witness whenever one exists yet run forever when none does.
* **Approximation.** Bound the error in the requested quantity. For absolute error use `|y_hat - y| <= epsilon`. Relative error needs care near zero. A small residual in another equation or a favorable average can leave this error open.
* **Distribution, samples or statistic.** Specify the random quantities and event behind a probability guarantee. For distributional accuracy, name the events, statistics or distance. Obtain a sampler for draws. To infer a population quantity from a sample average, justify the connection. Price the construction actually needed.
* **Continuing response.** Follow the arrival of each input to the performer who must respond. At each choice use only what that performer can then know. Try two later requests to find a conflict. For a guarantee, keep one response for each group of histories the performer cannot yet distinguish. Check that every possible next request still admits a timely response on the information then available. Continue that check at each choice (C.29.3 §4.3).

If the computation must give one exact value from the representation alone, inputs sharing it must require the same value. When any satisfactory witness will do, one common witness can suffice. Show how to obtain the acceptable answer. Restore a missing distinction, change representation or agree on narrower scope (C.29.1).

#### C.29.2:4.2 - Choose represented state and operations together

Choose state and operations together. An integer, interval and symbolic expression for one quantity support different next moves.

* **State.** Trace the first operation from the input and the next one from its result. Include the position in the instructions and any temporary values still needed. Give each stored value an initial meaning and show how the operation updates it. Try changing the history without changing what the computation has stored. Continue both histories with the same input. If they require different responses, work back to where the information first became available and arrange to retain or recover it (A.3.3).
* **Operations.** State what each elementary operation means. Exact addition or wraparound? Compare rationals or rounded readings? Include implementation conditions and cost when consequential.
* **Equations and constraints.** Mark what is given, what you can choose and which results must follow. To reverse the question, release the value that is now to be found. Keep independent constraints on it. Isolate an unknown where the relation and its domain allow it. Substitute into the remaining relations and retain the reconstruction rule. Where several values fit, carry every branch needed by the question. Solve the coupled remainder together. Derive consistent initial values from the constraints. A solver’s starting guess supplies no extra condition. Choose the numerical procedure and its accuracy separately.

**How can I give the executor another operation?** Try making the part that varies an input. List the elementary operations the executor already performs. Give each a distinct instruction and specify its operands. To implement a sequence, keep the current values and the position of the next instruction. Apply its operation, update those values and advance the position. Check which expressions the executor can distinguish and how it interprets them (A.6.3.RT §4.1). For a device, establish which inputs, changes and readings it permits (C.29.3). If every sequence misses a required effect, changing the instruction names cannot supply it.

#### C.29.2:4.3 - Obtain the computational construction

Look first for an applicable calculation. Follow a solved instance or a library call back to the inputs, steps and assumptions it needs (B.5). If you have only a specification, try expressing the required output using operations you already have. Work back from one such operation to its inputs until you can obtain them or locate the missing operation. Check executability and interpretation, including the inputs, guarantees and failures of libraries and solvers.

**Can we test the result without computing it in full?** [Work back through the calculation](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394344---which-paradigm-should-i-learn-or-invent). Write the test on the output first. For a terminating deterministic step `f`, replace the output in the test `Q` by the expression that computes it from the input `x`. Try simplifying the resulting test `Q(f(x))`. Check that the arithmetic and domain justify the simplification. Without simplification the substitution may save no work. Compare the exact test with the approximation in §5.2. For repeated use, compare preparing a test for many inputs with preparing a state that can answer many tests.

For a longer computation, ask what the next step could require from each earlier result. Try retaining just those answers. Can you also update them from what you kept (§4.2 and [C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer))? If every available operation preserves a restriction the result must break, work back from the required change and forward from the effects you can produce ([C.39.INV §§4.1–4.4](106-c-39-inv---invent-a-method.md#c39inv4---solution)). Try changing what is represented so an available operation has the required effect. Check the return to the original question. Specify a missing contribution by inputs, available operations, required result and constraints (C.39). To vary a construction or design a search, use C.40. When changing the representation (§5.3), specify how to update it and recover the required output. Bound the error and peak storage, including conversions ([two directions](../../library/reference/08-library-reference-7---how-the-language-makes-connected-work.md#libraryreference7333---which-way-of-thinking-should-i-learn)).

##### C.29.2:4.3.1 - When does capacity tell me every attainable amount?

Which targets can I reach, and how? Take a finite list of independently optional increments, each a positive integer in one exact unit. Each may be used once. A whole lot that can be taken or left contributes one such increment. Start with zero. An increment of size w leaves every old sum available and adds a copy of those sums shifted by w. These are all the choices.

**Try one interval first.** Sort the increments in increasing order, keeping ties. Initially P = 0. Suppose we have reached every integer from 0 through P, the sum so far. If `w ≤ P + 1`, the shifted interval starts at or before the next integer. Increase P by w. At the first failure, P + 1 is impossible. The preceding increments fall short and each remaining one is larger. Passing every step therefore justifies keeping capacity alone for possible totals. To construct a selection for any such target, work backwards through the list. Take the last increment if the target exceeds the sum before it. Subtract what you took and repeat. The interval argument ensures the remainder fits at each step.

**If there are gaps**, a failed scan can still settle a small target. For requests up to a nonnegative integer T, start with just entry 0 marked in a table from 0 to T. For each increment w visit t from T down to w. Mark t if `t − w` is marked. Keep existing marks. Going down reads the old table, so an increment cannot be used twice. To name a selection, record the increment’s index when each sum is first reached and follow the subtractions back to zero. The recorded increments then come from successively earlier steps.

**If the value of a selection matters**, assign a score v to each increment w. For additive scores keep the best score D(t) at each attainable sum. Initially only D(0) = 0 is available. In the same descending order take the better of

`D(t)   and   D(t − w) + v`

among available candidates. The two cases again exhaust the choices. Earlier choices with the same sum can use the same remaining increments. For the optimum value, keep just the best score. If all optimal selections are due, preserve or reconstruct all ties. If neither exists leave t unavailable. Keep a negative score if it is the best attainable. For a minimum take the smaller. With just group subtotals S and a score c per unit in that group, take the best of `D(t − x) + c·x` over feasible x in S using the table **before** this group. To return an optimizing selection retain the choices by stage or recompute them. A later improvement can overwrite a predecessor. With group tables this recovers group amounts. To identify the increments, keep a witness for each amount you need or arrange access to the lists (C.29.3:4.3.1).

**Price the alternatives.** The scan takes linear work after sorting. Allow T + 1 entries and at most n(T + 1) updates for n increments. When processing whole groups, allow two such tables and up to T + 1 visits per listed group value. Allow space for the input and any reconstruction. Count the bits for indices and signed scores. The table grows with the amount, which can be enormous even for a short list. An index of possible totals can cost more than the original list. For repeated use compare preparing it once with recomputing from that list. Try the capacity bound first if it can settle the decision (C.29.1:4.5).

#### C.29.2:4.4 - Explain the result and progress

Trace a particular input when its result is wanted or the state, order or output meaning is unclear. For a whole class derive the result from the operations.

* For a loop, try describing the answer for the part already processed. For a running count this can be “after reading the first `j` items, `s` counts the successes among them”. Both numbers may change. Check the statement before the first iteration. Assume it holds at the start of an iteration and show why it holds again when that iteration ends. Such a statement is a **loop invariant**. Derive the answer from it and the exit condition. If that leaves something missing, try including the missing relation and check the stronger statement from the start. Show separately why exit occurs, for example by a decreasing nonnegative integer. For recursion explain the base, smaller calls and combination of answers.
* For a finite composition substitution may suffice. For randomization give the probability argument. Work back from the error you need to avoid. For a guarantee about absolute error, one available argument uses its square. Whenever the error magnitude reaches a positive tolerance, the squared error is at least the tolerance squared. Elsewhere it is nonnegative. Divide an upper bound on the expected squared error by the tolerance squared to bound the probability of that event. How large a sample would make this fraction small enough? For a fixed positive number of independent readings with the same mean and finite variances, add their variances and divide by the square of the count to get the variance of the average. This is the expected squared error in estimating their common mean. If `V` is a finite upper bound on each variance, their sum is at most the count times `V`, so the expected squared error is at most `V` divided by the count. For equal variances, taking `V` equal to that variance gives equality. To keep the probability of reaching the tolerance at most `α > 0`, divide `V` by the product of `α` and the squared tolerance. Round the sample count up and use at least one reading. Recheck it if readings share a source of error, the quantity to estimate differs from their mean or the stopping rule depends on the readings (§5.5).
* For a continuing interaction, identify the responses due on particular occasions and what has to hold throughout. Check each that applies, including the intervening states where they matter. Show what lets the next step take place.

A trace covers that case. Tests can expose failures or support empirical findings. For a device or finite precision arithmetic, check how far the exact argument carries (§4.5 and C.29.3).

#### C.29.2:4.5 - Resolve accuracy and computational limits that affect the use

What operations can the recipient perform on the actual input? A finite string, a service answering questions and a sequence of approximations can represent the same value with different consequences.

**Can finer readings settle the comparison?** To decide `x ≤ c` for a rational limit *c*, obtain certified bounds `l ≤ x ≤ u`. Accept when `u ≤ c`, reject when `l > c`. Otherwise tighten the bounds, compare directly or reformulate (§5.2). If the distance from *x* to *c* is known to be at least *δ > 0*, an interval narrower than *δ* suffices. Establish what it costs to get one.

Work back from the required accuracy through output conversion, arithmetic, approximation and inputs ([C.29.1 §4.5](61-c-29-1---mathematical-result-transfer.md#c29145---derive-the-consequence-in-the-strength-that-survives)). For physical decisions include relevant measurement and model uncertainty. A common error in two readings can cancel in a difference and persist in their average (C.16.IR §4.3). A precision adequate to report a value may leave a threshold decision open. For a threshold, try carrying the comparison itself back through an increasing function on the relevant domain. When it is strictly increasing, `f(x) ≤ f(c)` is equivalent to `x ≤ c`. You may have an exact comparison even when computing either side to a chosen precision leaves the order open.

Suppose instead that for any positive rational width the supplier can return any closed rational interval of that width containing the same real *x*. You must decide for every *x*. At `x = c` the supplier can always centre the interval on *c*. After any finite number of such answers, a slightly larger *x* fits them all. The procedure would give the same answer where the two cases require different ones. **No procedure using only these replies guarantees an exact verdict in finitely many steps.** The entire sequence with widths tending to zero determines *x*. The recipient cannot wait for the entire sequence.

Change what the supplier provides or what the recipient must decide. Exact counts on a known grid can support exact comparison (C.2.3 §16.4). If either verdict is permitted in a band `[c − ε, c + ε]` for rational `ε > 0`, request width below `2ε`. Accept when `u ≤ c + ε`, otherwise `l > c − ε` permits rejection. This needs authority to use that band. With the original requirement, report an unresolved comparison if the available means leave both answers possible.

If you can list a finite domain and test each item, enumeration gives a terminating baseline. Estimate its cost. Stopping an unbounded search without an answer does not prove nonexistence. If the stored state stops changing, verify that the required accuracy is already attained or return to the arithmetic and stopping rule. The limit of the ideal iteration alone cannot warrant that conclusion.

#### C.29.2:4.6 - Calculate costs from the chosen representation

Begin with the resource that can decide the choice. For a stored array, derive how many elements the representation requires and how much storage each element occupies:

`payload storage = element count × bytes per element`.

Count each live allocation once. Two views of a 40 GiB array share its payload. Two simultaneous copies take 80 GiB, plus the original if still live. Include indices, workspace and temporary copies at the peak. A lower bound can rule out a fit. To establish a fit, bound the peak from above for one enforceable order or, if required, for all allowed orders.

Count operations and cost each one. Name the size parameters and derive the dominant term. Arithmetic steps, bit operations on growing integers, memory transfers and elapsed time give different estimates. For continuous dynamics obtain the duration and accuracy relation with C.29.3.

Include conversion, preparation and output. To price reuse on a common additive scale, subtract the cost per use after preparation from the cost per use without it. For constant costs, multiply this saving by the number of uses before the preparation becomes obsolete. Does it cover the extra preparation cost? Also check the first deadline and peak resources. An exponential output can dominate even with a small state. If over budget, locate what causes the excess and change the procedure, representation, precision, resources or agreed question. Recalculate. A limit for one representation can leave others open. Justify any reduction (C.29.1) and check its execution (C.29.3).

#### C.29.2:4.7 - Return the sufficient result and its next use

For a procedure give the operations, input and output meanings, conditions, result and cost. For an answer use an applicable result or compute it. Perform any required fresh run. For continuing service include state and progress conditions at successive inputs.

Return missing distinctions to formulation, missing algorithms to construction, numerical bounds to the numerical method and execution mismatches to C.29.3. Revising the apparatus may suggest a different computation.

A conditional procedure, a restricted result or an obstruction can be sufficient. Keep “no procedure obtained”, “this representation exceeds the budget”, “no algorithm exists in the stated model”, and “the implementation failed on this case” as different conclusions, each with its own basis.

### C.29.2:5 - Archetypal Grounding

The cases construct an interpreter, a bounded numerical approximation, a resource-sensitive representation, two computations from one system of relations, and a probability estimate with an error guarantee. Their conclusions follow under the stated mathematical and physical premises.

#### C.29.2:5.1 - Make calculation rules available as data

**Question.** A team must change an integer calculation without changing the executor. The input is an integer `x0` and a finite sequence `P` consisting of `n` instructions chosen from `increment` and `double`, followed by one `stop`. Other sequences are outside this procedure's admitted input class.

**Construction.** Store the ordered sequence and use mutable state `(p, x)`: the position of the next instruction and the current integer. Positions start at zero. The meaning of the output is the left-to-right composition of the arithmetic instructions applied to `x0`.

```text
p := 0
x := x0
while P[p] != stop:
    if P[p] == increment:
        x := x + 1
    else:                         # the admitted alternative is double
        x := 2*x
    p := p + 1
return x
```

This explains the elementary operations and their order. A parser or caller admitting other strings must validate the sequence or define the additional cases; it must not silently interpret an unknown instruction as doubling.

| Instructions and input | Initial state | After first operation | After second operation | Read at stop |
| --- | --- | --- | --- | --- |
| `increment, double, stop`; `x0 = 3` | `(0,3)` | `(1,4)` | `(2,8)` | `8` |
| `double, increment, stop`; `x0 = 3` | `(0,3)` | `(1,6)` | `(2,7)` | `7` |

**Argument.** After `p` arithmetic steps, `x` is the result of applying exactly the first `p` instructions to `x0`, and `0 <= p <= n`. Initialization gives the empty composition. Each branch applies the next specified operation and advances the position, preserving that statement. While an arithmetic instruction remains, `n-p` decreases by one and cannot be negative. At `p=n` the next instruction is `stop`, so the returned integer is the requested composition. With `P = [stop]`, the same procedure returns `x0`.

**Cost changes with representation.** Counting one step for each arithmetic instruction and the final `stop` gives `n+1` instruction steps, apart from validation and input/output costs. That does not make arbitrary-size arithmetic constant-time. Represent the magnitude in binary and retain the sign separately. Let `b0` be the binary length of `|x0|`, counting zero as one bit. Each operation increases the magnitude's length by at most one, so the current magnitude needs at most `b0+n` bits, plus one sign bit. The position and stored program need additional space.

With simple materialized binary arithmetic that scans or copies the current digits, an arithmetic step on `b` bits costs at most proportional to `b`. Summing the growing lengths gives an arithmetic-work upper bound proportional to `n*b0 + n^2` for that implementation. Add program-access costs when they matter to the estimate. A representation that treats doubling differently requires another estimate. On a fixed-width integer implementation, enough increments or doublings can instead overflow; the exact-integer argument then requires a range restriction or a different realization.

**What became possible.** The executor can perform any finite sequence of increments and doublings by reading it up to the final `stop`, subject to the storage and arithmetic limits above. [Turing's 1936 construction, §§5–7](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf), makes encoded computation rules available to an interpreter; this small case uses that constructive idea. Turing's universal-machine result concerns a richer simulation construction. Adding jumps or continuing input to this case changes its progress and cost questions and requires their own argument.

#### C.29.2:5.2 - Turn a root condition into a bounded approximation

**Question and representation.** Return a rational approximation `y` to the positive root of `z^2 = 2` with `|y - sqrt(2)| <= 0.001`. The equation characterizes the root. The requested rational output still needs a way to compute it. Use exact rational arithmetic in this construction.

The initial interval is `[l,u] = [1,2]` because `1^2 <= 2 <= 2^2`. For nonnegative arguments squaring is increasing, so a comparison of the midpoint's square with 2 determines which half still contains the root.

```text
l := 1
u := 2
epsilon := 1/1000
while u - l > 2*epsilon:
    m := (l + u)/2
    if m*m < 2:
        l := m
    else:
        u := m
return (l + u)/2
```

**Meaning and argument.** We want the midpoint to approximate the root, so keep the root between the endpoints. Initially `1 <= l <= sqrt(2) <= u <= 2`. If the midpoint squared is less than 2, the root is above the midpoint. Otherwise the root is at or below it. Each update therefore leaves the root in the new interval and halves its width. After `k` iterations that width is `2^(-k)`. The returned midpoint therefore differs from the root by at most `2^(-k-1)`. Choosing the first `k` for which this is at most `epsilon` supplies both the stopping rule and a finite bound on the iteration count for every positive requested tolerance.

| Halvings | Retained interval |
| --- | --- |
| 0 | `[1, 2]` |
| 1 | `[1, 1.5]` |
| 2 | `[1.25, 1.5]` |
| 3 | `[1.375, 1.5]` |
| 8 | `[1.4140625, 1.41796875]` |
| 9 | `[1.4140625, 1.416015625]` |

After nine halvings, return `1449/1024 = 1.4150390625`. Its error is at most `1/1024 = 0.0009765625`, which satisfies the requirement. The interval argument establishes the bound without requiring a previously calculated decimal expansion of the root.

Now suppose the receiver asks whether the root is at most 1.415. The accepted midpoint is slightly above 1.415, and the ninth bracket contains values on both sides. In this case a single exact comparison settles the new question. On the positive half-line squaring preserves order, and `1.415² = 2.002225 > 2`, so the root is below 1.415. The midpoint remains a valid answer to the original approximation request.

**Resource and accuracy consequences.** There are nine midpoint-square comparisons in this case. For finer tolerances, the dyadic numerators and denominators grow; a count of comparisons alone does not include the growing cost of exact squaring. A finite precision version must preserve the bracket decisions and avoid a midpoint that rounds to an endpoint while the tolerance remains unmet. Output rounding also consumes accuracy. These are returns to arithmetic and representation choices, not evidence that the exact rational construction failed.

For a costly general continuous function, an established bracketed method using interpolation may save function evaluations. Bisection remains useful when a simple interval argument and predictable reduction are worth the extra evaluations. For a function not known to be continuous, a sign change alone does not justify this root argument. A demand for an exact finite decimal expansion of this irrational root changes the answer format to an impossible one; an exact symbolic expression or a rational approximation is a different, obtainable request.

#### C.29.2:5.3 - Count a dense state before allocating it

**Question.** Can a proposed dense numerical pure-state array for 50 qubits fit in a 64 GiB memory budget? The representation stores one complex amplitude for each binary string of length 50. There are two choices at each position, hence `2^50` entries. Stipulate 16 bytes per stored complex value: two 8-byte components.

The payload alone is:

`16 × 2^50 = 2^54 = 18,014,398,509,481,984 bytes`,

or `16 PiB = 16,777,216 GiB`, where `1 GiB = 2^30 bytes` and `1 PiB = 2^50 bytes`. Since `64 GiB = 2^36 bytes`, the payload exceeds the budget by a factor of `2^18 = 262,144`. Workspace, copies and indexing cannot reduce this payload requirement. This rejects the proposed dense allocation without building the simulator.

**The count is tied to a representation.** It says nothing by itself about the cost of every way of answering a quantum-modeling question. Using 8 bytes per amplitude halves the payload to 8 PiB and still fails this budget; it also changes numerical precision. Discarding small amplitudes requires an error argument for the requested output. Calling the representation sparse supplies no bound on the number of retained entries or on growth during its operations.

**Construct a restricted alternative.** Suppose the admitted states are products of 50 normalized single-qubit pure states, every operation is a single-qubit unitary gate, and the requested output is the probability that a named qubit is read as 1. Store the 50 pairs `(alpha_i, beta_i)` instead of the full array. The corresponding joint amplitude for bit string `s` is the product, over positions `i`, of `alpha_i` when `s_i=0` and `beta_i` when `s_i=1`.

Initialize each pair from its supplied single-qubit state. For a gate with unitary 2-by-2 matrix `U` on qubit `i`, replace just that pair by `U*(alpha_i,beta_i)`, retaining the old two values while computing both new ones. The tensor-product rule preserves the product form, and unitarity preserves the pair's normalization. For normalized pairs, return `|beta_i|^2`. The payload is now `50 × 2 × 16 = 1,600 bytes`, with additional algorithm and representation overhead to be counted separately.

Starting with all pairs `(1,0)`, apply the Hadamard operation `(a,b) -> ((a+b)/sqrt(2),(a-b)/sqrt(2))` to the first pair. It becomes `(1/sqrt(2),1/sqrt(2))`, and the requested probability for the first qubit is `1/2`. The construction uses a fixed number of complex operations per gate and stores only the pairs. Its structural factorization is exact under the admitted model; stored numerical coefficients still require their precision account.

An entangling gate can invalidate that representation. The two-qubit state with nonzero amplitudes `1/sqrt(2)` at `00` and `11` and zeros at `01` and `10` cannot be one product: nonzero `alpha_0*alpha_1` and `beta_0*beta_1` would make all four factors nonzero, contradicting a zero cross term. The product procedure must therefore reject that extension or receive a richer representation and update algorithm. Even in the product class, requesting all `2^50` amplitudes explicitly restores an exponential output count.

**First result and next contribution.** The original dense proposal is ruled out. The factorized procedure answers the separately stated restricted question; it is not a replacement for an unspecified general circuit. To continue, recover the input-state and gate family, requested observable or samples, and tolerated error, then obtain and cost an applicable domain algorithm. The general method supplied the count and the construction question; quantum simulation supplies the representations and update/readout algorithms.

#### C.29.2:5.4 - Obtain different computations from the same circuit relations

**Model and questions.** An ideal resistor and capacitor are connected in series to a voltage source. Let `i` flow toward the capacitor's positive plate, `v_R` be the resistor's voltage drop in that direction, and `v_C` the capacitor voltage. Use `R = 10 ohm`, `C = 0.1 F` and these relations:

```text
v_s = v_R + v_C
v_R = R*i
i = C*dv_C/dt
```

The equalities do not assign a computational direction. One question supplies the source voltage and asks for current; another supplies a desired current and asks for the source voltage. Keep the component relations while changing which quantities are given and which must be obtained.

**Voltage given: construct the trajectory and its readouts.** Take constant `v_s = 12 V` and the initial condition `v_C(0) = 2 V`. Substitute the first two relations into the third:

`dv_C/dt = (v_s - v_C)/(R*C)`.

The reduced differential state is `v_C`. Retain `v_R = v_s - v_C` and `i = (v_s - v_C)/R` as readout expressions, so eliminating those variables from the state does not remove the requested outputs.

Here `tau = R*C = 1 s`. Put `z = v_s - v_C`; then `dz/dt = -z/tau` and `z(0) = 10 V`. Thus `z(t) = (10 V)*exp(-t/tau)`: differentiation gives `dz/dt = -z/tau`, and substitution at zero gives the prescribed initial value. Recover the original quantities as `v_C = 12 V - z`, `v_R = z` and `i = z/R`. At `t = tau*ln(2)`, the exponential is `1/2`, so the returned quantities are `v_C = 7 V`, `v_R = 5 V` and `i = 0.5 A`.

**Current given: choose another computational dependency.** Now require `i(t) = 0.5 A` and keep `v_C(0) = 2 V`; the source voltage is to be found. The same relations give `dv_C/dt = i/C = 5 V/s`, hence `v_C(t) = 2 V + (5 V/s)*t`. Then `v_R = R*i = 5 V` and `v_s(t) = 7 V + (5 V/s)*t`. At `t = 0.1 s`, return `v_C = 2.5 V`, `v_R = 5 V` and the required `v_s = 7.5 V`.

Release the earlier condition `v_s = 12 V` when making `v_s` an unknown. Keeping it would contradict the new question already at `t=0`, where the relations require `v_s = 7 V`. This change chooses another computation from the model; whether a source can deliver the resulting waveform is a C.29.3 question.

**Structural reduction and numerical choice are separate.** The substitutions remove algebraic unknowns and retain their reconstruction formulas under `R,C > 0`. They do not select a time-stepping algorithm. The closed form is adequate for the constant-voltage question above. A numerical variant could instead take a forward Euler step:

`v_C_next = v_C + h*(v_s - v_C)/(R*C)`.

With `h = 0.1 s`, its first step gives `v_C_next = 3 V`, from which the readouts are `v_R = 9 V` and `i = 0.9 A`. The closed form gives `v_C(0.1 s) = 12 V - (10 V)*exp(-0.1) ≈ 2.95162582 V`; this step's voltage error is about `0.04837418 V`. Selecting a step rule and size therefore needs the requested accuracy. The exact elimination of `v_R` and `i` did not cause that time-discretization error.

**Consistent initialization is another problem.** In the voltage-given question, the prescribed `v_C(0)=2 V` and `v_s(0)=12 V` force `v_R(0)=10 V`, `i(0)=1 A` and `dv_C/dt(0)=10 V/s`. An initializer's guess `i(0)=0 A` may be replaced while finding these values. Making `i(0)=0 A` an additional required condition instead contradicts the relations. The capacitor's prescribed initial voltage represents an initial physical condition in this model. A starting guess guides numerical search; the resulting numerical approximation is assessed against the initial constraints and required accuracy.

For a larger differential-algebraic model, obtain the needed consistent-initialization, tearing or index-reduction Method from that discipline. Return the equations, givens, initial constraints and requested readouts with the unresolved question. A numerical initialization failure alone does not establish that the constraints are inconsistent; the contradiction in this small case follows from the displayed algebra.

#### C.29.2:5.5 - Construct a probability estimate with a specified error guarantee

**Question and available operation.** Estimate a fixed unknown probability p from independent binary observations X_1,...,X_n with the same probability p of 1. Require the procedure's probability of an error of at least 0.05 to be at most 0.05, for every p in [0,1]. The sampling operation and its independence are premises supplied to this construction; C.29.3 examines their realization.

**State and procedure.** Retain two integer counters: observations read j and ones observed s, initially zero. For each observation x, set s = s+x and j = j+1. After the selected n observations, return p_hat = s/n. The invariant is that s counts the ones in the first j observations. Thus the counters obtain the sample mean without retaining every observation.

**Choose n from the guarantee.** For a binary observation, E[X]=p and Var(X)=p\*(1-p) ≤ 1/4. Averaging the expectations gives E[p_hat]=p. To bound the variance we use independence. The variances add for the sum, and division by n divides the variance by n², giving Var(p_hat) ≤ 1/(4\*n). On the event |p_hat-p| ≥ epsilon, the squared error is at least epsilon². Therefore

~~~text
epsilon² * P(|p_hat-p| ≥ epsilon)
    ≤ E[(p_hat-p)²]
    = Var(p_hat)
    ≤ 1/(4*n).

P(|p_hat-p| ≥ epsilon) ≤ 1/(4*n*epsilon²).
~~~

Taking n = 2,000 makes the bound 0.05 at epsilon = 0.05. The guarantee concerns repeated executions under the sampling model; it is not a posterior probability assigned to p after seeing one estimate. For instance, s=1,100 returns 0.55, while the guarantee still belongs to the stated procedure.

Suppose the recipient will act on one fixed sample of 2,000 observations when its mean is at least 0.55. If the true probability is at most 0.50, that action requires an estimation error of at least 0.05. The derived bound therefore limits the chance of taking that action under any such p to 0.05. Repeatedly inspecting interim means and acting at the first crossing changes the rule and requires its own error argument.

This construction consumes 2,000 observations and counter updates. Each counter needs 11 bits to represent values through 2,000; the output can be retained as the rational s/2,000. Include the cost of obtaining an observation when that cost matters. This conservative bound already supplies a finite construction; a sharper concentration argument can reduce the required observations when that saving is worth obtaining.

**Change the sampling premise.** If every read repeats one sampled bit B, then p_hat=B for every n. At p=0.5, its error is always 0.5, so the requested guarantee fails. More reads of that retained bit do not repair the construction. Obtain a sampling operation with the required independence, or recompute the error bound from the dependence supplied.

### C.29.2:6 - Bias-Annotation

| Bias | Correction that changes the work |
| --- | --- |
| Formula familiarity | Separate a condition on answers from the operations that obtain them; an existing executable construction can close the gap. |
| Digital-machine default | Treat supported physical operations as possible formulation inputs, while requiring a meaningful computational interpretation. |
| Exact-arithmetic default | Name representable values and operation semantics before transferring a proof to finite precision. |
| Successful-example confidence | Preserve the traced result but obtain the argument needed for a larger input claim. |
| Cheap-operation assumption | Recount when operand length, data movement or requested output size grows. |
| Representation inevitability | Reject the failed representation at its demonstrated scope; test an alternative rather than claiming the problem is impossible. |

### C.29.2:7 - Conformance Checklist

Apply these checks to the computational claim being made.

| Check | What must be recoverable |
| --- | --- |
| Answer and scope | The input class, required answer and any accuracy or interaction condition; an output characterization is distinguishable from its obtaining procedure. |
| Represented distinctions | The input meaning, computational state and output interpretation support the required operations. Where several inputs share a state or receive the same answer, that choice remains adequate for the commissioned work. |
| Available operations | What each consequential operation does and where any non-elementary construction comes from. |
| Obtaining construction | An executable ordering, an applicable solver for declared relations, another specified computational behavior, or a substantive missing-construction task. |
| Argument | The construction has an argument for its claimed range, including termination or response properties when claimed. A requested execution has its result. A worked input can exhibit a disputed step. An obstruction has an argument establishing its scope. |
| Accuracy | The error relation or probability guarantee used by the receiver and the arithmetic, approximation, sampling and interpretation conditions that support it. |
| Resources | The relevant element/operation counts, per-element or per-operation costs, size parameters and material preparation/readout costs. |
| Result boundary | A qualified answer, restriction or obstruction; no unsupported promotion of one trace, failed representation or simulated execution. |
| Return | The failed connection and the contribution that can change it, without requiring further work after a sufficient result. |

### C.29.2:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| “Solve the constraints” is the algorithm | Check a solver’s input conditions and guarantee against the task. To construct a procedure, work back from the required answer to operations you can perform (§4.3). If you can list finitely many candidates covering all possibilities and test each, estimate the cost of trying them in turn (§4.5). Show which inputs the procedure handles, what it returns and why (§4.4). |
| Store only the current answer estimate | Recover the control position, bounds, pending work or other information the next operation needs. |
| A branch chooses an exactly known sign of an arbitrary real value | Explain how that sign is obtainable from the available representation; use a justified enclosure or return the unresolved comparison. |
| The invariant holds, so the loop finishes | Supply the separate progress argument or state the continuing behavior intended. |
| A tiny equation residual proves a tiny answer error | Connect residual to output error under the applicable conditioning or other subject argument. |
| One matrix call is taken to cost the same for every size | Check which operations the cost model counts. For time or space, include the work and storage the call needs at the stated dimensions and representation. |
| The dense array fails, so no simulation is possible | Retain the dense-allocation rejection; examine the needed output and an applicable alternative algorithm. |
| A smaller numeric type is an exact compression | State the changed precision and establish the error consequence. |
| A reference simulator defines what the physical system did | Retain the computational result and use C.29.3 for preparation, execution and result-reading correspondence. |

### C.29.2:9 - Consequences

The practitioner can now tell whether the computation answers the question, answers a useful restricted question, or still lacks a construction. Procedure recovery can expose missing information before implementation, and a representation-level estimate can reject an infeasible design before substantial resource use.

The cost is making the answer-producing connection explicit. For an ordinary small calculation this may take only a few lines. A large or delicate problem can require substantial algorithmic and numerical work; this pattern helps identify that work and connect its results. Retaining a simple reference procedure may cost extra implementation effort while providing an intelligible comparison for an optimized candidate.

### C.29.2:10 - Architectural Rationale

**Why formulate around the answer and operations together?** Starting with a data structure is convenient when it already supports the required query. Otherwise it can discard the needed distinction or force an unnecessarily expensive computation. Starting only with an answer predicate has the opposite defect: it can hide unavailable operations. Connecting the two makes each choice answerable to the same use.

**Why recover a known construction before inventing another?** Its procedure and argument may already resolve the question at low cost. A new representation or specialized algorithm becomes worthwhile when an input property, repeated use, precision requirement or resource limit changes the result. A direct formula, a library routine, exhaustive enumeration and a new algorithm are alternatives; none wins merely by looking more formal or sophisticated.

**Why keep a simple procedure when a faster one exists?** A small exact baseline exposes meaning and can provide expected results for selected implementation tests. Bisection's interval reduction is easy to inspect; a more elaborate solver can reduce expensive evaluations. The choice depends on the present cost of evaluation and the needed guarantee. A reference calculation is not required if an already adequate construction supplies those answers.

**Why separate computability, correctness and feasibility?** A finite procedure can be correct yet exceed available memory. A fast implementation can return the wrong interpretation. A failed search can leave computability open. Distinguishing these questions makes the return useful: obtain a construction, repair its argument, choose another representation, or change the execution arrangement.

**Why allow formulation to return from realization?** Available physical operations may suggest a better computational model, and a mismatch may reveal that an assumed primitive or output is unavailable. The connected use therefore permits revising the formulation and the proposed executing arrangement together. The formulation still needs an interpretable result and a justified computational claim; the physical comparison remains a separate contribution.

### C.29.2:11 - SoTA-Echoing

**Practice question.** What is the strongest usable way to turn a stated mathematical result into a computation at the effort warranted by the task? The selected line is to reuse an applicable construction when possible, make its input/output meaning and argument explicit, and compare alternatives using the accuracy and resources that can change the answer. There is no single best algorithm across the input classes in this pattern.

#### C.29.2:11.1 - Meaning and correctness before a larger claim

The [Dafny tutorial, “Loop Invariants” and “Termination”](https://dafny.org/latest/OnlineTutorial/guide#loop-invariants) demonstrates constructing a preserved relation to the answer and proving progress separately. **Adapt** that practice in :4.4 and :5.1: a short manual argument can establish the finite interpreter's stated semantics; a few traces cannot establish its whole input class. Mechanized checking is an alternative when program complexity or assurance needs justify its specification and proof effort. Reopen the choice when the procedure or required assurance becomes too large for the retained argument.

#### C.29.2:11.2 - Choose numerical methods by their guarantees and costs

[Park et al., §1](https://lmcs.episciences.org/13822) give semantics for exact real computation with partial comparison and a choice between overlapping alternatives. Section 4.5 derives the obstruction from the permitted replies. It calls for agreement on acceptable outcomes before using overlap.

[SciPy bisection](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.bisect.html) states its bracketing premises and absolute and relative tolerances. Check which error in the returned value the receiving operation can tolerate (§4.1) and any tighter bound agreed for that value. Choose tolerances that secure those bounds. For §5.2 exact bisection gives a short bound. [Brent’s method](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html) combines bracketing with interpolation and may save costly evaluations. Reassess when the function class, precision or cost changes.

#### C.29.2:11.3 - Cost the represented objects, not the problem label

[Qiskit Aer's simulator documentation](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html) supplies a comparator: dense state-vector storage, alternative simulation representations, and controls that discard matrix-product-state coefficients. **Adopt** representation-sensitive counting in :4.6 and **reject** treating a truncation setting as an accuracy guarantee for an arbitrary observable. The :5.3 payload arithmetic and restricted product-state construction expose the gain. The suitable general simulator remains unselected until the state family, operations, output and error are known. Reopen the calculation when those conditions or the algorithm change.

For positive integer increments (§4.3.1), **adapt** [Brown’s completeness criterion](https://archive.lib.msu.edu/crcmath/math/math/b/b416.htm) to a finite list. If the interval breaks, [Demaine, Ku and Solomon, Lecture 18, pp. 4–6](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/f62798df9d8020e1c92130bd76a26f20_MIT6_006S20_lec18.pdf#page=4) give the subset sum recurrence and its dependence on the numeric target. We use the same choice of taking or skipping an increment to derive score limits. A test of existence alone leaves the best score open.

#### C.29.2:11.4 - Let executing capabilities change the formulation

[Kalita, Butler, Stepney and Kendon, *Novel models of computation from novel physical substrates: a bosonic example*, v1 (2026), §§1, 3–4](https://arxiv.org/html/2603.24531v1), develop computational concepts, a language and reference implementation from a physical-model contribution. Their bosonic example includes probability distributions in the computational meaning. **Adapt** the reverse entry in :4.2 and the return in :4.7 instead of requiring every device to implement a preselected model. This is a research Method candidate with a bosonic illustration. Section 4.7.1 explicitly leaves physical implementation for later work; its simulation does not establish device execution.

[Stepney, *Co-designing the computational model and the computing substrate* (2019), §§4–5](https://eprints.whiterose.ac.uk/id/document/1547865), proposes jointly exploring model and substrate rather than fixing one permanently. **Adapt** that reciprocal return while retaining a settled model when it already answers the use. Joint design costs a larger search; undertake it when a capability or mismatch can change the useful computation. The paper's demonstrated reservoir-characterization work does not establish the proposed general co-design process. Reopen for a useful operation excluded by the chosen model or a formulation whose required operation cannot be realized.

#### C.29.2:11.5 - Keep structural reformulation and numerical solution distinct

[ModelingToolkit's model-building reference, “System simplification” and “Exploring the results of simplification”](https://docs.sciml.ai/ModelingToolkit/stable/API/model_building/), describes reformulating equations and recovering eliminated variables through stored expressions. **Adopt** that pairing in :4.2 and :5.4. Hand substitution suffices for the small circuit; a symbolic compiler becomes useful when model size or changing equations make that work substantial.

[Its initialization tutorial](https://docs.sciml.ai/ModelingToolkit/stable/tutorials/initialization/) distinguishes required conditions from guesses and shows how changing the givens can require releasing a retained constraint. **Adapt** that distinction when parameters or initial quantities become unknowns. Consistency of an initial system and numerical success in finding its solution are different questions.

[Dyad's transient-analysis documentation](https://help.juliahub.com/dyad/stable/analyses/transient.html) separates the initial-value problem from algorithm and tolerance choices. **Adopt** that separation: structural reduction supplies a computational problem and recoverable outputs; numerical analysis supplies an appropriate solution method and accuracy argument. Reopen the affected choice when equations, initial constraints, requested outputs or accuracy change.

### C.29.2:12 - Relations

- **Member of C.29:** supplies the computational formulation used when the mathematical account does not yet provide a way to obtain its consequence. Direct entry is available.
- **Uses C.29.1 when needed:** establishes the result-preservation or bounded-transfer claim for a representation reduction or changed operation.
- **Exchanges results with C.29.3:** supplies represented inputs, operations, output interpretation and computational conditions; receives execution limits or available capabilities that can revise them.
- **Uses B.5:** recovers an available construction and its argument from an explanation, and revises dependent reasoning when premises change.
- **Uses A.3.3:** constructs sufficient state and permitted continuations, including control and retained history when required.
- **Uses A.6.3.RT:** constructs expressions under available notation rules and checks the content of a representation change. Notation- or language-design methods supply missing rules.
- **Uses C.39 and C.40 by their entry conditions:** C.39 helps construct a missing way. C.40 helps develop a variation, design a search or recover what earlier attempts produced (C.40 §1).
- **Uses subject Methods:** algorithm design, numerical analysis, symbolic computation and other computational disciplines supply their constructions, proofs and cost models. C.16 and physical-modeling methods supply measurement and empirical conditions when the requested result depends on them.
- **Coordinates with A.3.1, A.6.1, B.1.5 and B.1.6:** Method identity, an explicitly needed operation declaration, composition of identified Methods and resource accounting for performed Work remain under those patterns. A description of a procedure is not a claim that its execution occurred.
- **Uses C.2.1, A.10 and B.3 for the corresponding claims:** C.2.1 governs episteme identity, A.10 governs evidence use, and B.3 governs assurance of the result and reliance being asserted.

### C.29.2:End
