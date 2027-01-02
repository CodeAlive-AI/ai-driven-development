## CMP.10 - Choose a Computational Representation for Its Access and Update Operations

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.10:1 - Problem frame

**Use this when** a computation spends too much effort finding, updating, combining or storing information, and changing its representation could improve those operations. The mathematical objects may already be understood; the missing choice is how to obtain the needed answers from their stored form.

A sequence can be stored directly or through partial aggregates. A graph can be represented by a matrix or by lists of neighbors. The same relation can have very different computational consequences under those choices. Conversely, a compact representation can lose the multiplicity, ordering or state distinction needed after an update.

The result is a representation with effective read and update operations, a meaning-preservation argument, and a cost comparison for the intended workload. The reader needs the object's relevant operations and elementary algorithm analysis.

Keep the existing representation when it serves the work affordably. Choosing what the subject model should describe is a separate task. Here the target distinctions are sufficiently known to ask how different representations support their computation; a discovered missing distinction returns to that formulation.

### CMP.10:2 - Problem

How can a representation be constructed around the operations that matter, so that cheaper access or update retains the information and behavior required by the computation?

An encoding can be reversible yet expensive to query. A small stored summary can answer one question while making a later question impossible. An update can be cheap locally but invalidate a shared aggregate, index or cached interpretation.

### CMP.10:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Read cost and update cost | Precomputed answers accelerate queries but need maintenance when inputs change. |
| Compactness and accessible distinctions | Fewer stored bits can require expensive decoding or discard required identity. |
| Local operations and global invariants | A changed element can affect several summaries or indexes. |
| Initial conversion and repeated use | A better per-operation bound may never repay construction cost. |
| Abstract operation count and realization | Bit growth, memory transfer and output size can dominate a word-operation estimate. |
| Generality and workload fit | A versatile structure can cost more than a simpler one for the actual operation mix. |

### CMP.10:4 - Solution

**Name the operations → choose retained distinctions → construct representation and invariants → derive reads and updates → compare total work → use and revise the choice.**

#### CMP.10:4.1 - Start from the operations and their conditions

List the operations needed by the computation, including their inputs and returned results. Distinguish membership, enumeration, selection by order, aggregation, insertion, deletion and value replacement when their requirements differ. Include whether answers need original identities or only values. For each update, establish what the caller sends, which source data can still be read and whether the operation is promised valid. Having to reject an invalid request can require retaining information a valid update would never use.

Describe the anticipated operation sequence or range of workloads. A fixed dataset with many queries differs from a changing stream. If the mix is unknown, compare alternatives over the plausible range instead of inventing one universal average.

State which resources constrain the work: storage, worst-case response, total running time, memory transfers or communication. Include the required output size; listing k distinct items takes work to produce those k items under an ordinary explicit-output model.

#### CMP.10:4.2 - Choose what the representation must distinguish

Define how a stored state represents the abstract object or the observations required of it. State the invariants that make reads meaningful. A sorted array needs an order invariant; an aggregate tree needs each stored aggregate to agree with the segment it represents.

Suppose several source states leave the implementation with the same information. For exact observations they must agree on each required answer, now and after every common sequence of valid operations giving the implementation the same inputs. When availability itself must be reported, that too is an observation. If any of several answers will do, the one returned must work for the entire group (CMP.11 §4.2), and leave the implementation able to continue. For a deliberate approximation use the qualified answer relation in CMP.8.

Keep consequential identity, multiplicity and ordering. A set removes duplicates; a sequence retains positions. A zero numeric value need not mean an absent relation. An object reference and a copied value respond differently to later mutation.

#### CMP.10:4.3 - Construct operations from the representation's structure

Start with a direct implementation. Follow a costly or time-critical operation through the data it examines and changes. Which work recurs across queries? When the same test repeatedly selects a few records from many, group records by the key used in that test and choose a way to reach each group. In a sorted array, comparison with the middle key lets binary search exclude one side at a time. Grouping by source vertex makes outgoing edges accessible together.

When many queries combine overlapping parts, look for partial results they could share. Choose pieces from which each query can be assembled. Mark the pieces affected by a single update. If each read visits too many pieces, store larger combinations. If each change invalidates too many combinations, split them or organize them in a hierarchy. Derive the join and any extra information it needs as in CMP.2 §4.3. Discard the proposal if no affordable assembly and maintenance procedure results.

**Which operations on summaries suffice?** An associative operation permits regrouping in the original order. Changing the order needs a separate justification. An identity can represent an empty piece. To remove a known prefix aggregate `p` from a total `p · r`, hold both observations fixed. Must the required remainder `r` be the same on every attainable pair? If so, derive and cost the operation that recovers it. Left cancellation gives uniqueness. With associativity and an identity, a computable left inverse of `p` lets you recover `r` by applying that inverse on the left. If the observations allow incompatible remainders, use other data or combine pieces of the requested range directly.

**Derive the update.** Write the meaning of each stored field on the changed source. Substitute the update into that expression. Reuse unchanged terms and look for terms available in the old state, the message or an allowed lookup. If one is missing, retain or reconstruct it and derive the update for that extra information too. Continue until you can initialize and maintain every field, including shared indexes, or change the design. If you postpone repairs, show how to recognize stale data and restore the needed result before use. Include that work in the cost of the operation that performs it (CMP.3 §§4.4–4.5).

**What comes with the change?** Look for the first update that might undo a conclusion you have stored. What fact would tell you whether to reverse it? If the update supplies that fact, derive the new answer from it and what you keep. If it only names the item that changed, ask where the old contribution will come from. Try keeping just enough to retrieve or reconstruct it. If you can also change the update operation, design both sides together. Compare the cost of obtaining and sending that information with the cost of keeping it or reading the source again. See §5.3 for how changing what a deletion tells you changes the storage bound, and what you can store to meet the bound for valid deletions by known ID.

To test a proposed saving, take two possible inputs that you plan to store alike. Can a sequence of identical update messages, valid for both and with the same replies from any available lookups, force different answers? If so, distinguish them in storage or obtain further information. CMP.11:4.2–4.3 uses a family of such conflicts to bound storage. Suppose any of finitely many states can be the known start. There is a finite list of named deterministic operations. If **only their names** arrive thereafter, MATH.2 §4.3.1 constructs the coarsest grouping preserving exact answers and the availability of each operation at every step. A later observation can let you store less. For a finite table of inputs, later reports and required answers, C.29.1 §4.4 derives what a single saved message must distinguish when neither the message nor your actions affect the report or the required answer.

**Check the whole operation.** Show how initialization or conversion creates a valid representation. From any such state and an admitted operation, follow the concrete steps. Check the result sent to the caller, the effect on the represented object, what must stay unchanged and the invariant for the next operation. This step, repeated by induction, covers any finite sequence (CMP.16 §§4.4–4.5). If clients can change shared data outside these operations, include those changes or control that access.

#### CMP.10:4.4 - Count the complete computation under an explicit cost model

Compare construction and conversion, the intended reads and updates, reconstruction or output, and peak storage. A useful first comparison is `construction cost + sum of operation costs` for the workload. Count how often the procedure accesses each part of the data, including what it rereads after a pause or return. Keep several resource dimensions separate when no accepted trade-off combines them.

State what one elementary operation costs. Arithmetic on a bounded machine word can be treated as constant in an appropriate model; multiplying or comparing integers whose encoded lengths grow needs the corresponding bit cost. A symbolic expression that shares subexpressions can be small while its fully expanded output is large.

Include growth and rebuilding. With an initially empty array of capacity one, doubling capacity on overflow copies `1 + 2 + 4 + …` elements up to the last old capacity. For `n > 0` appends that sum is less than `2n`. With constant-cost moves, copying adds constant amortized work per append. One append can still copy the entire old array. A latency limit can favor incremental rebuilding or another representation. Count both arrays while they coexist.

If transfers dominate, follow accesses in order. Group addresses into blocks, state which blocks can remain in memory and count a transfer when a required block is missing. Include writing changed blocks back when the model charges it. In a cold sequential scan of `N` contiguous words with `B` words per block, alignment can add at most one block to `ceil(N/B)`. Scattered reads can each need a transfer. Use measurements on the relevant implementation when the comparison depends on costs the model leaves open.

Include invalidation and synchronization when shared updates are part of the workload. An operation that is correct in sequential use does not acquire a concurrent guarantee merely because its representation is shared.

#### CMP.10:4.5 - Compare alternatives at the receiving use

If the present representation already meets the need and no further comparison is required, keep it. Otherwise include the simplest credible design among the options. Compare raw storage with a precomputed index, full retention with reconstruction, or a compact representation with an expanded one according to the workload. First check hard limits, including peak space during conversion and deadlines for individual operations, even rare ones.

Require preservation of the needed answers before treating reduced cost as improvement. For a deliberate approximation, retain its qualified result and the loss it buys. Use the existing characterization, Pareto and improvement methods when choices trade storage, latency, update work and precision.

For one cost measure, subtract each proposed operation's cost from the old cost on the **same** sequence. Add the differences, including any extra maintenance or recovery. Convert for a net saving when the sum exceeds the extra setup cost and the risks are acceptable. If each query saves `s > 0`, each update adds `u` and setup adds `C`, then `q` queries and `r` updates save work when `q·s > C + r·u`. For variable costs use the individual differences or justified bounds on the total. Two upper bounds alone need not rank actual costs. If the decision changes within the plausible workload, give the conditions for each choice.

#### CMP.10:4.6 - Return a usable representation and reopen it locally

Return the structure, its meaningful state, read and update procedures, and the resource consequence that motivated the change. Explain why updates maintain the invariant. Trace a change through to the next read to help a reader see where the invariant matters.

Reconsider the choice when the query mix, update pattern, output identity, data magnitude or physical access cost changes. Preserve the abstract object and valid algorithms where they remain applicable. A newly required distinction that the old representation discarded may require returning to the source data, not merely rebuilding an index from the insufficient summary.

### CMP.10:5 - Archetypal Grounding

#### CMP.10:5.1 - Design stored aggregates for mixed queries and updates

Keep `n > 0` integers. Replace the element at position `i` (counting from 1), or find the sum of the first `k` elements for `0 ≤ k ≤ n`. Assume that word operations have constant cost and the values, intermediate sums and differences all fit. A raw array takes one write per replacement. A scan from zero uses `k` additions per query. Store all prefix sums instead, including zero for the empty prefix. Each query now takes one lookup. A change at `i` adds the difference between new and old values to each of the `n−i+1` affected sums. Retrieve the old value from the raw array or two consecutive prefixes before changing them.

For a workload, compare the sum of the query lengths with the sum of the affected suffix lengths plus the initial build, accounting for the different costs per step and per operation. Even frequent updates can be cheap near the end. Short prefixes can make scans cheap. For a single fixed prefix, keep just its sum alongside the array and adjust it only when a replacement falls within it.

If long scans and long repairs both matter, try a hierarchy of sums. A prefix that ends in the right half can use the sum of the entire left half at once. To repeat this shortcut on smaller segments, take the smallest power of two `p ≥ n` and append `p−n` zeros. Split each segment with more than one element into two equal halves until each leaf holds one value. In this balanced binary tree over consecutive segments, work up from the leaves, storing the sum of the two child values at each internal node. The `p` leaves and `p−1` internal nodes give fewer than `4n` nodes because `p < 2n`. Building the sums takes `p−1` additions, hence `O(n)` work.

To replace an element, change its leaf and recompute every ancestor from its two children. To query a prefix, use a fully included segment's stored sum. Ignore an excluded segment. At a partially included segment descend into its children. Only the boundary path is partially included, so at most a constant number of nodes per level are visited. Both operations take `O(1+log n)` additions/accesses, with integer bit costs counted separately.

For `[3,1,4,2]`, the two half sums are 4 and 6 and the root is 10. The prefix of length three combines the left half's 4 and the third leaf's 4, returning 8. Replace the second value by 5. Its leaf becomes 5, the left sum 8 and the root 14. The same query now returns 12.

If updates disappear and many long queries remain, the prefix array may be preferable. Now change the aggregation to concatenation. For leaves A,B,C,D, the prefix of length three must be ABC. Regrouping into AB and C is valid, but reversing them gives CAB. Copying growing strings changes the cost of a join.

To recover a range from two prefixes, remove the known initial string from the longer one by its length. This works without a group inverse. For maxima, both `[5,1]` and `[5,3]` give 5 for the first prefix and 5 for the whole. The second elements differ. Here the two prefix maxima cannot answer the range query. Build the tree with the requested operation and combine the pieces covering the range in order. Omit padding from the query or pad with an identity for that operation. Zero could change a negative maximum.

#### CMP.10:5.2 - Choose graph access by the question, retaining edge meaning

For a simple directed graph with n indexed vertices and m edges, a Boolean adjacency matrix supports a membership test by one entry lookup. Enumerating a vertex's outgoing neighbors scans n entries. An adjacency list stores one entry per outgoing edge. Enumerating those edges scans the list, and a membership test on a plain list can require the same scan. The matrix reserves `n²` entries. Lists with one head per vertex require `O(n+m)` space in words.

Count the work of finding `u→v` both for membership tests and for deletion. If that search is costly or time-critical, consider a hash index on the outgoing edges of `u`, keyed by destination. Use the hash to narrow the search and compare the destination keys to resolve collisions (CMP.3 §4.2). Compare the search costs with and without the index. Include the space and work to build and maintain it (§4.5).

Mark each vertex on discovery and scan its outgoing neighbors once. In depth-first search, save the next position before descending and resume there on return. Restarting the scan can reread a long prefix for every child. A single pass over each adjacency list reads at most `n` heads and `m` edge entries, giving `O(n+m)` accesses. A single pass over each corresponding matrix row reads `n` entries per reached vertex, up to `n²` in all. Both counts exclude construction and output. Repeated pair-membership questions on a dense graph can favor the matrix.

Now allow parallel edges. One bit per pair still answers a presence query. Delete one edge of a given pair. The bit alone cannot tell whether another remains. A count per pair suffices if each deletion is valid and supplies the endpoints. To delete by edge ID, recover its endpoints. To enumerate the edges or find the next cheapest after removing the cheapest, keep or recover the individual data those operations require.

Weights raise another question. If zero is used both for an absent edge and for an existing zero-weight edge, those two states become indistinguishable. For edges `0→1` with weight 0, `1→2` with weight 2 and `0→2` with weight 5, treating zero as absence deletes a path of cost 2 and leaves the apparent direct cost 5. Repair the representation with a separate presence indication or an absent value outside the admitted weights. Changing the shortest-path algorithm cannot recover an edge already discarded by its input representation.

#### CMP.10:5.3 - What a deletion has to tell you

**Example of deriving storage from a possible reversal.** We want the list of all methods that work on every task currently in a collection. A row records which methods work on one task. Rows can be added or removed without changing any other row. We require the exact list, receive valid updates and cannot reread the source or consult an earlier output.

With additions alone, start with every method and cross out those that fail each new task. Adding a row cannot bring a method back. With deletions, ask what would put a method back on the list. Removing its **last** failing task would. This gives two different designs.

* When deletion supplies the old row, keep a count for each method of the active tasks it fails. Increment on adding a row the method fails, decrement on removing one. A zero count means the method qualifies. With at most `n` active tasks and `m` methods, fixed-width binary counters take `m · ceil(log₂(n+1))` bits. Someone must be able to supply that old row. Count that work and the transfer as well as our storage.
* When deletion supplies only the task ID, ask which tasks could account for a count of one. With a single known task the count identifies the failure. With two active tasks A and B, the method could fail just A or just B. Deleting A brings it back only in the first case. To bound the required storage, let the initial `n` tasks and `m` methods have known names, and let any yes/no table be possible. Take two different tables. Keep one row on which they differ and delete all other tasks by ID in the same order. The remaining list reveals that row, so it must differ between the two tables. This works for any pair of different tables. Even before the first deletion a fixed-length store needs at least `n · m` bits to distinguish the `2^(n·m)` tables.

Why can the counters take less space than this bound? With old rows supplied, deleting the same IDs from different tables may deliver different messages. Those messages can restore distinctions omitted from the counters.

Suppose additions can introduce new IDs, each active task has a distinct ID and a deletion gives only the ID used when adding that task. One option is to keep a dictionary of active rows keyed by ID. On addition, insert the row and update the failure counts. On deletion, look up the row and use it to update the counts before removing it. Include the dictionary's storage, lookup and update costs in the comparison.

**Meet the bound for fixed IDs.** Give each of the `n` possible names one `m`-bit row. On deletion write an all-yes row. On addition write the supplied row. Return the columns containing only yes. An inactive name imposes no restriction, exactly the effect of all yes. The stored table takes `n · m` bits with known positions. A read can inspect `n · m` entries. For frequent reads, maintain failure counts as well, using the stored row before overwriting it.

**What if the store must reject an invalid deletion?** Now an absent task and an active all-yes task must be distinguished. For each known name there are `2^m` possible active rows and one absent state. If every configuration is allowed, all `(2^m+1)^n` configurations must be distinguishable. A deletion request tests presence wherever the active sets differ. With identical active sets, delete all but a differing active row as before. Adding a presence bit to each stored row gives one simple implementation. Asking for only one usable method, limiting the possible tables or allowing another source lookup changes the argument.

**Return to the design choice.** Identify the update that can reverse the answer, derive the information it needs, then decide where that information will still be available. Charging both ends of the update can reverse a preference suggested by local storage alone.

### CMP.10:6 - Bias-Annotation

Derive the structure from what the computation must read and what each update supplies. Even a deletion can require different stored information when it names only the item to remove. The costs here assume sequential computation. Establish the corresponding costs for other realizations.

### CMP.10:7 - Conformance Checklist

- Required reads, update messages, validation duties, output identity and workload conditions are stated.
- Stored states have an interpretation and the invariants needed by those operations.
- Reads and updates are effective and preserve the required distinctions.
- Cost includes construction, maintenance, recovery, output, peak storage and consequential growth. An amortized bound covers the stated sequence. Check individual deadlines separately.
- Keeping the present representation settles the request, or the choice follows from comparing credible designs on the same workload, including the simplest one that could serve it.
- A changed operation or lost distinction leads to a specific reconstruction or source-return step.

### CMP.10:8 - Common Anti-Patterns and How to Avoid Them

| Tempting move | Failure | Useful repair |
| --- | --- | --- |
| Choose the smallest encoding | Decoding or updates dominate the computation. | Compare the required operations including conversion. |
| Treat all integers as constant-cost values | Operand lengths grow beyond the cost model. | Count bit operations or bound the admitted magnitudes. |
| Update only the changed leaf | Dependent aggregates or indexes retain obsolete answers. | Restore the affected invariants or mark invalid data and repair before use. |
| Reorder associative aggregates | Associativity alone does not permit exchanging operands. | Preserve order or establish commutativity for this operation. |
| Encode absence and a value such as zero alike without checking later operations | A read, update or validity test may require different answers. | Keep a way to distinguish the cases whenever an operation needs it. Otherwise the shared encoding can suffice. |

### CMP.10:9 - Consequences

Algorithmic cost becomes changeable through a deliberate representation choice. A reader can replace an expensive access pattern, expose hidden maintenance or decoding work, and retain the original computational meaning through the change.

The best choice can vary with workload and realization. A new operation can reveal that a previously adequate summary is insufficient, so check whether the richer source is still available and what to retain for the new operation. To see whether a different answer would serve, follow it through the recipient’s next operation (CMP.11 §4.5). Ask the recipient about any unresolved use. Obtain agreement from those entitled to change the commission before changing it.

### CMP.10:10 - Architectural Rationale

A computational representation is useful through what its operations obtain. Reversible encoding, mathematical equivalence and fast access are distinct properties; none implies all the others. Invariants connect them by explaining how stored states support the required observations and updates.

The method therefore places operation design and resource comparison together. It uses mathematical preservation and general portfolio comparison while retaining algorithmic responsibilities for effective conversion, access, maintenance and output.

### CMP.10:11 - SoTA-Echoing

Which representation serves a required mix of operations? Adopt the interface-to-implementation comparison in Morin's [*Open Data Structures*, chapters 2](https://opendatastructures.org/newhtml/ods/latex/arrays.html) and [12](https://opendatastructures.org/newhtml/ods/latex/graphs.html) for §§4.1–4.5 and §5.2. Compare the operations on an array or matrix with those needed to build and use an additional index. Savings on queries can be outweighed by storage and maintenance costs. Section 5.1 derives a balanced aggregate construction with those obligations. A changed query/update mix or required identity reopens the comparison.

[Cornell's account of abstraction functions and representation invariants](https://www.cs.cornell.edu/courses/cs3110/2009fa/Lectures/lec08.html) compares an operation on stored data with its intended abstract effect. Use that comparison in §§4.2–4.3. For the tree in §5.1, the [AtCoder Library segment tree](https://atcoder.github.io/ac-library/production/document_en/segtree.html) specifies an associative operation with identity and states the cost assumption on each combination. Check that assumption again if the summaries grow.

When memory transfers dominate, adapt the external-memory and cache-oblivious analysis developed in [Demaine's survey](https://erikdemaine.org/papers/BRICS2002/paper.pdf#page=7) to §4.4. Its competing cost model exposes a limit of equal-cost memory accesses. A blocked or recursive layout can reduce transfers while adding construction complexity. Choose it only when that saving matters for the receiving work. Use the survey for the transfer model. A ranking on current hardware needs its own grounds. A changed memory hierarchy, data layout or measured bottleneck can reverse the practical selection without invalidating the abstract operation argument.

For §4.3 adapt [Liu, *Efficiency by Incrementalization*](https://www3.cs.stonybrook.edu/~liu/papers/IncEff-HOSC00.pdf) on deriving a new result from an earlier computation and the change to its input. [*Making aggregate views self-maintainable*](https://www.sciencedirect.com/science/article/abs/pii/S0169023X99000166) asks what auxiliary information lets an update proceed without consulting the source. Include the cost of updating those auxiliary results as well. Section 5.3 works out what changes when a deletion carries different information. The memory bound follows from the stated input family and allowed deletions.

### CMP.10:12 - Relations

- **C.29.2:** supplies computational formulation and the elementary resource model.
- **MATH.2, MATH.17 and MATH.18:** supply identification under operations, operations as objects and preservation through interpretation.
- **CMP.2 and CMP.3:** construct recursive operations and shared intermediate results.
- **CMP.8:** supplies a controlled approximation when the representation intentionally loses information.
- **C.29.3:** establishes relevant physical realization conditions.
- **C.11.DUA and the general characterization, Pareto and improvement methods:** compare the useful effect of conversion, measurement and further optimization.

### CMP.10:End
