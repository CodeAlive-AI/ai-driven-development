## CMP.4 - Construct Computational Search with Justified Exclusions

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.4:1 - Problem frame

**Use this when** an answer must be constructed by choosing among alternatives, direct enumeration is too costly, and information about a partial choice can eliminate some of its completions. You need a search procedure that saves work while retaining the answers its recipient needs.

Examples include finding an assignment satisfying constraints, selecting a best combination, constructing a counterexample and exploring possible program states. The general difficulty is deciding which alternatives may be omitted. A promising search order can find an answer quickly while providing no reason to exclude the alternatives visited later.

The gain is a search with explicit coverage, useful exclusion rules and a result that remains interpretable if computation is interrupted. The reader needs finite sets, logical conditions and inequalities; MATH.20 supplies a more developed bound argument. C.29.2 supplies the wanted computational answer.

Use direct construction or enumeration when it already solves the problem at acceptable cost. Heuristic search is also useful when a good candidate is enough. Justify exclusions against the requested result. A satisfactory candidate can suffice without a proof of global optimality.

### CMP.4:2 - Problem

How can a procedure omit whole sets of candidates and still return a valid witness, a justified optimum or a warranted statement that no required answer exists?

The exclusion must concern every relevant completion represented by the omitted branch. Failure of one attempted completion or poor predicted performance alone does not establish that result.

### CMP.4:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Coverage and early progress | Broad exploration retains alternatives; informed order may obtain a useful witness sooner. |
| Cheap and strong exclusions | A weak inexpensive bound can save more total work than a costly tight bound. |
| One answer and all answers | A rule preserving one optimum can discard other attaining objects. |
| Current candidate and remaining possibility | A feasible result establishes what can be done; a branch bound constrains what remains possible. |
| Reuse and assumptions | A learned conflict can remain useful across branches but fail after constraints change. |
| Return time and strength of conclusion | An interrupted search can still supply a candidate and a bound, while exhaustion supports a stronger conclusion. |

### CMP.4:4 - Solution

**Represent the alternatives → cover them by extensions → derive exclusions → choose exploration order → retain the remaining possibility → return the supported answer.**

#### CMP.4:4.1 - Define a partial choice and its completions

State what constitutes a complete candidate, when it is admissible, and which result is wanted: one witness, a best value and witness, every optimum, a count, or a counterexample. For optimization, state the criterion and its direction.

Choose a representation `s` of partial choices. Explain which complete candidates it represents and what information is still undecided. Include past choices when they change future feasibility or cost. If several histories have the same remaining question, CMP.3 can share that question while preserving the history-dependent contribution.

Construct extensions that cover the relevant completions. Binary inclusion/exclusion, a variable's remaining values and legal next transitions are common forms. Overlap is permitted for finding one witness but can duplicate results; counting and enumeration need a way to handle it. A symmetry reduction needs an account of which answers it identifies and whether the recipient accepts that identification.

#### CMP.4:4.2 - Derive an exclusion that applies to the entire branch

Select a reason for omitting `s` according to the result required:

| Reason | Required argument | What it allows |
| --- | --- | --- |
| Infeasibility | No completion of `s` can satisfy the original conditions. | Discard `s` when looking for admissible answers. |
| Bound | Every completion has a value no better than a bound compared with an already admissible answer. | Discard `s` for the corresponding optimization conclusion. |
| Dominance | For one optimum a retained choice can replace the discarded one if it is feasible and at least as good on every relevant continuation. | For all optima preserve ties with the required multiplicities. To count all feasible answers, also account for strictly worse ones. |
| Equivalent completions | A retained representative accounts for the answers required from `s`. | Share or omit duplicate work with the appropriate treatment of identity and multiplicity. |

Construct these arguments from the constraints and the partial state. Propagating a choice can shrink the permitted values of other variables; an empty remaining domain then excludes that branch. A bound may come from relaxing the remaining problem through CMP.5. Dominance must include future possibilities, not merely compare the current partial scores.

For a maximization problem, let `L` be the value of the best admissible candidate already obtained, often called the incumbent. Let `U(s)` be at least as large as the value of every admissible completion of `s`. If one optimum is required, `U(s)≤L` permits exclusion. If every attaining candidate is required, equality can still contain needed answers; use `U(s)<L` for this bound-based exclusion and preserve the attaining alternatives.

For minimization, reverse the bound directions: a lower bound on every completion is compared with the cost of a known feasible candidate. A candidate score and a bound on all completions have different roles even when their numerical values coincide.

#### CMP.4:4.3 - Reuse consequences within their conditions

When a conflict occurs, identify which partial assignments and original conditions imply it. A smaller conflicting subset can exclude the same combination elsewhere, saving repeated discovery. Apply the learned consequence only where those conditions hold.

Keep its scope simple enough to use. A consequence of the fixed problem can be retained throughout that search. A consequence relying on a temporary assumption applies only under that assumption, unless the assumption is retained in the learned condition. After a constraint or domain change, revisit consequences depending on it.

An observation that a branch was unpromising can guide ordering. Turning it into an exclusion requires the corresponding all-completions argument or an explicitly weaker heuristic conclusion. This is particularly relevant when a learned model proposes branches or estimates their value.

##### CMP.4:4.3.1 - What can I still build from two unsuccessful programs?

*What does each program leave in each case? Could the same next instruction expose a difference? What would be enough to choose between finished programs?*

Use this when constructing a program from a finite set of operations. You want one sequence that works on a finite group of possible inputs. You can later ask which earlier observations would let you use different sequences for different groups ([C.39:4.3.4.2](../../../sections/09-part-c---kernel-extension-specifications/99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394342---what-can-i-make-of-an-attempt-that-fell-short)). You need the construction below only if a simpler argument leaves the choice open.

**Construct the effects before comparing the verdicts.** Suppose each instruction acts on a finite state and has a unique successor wherever it is available. Include anything about the past that affects availability or the required result. At the end, the acceptable states can differ by input. Instructions can be freely concatenated subject to availability. Count one step per instruction. There is no further observation or branching within the sequence.

1. Make one row for each possible input in the group. Write its starting state, what would count as success for this row and its current state. Start with the empty program. Its column of current states is the starting column.
2. For each instruction available on **every** row, apply it down the current column to produce a successor column. Compare columns row by row. Keep a newly reached column with the column it came from and the instruction used. Explore in order of increasing length. Stop at the allowed length if there is a bound.
3. If a column passes in every row, trace its predecessors back and reverse the instruction list. This gives a shortest sequence. If you need the other effects you could obtain, continue exploring. If an instruction cannot run on some rows, a group that excludes them might still use it. Repeat the search on that group before ruling it out.

With `n` states and `m` rows there are at most `n^m` columns. Every permitted sequence follows a path from the starting column. Once two paths reach the same column, the same instructions are available and each will produce the same successor. The shorter path leaves at least as much of the length allowance. Keeping the first visit therefore suffices for a shortest witness. Exhaustion without a successful column establishes impossibility for the group under the stated limits. For a different cost measure, preserve the costs that can affect the choice. If you need all shortest programs, retain alternative predecessors at equal length and finish checking the first length that yields a solution. Recover all paths to every successful column at that length. Ignore longer paths even if you have already put them in the queue.

**Why keep the row identities?** When different starts call for different results, two programs can reach the same set of states and assign them to different inputs. When every row has the same goal and only the current states matter, a set of possible states can suffice. If you later want to split the inputs, you may have to recover the correspondence.

**Can I keep less?** Try replacing each state by the answer to “Would stopping here work?” This can settle whether to use a *finished* program. To build on a prefix, try the same next instruction after both prefixes. Two failures can now yield a failure and a success. To find exactly which distinctions matter for each row, apply [MATH.2:4.3.1](../math/15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change) with that row's success test and the available instructions. Refine groups of states whenever the same instruction would take members to different groups. Keep the instruction and the earlier reason for the split. Together they give a continuation that exposes the difference. A split made because an instruction is unavailable on one side already has its witness.

The resulting groups preserve that row's answer and availability after every continuation. They may distinguish more than necessary for one bounded search or one group of inputs. To check whether a distinction matters **for the group**, apply the same refinement to the graph of columns with the joint success test and jointly available instructions. For a remaining limit of `k` steps, compare stopping now, then compare which instructions can run next and the results of the comparison for `k−1` steps after each. At zero compare only stopping. This bounded test preserves the ability to try the same suffix and obtain the same verdict within the allowance.

**What survives a change?** With the same operations, test a new goal on the retained columns if the recorded states still determine success for each input. If you stopped after the first success, recover the unexplored alternatives too.

**Example of losing a fact about the path.** A counter cycles from 0 through 5 and back to 0. Starting at 0 with six steps available, stopping at once and making one circuit leave the same number. Now the goal is to return to 0 after visiting 3. A search that kept only the shortest way to each number has dropped the solution. Record whether 3 has been visited as part of the state and repeat the search.

**For a revised task**, recover any new fact that can affect the answer before reusing an earlier exclusion. If you grouped programs by tests on a sample, a new input can separate old groups. Retain enough to recover candidates or regenerate them before ruling out a solution on the enlarged domain. Compare the cost of keeping alternatives with the cost and feasibility of rebuilding them ([CMP.10:4.3](18-cmp-10---choose-a-computational-representation-for-its-acces.md#cmp1043---construct-operations-from-the-representations-structure)).

#### CMP.4:4.4 - Choose the exploration order for the next useful result

Maintain the unprocessed partial states. Depth-first exploration retains relatively little state; an order based on bounds can tighten the remaining optimum range; a feasibility heuristic can obtain an incumbent early. Choose according to the result and resources needed now.

At each selected state, propagate applicable conditions, apply a useful exclusion, return or improve a complete admissible candidate, or generate covering extensions. A finite search space and complete processing support eventual exhaustion. In an infinite space, eventual discovery additionally depends on how branches are scheduled; repeatedly expanding one branch can leave an existing witness unvisited.

Compare the cost of an exclusion with the work it is likely to avoid. It can be rational to skip a difficult bound and explore the branch.

#### CMP.4:4.5 - Preserve the meaning of bounds during computation

A mathematical bound must retain its direction in the arithmetic that computes it. For a maximizing search, an upper bound rounded downward without justification may exclude a better answer. So may rounding the incumbent up. Compare a safe upper bound for the branch with a guaranteed lower bound on the value attained. Conservative rounding, interval bounds or a justified rational calculation can preserve the exclusion. A score predicted by a model is an estimate unless a suitable bound property has been established.

Use stronger arithmetic or independent checking where an erroneous exclusion could alter a consequential result. Ordinary exploratory search can instead keep a borderline branch or report a qualified result. C.11.DUA selects that extra work by its possible effect on the receiving decision.

For maximization keep a lower bound attained or exceeded by a feasible answer. With exact best value `L` so far, the optimum is at most `max(L, max U(s))` for pending states, including interrupted expansions. For interval scores, use the largest upper endpoint among evaluated contenders in place of `L` in that upper bound. Unbounded pending work can leave the upper bound open.

#### CMP.4:4.6 - Return the strongest result actually obtained

Return the witness and what establishes admissibility. For optimization include the value or interval and remaining bounds. Once coverage and sound exclusions leave no pending work, absence of a feasible witness proves infeasibility. Otherwise check that the score comparisons justify the requested optimum. Overlapping intervals can leave the winner open even with an empty queue.

On interruption, return the available candidate and unresolved possibility. “No witness found within this run” is useful information but does not establish that no witness exists. If the recipient requested only a satisfactory candidate, finding one can finish the work before the search is exhausted.

Check the conclusion against the requested output. Changing the request from one optimum to all optima can expose an exclusion that was sufficient only for naming one. Use such a contrast when the scope of the argument is open. A verified witness completes a request for one, and a general exclusion applies throughout the domain its premises cover.

### CMP.4:5 - Archetypal Grounding

#### CMP.4:5.1 - Select a best subset and interpret an interrupted search

Choose a subset of three items within capacity 5. Their `(weight,value)` pairs are `A=(4,7)`, `B=(3,5)` and `C=(2,3)`. Values and weights are positive integers. A partial state fixes which items are included or excluded; the next undecided item supplies the two covering extensions.

An initial candidate `{A}` is admissible with value 7. To bound the root, allow fractions of items. Filling by value per weight takes A and one third of B, giving `7+5/3=26/3`. To establish that this is an upper bound, let a, b and c be the selected fractions. For `0≤a,b,c≤1` and `4a+3b+2c≤5`,

`7a+5b+3c=(5/3)*(4a+3b+2c)+a/3-c/3≤25/3+1/3=26/3`.

The displayed fill attains the bound. Every integral subset is included in this relaxed set, so it too has value at most `26/3`. Since integral subset values are integers, 8 is also a valid upper bound.

If the run is interrupted here, it has established `7≤optimum≤8`, together with candidate `{A}`. It has not established optimality of A.

In the include-A branch, neither B nor C can also fit, so its best completion is A with value 7. In the exclude-A branch, B and C fit together and give 8. This meets the global upper bound, establishing that `{B,C}` is optimal. The algorithm obtained both a usable subset and a stopping reason.

**Changed output:** add an item `D=(5,8)` and ask for all optimal subsets. Once `{B,C}` has value 8, pruning a branch with upper bound 8 could lose the distinct answer `{D}`. Retain equality branches, or use a separate enumeration phase constrained to the established optimum value. The former “one optimum” exclusion answers a different request.

#### CMP.4:5.2 - Use a conflict, then revise its assumptions

Three tasks A, B and C must occupy slots 0 or 1. Every pair conflicts, so conflicting tasks must use different slots. After choosing `A=0`, propagation forces `B=1` and leaves C with no allowed slot. The branch is infeasible. Choosing `A=1` gives the symmetric conflict. Exhausting these two A choices proves that no assignment exists under these constraints.

If a third slot 2 becomes available, the earlier impossibility no longer applies. The construction `A=0, B=1, C=2` is feasible. An implementation reusing conflicts learned under the two-slot domain must retain or reconsider that domain assumption. Searching faster with an obsolete conflict would prevent the useful new answer.

#### CMP.4:5.3 - Keep the difference between failures

**Example of extending a program.** A display advances by one position round the cycle `0, 1, 2, 3, 4, 5, 0`. It starts at 2 and must finish at 1 or 4 in at most two steps. The empty program leaves 2. One advance leaves 3. Both fail if we stop. If we merge them on that verdict and keep only the shorter program, another advance takes us back to a verdict we already rejected. Yet one advance from 3 reaches 4. The witness for separating the two states is a single advance. From position 2 the two advances fit the allowance.

**Back to the search.** The argument for merging used the answer at the end of a program while the search could still extend it. [Library.Reference §7.3.5](../../../library/reference/08-library-reference-7---how-the-language-makes-connected-work.md#libraryreference735---what-should-i-keep-from-an-unsuccessful-attempt) develops the same task for an unknown starting position and a choice of what to observe.

### CMP.4:6 - Bias-Annotation

An early good answer can make unvisited alternatives seem irrelevant. That is a valid stopping choice when the recipient needs only a satisfactory candidate; it does not itself justify an optimum claim. Conversely, insisting on exhaustion can waste resources after further improvement no longer matters.

Examine a bound’s direction and scope. The relevant distinction is what the bound establishes about possible completions, including the arithmetic and assumptions used to obtain it.

### CMP.4:7 - Conformance Checklist

- Partial states have a stated meaning and their extensions cover the answers that must be retained.
- Each exclusion applies to every relevant completion represented by the omitted state.
- The use of equality, symmetry, dominance and duplicates matches the request for one answer, all answers or a count.
- The incumbent is admissible; each bound has the correct direction and computational support for its use.
- Learned consequences retain assumptions that limit their reuse.
- When merging partial programs, check what the same continuation could do after each, within the remaining allowance. Can a discarded program still lead to a required answer that would otherwise be lost?
- Interrupted work remains represented in the pending possibility, and the returned conclusion matches what was completed.
- Additional pruning or assurance work is chosen for its useful effect.

### CMP.4:8 - Common Anti-Patterns and How to Avoid Them

| Misstep exposed by the method | Consequence and repair |
| --- | --- |
| Exclude a branch because one completion failed | Another completion may work. Derive a conflict applying to the entire represented set or continue branching. |
| Use a predicted score as a bound | A better answer may be discarded. Keep the prediction as an ordering heuristic unless its bound property is established. |
| Prune ties while enumerating all optima | Distinct attaining answers disappear, as in the added-D case. Retain equality branches or use a separate complete enumeration. |
| Report interruption as impossibility | Unvisited alternatives remain. Return the candidate, remaining bounds and the limit on the conclusion. |
| Reuse a conflict after its domain changes | A newly feasible answer can be excluded. Reconsider the consequence with its original conditions. |

### CMP.4:9 - Consequences

The search can avoid large parts of a combinatorial space and still support a precise result. If a run stops early, report what the search established and what remains possible. Include any bounds that matter to the recipient.

Exclusions may be weak, expensive or scarce, and the remaining space may still grow exponentially. A changed formulation, relaxation, shared subproblem or weaker requested conclusion can then be the next useful move.

### CMP.4:10 - Architectural Rationale

Coverage and exclusion are complementary: a complete branching scheme loses its guarantee if an unsupported pruning rule is added, while sound pruning cannot recover alternatives that the branching never represented. Exploration order is kept separate because it can improve time to a witness without changing which branches are valid to omit.

MATH.20 supplies the mathematical bound. CMP.5 constructs a relaxed problem that can provide one; CMP.3 can share repeated remaining questions. This pattern combines such contributions into the algorithmic construction and interpretation of search. C.40 concerns broader exploration and further problem development; its interests and stepping stones need not be reducible to a fixed search objective.

### CMP.4:11 - SoTA-Echoing

[Erickson, *Algorithms*, chapter 2](https://jeffe.web.engr.illinois.edu/teaching/algorithms/book/02-backtracking.pdf) develops recursive exploration of choices. Adopt the separation between a partial choice, its extensions and the recursively obtained answer. The present synthesis adds the result-sensitive treatment of branch bounds, interrupted search and changed assumptions.

[Alur, Radhakrishna and Udupa (2017)](https://arjunradhakrishna.github.io/publications/tacas2017.pdf#page=8) retain which input points a term covers when building a decision tree. [Frankel et al. (2026)](https://steuwer.info/files/publications/2026/FMCAD-2026.pdf#page=1) keep programs grouped by observations and refine the groups as new counterexamples arrive. For §4.3.1 distinguish three uses. Where a completed candidate succeeds helps select it. What each prefix leaves on each input determines how it can be extended. Recoverable alternatives matter if the comparison changes. The finite construction here uses the full stated input group. Passing on a sample alone gives no such guarantee.

The primary report [*The SCIP Optimization Suite 10.0*](https://optimization-online.org/wp-content/uploads/2025/11/scipopt-100.pdf) describes current mathematical-programming search and a numerically rigorous mode combining rational and directed-rounding computation. Adopt its substantive lesson that a bound's mathematical direction must survive its computation. The additional cost and supported problem classes limit when that mode is appropriate. This pattern neither requires a solver certificate for ordinary search nor treats a floating-point estimate as an unconditional exclusion.

For :4.2–4.6, compare justified exclusions with simpler exhaustive exploration and heuristic ordering alone. A bound is useful when the branches it safely avoids repay the work of obtaining and maintaining it, or when its conclusion settles the task before exhaustion. If finding a satisfactory candidate is enough, cheap ordering can win without proving a stronger bound. Retain ordinary conservative arithmetic when it supports the required comparison; rational or directed-rounding machinery is useful only when its added cost buys a consequential warranted exclusion. Reopen this selection when the requested output, admitted assumptions, cost of bounds or evidence for their soundness changes. In particular, asking for every optimum changes the usefulness of equality bounds.

### CMP.4:12 - Relations

- **C.29.2:** states the wanted computational answer and its resource conditions.
- **CMP.2:** supplies recursive decomposition; **CMP.3** identifies repeated remaining subproblems and schedules their evaluation.
- **CMP.5 and MATH.20:** construct useful relaxed bounds and justify the corresponding inequalities.
- **MMP.10:** supplies the admissible problem when search serves a modeled subject question.
- **C.11.DUA:** guides the value of further exploration, stronger bounds or additional checking.
- **C.40:** supports the wider development of alternatives and problems, including situations in which the search space or objective itself is being changed.

### CMP.4:End
