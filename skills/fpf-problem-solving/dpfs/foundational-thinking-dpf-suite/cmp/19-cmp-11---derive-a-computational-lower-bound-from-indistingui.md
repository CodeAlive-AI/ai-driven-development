## CMP.11 - Derive a Computational Lower Bound from Indistinguishable Inputs

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.11:1 - Problem frame

**Use this when** attempts to accelerate a computation leave a question about what any algorithm could achieve with the available observations. State what an input may be and what output the recipient will accept. A useful limit follows when a procedure can still see the same query replies on inputs for which no one answer works.

The gain is a lower bound tied to an explicit computational model, or a concrete change of access or requested answer that escapes that bound. This can stop fruitless optimization, reveal a needed index or observation, and separate an intrinsic restriction of the chosen model from a poor implementation.

The reader needs to follow the input family, allowed observations and the demanded answer. Counting, elementary probability or a mathematical adversary argument is used according to the branch. The adversary is a proof construction: it keeps several inputs consistent with what an algorithm has learned.

Use a known applicable bound directly when no new argument is needed. Timing one program establishes its performance, not a lower bound for every program. Undecidability through an effective reduction uses CMP.1; physical energy or transport limits use their physical formulation. The present method establishes computational information requirements under specified access.

### CMP.11:2 - Problem

How can one establish a minimum amount of computational work without enumerating every possible algorithm, and use the result without extending it beyond the model that made the proof valid?

An algorithm can make adaptive choices, preprocess data, exploit a promise or use randomization. A proof that ignores an allowed operation can forbid a working procedure. A lower bound valid for a comparison model can disappear when keys have an accessible integer encoding.

### CMP.11:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Universal algorithm claim and bounded model | The proof must cover every admitted procedure without claiming more access restrictions than the task has. |
| Adaptive queries and remaining alternatives | Later queries depend on earlier answers, so the argument must survive that choice. |
| Strong answer and affordable observation | Exact identification can cost more than approximation or a promise-restricted decision. |
| Worst-case and expected cost | A hard input for each deterministic rule need not be one hard input distribution for randomization. |
| Preprocessing and online response | A cheap query can hide information acquired earlier. |
| Usefulness and scope of a lower bound | A bound can settle what is impossible under given assumptions while leaving other models or guarantees open. Which demand does it rule out? |

### CMP.11:4 - Solution

**Fix access and answer → construct indistinguishable alternatives → bound how fast observations separate them → respect the cost and error quantifiers → state the limit → change the assumption that constrains the work.**

#### CMP.11:4.1 - State the computational model and the claimed quantity

Specify the admitted inputs, promised structure, allowed queries or operations, prior information and required output. Count what the claim concerns: number of input probes, comparisons, transmitted bits, retained states, total time or another defined resource.

Include preprocessing and advice where they depend on the input. If preprocessing builds an index, distinguish its cost from a subsequent query's cost. An operation that reveals an entire vector is different from one that reads one bit, even if both are written as one function call.

State whether the bound concerns worst-case or expected cost, deterministic or randomized computation, and exact or error-tolerant answers. For randomization, say whether the error guarantee holds on every input and which randomness is available. These quantifiers determine the argument.

Distinguish three promises about the number of observations. Will the new procedure use fewer on average? Will it lower the largest count? Will it save observations on some inputs without using more on **any** input? For the last question, start with what the current procedure uses on each input ([MMP.8:4.3](../mmp/14-mmp-8---formulate-information-dependent-choices-mathematical.md#mmp843---state-the-required-quantifiers-and-performance-criterion)).

#### CMP.11:4.2 - Construct alternatives that the available observations have not separated

A transcript is the sequence of replies, messages and observations available to the procedure at its next choice. Consider the admitted inputs consistent with that transcript. For an exact value, two such inputs with different values prevent a deterministic procedure from returning a correct value on both. For a choice among several acceptable outputs, a single output returned at this point must be acceptable on every input still possible.

Construct those alternatives rather than simply counting unknown data. For a bit query, place a decisive difference at an unread position. For a comparison algorithm, retain different orders compatible with the observed comparisons. For a communication or streaming algorithm, find different earlier inputs that lead to the same message or stored state but require different outputs after one common continuation.

For a guaranteed choice, take the intersection of the acceptable output sets for the entire group of possible inputs. Suppose three devices accept formats {A,B}, {B,C} and {A,C} respectively, and the available replies leave all three devices possible. Every pair accepts a common file format. No format works for all three. A timely reply that separates the third device from the first two suffices for this choice. Send B in the first group and A for the third. A device identification is unnecessary. If risk is allowed, use its specified error criterion and probability assumptions.

An unused reply pattern entails no obligation to return an answer for the stated input family. If it actually arrives, check how the reply was read and whether the input promise holds. For a current reachable transcript, an available common output can finish the task. To deliver an algorithm for the entire family, give one procedure that reaches a decision on every admitted input within the promised budget. Before it stops it may request another permitted observation. Whenever it stops, the output must work for every input compatible with the transcript at that stopping point. Its existence as a permissible value on each input alone gives no running-time or computability result.

#### CMP.11:4.3 - Turn indistinguishability into a resource bound

Use the form that fits the access:

- **Adversary:** for every allowed deterministic query strategy limited to the proposed budget, exhibit a reachable stopping point, or follow its queries until it uses up the budget, with no common acceptable output for the remaining inputs. Two inputs requiring different exact values are sufficient. Failure of a particular querying strategy establishes a limit for that strategy.
- **Counting:** for inputs with the same initial information, a deterministic procedure making at most q observations with at most b replies each has at most `b^q` completed transcripts. If N of those inputs need mutually different answers and `b ≥ 2`, then `q ≥ log_b N`.
- **State or message collision:** with fewer than N distinguishable retained states or messages, two of N necessary input classes collide. A shared continuation then forces an error.

Establish that each constructed transcript is consistent with at least one admitted input. An adversary that combines incompatible answers proves nothing about the admitted inputs. What could one reply sequence settle? Among N inputs with the same starting information, suppose each answer is acceptable on at most k of them, with k positive. A deterministic procedure with the same starting information gives the same answer after the same replies. One completed sequence can therefore serve at most k inputs. To answer correctly on all N, the procedure must reach at least N/k different completed sequences, rounded up. To find such a k for a small finite table, count the inputs accepting each answer and take the largest count. This argument can work even when every pair of inputs shares an answer (§4.2). If no answer is acceptable on some input, the specification itself cannot be met.

When an algorithm already provides an upper bound in the same model, compare the two. Matching orders of growth can establish asymptotic optimality for that model. A gap locates remaining room for a better construction or a stronger argument; it is not itself proof that the current algorithm is improvable.

**Can I save a question on one input without asking more on another?** Suppose you need to identify exactly which of a finite set of inputs you have. The procedure is deterministic. Each test gives a reliable yes or no, determined by the input and the tests performed so far.

First group the inputs by what you already know when you start counting. Work within one group at a time. From then on, the only clues you get are the replies to the tests you count. Count each test once.

Give each input a limit on the number of questions. To try to improve on a procedure, start with its actual counts. Lower one positive count by one and leave the others unchanged. Can any procedure meet all these limits? If this fails, restore the old counts and try lowering another. Any improvement that saves questions somewhere without costing more elsewhere will meet at least one of these sets of limits.

**Why does stopping early matter?** Imagine all strings of yes/no replies as long as the largest limit. If a procedure that meets the limits stops after d replies, every string with that beginning leads to the same answer. No other input in the group can use any of those strings. Stopping there takes up a fraction `1/2^d` of all the strings. To finish within k questions on a given input, allow at least `1/2^k` for it. If these fractions add up to more than one, no choice of yes/no questions can meet the limits. This is the binary Kraft inequality applied to the limits.

When the fractions for the old counts already sum to one, **saving a question on any one input means asking at least one more on another**. You can see this directly when, at every question the old procedure asks, both replies are still possible among the inputs that fit all earlier replies. Follow any string until the procedure stops. Each successive reply still fits some input, so the completed sequences account for every string. If instead a reply was predictable, check whether you can omit that test. Performing it might still make a later observation possible.

**Derive questions from the limits.** If you can test membership in any subset in one question and the fractions sum to at most one, you can construct a procedure. Take the inputs in order of increasing limit. For each input, assign a string of k bits, where k is its limit. Choose one that starts with none of the strings already assigned. Each earlier assignment excludes a whole number of k-bit strings, and the remaining fraction is at least `1/2^k`, so at least one string is still free. For each bit position in turn, ask whether the unknown input belongs to the group with a 1 in that position. Keep the matching group and repeat until only one input remains.

**Can the performer make those observations?** With a restricted choice of tests, work out what each test would leave to do. Each reply has half the strings available when you ask a question. Add the fractions for the inputs giving that reply. If either sum exceeds one half, try a different test.

For a test that fits, reduce each remaining limit by one. Repeat the check separately for each possible reply, using the tests available after that reply. Stop when only one input remains. If a limit reaches zero with two or more inputs still possible, or no test works, go back and try another choice. Estimate the work across the tree and peak storage. Even finite branching and depth can make construction prohibitive. To rule out all procedures cover every allowed choice, by a general bound where possible. To devise a new test, find where the available choices fail. Which groups would fit on each side there? Check how you could finish in each group (§5.4).

#### CMP.11:4.4 - Handle randomization and average cost with their own argument

Fixing random choices gives a deterministic procedure, but its hard input may depend on those choices. That alone does not establish a bounded-error randomized lower bound on a fixed input.

One route chooses a distribution on inputs before the random choices. If every deterministic procedure within the allowed budget has error greater than δ under that distribution, averaging gives the same obstruction for any mixture of them. A randomized algorithm with error at most δ on every input would contradict it. Use the matching cost convention; a worst-case budget argument does not automatically establish a claim about expected budgets.

Couple two terminating runs on different inputs using the same random choices. Until observations differ, a procedure with access only through these observations makes the same choices in both runs. If the allowed answers are disjoint, on every run with identical observations at least one answer is wrong. The probability of seeing no difference is therefore at most the sum of the two error probabilities. This gives the probability of distinguishing the inputs that the access budget must allow. Apply the requirement to every competing input against one fixed input. Charge each query for the alternatives it can distinguish (§5.1). Overlapping observation laws can require a statistical bound.

Keep quantum queries or stronger observation primitives outside a classical-query conclusion unless the proof covers them. Their admissibility is a model choice, not an implementation detail that can be ignored.

#### CMP.11:4.5 - Return the limit with a useful continuation

State the bound, input family, access, error and cost conditions together. Indicate whether it rules out the requested budget, establishes optimality within an order, or leaves a gap.

Which premise forces the bound? If it rests on inputs that the procedure cannot tell apart, keep those inputs. For an exact value, trace the difference in values to the input facts that determine them. If each input admits a choice but no output works throughout, trace each candidate’s failure to an input that excludes it (§4.2). Look for a stage that can still inspect those facts. Try retaining their contribution there, changing the representation or supplying a further observation. To consider a different form of answer, follow the distinctions the procedure misses into the recipient’s work. Try reporting only what they use, such as whether a value exceeds a threshold. Check the proposed answer against that use and any limits on error. To guarantee a correct reply at that point, one answer must serve throughout the group. Before adopting a change to the agreed task, obtain the consent of those entitled to change it. For a limit on what one step can reveal, derive the split a stronger test would have to make (§4.3). [Connect a reachable intermediate result to a way of finishing](../../../sections/09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do) with the proposed change. Justify any restriction on inputs or relaxation of accuracy or error probability. Account for preparation, storage and access under the new cost model. Losing the old argument for a bound leaves the attainable cost open.

A sufficient lower bound can settle the question or justify changing the task. Supply any further argument the task requires. For an optional tighter bound or an extra observation, weigh what it could change in the conclusion or the design against its cost (C.11.DUA §4.2).

### CMP.11:5 - Archetypal Grounding

#### CMP.11:5.1 - Determine whether any bit is one

An unknown n-bit input is accessed one bit at a time. Return whether it contains a one. For a deterministic always-correct algorithm, answer zero to every query. Before all n distinct positions have been read, both the all-zero input and an input with a one at an unread position remain possible. Their correct answers differ. Therefore some input requires n queries. A complete scan attains that bound.

Allow a randomized algorithm that uses at most q queries on every run and errs with probability at most `δ<1/2` on every input. Couple its runs on the all-zero input and on the input with just position j set to one, using the same random choices. Unless the zero-input run queries j, both runs have the same transcript and output. Let `p_j` be the probability it queries j on the zero input. Consequently,

`P(output 1 on singleton j) ≤ P(output 1 on zeros)+p_j ≤ δ+p_j`.

Correctness on the singleton requires the left side to be at least `1-δ`, so `p_j≥1-2δ`. Summing over j gives

`q ≥ sum_j p_j ≥ n*(1-2δ)`.

For `δ=1/3`, this gives `q≥n/3`. It applies to the maximum number of queries per run.

Now change the promise: either all bits are zero or at least half are one. Query k independently chosen uniform positions, returning one if any query finds it. On a nonzero promised input, the probability of missing every one is at most `2^-k`; zero inputs always receive the correct answer. For `0<δ<1/2`, choosing `k=ceil(log2(1/δ))` therefore achieves the error requirement independently of n, subject to generating and accessing those positions. For n>2, the singleton inputs used in the earlier bound are excluded. This explains why the new algorithm escapes that growth in cost.

#### CMP.11:5.2 - Bound comparison sorting and identify its escape

Sort n distinct opaque keys, with their order available only through pairwise comparisons. A comparison has two possible outcomes. The `n!` possible input orders require different output permutations, so a correct decision tree needs at least `n!` leaves. A binary tree of height q has at most `2^q` leaves. Thus the worst case needs at least `ceil(log2(n!))` comparisons, which grows as `Ω(n log n)`.

This bound is about comparison sorting. If each key is an integer in `0..K-1` and direct array indexing is an allowed elementary operation, count occurrences in K counters and emit keys in index order. That construction uses `O(n+K)` counter/access operations and corresponding output work. It escapes the comparison bound by observing the encoding through indexing. Large K, long integers or a requirement to preserve distinct record identity can change its storage and reconstruction costs.

A practical consequence is to compare representations and access before spending effort trying to make an ordinary comparison procedure sort arbitrary distinct keys in fewer than order `n log n` comparisons. If comparisons themselves are expensive, a matching comparison count still leaves their internal cost to reduce.

#### CMP.11:5.3 - Expose information hidden in a message

One agent has an n-bit string x and sends one fixed-length binary message to another agent holding y. The receiver must decide whether x=y with no error. If two different strings x and x' produce the same message, take the common receiver input y=x. The receiver sees identical information in both cases but must answer differently. All `2^n` strings therefore need distinct messages, requiring at least n bits. Sending x achieves it.

If a one-sided error is allowed, fix the two inputs independently of the public random choices. In each of k rounds the agents share a fresh uniform n-bit mask with independent fair bits. The sender transmits the parity of x on the selected positions. The receiver compares it with the parity of y on those positions. A mismatch certifies inequality. For a fixed unequal pair, condition on all mask bits except one where the strings differ. The remaining fair bit makes the parities agree with probability 1/2. Equal strings always pass. An unequal pair passes all k independent rounds with probability `2^-k`. This protocol uses k message bits, kn shared random bits and local parity computations. If inputs may be chosen after seeing the masks, the per-pair bound no longer follows. If sending x itself fits the budget, the agents can obtain an exact answer without random choices.

#### CMP.11:5.4 - Improve the worst case or protect each case?

For example, exactly one of four records A, B, C and D has changed. The task is to identify it. The initial report leaves all four possible. A query checks one record for change. Check A, then B, then C, stopping at the first yes. Three negative replies identify D. The counts by changed record are `1, 2, 3, 3`.

Can we save a query on any record without spending an extra query on another? The fractions in §4.3 add up to `1/2 + 1/4 + 1/8 + 1/8 = 1`. Even unrestricted yes/no queries cannot deliver that improvement.

Now aim to finish in two queries for every record. The four fractions are each `1/4`. Every possible first check of a single record leaves three records after a no. Their combined `3/4` exceeds the half available. This tells us what to build. A first query must separate two pairs. If a change index can report whether either A or B changed, check A after a yes and C after a no. All counts become two. The worst count falls from three to two, but A now takes two queries instead of one.

Suppose instead that the initial report already tells you which pair contains the changed record. Now one query suffices within each pair. Count the work of preparing that report when comparing total costs. For a claim about time saved, include the time spent maintaining the index and answering each kind of query (§4.1).

### CMP.11:6 - Bias-Annotation

**Which restriction did the proof use?** Change it and try constructing a procedure with the new access. Match the model’s inputs and permitted operations to the subject and the means available. In a service, trace what its device can read in one operation, including any index it has already built. For a time bound, find which steps must run in sequence or how many can run at once. Add lower bounds on the durations of successive steps that cannot overlap. If at most k steps can run at once, with k positive, dividing a lower bound on total processing time by k also gives a lower bound on elapsed time.

### CMP.11:7 - Conformance Checklist

- Inputs, promises, observations, preprocessing and required outputs are specified.
- Specify the cost and error guarantees, including what is bounded on every run and what is averaged over a stated distribution. Distinguish a common observation limit from a separate limit for each input.
- For a deterministic query lower bound, cover **every** allowed strategy. At a reachable stop or when the query budget is exhausted, exhibit compatible inputs with no common valid answer. A counting argument can also show that too few complete transcripts are possible to separate the required answers. For randomised claims bound the probability of error under the stated resources. Computing or writing a known answer can have a separate cost.
- The adversary, counting or collision argument covers adaptive behavior allowed by the model.
- Randomized claims use an argument valid for randomization and the stated cost convention.
- The conclusion names both its restriction and a useful continuation or unresolved gap.

### CMP.11:8 - Common Anti-Patterns and How to Avoid Them

| Question | Risk | Useful repair |
| --- | --- | --- |
| Does one slow implementation establish a lower bound for all algorithms? | Another algorithm may avoid its work. | Fix the cost measure and proposed worst-case bound. For each admitted correct procedure, show that some input requires at least that cost. For a deterministic guarantee, try varying unseen inputs while keeping a possible history of observations fixed. Can you rule out a common answer until the bound is reached (§§4.1–4.3)? |
| Can we just count inputs or check that each pair has an answer in common? | Several inputs may share an output, and different pairs may rely on different outputs. | Test whether the whole group can accept one answer. Use counting when the required outputs really are distinct. |
| Can an adversary give replies that rule out every admissible input? | That would leave no actual problem instance to support the argument. | Retain a nonempty compatible input family. |
| Can we fix the random choices and then pick a different hard input for each seed? | This can miss a successful randomized algorithm. | Use one prior input distribution or a valid coupled argument. |
| Can we ignore input-dependent preprocessing or stronger access? | The algorithm may already have access to the supposedly missing information. | Charge or expose that resource and restate the model. |

### CMP.11:9 - Consequences

A failed search for a faster algorithm can become a specific limit or a more promising problem. The bound identifies which observations, distinctions or access restrictions determine the remaining cost and helps decide whether to optimize, reformulate or change the requested answer.

The conclusion is conditional. It can remain correct while a new representation, promise or randomization changes what is achievable in the practical task.

### CMP.11:10 - Architectural Rationale

Lower bounds complement construction by studying what a successful construction must distinguish. Transcript-based reasoning handles entire classes of algorithms because identical observed information forces identical deterministic behavior, or bounds the separation of randomized behavior.

The access model belongs in the claim because it determines the observations available. This connects computational complexity to representation and mathematical argument.

### CMP.11:11 - SoTA-Echoing

How can a performance limit cover procedures not yet invented? **Adopt** the decision-tree construction in [Morin's comparison-sorting analysis](https://opendatastructures.org/newhtml/ods/latex/sorting.html), in :4.2–4.3 and :5.2. It overcomes the limit of timing or analyzing only the current algorithm by counting distinctions every comparison procedure must make. Direct performance analysis remains the cheaper sufficient method when the question concerns only that implementation. A new access primitive, key promise or output requirement reopens the universal comparison claim.

**Adapt** [Gallager’s treatment of the Kraft inequality and its converse, Theorem 2.3.1](https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/5fd6b5c839a76dd0c52d8480c3dad224_book_2.pdf#page=8) to different query limits on individual cases (§4.3). A completed reply sequence serves as a codeword. [Filmus and Mehalel](https://arxiv.org/abs/2106.01737) ask which sets of questions suffice to minimize an expected count. Here we check the questions a performer can ask against a separate limit for each case. The code construction alone settles feasibility when arbitrary subset queries are available. Restricted access calls for the additional test in §4.3.

For randomized access, **adopt** the explicit separation of deterministic, zero-error, bounded-error and expected-cost models in [Blais's *Randomized Complexity*, query-complexity treatment](https://cs.uwaterloo.ca/~eblais/cs860/w25/queryseparations), for :4.1 and :4.4. The coupled proof in :5.1 supplies its own bound rather than transferring a deterministic adversary unchanged. A direct coupling is lighter than a general minimax argument when it settles the limit; an input-distribution or stronger information method is useful when the simple pair does not. Changed promises, error or cost quantifiers reopen that selection.

The same course's [communication-complexity treatment](https://cs.uwaterloo.ca/~eblais/cs860/w25/communication), following Rao and Yehudayoff's 2020 account, supplies the transcript and public-randomness distinction adapted in :5.3. A full string is the simple zero-error choice; random parity accepts bounded error to reduce communication while retaining local computation and shared randomness. A changed requirement for zero error, private randomness or adaptive adversarial inputs changes the comparison.

### CMP.11:12 - Relations

- **MATH.19 and MATH.20:** supply argument construction and bounds.
- **CMP.1:** transfers algorithms or impossibility through effective reductions; this method derives a limit directly from available information.
- **CMP.9:** constructs random operations and their probability qualifications.
- **CMP.10:** changes representation, access and preprocessing while retaining the required answers.
- **C.29.2:** states the computational problem and cost model; **C.29.3 and PHY.3** address physical realization and physical limits separately.
- **C.11.DUA §4.2 and C.40:** consider what further evidence could establish and when to seek another resource or revise the problem.

### CMP.11:End
