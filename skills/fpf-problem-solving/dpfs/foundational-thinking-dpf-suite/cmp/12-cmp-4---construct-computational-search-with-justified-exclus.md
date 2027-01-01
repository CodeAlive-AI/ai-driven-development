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

Decide what counts as one complete candidate and how to check admissibility. Do you need a feasible witness, just the optimum value, one optimal witness, every optimum, a count or a counterexample? For optimization, state the criterion and its direction. For enumeration or counting, decide when two constructions represent the same answer.

Try building a candidate one decision at a time. At a pause, vary the earlier decisions. Keep enough in the representation `s` to reconstruct the required answer and to recognise what can still be added, at what cost. Explain which complete candidates it represents and what information is still undecided. Include past choices when they change future feasibility or cost. If several histories have the same remaining question, CMP.3 can share that question while preserving the history-dependent contribution.

Start with a state covering the full question. Pick an undecided choice and give a child to each remaining possibility. For any required completion, show which child can still produce it. When a partial choice can itself finish the job, consider stopping there **as well as** extending it. An answer available now may leave longer answers to find.

For a count, add the counts for stopping and for the children only when their sets of requested answers are disjoint. Two paths, or two different assignments to auxiliary variables, can name the same answer. Give each answer one construction by fixing the order and resolving remaining duplicates, or identify the answers and count each once. To use symmetry, show how to get the required answers from the representatives. Count distinct images when a symmetry can fix an answer.

#### CMP.4:4.2 - Derive an exclusion that applies to the entire branch

Select a reason for omitting `s` according to the result required:

| Reason | Required argument | What it allows |
| --- | --- | --- |
| Infeasibility | No completion of `s` can satisfy the original conditions. | Discard `s` when looking for admissible answers. |
| Bound | A valid bound on every admissible completion meets the pruning test for the required result. | Discard the branch for that objective and request. |
| Dominance | For one optimum a retained choice can replace the discarded one if it is feasible and at least as good on every relevant continuation. | For all optima preserve ties with the required multiplicities. To count all feasible answers, also account for strictly worse ones. |
| Equivalent completions | A retained representative accounts for the answers required from `s`. | Share or omit duplicate work with the appropriate treatment of identity and multiplicity. |

**Propagate the constraints.** For a variable with a finite domain, take a possible value and one constraint involving it. Can this value and some combination of remaining values for the other variables satisfy that constraint together? If no such combination exists, remove that value from the variable’s domain. Any solution using that value would have supplied such a combination. Reconsider constraints affected by a deletion. An empty domain proves a conflict. Support in each constraint separately can come from incompatible assignments, so surviving values can still need search. When you backtrack, undo restrictions that depended on the abandoned choices (§4.3).

**Construct a replacement.** For dominance, take an arbitrary admissible completion of the branch you would drop. Try to carry its remaining choices over to the retained branch. Check that the resources, restrictions and accumulated score permit that continuation or give an explicit substitute with at least as good a final score. Keep a route to the substitute. Two equivalent branches cannot justify dropping each other. For all optima, recover distinct tied answers as well.

**Bound the remaining possibility.** For maximization, a verified feasible candidate with value `L` establishes a lower bound on the optimum. The best feasible candidate found so far is the *incumbent*. Derive an upper bound `U(s)` on all admissible completions. With an additive score, include the contribution already fixed and bound the rest under the resources still available. You can enlarge the remaining feasible set and bound its optimum from above (CMP.5 §4.2). A feasible point of the enlargement alone gives no such guarantee.

If only the optimum value is required, `U(s)≤L` rules out any improvement in this branch. You can retain the established bound without keeping the candidate itself. If you must also return one optimal witness, use this exclusion when you can still deliver a feasible candidate worth at least `L`. If every attaining candidate is required, equality can still hide another answer. Use `U(s)<L` for this exclusion by score alone. When a better incumbent appears, replace the old list of winners. When another candidate ties, keep it or a way to recover it if the request needs it.

For minimization, reverse the bound directions: a lower bound on every completion is compared with the cost of a known feasible candidate. A candidate score and a bound on all completions have different roles even when their numerical values coincide.

#### CMP.4:4.3 - Reuse consequences within their conditions

Trace a contradiction back to the decisions and conditions that forced it. For an empty domain, account for every value ruled out. Follow each inferred restriction back through the earlier restrictions and constraints that justified it. Their joint premises rule out the combination even on another path. To shorten that conflict, drop a premise only if you can still establish the contradiction. A shorter explanation can exclude more branches.

Use such a forbidden combination (a *nogood*) wherever the constraints and assumptions used to derive it hold. If all but one of its assignments are forced, exclude the remaining assignment. Keep any temporary assumption in the condition or limit use to its scope. In particular, failure to beat a target under a score cutoff leaves open whether the original constraints have a solution.

After a domain, constraint or objective change, recheck the affected inferences. Adding a restriction alone preserves a proved infeasibility for that branch. Relaxing one can reopen it. Before reusing a bound, check that its grounds still hold, including the feasibility and score of any candidate it relies on. If a conflict or bound loses its justification, restore or regenerate the branches it excluded unless another argument still covers them.

An observation that a branch was unpromising can guide ordering. Turning it into an exclusion requires the corresponding all-completions argument or an explicitly weaker heuristic conclusion. This is particularly relevant when a learned model proposes branches or estimates their value.

##### CMP.4:4.3.1 - What can I still build from two unsuccessful programs?

*What does each program leave in each case? Could the same next instruction expose a difference? What would be enough to choose between finished programs?*

Use this when constructing a program from a finite set of operations. You want one sequence that works on a finite group of possible inputs. You can later ask which earlier observations would let you use different sequences for different groups ([C.39:4.3.4.2](../../../sections/09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394342---what-can-i-make-of-an-attempt-that-fell-short)). You need the construction below only if a simpler argument leaves the choice open.

**Construct the effects before comparing the verdicts.** Suppose each instruction acts on a finite state and has a unique successor wherever it is available. Include any past facts that affect availability, the next state or the required result. The finite-state bound below applies to the enlarged states, so check that there are still only finitely many. At the end, the acceptable states can differ by input. Instructions can be freely concatenated subject to availability. Count one step per instruction. There is no further observation or branching within the sequence.

1. Make one row for each possible input in the group. Write its starting state, what would count as success for this row and its current state. Start with the empty program. Its column of current states is the starting column.
2. Explore columns in order of increasing program length (breadth-first search). Test for success on every row, starting at length zero and including any allowed length limit. At the first success, follow the predecessors back and reverse the instruction list to obtain a shortest sequence. Continue if you need other reachable effects.
3. Unless the length limit has been reached, try each instruction available on **every** row. Apply it down the column. Compare successor columns row by row. Queue each newly reached column once and keep its predecessor and instruction. If some rows prevent using an instruction, a group excluding those rows may admit it. Search again on that group before ruling it out.

With `n` states and `m` rows there are at most `n^m` columns. Every permitted sequence follows a path from the starting column. Once two paths reach the same column, the same instructions are available and each will produce the same successor. The shorter path leaves at least as much of the length allowance. Keeping the first visit therefore suffices for a shortest witness. Exhaustion without a successful column establishes impossibility for the group under the stated limits. For a different cost measure, justify the exploration order and the comparison of paths again.

To recover **all** shortest instruction sequences, store every predecessor and instruction reaching a column at its shortest length. This includes repeated visits at that length. Two different instructions from the same predecessor can both count. Finish generating and checking the entire first successful length. Recover all paths to every successful column at that length. Ignore longer paths even if you have already put them in the queue. Every prefix of a shortest solution is shortest for its column, since replacing it by a shorter prefix would let the same suffix finish sooner.

**Why keep the row identities?** When different starts call for different results, two programs can reach the same set of states and assign them to different inputs. When every row has the same goal and only the current states matter, a set of possible states can suffice. If you later want to split the inputs, you may have to recover the correspondence.

**Can I keep less?** Try replacing each state by the answer to “Would stopping here work?” This can settle whether to use a *finished* program. To build on a prefix, try the same next instruction after both prefixes. Two failures can now yield a failure and a success. To find exactly which distinctions matter for each row, apply [MATH.2:4.3.1](../math/15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change) with that row's success test and the available instructions. Refine groups of states whenever the same instruction would take members to different groups. Keep the instruction and the earlier reason for the split. Together they give a continuation that exposes the difference. A split made because an instruction is unavailable on one side already has its witness.

The resulting groups preserve that row's answer and availability after every continuation. They may distinguish more than necessary for one bounded search or one group of inputs. To check whether a distinction matters **for the group**, apply the same refinement to the graph of columns with the joint success test and jointly available instructions. For a remaining limit of `k` steps, compare stopping now, then compare which instructions can run next and the results of the comparison for `k−1` steps after each. At zero compare only stopping. This bounded test preserves the ability to try the same suffix and obtain the same verdict within the allowance.

**What survives a change?** With unchanged instructions, try the new goal on the retained columns. Do the recorded states still determine success for every input? Are the distinctions dropped when merging columns still irrelevant? Rebuild any lost alternatives the new goal needs. Even if the old mergers remain valid, a stop at the first success may have left columns unexplored.

**For a revised task**, check which premises an earlier exclusion used. Reuse it where those premises still hold. If you grouped programs by tests on a sample, a new input can separate members of an old group. Before ruling out a solution on the enlarged domain, recover or regenerate any candidates whose exclusion you can no longer justify. Compare the cost of keeping alternatives with the cost and feasibility of rebuilding them ([CMP.10:4.3](18-cmp-10---choose-a-computational-representation-for-its-acces.md#cmp1043---construct-operations-from-the-representations-structure)).

#### CMP.4:4.4 - Choose the exploration order for the next useful result

Start with the whole problem pending. If memory for pending branches is scarce, try depth-first search with one child generated at a time. At each unfinished ancestor, keep enough information to restore the state and resume with the next child. Count the space for these records along the current path. Include any other storage for generating children, tracking visited states, retaining conflicts and returning answers. To improve the remaining bound, try the branch that currently limits it. To obtain an incumbent early, try a promising feasible completion.

For each selected state, propagate the applicable constraints and use any justified exclusion. Check a candidate available by stopping here. Record what the request needs from it. If that settles the request, stop. Otherwise generate the remaining extensions, together or as needed in the chosen order, even after a success.

Keep the following coverage throughout. Every answer that could still matter is either accounted for or represented in unfinished work. Include work taken out of a queue for processing. During a split, keep the parent or its unprocessed remainder until the children and exclusions account for it. A child can inherit a valid bound on its parent before you spend work tightening it. On resumption avoid counting completed work twice.

For exhaustion, show that each expansion finishes and the work runs out. Finite branching with strict descent as in CMP.2 §4.4 suffices. On a finite graph, justify merging states for this request and limit repeated expansion. A finite graph can have infinitely many walks. To reach every finite witness in an infinite, finitely branching tree, one option is to finish each depth before going deeper. This gives no general stopping test for absence.

Compare the cost of an exclusion with the work it is likely to avoid. It can be rational to skip a difficult bound and explore the branch.

#### CMP.4:4.5 - Preserve the meaning of bounds during computation

A mathematical bound must retain its direction in the arithmetic that computes it. For a maximizing search, an upper bound rounded downward without justification may exclude a better answer. So may rounding the incumbent up. Compare a safe upper bound for the branch with a guaranteed lower bound on the value attained. Check the direction through intermediate calculations as well as the final comparison. Enclose intermediate results with outward rounding, derive an error allowance or use exact arithmetic. Verify feasibility under the original constraints before relying on a score. Keep uncertain cases open. A score predicted by a model is an estimate unless a suitable bound property has been established.

Keep a branch open if excluding it could lose a required answer or leave a gap in the proof. Stronger arithmetic or an independent check may settle the question. Report a qualified result when the task allows one. Perform any required checks. If the choice is open, compare the cost of checking the exclusion with the cost of exploring the branch. What would the check add to the answer or its proof? See C.11.DUA §4.2.

For maximization take the largest lower endpoint among verified feasible candidates as a guaranteed lower bound. For the upper bound, take the maximum over both groups below.

- Include the upper endpoint of each evaluated contender still needed to account for possible winners.
- Include valid upper bounds covering **all** unfinished branches, including interrupted expansions and candidates awaiting a feasibility test.

Omit an empty group. A branch without a known finite upper bound can leave this side open. Without a feasible candidate this calculation supplies no lower bound backed by a witness. For exact scores and incumbent value `L`, the upper bound reduces to the largest of `L` and the pending bounds. Reverse the comparisons for minimization.

#### CMP.4:4.6 - Return the strongest result actually obtained

A verified feasible candidate maximizes the objective if its guaranteed lower endpoint meets or exceeds every **other** contender's upper endpoint and every unfinished upper bound. Its own exact score can still be unknown. For all winners, establish which contenders actually tie and account for every branch that could add a distinct winner. Even with an empty queue, overlapping intervals can leave the winner open. Refine the decisive comparisons, use other proved relations between the scores or return the unresolved alternatives.

On interruption, return the available witness, its grounds for admissibility, its value or interval and the remaining bounds as applicable. A verified satisfactory candidate may already settle the request. Failure to find one establishes infeasibility only if the search accounted for every possible feasible answer and ruled each one out. Ruling out every strict improvement establishes optimality for a feasible incumbent. It leaves possible ties open.

Check the conclusion against the requested output. Changing the request from one optimum to all optima can expose an exclusion that was sufficient only for naming one. Use such a contrast when the scope of the argument is open. A general exclusion applies throughout the domain its premises cover.

### CMP.4:5 - Archetypal Grounding

#### CMP.4:5.1 - Select a best subset and interpret an interrupted search

Choose a subset of three items within capacity 5. Their `(weight,value)` pairs are `A=(4,7)`, `B=(3,5)` and `C=(2,3)`. Values and weights are positive integers. A partial state fixes which items are included or excluded; the next undecided item supplies the two covering extensions.

An initial candidate `{A}` is admissible with value 7. To bound the root, allow fractions of items. Filling by value per weight takes A and one third of B, giving `7+5/3=26/3`. To derive a bound, price each unit of weight at the last item’s rate, B’s `5/3`. A can contribute more per unit, up to its full allowance. C contributes less. To check the bound, let a, b and c be the selected fractions. For `0≤a,b,c≤1` and `4a+3b+2c≤5`,

`7a+5b+3c=(5/3)*(4a+3b+2c)+a/3-c/3≤25/3+1/3=26/3`.

The displayed fill attains the bound. Every integral subset is included in this relaxed set, so it too has value at most `26/3`. Since integral subset values are integers, 8 is also a valid upper bound.

If the run is interrupted here, it has established `7≤optimum≤8`, together with candidate `{A}`. Even if the root has left the queue and only the include-A branch has been examined, keep 8 as an upper bound for the unprocessed exclude-A branch.

In the include-A branch, neither B nor C can also fit, so its best completion is A with value 7. In the exclude-A branch, B and C fit together and give 8. This meets the global upper bound, establishing that `{B,C}` is optimal. The algorithm obtained both a usable subset and a stopping reason.

**Ask for all winners after adding another item.** Here `D=(5,8)`. Subsets without D still have upper bound 8. Including D uses the full capacity and gives exactly 8. The fractional proof also survives a fresh calculation. With fraction `d` of D, the weight term inside the parentheses increases by `5d`, and the correction acquires `−d/3` since `8−5·(5/3)=−1/3`. So `26/3` still bounds the relaxation. In CMP.Reference §4, D weighs 4 and the relaxed value reaches `39/4`. For that variant, split on D again. Including it leaves only one unit of capacity, and excluding it restores the old problem. This rules out value 9.

Here, with `{B,C}` already retained, equality pruning could lose `{D}`. The two branches above establish the complete list because among A, B and C only B and C together attain 8. In a larger search, retain the unresolved equality branches or run a separate complete enumeration at the proved optimum value.

#### CMP.4:5.2 - Use a conflict, then revise its assumptions

Tasks A, B and C each need one of slots 0 and 1. Every pair must use different slots. Initially each slot has support in each pair separately. Choose `A=0`. This rules out 0 for C directly and also forces `B=1`, which rules out 1 for C. C has no slot.

Trace the two deletions back. The first used the A–C conflict. The second used the B–C conflict, the A–B conflict and B's two-slot domain. Together with C's two-slot domain these reasons exclude `A=0` wherever they hold, regardless of any other choices. Swapping the slots excludes `A=1`. Those are all of A's options, so no assignment exists.

If all three tasks can now also use slot 2, the earlier impossibility no longer applies. Choosing `A=0` no longer forces `B=1`, and the two deletions would no longer exhaust C's domain. The construction `A=0, B=1, C=2` is feasible. Reuse the earlier conflict only where its two-slot assumptions still hold.

#### CMP.4:5.3 - Keep the difference between failures

**Example of extending a program.** A display advances by one position round the cycle `0, 1, 2, 3, 4, 5, 0`. It starts at 2 and must finish at 1 or 4 in at most two steps. The empty program leaves 2. One advance leaves 3. Both fail if we stop. Suppose we keep only the shortest program for each verdict. We discard the program reaching 3 as soon as we generate it, so we miss the second advance to 4.

With no steps left, positions 2 and 3 give the same verdict. With even one step left, the same advance takes 2 to 3 and 3 to 4. Keep that distinction while extending the programs. [Library.Reference §7.3.5](../../../library/reference/08-library-reference-7---how-the-language-makes-connected-work.md#libraryreference735---what-should-i-keep-from-an-unsuccessful-attempt) varies the starting position and the observation available before the first move. Its second goal uses the display's two acceptable positions, 1 and 4.

**Example of losing a fact about the path.** A counter cycles from 0 through 5 and back to 0. Starting at 0 with at most six steps, we must finish at 0 having visited 3. Stopping at once and making one circuit leave the same number. Here the verdicts already differ **at the stop**. Only the circuit has visited 3, and it has no steps left. A search that kept only the shortest way to each number has dropped the solution. Record whether 3 has been visited as part of the state and repeat the search.

### CMP.4:6 - Bias-Annotation

An early good answer can make unvisited alternatives seem irrelevant. That is a valid stopping choice when the recipient needs only a satisfactory candidate; it does not itself justify an optimum claim. Conversely, insisting on exhaustion can waste resources after further improvement no longer matters.

Examine a bound’s direction and scope. The relevant distinction is what the bound establishes about possible completions, including the arithmetic and assumptions used to obtain it.

### CMP.4:7 - Conformance Checklist

- A partial state covers specified completions. Stopping and extension together cover the answers that must be retained. The search can recover each answer it promises.
- Each exclusion applies to every relevant completion represented by the omitted state.
- The use of equality, symmetry, dominance and duplicates matches the request for one answer, all answers or a count.
- Any score used as an attained value comes from a verified feasible candidate. Each bound has the required direction in the arithmetic used. If only the optimum value is requested, you can keep the established bound without retaining the candidate. If witnesses are requested, can you still return them, including any required ties?
- Learned consequences retain assumptions that limit their reuse.
- When merging partial programs, check what the same continuation could do after each, within the remaining allowance. Can a discarded program still lead to a required answer that would otherwise be lost?
- Interrupted expansions and unresolved feasibility or score comparisons are accounted for, even with an empty queue. A claim of exhaustion explains why the work runs out.
- Which checks are required? Would further pruning or verification be worth the work?

### CMP.4:8 - Common Anti-Patterns and How to Avoid Them

| Misstep exposed by the method | Consequence and repair |
| --- | --- |
| Exclude a branch because one completion failed | Another completion may work. Derive a conflict applying to the entire represented set or continue branching. |
| Use a predicted score as a bound | A better answer may be discarded. Keep the prediction as an ordering heuristic unless its bound property is established. |
| Prune ties while enumerating all optima | Distinct attaining answers disappear, as in the added-D case. Retain equality branches or use a separate complete enumeration. |
| Treat an interruption or an empty queue as proof of impossibility | Account for work still in progress and unresolved tests. Report any answer and bounds already justified. For impossibility, rule out every required completion. |
| Reuse a conflict after its domain changes | A newly feasible answer can be excluded. Reconsider the consequence with its original conditions. |

### CMP.4:9 - Consequences

The search can avoid large parts of a combinatorial space and still support a precise result. If a run stops early, report what the search established and what remains possible. Include any bounds that matter to the recipient.

Exclusions may be weak, expensive or scarce, and the remaining space may still grow exponentially. A changed formulation, relaxation, shared subproblem or weaker requested conclusion can then be the next useful move.

### CMP.4:10 - Architectural Rationale

Coverage and exclusion are complementary: a complete branching scheme loses its guarantee if an unsupported pruning rule is added, while sound pruning cannot recover alternatives that the branching never represented. Exploration order is kept separate because it can improve time to a witness without changing which branches are valid to omit.

MATH.20 supplies the mathematical bound. CMP.5 constructs a relaxed problem that can provide one; CMP.3 can share repeated remaining questions. This pattern combines such contributions into the algorithmic construction and interpretation of search. C.40 concerns broader exploration and further problem development; its interests and stepping stones need not be reducible to a fixed search objective.

### CMP.4:11 - SoTA-Echoing

[Erickson, *Algorithms*, chapter 2](https://jeffe.cs.illinois.edu/teaching/algorithms/book/02-backtracking.pdf) develops recursive exploration of choices. Adopt the separation between a partial choice, its extensions and the recursively obtained answer. [Boyd and Mattingley, pp. 2–3](https://web.stanford.edu/class/ee364b/lectures/bb_notes.pdf#page=2) combine bounds over a covering partition for minimization. In §§4.4–4.6 keep that coverage even during an unfinished split, reversing the direction for maximization. A bound on the best value can settle a comparison while leaving other winners undiscovered.

[Mackworth, §6](https://www.cs.ubc.ca/~mack/Publications/AI77.pdf) revises domains for binary constraints. In §4.2 a constraint involving more variables needs support from a tuple satisfying that constraint. For reuse, [SCIP's account of conflict analysis](https://scipopt.org/scip/doc-10.0.0/html/CONF.php) traces inferred restrictions back to their reasons. Keep enough of the explanation to check §4.3's assumptions. Recomputing a cheap inference can cost less than keeping and revisiting it.

[Shabana and Volkov, §6](https://arxiv.org/pdf/2002.01045#page=29) describe a search over sets of possible states with a transition only where every member admits it. Their synchronization goal asks to reach a singleton. In §4.3.1 different inputs can have different final tests, so keep the correspondence between inputs and states when a set would erase it.

[Alur, Radhakrishna and Udupa (2017)](https://arjunradhakrishna.github.io/publications/tacas2017.pdf#page=8) retain which input points a term covers when building a decision tree. [Frankel et al. (2026)](https://steuwer.info/files/publications/2026/FMCAD-2026.pdf#page=5) keep programs grouped by observations and refine the groups as new counterexamples arrive. For §4.3.1 distinguish three uses. Where a completed candidate succeeds helps select it. What each prefix leaves on each input determines how it can be extended. Recoverable alternatives matter if the comparison changes. The finite construction here uses the full stated input group. Passing on a sample alone gives no such guarantee.

[*The SCIP Optimization Suite 10.0*](https://arxiv.org/pdf/2511.18580#page=7), §3.1, describes an exact solving mode for mixed-integer linear programs. This mode combines rational arithmetic with directed rounding. For the maximization test in §4.5, check both bounds after accounting for intermediate rounding. The upper bound must cover every feasible value in the branch. The lower bound must be no greater than the score of a verified feasible candidate. When the choice of arithmetic is open, weigh the extra cost of exact solving (§3.1.9) against what it would establish about the comparison.

For §§4.2–4.6, compare justified exclusions with simpler exhaustive exploration and heuristic ordering alone. A bound is useful when the branches it safely avoids repay the work of obtaining and maintaining it, or when its conclusion settles the task before exhaustion. If finding a satisfactory candidate is enough, cheap ordering can win without proving a stronger bound. Retain ordinary conservative arithmetic when it supports the required comparison. Stronger arithmetic can be worth its cost when it settles feasibility, a comparison or an exclusion that matters to the result. Reopen this selection when the requested output, admitted assumptions, cost of bounds or evidence for their soundness changes. In particular, asking for every optimum changes the usefulness of equality bounds.

### CMP.4:12 - Relations

- **C.29.2:** states the wanted computational answer and its resource conditions.
- **CMP.2:** supplies recursive decomposition; **CMP.3** identifies repeated remaining subproblems and schedules their evaluation.
- **CMP.5 and MATH.20:** construct useful relaxed bounds and justify the corresponding inequalities.
- **MMP.10:** supplies the admissible problem when search serves a modeled subject question.
- **C.11.DUA:** guides the value of further exploration, stronger bounds or additional checking.
- **C.40:** supports the wider development of alternatives and problems, including situations in which the search space or objective itself is being changed.

### CMP.4:End
