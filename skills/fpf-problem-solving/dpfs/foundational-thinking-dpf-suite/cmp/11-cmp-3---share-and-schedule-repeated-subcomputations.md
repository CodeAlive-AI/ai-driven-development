## CMP.3 - Share and Schedule Repeated Subcomputations

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.3:1 - Problem frame

**Use this when** a procedure repeatedly obtains the same intermediate answer, or retains so many intermediate values that it cannot finish within the available memory. You need to determine which work can be shared, when to perform it, and what to retain for later use.

The situation occurs in dynamic programming, symbolic evaluation, database computations, program analysis and differentiation of computational graphs. The repeated unit is a subcomputation with stated inputs and a needed result. Similar-looking calls may still require different answers because their data, assumptions or effects differ.

The gain is an evaluation procedure that performs less repeated work or fits the available storage while preserving the requested answer. The reader needs to understand a function call and a directed dependency graph; the graph is explained here as a set of intermediate results with arrows from each prerequisite to its consumer. CMP.2 can supply the original recursive procedure.

Direct recomputation is often best for a cheap, seldom-repeated operation. Apply this method when sharing or storage choices can change the feasibility or cost of the computation. A changing environment requires the meaning of reuse to be established before previous results are used.

### CMP.3:2 - Problem

How can repeated computations be identified and reorganized without merging cases that need different answers, using an evaluation order and storage policy that support the requested result?

“Cache the answer” leaves three questions open: what counts as the same question, which answers must already be available, and whether the retained information suffices for the eventual output.

### CMP.3:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Sharing and distinctions | A coarse reuse key saves work but can conflate different continuations. |
| Demand and predictable order | Computing only requested states avoids unused work; a regular order can simplify access and scheduling. |
| Time and storage | Retaining values avoids computation but can exhaust memory or increase data movement. |
| Value and witness | A small working table can retain the optimum value while losing the path attaining it. |
| Reuse and change | An answer remains usable only while the data and conditions on which it depends still apply. |
| Mathematical equality and execution effects | Repeating a pure calculation and repeating an observation or state change can produce different behavior. |

### CMP.3:4 - Solution

**Name the repeated question → retain its determining information → expose dependencies → choose evaluation order → choose retained values → recover the required output.**

#### CMP.3:4.1 - State what a subcomputation means

Describe the result of one subcomputation as a function of its inputs and fixed environment. Which data, operations or costs did you hold fixed when you named the question? Try changing what you held fixed. If a change affects the answer or how the next step can use it, keep that information in the question or restrict reuse to where it stays fixed (§5.1).

For optimization, distinguish the best remaining value from accumulated cost already incurred. If two histories lead to the same remaining problem but have different past costs, share the remaining answer and combine it with each history's cost. Merging the complete histories may lose a better total. When history changes the allowed future choices, retain that history information in the state.

Even before implementation, trace a proposed calculation back from the answer. Where it branches, look for inputs to one branch that another branch must also obtain. If the split is still open, try the alternatives for the last step and work back to what each would need (CMP.2). Check whether one answer can serve the different calls (§4.2). If the pattern of calls is unclear, try varying the input to see where the question recurs. A recursion tree can then be designed around those questions instead of optimized after the fact.

#### CMP.3:4.2 - Define reuse by the answer the continuation needs

Choose a representation of subproblem identity, often called a key. For each key, check every answer the cache could supply against every call that could receive it. Each continuation must still get an acceptable result. If calls allow different sets of answers, try computing and storing only answers they can all use (CMP.2 §4.3). The key can contain input values, an immutable object's identity, a data revision, parameters and relevant assumptions. A cache local to one fixed computation may keep some of these implicit in its scope.

**What can we share when the answers differ?** Write each answer in terms of the common data and the request. Look for an earlier result the calls can share. Try moving an operation on every stored item to the request side of the expression. Can we do it once per request? What still needs doing for each item?

In attention, suppose a head scores each stored column vector `x` by forming its key `Kx` and taking the inner product with the query `q`. In exact real arithmetic `qᵀ(Kx) = (Kᵀq)ᵀx`. When the head uses the same linear map `K` for every item, transform its query once and score the common store of vectors. Heads may keep different maps. If the head also uses one linear value map `V`, the weighted sum of the vectors `Vx` equals `V` applied to the same weighted sum of the original vectors. If each key `Kx` then undergoes a rotation `Rᵢ` that varies with position, the transformed query `KᵀRᵢᵀq` can vary too. Try sharing the part of the calculation that stays fixed and count the remaining work at each position.

When would the common store save space? For each retained item compare the size of `x` with the combined size of the keys and values it would replace. Count shared data once on each side. If both designs must keep `x` for another use, count only the extra space each scheme needs alongside it. Check how many items must be live together (§4.4). Compare the costs of preparing and reading each representation and processing each request. One stored copy may still be read separately by every head.

**Could we answer later requests without revisiting the items?** Try writing what each item contributes to a scalar total as a sum of products. In each product one factor should depend only on the request and the other only on the item. Look for the same request factor in several terms and collect them. A dot product already has this form, with one product per coordinate. Taking its exponential need not preserve that separation.

How can we find such a split from a finite table of contributions? Put the items in columns. Each row gives the contributions to one request. Start with no rows selected. Work down the table. Try to express each row as a linear combination of the selected rows. With none selected you can produce only a zero row. If you cannot, select it too. For each column write one equation requiring the combination to give its entry. Solve these equations together by elimination in exact arithmetic. Each selected row now gives one factor as a function of the item. For each request the coefficients that reproduce its row give the request factors. This works because adding rows leaves each earlier combination available. Why is that the least number of products? A split with fewer products cannot give the whole table. Its item factors would have to span all the selected rows, which are linearly independent. This limit concerns exact sums of products on that table. For requests or items outside it, derive the split from the rule for their contributions.

Now add up each item factor as the items arrive. At a request, multiply each running sum by its request factor and add the results. Expanding these sums gives each item’s contribution once. Check whether the factors are available in time and whether calculating them, keeping the sums and combining them costs less than reading the items again.

**Can a recurrent block do the work of attention?** Write the weighted average as a sum of weighted values divided by a sum of weights. Look for a split of each unnormalised weight into a fixed number of products as above. For each product keep two sums, starting from zero. Add the item factor to one and the item factor times the item’s value vector to the other. Apply the request factors to form the denominator and numerator respectively. Divide once. This gives the same average in exact arithmetic for a positive total weight. For fixed vector sizes the number of accumulators stays fixed. Check how much precision they need as the history grows. If the value of an old item can change, what must we keep to subtract the old contribution and add the new one? Check too which items each request may use. A sum that includes forbidden items needs a way to exclude them.

If the split approximates the weights, suppose both sets of weights are nonnegative and both totals positive. Subtract the approximate average from each value. The sum of those differences with the approximate weights is zero. With the exact weights it is the difference between the averages times the exact total weight. Subtract the zero sum. Each difference now carries just the error in its weight. Its length is at most the largest distance between two values, since the approximate average is a convex combination. An upper bound on the error in the average is therefore that distance times the sum of the absolute weight errors divided by the exact total weight. Can we use the bound without reading all the items? If each absolute weight error is at most a fraction of its exact weight, the sum of the errors in absolute value is at most that fraction of the total. Multiply the fraction by a known diameter bound for the values.

To keep recent items separate, add older items to the sums as they leave the recent window. Combine both groups’ numerators and both denominators on the same scale before dividing. Which work can proceed before the next request arrives ([CMP.2 §4.3](10-cmp-2---derive-a-recursive-procedure-from-a-problem-decompos.md#cmp243---strengthen-the-returned-result-when-the-join-needs-more))?

**Could we read only the best matches?** Check rounding and which items the search returns. Keeping only the items with the largest scores can change the answer even if the scores are exact. With softmax over finite scores, split the items into two nonempty groups. The full answer mixes the two weighted averages of the value vectors in proportion to the groups’ total weights. Renormalizing on the retained group gives just its average. Subtracting, the error in any norm is the omitted fraction of the total weight times the distance between the two averages. To bound that distance, use an upper bound that covers every pair of a retained and an omitted value vector. The difference of the averages is itself a weighted average of these pairwise differences. If a search index bounds each of the `m` omitted scores by `u`, their unnormalized weight is at most `m exp(u)`. Divide that bound by itself plus the retained unnormalized weight to bound the omitted fraction. Check whether the bounds needed for the promised accuracy are available within budget.

MATH.2 supplies the reasoning behind an identification: the operation used after identification must give the same required result whichever representative was used. An implementation also needs an effective way to recognize the keys. A hash narrows candidates; resolve collisions before treating different data as identical.

Distinguish completed answers from computations that have merely begun. Reading an unfinished entry as a result can introduce circular reasoning. In parallel evaluation, decide whether repeated demand waits for one producer or safely computes another copy; preserve the meaning of completion in either case.

For operations with effects, ask what would happen a different number of times. Would reuse change what is observed, what is done or how the results depend on each other? If it would, separate obtaining the inputs from the pure calculation on them. Check which occurrences the recipient needs to keep (§5.2).

#### CMP.3:4.3 - Construct the dependency graph and an evaluation order

For each distinct subproblem, identify which other results are needed to obtain its answer. Make the direction from prerequisite to consumer explicit. Count distinct states and the work needed to combine each state's prerequisites and alternatives; the number of states alone does not establish the total cost.

For finitely many required states with acyclic dependencies and finite work at each state, two standard constructions are available. An acyclic chain of ever new prerequisites need never return.

| Construction | How it obtains results | Useful condition |
| --- | --- | --- |
| Memoized evaluation | On a call, return a completed stored answer if present; otherwise obtain prerequisites, compute the result and store it. | Only part of the possible graph is expected to be reached. |
| Ordered table evaluation | Obtain a topological order, in which prerequisites precede their consumers, and compute states in that order. | The needed state region and dependency order are known and regular access helps. |

To order a finite graph, direct each dependency from prerequisite to consumer. Take any state with no incoming edges, enter it in the order and remove its outgoing edges along with that state. Continue among the remaining states. Each enters after all its prerequisites. If states remain but none is ready, follow a remaining incoming edge backwards at each step. Finiteness forces a repeated state, exhibiting a cycle.

These methods can be combined by regions. Independent ready states can also be evaluated concurrently, provided the sharing and combination operations preserve the result.

A directed cycle prevents this simple ordering. Determine whether it is an erroneous recursive dependency, a finite-horizon problem missing its horizon coordinate, or a genuine fixed-point problem. For a genuine cycle, provide the iteration, ordering or other solving method and its result conditions. Adding memoization alone does not solve mutually dependent equations.

#### CMP.3:4.4 - Retain what remains live, and recompute selectively

A value is live along an execution path while a later operation on that path still needs it. Include uses in reconstructing the requested output. For a fixed schedule, find the last consumer and release the storage after that use. When the schedule or the next branch is still open, work back from each permitted later read to where its value must come from. At a choice still open, preserve a way to obtain every value a permitted continuation can need until that choice or another observation rules the need out. A live value can also be discarded earlier if it can be obtained again when needed at an acceptable cost and with the required meaning.

Compare full retention, a moving set of recent values, and selected stored checkpoints from which intervening work is recomputed. Include key storage, lookup, copying, arithmetic size and transfer costs where they affect the required cost estimate or choice. The mathematical dependency graph can be unchanged while these execution costs differ substantially.

Recomputation must reproduce the needed value from retained inputs and conditions. If it repeats an external effect or uses changed data, its meaning needs separate treatment. A stored checkpoint is useful only if it contains enough information to restart that part of the computation.

#### CMP.3:4.5 - Recover the value, witness or continuation actually requested

For each return, ask what the recipient must obtain. A dynamic program may return only an optimum value, one attaining sequence of choices, a count, or all attaining sequences. Store a selected predecessor when one witness is required, retain all relevant alternatives when their multiplicity matters, or provide an additional reconstruction procedure.

**How can we recover one optimal path after discarding predecessors?** On a finite acyclic graph with additive costs, find a set of states that every feasible path must visit. In a topological order (§4.3), coincident endpoints need only the empty path and a finish before the start is unreachable. Otherwise cut the order between start and finish. Take the heads of all edges crossing the cut. Every path has to cross. Give the start cost zero. In topological order, give each other reachable state the least sum of the cost to a predecessor and the cost of the edge from it. Work back from zero at the finish in reverse order, using outgoing edges and the costs from their heads to the finish. At each such state obtain the least cost to reach it and the least cost to finish from it. Keep only states reachable from the start and able to reach the finish. If none remain there is no path. Otherwise minimize the sum, counting each cost once. Every path costs at least that much. Joining minimizing parts attains the bound if the state carries everything needed to make the two parts compatible (§4.1).

Repeat on the two parts when both parts are smaller. Otherwise solve directly or change the split. Release the stored costs before descending. Count the work of the extra passes and the space for outstanding calls, as well as what the computation must retain for each pass. A tie permits a choice when any optimal path will serve. To reproduce a particular choice, preserve the tie rule across the split (§5.1).

**What changes when we use the answer again?** Check the requested result and key first. Invalidate affected consumers, recompute them or establish why the change cannot affect them. For a fixed, deterministic calculation on immutable inputs for each run, with all reads recorded and no other effects, check the old reads in their original order. Unchanged answers imply the same next read or return. Upon the first changed answer, [recover which inputs the calculation now needs](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe45---perform-the-operation-and-repair-the-expression). A later read from the old run may no longer be valid. Retain the new dependencies even when the returned value agrees. Continue reusing that value wherever agreement settles the whole receiving question (§5.2). Rebuilding a small calculation can cost less than tracking these dependencies.

#### CMP.3:4.6 - Compare the resulting procedure with the original

Compare both procedures for the whole requested result, including its recovery. Establish why reuse and the storage policy preserve that result throughout the claimed range. To probe a doubtful dependency, vary an input or use that could break the proposed identification or storage policy. Check returned content as well as operation counts. The method's result is the changed computation and its resource consequence.

A theoretical bound can guide an initial implementation. Measurements can distinguish alternatives whose constant factors or memory use matter. Obtain the observations and arguments the task requires. For optional work, use C.11.DUA §4.2 to compare what a measurement, argument or experiment could establish with the cost of obtaining it.

### CMP.3:5 - Archetypal Grounding

#### CMP.3:5.1 - Obtain a sequence-editing answer without expanding repeated calls

Let `D(i,j)` be the smallest number of unit-cost insertions, deletions and substitutions transforming the first `i` characters of fixed sequence `A` into the first `j` characters of fixed sequence `B`. Matching characters cost zero. Then:

```text
D(0,j) = j
D(i,0) = i
D(i,j) = min(D(i-1,j)+1,
             D(i,j-1)+1,
             D(i-1,j-1) + (0 if A[i]=B[j] else 1))
```

The original characters that survive keep their order. Align them with their final positions. Each changed survivor costs at least one substitution, each lost original a deletion and each new character an insertion. Editing by columns attains that cost. Thus an optimal alignment suffices even when edits occur in any order. Its last column consumes A’s last character, B’s or both. Removing it gives a smaller prefix problem. Appending it to an optimal smaller alignment gives the corresponding candidate. Positions start at 1.

Naively unfolding this recurrence repeatedly requests the same prefix pairs. Within one fixed pair of sequences and one cost rule, use `(i,j)` as the key. Each dependency lies in the previous row or earlier in the current row, so increasing rows and then columns works. The decrease in `i+j` also permits evaluation in increasing order of that sum.

For `A=CAB` and `B=AB`, the complete table is:

| Prefix of A | Empty | A | AB |
| --- | --- | --- | --- |
| Empty | 0 | 1 | 2 |
| C | 1 | 1 | 2 |
| CA | 2 | 1 | 2 |
| CAB | 3 | 2 | 1 |

The result is 1; deleting the initial C attains it. There are `(m+1)(n+1)` states for lengths `m,n`, with constant work per interior state under constant-cost character comparison and small-integer arithmetic. Full retention uses `O(mn)` cells. If only the distance is required, the preceding and current row suffice, giving `O(n)` working cells.

**Changed output.** The recipient now needs an edit script. To see what the last two rows can lose, compare editing `CAA` and `ABA` to `AA`. Both end with rows `2,1,1` and `3,2,1`. A one-edit script must delete the first character in one case and the second in the other. The rows alone cannot choose the position. Storing a minimizing predecessor in each cell would let us trace a path back from `(m,n)`.

**If we can reread the strings**, apply §4.5. Every edit path visits the middle row because each step advances at most one row. Compute costs to that row from both ends, using the suffixes for the backward pass. Choose a column minimizing the sum. Discard the rows and reconstruct the two paths [recursively](10-cmp-2---derive-a-recursive-procedure-from-a-problem-decompos.md#cmp24---solution). Solve directly if either string is empty or the first has length one.

Splitting the first string as evenly as possible gives each part at most two thirds of its length for $m\ge 2$. The two widths sum to $n$, so the total area still to process falls by at least a third per level. With constant work per cell, the passes together take $O(mn)$ time for positive lengths. Empty sides need only the edits they emit. Rolling rows take $O(n+1)$ cells and the stack takes $O(1+\log m)$ entries with ranges into the given strings. The allowed edits stay the same.

**Changed reuse scope:** for `A=CB`, `B=AB`, the value at `(2,2)` is 1; for `A=CA`, `B=AB`, it is 2. A global cache keyed only by `(i,j)` would conflate them. Restrict the cache to a fixed pair of strings with fixed edits and costs or include the input identity and any differences in permitted edits or costs that affect the answer.

#### CMP.3:5.2 - Share an expression while preserving its interpretation

For `f(x,y)=(x+y)*(x+y)+(x+y)`, build one node `t=x+y` with three uses, then obtain `t*t+t`. With `x=2,y=3`, the result is 30. This replaces three additions of `x+y` by one and shares its stored value until the final addition.

If `y` changes to 4, `t` and its consumers change. The new result is 42. But suppose each occurrence of `y` means “read the next measurement”. Reuse can replace three different measurements by one. Repeating a random draw and sharing one sample can also give different dependencies. Share the pure addition only where the intended inputs permit it (§4.2).

Now obtain `y` from one of two records selected by a flag. Switch the flag when both records say 4. The answer stays 42. The next change to the newly selected record must reach the addition, even if the former record has since been removed (§4.5).

In differentiation of a longer expression graph, intermediate values may be needed again in reverse order. Keeping all of them can exceed memory. Retain selected restart values and recompute intervening pure operations when needed, comparing the extra work with reduced storage. This applies the same method to a different receiving algorithm.

### CMP.3:6 - Bias-Annotation

Visible repetition can encourage indiscriminate caching. The profitable unit may instead be a larger common subproblem, or no shared unit at all when lookup costs dominate. A small count of stored cells can also hide large objects, metadata and movement between memory levels.

Results obtained from fixed data invite overgeneralization to changing environments. State where a key's omitted parameters are held fixed, and revisit that boundary when the result is reused elsewhere.

### CMP.3:7 - Conformance Checklist

- Two questions sharing a key in its scope can use the same stored answer, including any required recovery of witnesses.
- Equal keys justify the required reuse, including relevant effects, randomness and changed inputs.
- Dependencies determine an evaluation order, or a separate method resolves the genuine cycles.
- Completed results are distinguished from work still being evaluated.
- Storage and recomputation choices preserve the final value, witness or continuation that is required.
- The resource comparison counts relevant transitions, arithmetic, access and storage as well as states.
- The changed-condition use follows the dependency or output requirement that changed.

### CMP.3:8 - Common Anti-Patterns and How to Avoid Them

| Misstep exposed by the method | Consequence and repair |
| --- | --- |
| Key a subproblem by its position across changing inputs | The same indices can name different pairs of prefixes. Bind the key to the input and conditions or narrow the cache's lifetime. |
| Treat an in-progress entry as an answer | A cyclic dependency can return unsupported content. Keep completion explicit and supply the appropriate cycle-solving method. |
| Discard predecessors while promising a witness | The retained values alone may leave the attaining object undetermined. Retain choices or construct a reconstruction pass. |
| Share effects as if they were pure calculations | Observations, updates or random dependence can change. Identify the fixed data calculation that is interchangeable. |

### CMP.3:9 - Consequences

Many repeated call trees become a much smaller graph of distinct questions. Evaluation order and retention become design choices, making time, memory and output reconstruction comparable.

The transformation creates responsibilities for identity and change. Its benefit depends on repetition, graph size and access costs; a dependency graph can itself be enormous. A correct shared computation can still be unaffordable, which may call for a changed representation, approximation or problem formulation.

### CMP.3:10 - Architectural Rationale

Identity, dependencies, evaluation and lifetime form one method because changing the result being shared can alter all four. Separating “add a cache” from the required continuation would hide the main correctness question. Including selective recomputation prevents storage minimization and computation minimization from being treated as the same objective.

The mathematical identification is supplied by MATH.2, the subproblem construction by CMP.2, and common computational formulation by C.29.2. This pattern supplies the algorithmic reorganization. It can serve numerical, symbolic and learning procedures.

### CMP.3:11 - SoTA-Echoing

[Erickson, *Algorithms*, chapter 3, especially §3.7](https://jeffe.web.engr.illinois.edu/teaching/algorithms/book/03-dynprog.pdf) develops memoization, deliberate evaluation order, space saving and reconstruction of sequence-editing answers. Adopt the progression from a meaningful recurrence to distinct subproblems and their evaluation. Extend the identity question explicitly to changing inputs and effectful operations. Section 5.1 shows what the last two rows allow us to infer.

[Hirschberg, Algorithm C](https://ics.uci.edu/~dhirschb/pubs/p341-hirschberg.pdf) reconstructs a longest common subsequence in linear space. **Adapt** the split to additive path costs in §4.5 and to edit scripts in §5.1. It saves the predecessor table at the cost of repeated passes. It relies on access to the inputs and on being able to join both paths at the chosen state.

The [JAX checkpointing guide](https://docs.jax.dev/en/latest/gradient-checkpointing.html) shows what to save, transfer to host memory or recompute for differentiation. **Adopt** that choice in §4.4. The best schedule depends on the compiler and hardware. For a changed input, **adapt** [rustc’s ordered dependency checks](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation.html) in §4.5. Revisiting an obsolete branch first can attempt an answer that is no longer defined (§5.2).

Compare the cost of repeated passes with storing and retrieving the answers (§§4.3–4.5). Full retention is simpler when memory is ample and reconstruction would dominate. Prefer recalculation for cheap or rarely used answers. Reconsider the choice when effects change what can be shared, the requested witness or readout costs change, or a competing method improves the trade-off.

### CMP.3:12 - Relations

- **CMP.2:** constructs the subproblems and their combination; this method changes how repeated questions are evaluated.
- **MATH.2:** supplies identification under operations; **A.3.3** helps restore state information when equal retained states allow different continuations.
- **C.29.2:** supplies computational result and resource conditions. **C.29.3** applies when realization changes the relevant execution assumptions.
- **MMP.8:** supplies information restrictions for adaptive choices; a computation used to obtain such a policy must preserve the observations and history on which its choices depend.
- **C.11.DUA §4.2:** identify the checks and measurements due. Weigh the value of further evidence or optimization against its cost.

### CMP.3:End
