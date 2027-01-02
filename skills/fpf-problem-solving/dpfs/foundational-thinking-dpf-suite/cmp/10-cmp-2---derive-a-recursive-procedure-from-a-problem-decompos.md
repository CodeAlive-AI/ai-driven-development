## CMP.2 - Derive a Recursive Procedure from a Problem Decomposition

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.2:1 - Problem frame

**Use this when** you can state the answer required from a finite input, but a procedure for obtaining it is missing or unaffordable. Parts of the task resemble the whole, or a transformation produces another instance whose answer could help. You need to choose those subproblems and determine what they must return.

A practitioner may recognize a recursive formula yet be unable to turn an unfamiliar problem into one. A common difficulty appears at recombination: each part returns a correct answer to its own question, but those answers omit information needed for the whole. Another appears at progress: a call changes its input without bringing computation closer to a return.

You can derive a recursive procedure with usable base cases, a reason its calls return, a justified join and an initial account of cost. Where a proposal fails, you can identify a missing operation, an unjustified step or a cost that rules it out. The reader needs to follow finite case distinctions, functions and a simple inductive argument. MATH.4 can supply that argument; C.29.2 supplies the relation between a computational answer and the question it is meant to settle.

Use a suitable existing procedure directly when it already answers the question within the available resources. This method develops recursion for obtaining a finite answer. A server, stream or other intentionally continuing process needs a progress condition appropriate to that behavior.

### CMP.2:2 - Problem

How can one discover a recursive algorithm whose subproblems are obtainable, whose answers suffice to reconstruct the requested result, and whose unfolding has an acceptable cost?

Choosing a familiar equation or writing a self-call does not settle those questions. The designer must connect the meaning of a subproblem to the operation that uses its answer.

### CMP.2:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Small subproblems and sufficient answers | A short returned value can omit the boundary information needed for recombination. |
| Natural structure and useful decomposition | Following input syntax makes some arguments easy; a different split may reduce work or expose the needed result. |
| Generality and effective choice | A mathematical existence argument can leave the next branch or object unavailable to computation. |
| Progress and branching | Every call may become smaller while their number grows too quickly. |
| Simple cost model and actual representation | Counting additions can hide copying, growing integers or expensive access. |
| Reuse and changed questions | A summary adequate for one result may discard information needed by a later result. |

### CMP.2:4 - Solution

**State the answer → propose smaller questions → derive the join → strengthen the result if needed → establish return → compare the work.**

#### CMP.2:4.1 - Fix the question and the available operations

Describe an input `x`, the information available about it, and what a returned answer must allow its recipient to do. Asking for an optimum value, one attaining object, or every attaining object gives different result requirements. State the empty and degenerate cases when they belong to the input family.

List the operations available on this input: inspect a constructor, split an interval, compare keys, compute a remainder, test a condition, or call a supplied procedure. A proposed step such as “choose the correct partition” remains a construction task until the partition can be obtained.

#### CMP.2:4.2 - Choose a decomposition by asking how answers would join

Try a representative input. Where can you take it apart? Follow its constructors, remove one element or split it into smaller pieces. Ask how a solution could use each piece. Alternatively, start with the last choice in a solution. For each possible choice, work out what remains to be solved and what information about the choice the smaller problem needs. When the input does not split naturally, look for a transformation that preserves the answer or lets you recover it from a simpler instance.

For each proposed decomposition, assume correct answers to the smaller questions. Write how to obtain the whole answer for an arbitrary input in each case. Show that the cases cover what the question requires. To find a maximum, for instance, bound every competing value and show how to attain the best one. To return every maximizer, also account for every way of attaining it.

Distinguish what the caller still has from what it must recover. It may be able to inspect the original parts as well as the returned answers. Count that access. A scan at every join can justify the answer yet make this decomposition too costly.

#### CMP.2:4.3 - Strengthen the returned result when the join needs more

Write out the expression for the whole. Pick out any term that depends on just one part and cannot be obtained cheaply from what the caller has. Give the term a meaning on an arbitrary subproblem and ask that subproblem to return it too. For a term that depends on several parts, follow its operands back to the split. Try returning what each part can supply on its own. If a choice in one part restricts the others, try separate returns for each relevant restriction, as for the lengths in §5.1. If a decision depends on context, pass the context down when it is known or delay the decision until the contributions meet.

Now apply the same decomposition to **each added result**. Derive its base values and its expression in terms of the smaller results and available local data. Continue until every call can build the entire promised result for its caller. At the root take the answer originally requested. This is the computational use of strengthening an induction hypothesis (MATH.4). If the extra requirements keep growing or cost too much, reconsider the split, the work done locally or the form of the answer returned by a call.

**Can we process a later piece before we know the earlier result?** In a finite sequence of deterministic updates, leave the incoming state of the later piece as a variable. Try returning the effect of that piece as a function of the variable. Start with one update. Substitute the first of two successive functions into the second. Can we represent the result in the same form, obtain the representations from each piece alone and combine them within budget?

For an affine update `h ↦ Ah + b` with coefficients available locally, return `(A,b)`. If the next update is `h ↦ Ch + d`, together they give `C(Ah + b) + d`. Return `(CA, Cb + d)`. The empty piece leaves the state unchanged. The coefficients may vary with the inputs to each piece. If they depend on the incoming state, this way of preparing the pair needs another argument.

Suppose all inputs to the updates except the states are ready. To obtain every intermediate state, combine neighbouring pieces up a balanced tree, keeping their order. Give the root the starting state. At each split pass the parent's incoming state to the left child. Apply the left child's stored function to that same state to obtain the right child's incoming state. Apply the update at each leaf. In exact arithmetic this works because both groupings of any three successive functions give the same function. Starting at the root, each child therefore gets the state it would have received in sequence. If the next input must be generated from the current output, only the work with inputs already available can start this way. With rounding, check the error against the permitted tolerance for the outputs due. Include the time to obtain the inputs, the cost of the joins and the storage for the tree.

A failed formula alone does not show that the parts returned too little. To test whether information is missing, hold fixed everything the join can observe and vary the underlying parts (CMP.16 §4.5). Different required exact answers rule out every deterministic join with just those observations. If several answers are allowed, look for one acceptable for the entire group of inputs consistent with those observations (CMP.11 §4.2). Even when such an answer exists, give a procedure for obtaining it at the required cost.

#### CMP.2:4.4 - Supply base cases and a decreasing measure

Give a direct result for every stopping case, including any added fields. Cover the remaining inputs with effective branch tests and calls. Require finite local work and finitely many calls at each node. Show that each call stays in the promised domain and moves down in an order admitting no infinite descent. If a later call uses an earlier return, establish both properties for every return allowed at that point.

Look for what remains to process. A proper subterm of a finite tree, a count of unresolved choices or the distance to a stopping boundary may give the decrease. For a nonnegative integer measure, check a strict decrease on every recursive branch under its branch condition. If it never grows but some branches leave it unchanged, try a second such measure that decreases on those branches. The second may grow where the first falls. The pair then decreases in lexicographic order. An infinite path would eventually stop decreasing the first component and have to decrease the second forever, which is impossible.

Use induction in that order to prove return and correctness together (§4.5). Each smaller call returns a valid answer by the induction hypothesis. That justifies using it to construct any later call. With finite local work and finitely many calls, the join can finish. On a failed termination check, look for a missing branch fact, invariant or measure. If an admitted execution can run forever, repair the procedure or report which part of the finite-answer requirement remains unmet.

#### CMP.2:4.5 - Establish the result and expose its computational cost

Use the base and smaller-call assumptions to establish the returned property. Recombination must work for every smaller answer allowed by its specification, including the selected tie behavior. When deriving a program from an existing proof, MATH.12 recovers the operations hidden in that proof.

For one invocation, add the work of testing, dividing, joining and delivering the result to the work of every call it actually makes. Count repeated calls each time, and charge the direct work at leaves. To bound the sum, group calls by depth and bound the work at each depth, using the sizes of the parts and the costs of their operations. A recurrence for the returned values alone leaves this sum open.

For peak space, follow the evaluation order. Count what must coexist, including unfinished calls, earlier results waiting for a join, copies and output. A different order or representation can change that peak without changing the answer. Compare both bounds with the available resources. CMP.3 can share repeated work, CMP.4 can justify excluding alternatives, and CMP.10 can change the cost of access, storage and updates.

#### CMP.2:4.6 - Use the result and revisit the assumption that changed

Recover the requested answer from the return and use it. When the question changes, work back from the new answer to the cases, observations and choices the join needs. Revisit the affected bases, progress and cost. If you try a run, choose one on which the disputed condition matters. A proof covering the promised domain can settle the general claim. For a claim about an implementation, check how it realizes the construction under the conditions of use.

The result may be a working procedure, an unaffordable but informative construction, or a missing operation you can now identify. If construction must continue, use that difference to choose the next move. Supply any proof or test the task requires. Focus further checks on uncertainties that matter to the answer or its use.

### CMP.2:5 - Archetypal Grounding

#### CMP.2:5.1 - A join that initially loses the answer

Find the largest sum of a nonempty contiguous segment of a sequence of integers. A request for the segment itself also needs endpoints. Exclude empty inputs for now. Allowing the empty segment would change the answer on an all-negative input.

Split `[-2,3,-1,4,-5]` into `[-2,3,-1]` and `[4,-5]`. The best sums are 3 and 4, but the segment `[3,-1,4]` crosses the split and gives 6. Replace the left part by `[-1,3,-2]`. Its length and best sum are unchanged, yet the answer is now 5. No join given only the two lengths and best sums can answer both questions correctly.

Every nonempty segment lies on one side or joins a nonempty left suffix to a nonempty right prefix. Either boundary choice can accompany any choice on the other side, so their separate maxima suffice for the crossing sum. Ask each side for its best prefix and suffix too. A prefix of the whole that crosses the split takes **all** of the left part, so it also needs that part's total. A suffix has the reverse requirement. This gives four quantities for each nonempty part:

- `T`: the sum of the whole part;
- `P`: the largest sum of a nonempty prefix;
- `S`: the largest sum of a nonempty suffix;
- `B`: the largest sum of a nonempty contiguous segment.

For a left summary `L` and right summary `R`, construct:

```text
T = L.T + R.T
P = max(L.P, L.T + R.P)
S = max(R.S, R.T + L.S)
B = max(L.B, R.B, L.S + R.P)
```

A singleton `v` returns `(v,v,v,v)`. Split every longer interval into two shorter nonempty intervals. Length decreases on both calls. These formulas recover all four quantities, so induction on length covers every nonempty input. For one attaining segment, carry original endpoints with each selected prefix, suffix and best segment, breaking ties consistently. For all winners, retain or reconstruct all tied alternatives, including all attaining pairs at a winning crossing.

For the original split, the strengthened summaries are `L=(0,1,2,3)` and `R=(-1,4,-1,4)`, ordered as `(T,P,S,B)`. The join yields `(-1,4,1,6)`. With attaining endpoints retained, it returns the segment from the second through fourth element.

With interval views and constant-cost arithmetic, finding one best segment takes constant work per node. For balanced splits the recurrence `W(n)=W(floor(n/2))+W(ceil(n/2))+O(1)` gives `O(n)` work because there are `n` leaves and `n−1` joins. Any binary split down to singletons gives the same node count. Balance controls depth. With balanced splits, depth-first evaluation keeps `O(log n)` fixed-size summaries on the stack. Copying all elements at every split adds linear work per full level. Growing integers can change the cost per addition. Listing all winners can itself take quadratic space if all segments tie and the output stores every pair of endpoints.

**Changed condition.** Limit the length to at most two elements. The earlier winner has length three. The best crossing sum now uses just the last left and first right elements, giving `−1+4=3`. The best internal sum is 4, attained by `[4]`.

Why keep more information? The left parts `[5,4,1,2]` and `[5,4,2,1]` both return `(12,12,12,12)`. Even their best internal sums of length at most two are equal at 9. Append the same right part `[10]`. The new optima are 12 and 11. The limit couples the two boundary choices, so the caller needs to know what each side can contribute within the length left by the other.

For one fixed limit `k ≥ 1`, keep the part's length and total, its best internal sum of length at most `k`, and prefix and suffix sums for each **exact** length from 1 to the smaller of the part's length and `k`. A singleton initializes all the sums with its value. A prefix of length `t` within the left part is already available. A longer one uses the whole left total and the right prefix of length `t − left length`. Reverse the sides for suffixes.

Compare the two internal best sums with all crossings whose two positive lengths add to at most `k`. If no crossing qualifies, use just the internal results. This covers all allowed segments. Direct pairing takes `O(k²)` work per join. For one best sum, build running maxima of right prefix sums in order of length. For each left suffix length `i < k`, look up the best right prefix fitting in `k−i`, capped at the right length. The same comparison now costs `O(k)` per join, including construction of the tables, under the same arithmetic assumptions. This gives one bounded optimum. Reporting every attaining pair also costs the work of recovering and emitting them.

#### CMP.2:5.2 - A subproblem obtained by a transformation

For nonnegative integers with `b>0`, the call in Euclid's algorithm `(a,b) → (b,a mod b)` decreases the second component because `0≤a mod b<b`. The first component may increase relative to its old value. It is the selected measure that must decrease. At `b=0`, return `a`, with the intended convention for `(0,0)` fixed separately.

To compute `gcd(48,18)`, replace the pair by `(18,12)`, then `(12,6)`, then `(6,0)`, and return 6. The equality `gcd(a,b)=gcd(b,a mod b)` follows because a common divisor of either pair divides both entries of the other pair. The remainder operation and decreasing second component turn that equality into a returning procedure.

If the next use also needs coefficients `u,v` with `u*a+v*b=gcd(a,b)`, the returned number alone is insufficient. At `b=0` use `u=1, v=0` when the answer is `a`. Suppose the smaller call supplies `d=u'*b+v'*r`, with `r=a-q*b`. Substitution gives `d=v'*a+(u'-q*v')*b`. Return the updated coefficients too. For the original pair, `6=(-1)*48+3*18`. The same recursive decomposition supports a stronger output through a changed join.

### CMP.2:6 - Bias-Annotation

Familiar syntax can make one decomposition appear inevitable. Compare its join and cost with another plausible decomposition when those differences can change the choice. Conversely, an elegant asymptotic bound can hide operations that the representation in use makes expensive.

To see what crosses the split, trace which operands the join reads. For the general result, justify the base, the join and progress, then obtain any further assurance the intended use requires.

### CMP.2:7 - Conformance Checklist

- The input and wanted result distinguish a value from any witness or continuation information that is needed.
- Each call can be constructed from the data available at that point. Its input is in the promised domain for every permitted earlier return.
- Each node does finite local work and generates finitely many calls. Every recursive path decreases in a well-founded order and ends in a covered base case.
- Bases and joins produce every required field, including any needed by another join. The join works for all allowed returns given the observations available to it, including boundaries and the chosen treatment of ties.
- The cost account includes the branching, recombination and representation costs needed for the requested bound or comparison.
- A changed requirement is followed through the returned information and affected clauses before the procedure is reused.

### CMP.2:8 - Common Anti-Patterns and How to Avoid Them

| Misstep exposed by the method | Consequence and repair |
| --- | --- |
| Assume that the final value for a part suffices for the whole | Try to derive the join with the data it can read. When indistinguishable cases require incompatible answers, look for an extra observation the caller can afford, change what the parts return or reconsider the split. |
| Treat a changed input as a smaller input | Calls can continue indefinitely. State a well-founded decrease and check every recursive branch against it. |
| Treat termination as affordability | An exponential call tree can terminate correctly. Count calls and local work; share repeated subproblems when useful. |
| Reuse a summary without checking a changed question | Work back from the new answer. Keep the summary if the join can still obtain that answer at acceptable cost. Otherwise revisit the missing information and how to obtain it. |

### CMP.2:9 - Consequences

The method makes recursive algorithm design available as a sequence of inspectable choices. It exposes a useful link between mathematical construction and algorithmics: strengthening what a subproblem returns can make a previously unavailable or costly computation possible.

The resulting algorithm need not be the fastest one. Its explicit subproblem and join create opportunities for sharing, new representations, parallel execution or replacement by another algorithm. Those improvements retain their own correctness and resource questions.

### CMP.2:10 - Architectural Rationale

Subproblem meaning, recombination, progress and cost belong together because changing one can force a change in the others. Starting from a recursive syntax would obscure the discovery of the required question and summary. Starting from an induction proof alone can leave the effective decomposition and cost unresolved.

MATH.4 supplies witness construction by induction; MATH.12 supplies extraction from a proof. This pattern constructs and compares recursive obtaining procedures, including decompositions that do not follow the input's constructors. CMP.3 changes how repeated calls are evaluated without silently changing what they ask. C.29.2 retains the common computational formulation and its connection to the receiving question.

### CMP.2:11 - SoTA-Echoing

[Erickson, *Algorithms*, chapter 1](https://jeffe.cs.illinois.edu/teaching/algorithms/book/01-recursion.pdf) develops recursion through reductions to simpler instances and separate correctness and running-time arguments. Adopt the local design question about a correct smaller answer. Adapt it by making the information required at the join explicit and testing a changed output request. A remembered recurrence alone supplies less help when the decomposition itself is missing.

[Ji and colleagues, Definition 3.1, equation (9)](https://arxiv.org/pdf/2202.12193#page=12) require a combination rule that produces both the original result and the auxiliary result at the next level. Their synthesis starts with a program, a constructor and specified languages for the candidate operations. In §4.3 you can use this condition to derive results by hand while the decomposition is still open. It gives no guarantee of a cheap summary.

The available inputs to a join matter. [Hong and Aiken, §1](https://theory.stanford.edu/~aiken/publications/papers/pldi24.pdf#page=2) show how a recursive step can use both the original tail of a list and the result computed for it. Keep a simple return when it suffices on its own or with affordable local access or recomputation. Compare that cost with computing, storing and combining extra fields at every node. A change in representation, memory budget or demand for witnesses can reverse the choice (CMP.3 §§4.4–4.5).

The [Lean reference on recursive definitions](https://lean-lang.org/doc/reference/latest/Definitions/Recursive-Definitions/) distinguishes structural recursion, well-founded measures and forms of partial or continuing behavior. Adopt the distinction between a missing syntactic decrease and an absent termination argument. For a difficult decrease, [Bulwahn, Krauss and Nipkow, §3](https://www21.in.tum.de/~nipkow/pubs/tphols07.pdf#page=5) compare candidate measures at each recursive call in Isabelle/HOL. Try those comparisons by hand in §4.4. An unknown comparison may need proof even when the call decreases. Formal checking can justify its cost for a consequential construction.

### CMP.2:12 - Relations

- **C.29.2 - Computational Formulation:** supplies the requested computational result, elementary operations and connection to use.
- **CMP.1:** supplies reuse through an effective reduction; recursion constructs the repeated same-family reduction and its return.
- **MATH.4 and MATH.12:** supply inductive construction and the obtaining operations recoverable from proof.
- **CMP.3:** shares repeated calls and chooses their evaluation and storage. **CMP.4** handles exclusions among alternative extensions.
- **CMP.11 §4.2 and CMP.16 §§4.4–4.5:** distinguish missing information from a faulty join and explain when a summary can be used again.
- **MATH.20:** supplies bounds used when comparing cost or consequences. The general resource and portfolio methods choose among the constructed alternatives.

### CMP.2:End
