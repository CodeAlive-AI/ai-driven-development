## MATH.2 - Treat Objects as the Same While Preserving Operations (Quotient)

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### MATH.2:1 - Problem frame

Use this pattern when you want to treat several mathematical objects as one because a working question appears not to distinguish them. You still intend to apply operations to the resulting classes. The recurring difficulty is that two apparently interchangeable inputs can produce different classes of output, or permit different next operations. You can also start with the operations and answers you must preserve and [find how much you need to remember](15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change).

If you have a proposed identification, start with it and one operation the receiver will use. Find two identified inputs and apply that operation. A differing output class, or availability after only one input, is already a useful counterexample. Find out which condition, if any, you may change (§4.3).

The method constructs a quotient: a set of equivalence classes with operations inherited from the original objects. You need elementary sets, relations and functions. It applies to specified total operations, and to partial operations under the additional domain condition in :4.3. When individual objects already support the question economically, use them directly.

### MATH.2:2 - Problem

An equivalence relation makes classes, but by itself it does not determine usable operations on those classes. An operation defined by selecting a representative is ambiguous if a different representative changes the returned class.

There is a second loss to check: even a mathematically sound quotient may discard the quantity or distinction the receiver wants. The task is to construct an identification that preserves both the selected operations and the intended class-level question, or to expose why the proposed identification cannot do so.

### MATH.2:3 - Forces

| Force | Tension |
| --- | --- |
| Fewer objects and retained operations | Merging objects simplifies reasoning but may erase a distinction used by an operation. |
| A convenient resemblance and an equivalence relation | Closeness or one shared property may suggest a grouping without giving reflexivity, symmetry and transitivity. |
| Total and partial operations | Matching returned classes is enough for a total operation; a partial operation also has an availability condition. |
| Valid quotient and useful answer | An operation can descend to classes while the receiver's requested quantity cannot. |

### MATH.2:4 - Solution

**Local mantra.** What must count as the same? Which answers and operations must survive? Follow the equalities they force. Revise an optional identification or show which requirements conflict. Form the classes and use the answers they preserve.

#### MATH.2:4.1 - Specify the carrier, operations and receiving question

Recover which source objects the work treats as units and which subsequent joins or queries they must support. Joining disjoint lists, uniting overlapping sets and composing consecutive actions can require different identifications even when the local totals match. Name the set `A` of objects and the operations to retain. An n-ary total operation `f` maps every tuple in `A^n` to an element of `A`. A partial operation has a stated domain `D_f⊆A^n`.

When an operation takes inputs from different sets or returns a result in another set, choose an equivalence relation on each participating set. Compare corresponding inputs under their sets' relations and the resulting outputs under the output set's relation. A transition on states and concatenation of paths are different operations; choose the one used by the proposed identification.

State the receiving question. For example, the receiver may need the parity of a sum, the cost of a continuation, or whether a next step is available. This determines which distinctions a useful quotient can lose.

#### MATH.2:4.2 - Make the proposed equality into an equivalence relation

Write `a~b` for the proposed identification. An equivalence relation is reflexive, symmetric and transitive. Its class `[a]` contains all objects identified with `a`; these classes partition `A`.

If the candidate is a resemblance, test the missing law before forming classes. For instance, on integers `a~b` defined by `|a-b|≤1` is reflexive and symmetric but fails transitivity: 0 is related to 1 and 1 to 2, while 0 is not related to 2.

You can refine a proposed relation by retaining an additional property. Requiring both `a~b` and `h(a)=h(b)` remains an equivalence relation when `~` was one. Choose `h` from the failure that matters to the operation or query. The repaired relation still needs the operation test.

#### MATH.2:4.3 - Test compatibility, including the domain of a partial operation

For a total operation `f`, compare tuples whose corresponding entries are equivalent. The compatibility condition is:

`a1~b1, …, an~bn ⇒ f(a1,…,an)~f(b1,…,bn)`.

An equivalence relation satisfying this condition for every retained total operation is a congruence for those operations.

For a partial operation, first require agreement about whether it can be applied:

`a1~b1, …, an~bn ⇒ ((a1,…,an)∈D_f ⇔ (b1,…,bn)∈D_f)`.

Where both tuples are in the domain, require equivalent outputs as above. This pattern uses the resulting quotient convention in which availability is independent of the representative. A set-valued or approximate account that deliberately combines differing possibilities is another construction.

**Which equalities do the proposed identifications force?** For total operations of finite arity, start with the pairs that must be equal. Add identical pairs, reversals and pairs joined by chains. Whenever the corresponding arguments are related, relate the outputs of the same operation. Respect the sorts throughout. Continue to closure. Every congruence containing the starting pairs must contain each added pair. Conversely the closure satisfies the equivalence and operation laws, so it is the least such congruence. For a finite set of possible pairs and a finite list of operations the additions stop. In general, the pairs with finite derivations already form the closure, since each rule uses only finitely many premises.

For partial operations, add output pairs only where both applications are defined. If forced equalities ever identify tuples with different availability, no further merging can restore the required agreement. Likewise a difference in an answer that must be preserved can rule out a proposed identification. One such failure suffices. For a positive claim give an argument for arbitrary equivalent inputs, or check every relevant tuple for every operation when the tables are finite and available.

If a required equality or one forced by it conflicts with a required answer or with availability, trace the conflict back to the requirements. Splitting the class would break at least one of them. Which identification, operation or question, if any, can you change? When the identification was optional, keep the distinguishing information. For a finite partition, split the failing class along that distinction and retest the affected operations. If you narrow the intended use instead, state which operations and answers the construction still supports.

##### MATH.2:4.3.1 - Find the coarsest classes that preserve answers after every change

Use this when you want to know **what you have to remember now to keep answering correctly later**. Take a finite set of states and a finite list of named operations. Each operation is either unavailable at a state or has a unique successor there. You know the starting state, which can be any of these states. After that you learn only the names of the operations performed. At every point you need the exact answers to the questions you specified and the set of operations available next.

1. Group states together exactly when they give the same answers and allow the same operations.
2. For each available operation in each group, find which groups its successors belong to. If they fall in several groups, split the original group by the destination of that operation. States with the same destination group stay together in this split.
3. Recheck operations leading into a group you split, including operations from the group itself. Repeat until each operation available to a group leads to just one group. Each split increases the number of groups and there are only finitely many states.

**Why a group now suffices.** Its members have the same answers and available operations. Given the name of the next operation, you know the next group. Repeating this argument covers every finite continuation.

**Why every split was necessary.** For states separated at the start, an answer or availability already differs. For states separated later, take the operation that sent them to different groups. Follow it by the sequence that distinguishes those successors, which an earlier split supplied. Keeping the reason for each split therefore lets you produce a sequence that exposes the loss if you merge any two distinct final groups. A procedure that remembered the same thing in both starting states would receive exactly the same operation names up to that point and have to give different answers or report different availability.

Thus the number of groups is the least number of distinct memory states for this task. Preparing the groups can cost more than keeping the original states. If observations arrive with the changes, use whatever they tell you in the comparison. If the task is to select any one satisfactory action, several different answers may all work. In that case ask whether a common action works throughout a group (MMP.8:4.4). The minimality argument above relies on preserving all specified answers and availability.

**Is there a coarsest partition when I only need one workable response?** Suppose a sender sees one of finitely many records. They can send any one mark determined by the record. A recipient with only that mark and an agreed rule must select a response. For each record, take the responses that work in every situation that could produce it. Use these sets directly if supplied. If one record has none, even sending it in full would not solve the problem.

A partition is sufficient if every group has a response that works for all its records. Ask two questions. How few groups will do? Is there a sufficient partition I could recover from **every** sufficient partition just by merging groups?

A cover is a set of responses offering at least one workable response for each record. Group records by assigning each to one such response. Conversely, one response per sufficient group gives a cover. Thus the two minima coincide. For a finite menu, start with any cover. To seek a smaller one, branch on a record with few available responses. Try each, setting aside the records it covers. Among the records still uncovered, find a set no two of which share a response. Each needs a different additional response. Stop a branch when that bound plus the responses chosen cannot improve the cover ([C.39:4.3.4.1](../../../sections/09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394341---which-question-can-i-afford-to-leave-until-later)). An unfinished search can leave the minimum open. Even the minimum alone cannot settle the second question.

1. Join two records whenever some response works for both. A partition grouping just this pair and leaving all other records separate would be sufficient.
2. A coarsest sufficient partition would have to keep every joined pair together. Follow the joins. The entire connected component would have to stay together.
3. Look for **one** response that works throughout each component. If any component has none, no coarsest sufficient partition exists. Otherwise the components give it. Each group of any sufficient partition lies within a component because its members share a response.

**Example of the difference between having the fewest groups and being coarsest.** Four records allow these responses. The recipient must choose just one.

| Record | Allowed responses |
| --- | --- |
| 1 | a |
| 2 | a, b |
| 3 | b, c |
| 4 | c |

Records 1 and 4 force a and c. With just two groups, 2 must join 1 and 3 must join 4. This is the only partition with two groups that works. Yet I can also put 2 and 3 together and use b, leaving 1 and 4 separate. Given that middle group's mark I cannot tell which of the two marks I would have received in the unique minimum. The chain connects all four records and no response works for all four.

**Back to the assumptions.** If I must recover **every** permitted response, different lists must stay distinct ([C.32.LCA:4.4](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). If a response is a way to finish later, include how to interpret each later observation. If any needed information can disappear, pool the histories that leave the same evidence at the decision. You may still know the mark but have forgotten which question it answered. The earlier choices must permit one finish in each resulting group. Otherwise the separate rules cannot be used together ([A.6.3.RT.OE:4.5](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe45---perform-the-operation-and-repair-the-expression)). A [different early action](../../../sections/09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943412---design-the-action-and-the-grounds-for-continuing-together) may remove the need to remember the difference. With restrictions on what can be sent, test which partitions can actually be made. Even step 1 relied on freedom to group just one pair.

**Which pairs did you join?** Here a link means that one response works for both records. In [C.29.1:4.4](../../../sections/09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer) a link means that two observations need **different** marks for an exact answer given a later report. If several responses are acceptable, each pair of records can share a response without any one response working for all of them. Check each proposed group as a whole.

#### MATH.2:4.4 - Define the quotient operation and show that it is well defined

When the conditions hold, form `A/~`, the set of classes, and define the inherited operation by:

`f_bar([a1],…,[an])=[f(a1,…,an)]`.

The right side is independent of the chosen representatives precisely because compatible inputs return equivalent outputs. For a partial operation, agreement of domains also makes its availability independent of that choice.

This argument is reusable for unchanged conditions. The useful result is an operation on classes, together with the relation and the reason it is valid.

If any member will do, keep a representative or a way to construct one. To recover the original object, retain it or the information that identifies it within the class. Knowing only a class may be sufficient for one answer and insufficient for a later request about a member.

#### MATH.2:4.5 - Check which answers can be recovered and use the result

A value `q(a)` can be recovered from `[a]` when it is constant on that class: `a~b ⇒ q(a)=q(b)`. Then define `q_bar([a])=q(a)`. If this fails, return to the original objects, retain more information, or return the range of possibilities when that answers the question.

The recipient may ask for one permissible action. Find an action allowed for every object in the class when a fixed choice is required. Different exact values can permit the same action. If a choice may depend on further information, group the cases by what the decision maker can distinguish before acting.

Use the quotient for the declared operations and answers. A new operation or query can require a finer relation. The old quotient retains its earlier use; revise the part that the new question distinguishes.

Stop with a valid class-level operation and usable answer, or with a counterexample identifying the lost operation or quantity. Additional formalization is useful only when it resolves a remaining mathematical or receiving question.

### MATH.2:5 - Archetypal Grounding

#### MATH.2:5.1 - Absolute value fails, parity works for addition

Suppose integers are identified when they have the same absolute value. Then 1 and -1 are identified. Add the same integer 1 to both: the results are 2 and 0, which have different absolute values. This equivalence relation therefore cannot support addition inherited from integer representatives.

For a question about parity, choose a different relation: `n~m` when `n-m` is even. Reflexivity, symmetry and transitivity follow from the corresponding facts about differences divisible by 2.

If `n~n'` and `m~m'`, then `(n+m)-(n'+m')=(n-n')+(m-m')` is even. Addition therefore preserves the relation. There are two classes:

| `+` | Even | Odd |
| --- | --- | --- |
| Even | Even | Odd |
| Odd | Odd | Even |

The class of 7 plus the class of 4 is Odd. This answers the parity question using two classes. It does not determine whether the sum is 11 or another odd integer; a request for the sum itself requires the operands or more information.

Now request multiplication as well. The earlier addition argument does not settle the new operation. Here a separate calculation does:

`n*m-n'*m'=(n-n')*m+n'*(m-m')`.

Both terms on the right are even when the corresponding inputs have the same parity. The quotient can therefore also support multiplication. The changed request led to a new compatibility argument while preserving the earlier addition result.

#### MATH.2:5.2 - A location class loses availability

Let `V0` and `V1` be states at location `V`, without and with permission. A partial transition `r` is defined at `V1` and returns `T`; it is undefined at `V0`.

The proposed location-only relation identifies `V0~V1`. Output comparison alone would find no conflicting pair of returned values, because one value does not exist. The domain test detects the failure: `V1∈D_r` and `V0∉D_r`.

Refine the relation to retain permission. The two states are now in different classes, and the inherited transition is available only on the class containing `V1`. In MATH.1's route case, this retains the permitted `q;r` of cost 6 and excludes the apparent `p;r` of cost 3.

A convention that declares a class enabled whenever any representative is enabled would answer a different question: a transition is possible from some member. To execute it from the actual state, that convention still needs a suitable member or an enabling step. The present construction preserves the availability of the given operation at the represented state.

**Example of a split that reaches an earlier decision.** Extend this location example with two states at the same earlier location, `U0` and `U1`. From them the only operation is `enter`, taking `U0` to `V0` and `U1` to `V1`. At V the only possible operation is `r` from `V1` to T. No operation is available at T. We want the location and the operations available now and after each move.

At U both answers agree. At V availability separates the states immediately. Working back through `enter` splits U as well. Forgetting which U state we started in would lose the answer to “Can I use `r`?” just one move later. In general the operation that exposes a loss may be several moves away. Each split tells you how to carry that reason back one move.

#### MATH.2:5.3 - Identifying words changes the question they answer

Take the one-generator paths `a^n` from MATH.1, with concatenation `a^m;a^n=a^(m+n)`. Impose `a^2~a^0` and choose the smallest equivalence relation compatible with concatenation that contains this equation.

Compatibility propagates this equation under concatenation. Adding one `a` gives `a^3~a`, and repeated deletion of a pair reduces every even-length word to the empty path and every odd-length word to `a`. These two groups remain distinct: parity itself is a compatible relation satisfying the imposed equation, as :5.1 shows, so the smallest such relation cannot identify opposite parities. This yields two classes and a composition table identical to the addition table above.

The quotient can describe the parity of repeated toggling. It discards the number of toggles. If each use takes time, elapsed cost cannot be recovered from those two classes alone. Retain the length or accumulated cost for a question that consumes it.

#### MATH.2:5.4 - Normalize labelled values before identifying them

A temperature-checking method accepts values labelled Celsius or kelvin. It converts them to kelvin, then tests membership in the inclusive interval [273.15,303.15]. Grouping inputs by their numeral alone loses the answer: 20 Celsius becomes 293.15 kelvin and passes, while 20 kelvin fails.

Let n(v,C)=v+273.15 and n(v,K)=v. Identify inputs when their n-values agree. Every input has a normalization result, and identified inputs have equal results; both the normalization and the following interval test therefore descend to these classes. This uses the separate input and output sorts of :4.1.

A later question about the original unit cannot be answered from the class alone. Retain the label when that question matters. If the description places comparison first, check which interval it uses. Testing Celsius values against [0,30] gives the same decision here. Using the kelvin limits on those numerals does not. Check any separate requirement to normalize or to do so first. Use Method Engineering A.3.1.CC:4.4 to locate and repair a conflict. The mathematical compatibility test and the repair of the described work answer different parts of this example.

### MATH.2:6 - Bias-Annotation

A shared appearance or outcome can make identification seem self-evident. The absolute-value case tests that intuition through an operation, and the permission case tests it through availability.

Compression can also look like improvement simply because there are fewer classes. The query condition in :4.5 keeps the receiving answer in view. A larger description can be preferable when it retains a consequential distinction.

### MATH.2:7 - Conformance Checklist

- Are the carrier, the receiving query and the operations that must remain available on its classes grounded in the intended use? For an answer on a single supplied class, can the requested conclusion already be obtained there?
- Does the relation used to form classes satisfy equivalence, rather than only resemblance or proximity? Does it contain every required identification, including those forced by the operations?
- Do equivalent input tuples give equivalent outputs for every operation claimed on the quotient?
- For each retained partial operation, is availability also independent of the representative?
- Does the quotient definition return one class without requiring an unstated representative choice?
- Is the requested value constant on each relevant class, or can an action permitted across that class already settle the question? Where required distinctions were lost, is there enough information to restore them or to return the requested range?
- If you claim a minimum, what rules out fewer classes or memory states with the same information and freedom of action?
- Has a changed operation or query been checked at the condition it changes?

A counterexample closes a failed proposed identification. It does not require a completed replacement quotient before it can be useful.

### MATH.2:8 - Common Anti-Patterns and How to Avoid Them

**Use a resemblance as if it partitioned the set.** Check reflexivity, symmetry and transitivity (§4.2). To challenge transitivity, look for two objects related through a third but unrelated to each other.

**Check outputs but ignore availability.** For a partial operation, test whether changing representatives can turn a permitted application into an unavailable one (§4.3). Where both are defined, compare their output classes too.

**Treat any valid quotient as adequate for every query.** Within each relevant class vary the representative. A required exact value must stay fixed. If one acceptable action will do, group the possibilities by all the information available when acting. Seek a common action within each resulting group (§4.5).

**Impose one equation but ignore its consequences under composition.** Carry the equation through the retained operation (§4.3). With concatenation retained, identifying `a^2` with the empty path also identifies `a^3` with `a`. Keeping the latter two distinct then requires giving up the first identification. If both concatenation and the first identification are required, show which answers the quotient cannot supply (§5.3).

### MATH.2:9 - Consequences

A successful construction gives equivalence classes on which the retained operations remain meaningful. It can reveal a simpler mathematical structure, such as addition on two parity classes.

A failure identifies the information that the proposed grouping would erase. This can improve the original formulation, expose an unavailable continuation, or suggest a better question before an algorithm is built.

Refinement preserves more information and can increase the cost of representation and calculation. Deliberate approximation or set-valued abstraction can be worthwhile alternatives when their weaker answer is useful; they require their own stated operation and result conditions.

### MATH.2:10 - Architectural Rationale

Quotient construction and result transfer answer related but different questions. Here the mathematical operation on equivalence classes is constructed and its well-definedness established. A subsequent interpretation determines whether those classes and operations answer a question about another subject.

The domain condition is explicit because partial operations can fail before returning a value. The permission example would pass an output-only test vacuously, yet the intended next step would depend on the representative. Preserving availability repairs that defect.

The receiver's query remains separate from operation compatibility. A congruence can make addition well defined and still lose the requested sum. This separation lets one quotient remain useful for parity while a different use retains the individual numbers.

Test the proposed identification. Broader search for an optimal quotient, automated state minimization or a learned abstraction can reuse these conditions while supplying additional algorithms and selection methods.

### MATH.2:11 - SoTA-Echoing

**Question:** when can operations be inherited by classes without depending on an arbitrary representative?

**Adopt** congruence and quotient algebra from Burris and Sankappanavar, [*A Course in Universal Algebra*, corrected 2012 edition](https://www.math.uwaterloo.ca/~snburris/htdocs/UALG/univ-algebra2012.pdf), Chapter II §5, pp. 35–38. The compatibility condition and quotient definition supply §§4.3–4.4 for total operations. See Theorem 5.5 and Definition 5.6 for closure on pairs and generated congruences. The additional check of availability in §4.3 concerns partial operations.

The serious alternative is an equivalence relation chosen only by a shared property. It costs less to state, but the absolute-value example cannot support the required addition. The compatibility argument adds work where the quotient operation is claimed and resolves that ambiguity.

**Adapt** the construction to the partial-operation use by preserving domain membership as well as output classes. The alternative existential convention permits an operation when some class member permits it. That is useful for a possible-transition question but loses availability at the represented state. To report availability at the actual state, require the agreement in §4.3. The cited total-algebra passage does not supply this partial-operation convention.

For §4.3.1 **adapt** Moore's partition refinement as presented by [Berstel, Boasson, Carton and Fagnot, §4](https://arxiv.org/pdf/1010.5318#page=6). Start from the required answers and the availability of each partial operation. Carry the reason for each split back to an earlier choice. Compare [Sakcak et al., Definition 5](https://lavalle.pl/papers/SakTimWeiLav23.pdf#page=10) on minimal sufficient refinement for transitions. The exact memory claim here uses deterministic transitions and no further observations beyond the operation names. A different observation or a choice among acceptable actions reopens it.

For the choice of one workable response, compare [Tomar, Rungger and Zamani, §6.2](https://arxiv.org/pdf/1706.05242#page=20). A controller can use one input throughout an element of an invariant cover. [Basu, Seo and Varshney, pp. 4–5](https://arxiv.org/pdf/2204.02586#page=4) group inputs allowing a common approximation for each item of side information. **Adapt** the shared-response test in §4.3.1 to compare covers with partitions under unrestricted marking. The connected-component argument asks a further question about recovering one partition from all others. It gives no data rate for repeated control or for coding blocks.

**Adopt** the composition consequences of imposed path equations from Fong and Spivak's [*Seven Sketches in Compositionality*](https://arxiv.org/pdf/1803.05316), §3.2.2, pp.84-85, in :5.3. Reopen the choice if the receiving question accepts a weaker bound or set of possibilities at lower cost, or a new operation distinguishes members of an existing class.

### MATH.2:12 - Relations

- **Uses or follows MATH.1:** a generated path structure provides objects and composition to identify.
- **Connects with FPF C.29.1:** use the quotient and its map in a wider result correspondence; check the subject interpretation separately.
- **Connects with FPF A.3.3.PI:** a description can lose a distinction needed to predict continuation; the present method supplies the quotient-side operation and domain test.
- **Connects with FPF B.5.RR and B.5.QD:** revise the argument after a changed operation, or turn a counterexample into a new construction question.

### MATH.2:End
