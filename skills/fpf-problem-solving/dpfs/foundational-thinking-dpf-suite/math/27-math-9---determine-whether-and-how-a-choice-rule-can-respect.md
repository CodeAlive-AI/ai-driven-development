## MATH.9 - Determine Whether and How a Choice Rule Can Respect Symmetry

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### MATH.9:1 - Problem frame

Use this pattern when a mathematical rule must choose an answer and transforming the input should transform that answer in the corresponding way. Examples include selecting an element after relabeling a configuration, returning a direction after rotating geometric data, and choosing a solution from problems related by a symmetry.

Start with one transformation that leaves the supplied input unchanged. Ask which permitted answers it leaves unchanged too. This can exclude a candidate or expose an impossible choice before a selector is implemented. To use a surviving answer across the orbit, check that it respects every symmetry fixing the input and remains permitted on transport to each related input.

The method then constructs a rule from one suitable answer for each represented input orbit. When the symmetries of an input preserve its solution set, uniqueness restricts the solution to their fixed points. A useful result is a compatible choice rule, a smaller set of candidates to check, or a proof that no rule works. To rule out a selector on an orbit, show that each answer permitted at a representative is moved by some symmetry fixing that input or is carried by some transformation to an answer forbidden at the transformed input (§§4.2–4.3).

The reader needs sets, functions, composition and elementary algebra. MATH.8 supplies group actions, orbits and stabilizers; the definitions needed for the choice argument are restated here. The plane example uses vector length and rotation. If a supplied rule already has the required correspondence, apply it. If the task accepts any answer in the given coordinates and requires no symmetry relation, use an ordinary selection method.

### MATH.9:2 - Problem

A problem can allow several answers while supplying no distinction that a requested deterministic rule is allowed to use. An arbitrary tie-break can then violate relabeling or rotation consistency.

Normalization can hide the same difficulty. Two transformations may put the input into the same representative form but return a proposed answer to different places. A common representative alone leaves that choice unresolved.

The task is to determine which permitted outputs respect the symmetries of the supplied input, then extend those choices consistently to related inputs.

### MATH.9:3 - Forces

| Force | Tension |
| --- | --- |
| One answer and indistinguishable alternatives | A deterministic output may require a distinction absent from the input. |
| A symmetric problem and its individual solutions | Symmetry preserves the solution set; uniqueness supplies the additional step that fixes an individual solution. |
| Reduced input and returned coordinates | The transformation used for normalization can affect an output even when the normalized input is unchanged. |
| Equivariance, cost and continuity | A rule can satisfy the transformation law while its evaluation is expensive or its values change discontinuously. |

### MATH.9:4 - Solution

**State the selection and transformation law → find an allowed answer fixed by the stabilizer → check its admissibility throughout the orbit → extend it and construct the rule on the required inputs.**

#### MATH.9:4.1 - State the input, permitted answers and transformation law

Let D be the inputs and Y the possible outputs. Write A(d) for the subset of outputs permitted for input d. An admissible root, minimizing allocation or selected vertex can define this subset.

Give a group G acting on both D and Y. Its action satisfies `e*d=d` and `(g*h)*d=g*(h*d)`, with analogous rules for outputs; every transformation has an inverse. Different actions on input and output can use the same group elements.

A common way to obtain the requested rule is to establish that all permitted answers transform with the input, `A(g*d) = g*A(d)`, where `g*A(d)` consists of the `g*y` for y in A(d). MATH.8 can establish this correspondence. If the task calls for one compatible choice, it suffices that its selected answers transport correctly. Other permitted answers can disappear or be added under a transformation. If the full solution sets are the requested outputs, the displayed equality is the relevant obligation.

The requested deterministic rule f must satisfy both f(d) in A(d) and

`f(g*d)=g*f(d)`.

This relation is *equivariance*. If the requested output stays unchanged under the transformations, use the trivial output action `g*y=y`; the relation then expresses invariance.

Keep attributes that the rule is allowed to use inside d. A distinguished label, orientation or mark can change the stabilizer and the existence of a choice. A coordinate label that merely changes under relabeling cannot silently serve as a fixed priority.

#### MATH.9:4.2 - Find the permitted answers fixed by the input's stabilizer

The stabilizer of d is the subgroup

`K_d = {g in G | g*d=d}`.

For every g in `K_d`, equivariance requires `f(d)=g*f(d)`. This gives the local candidates

`B(d) = {y in A(d) | g*y=y for every g in K_d}`.

To construct B(d), first obtain the transformations fixing the supplied data, then solve their fixed-point conditions together with membership in A(d). Given finite lists of group elements and permitted answers, apply each transformation to the input. For those that fix it, retain only answers they fix too. This enumeration requires that you can compute the actions and decide the equalities on both inputs and answers. When either is infinite, use an algebraic description or another available construction; a failed finite search leaves the unsearched range open.

If B(d) is empty, no deterministic equivariant rule can answer this input under the stated choice law. Give the grounds for emptiness. If there are permitted answers, show that for each of them some symmetry fixing the input moves that answer. The symmetry can differ from one answer to the next. This rules out keeping the same input, permitted answers and choice law together. Check which of them the use allows you to change (§4.5).

If the original problem has a unique permitted answer y and the relation carries it to a permitted answer for each g in `K_d`, uniqueness forces each `g*y` to equal y. The fixed-point equations can therefore restrict or find that answer. Establish existence and uniqueness on the range used by this deduction. With several permitted answers, the fixed-point calculation gives candidates at this input. Test their transport in :4.3 to find a choice compatible throughout its orbit.

#### MATH.9:4.3 - Extend a selected answer over one input orbit

Choose representative data d0. Keep those y in B(d0) for which `g*y` belongs to `A(g*d0)` for every g in G. Call this set T(d0). It equals B(d0) when the full solution relation is preserved as in :4.1. An equivariant selector on the orbit must choose its value at d0 from T(d0), since that value fixes its value at every transformed input. Thus an empty T(d0) rules out the requested selector on this orbit. If y0 is in T(d0), take any g with `d=g*d0` and define

`f(d)=g*y0`.

The transported answer is permitted by membership in T(d0). It is independent of the transformation used. Indeed, if `g1*d0=g2*d0`, then `k=g2^-1*g1` fixes d0. Since k fixes y0,

`g1*y0=g2*(k*y0)=g2*y0`.

The rule is also equivariant: for another transformation q,

`f(q*(g*d0))=(q*g)*y0=q*f(g*d0)`.

This constructs the entire rule on that orbit. To evaluate it, retain a way to find g, or an equivalent formula for f(d). An existence argument for g alone may leave the computation unresolved.

If a normalization procedure instead supplies h with `h*d=d0`, return `h^-1*y0`. Keeping the direction of this transformation prevents returning a coordinate answer in the normalized frame. The position-selection case in :5.4 carries out both inverse returns.

#### MATH.9:4.4 - Cover the requested input range

If a direct formula works, check membership in A(d) and equivariance. For a finite input set closed under the action, try constructing the rule **from a finite set of group generators**. Link each input d to its image under each generator g. Choosing y at d forces `g*y` at the other end. With a bijection, use its inverse to go back. Connected components are orbits. The links give the entire law since respecting each generator and its inverse gives the law for every product.

**How much has to agree?** In each component start anywhere. Try one permitted answer there. Use a spanning tree to carry that answer to each input. If you need to build the tree, follow the links from each newly reached input, starting with the chosen one. Keep the first link by which you reach each new input. Check permission at every input and agreement on every link, including loops and other ways to reach the same input. A failure excludes this starting answer since every step was forced. A pass gives the rule throughout the component. If no starting answer survives, that component alone defeats the rule. To establish this, check a complete finite list or give an argument covering every permitted starting answer. The survivors are exactly T(d0) in :4.3. In :5.4 two routes disagree on how to name two positions but agree on the one we need.

This works even with different sets of choices at different sites and a prescribed map on each link. For one-way maps, start at a site from which all sites in the component are reachable in the given directions. If you need to find such a root, try each site in turn, following links only in their given directions. A directed spanning tree suffices. If no root reaches the component, one starting choice need not determine it. Start another tree at an unreached site until the trees cover the component. Try the permitted root answers together and check every link, including those between trees. The number of combinations can grow as a product of the menu sizes. Check every remaining constraint on the forced assignment. Several possible successors on a tree link would reopen a choice. Failure along just one such branch proves too little.

For one tree per connected component, V sites, E links and at most k candidate answers per root (k ≥ 1), allow `O(k(V + E))` time to propagate the candidates and check site permissions and links with the trees given and constant time per candidate, map application, equality and membership test. Count graph construction and any further constraints separately. If a constraint couples components, check that their surviving choices can satisfy it together. An input orbit can itself be enormous.

**What if we promise probabilities?** To satisfy all the links on each run in a rooted component, the distribution at its root must be supported on survivors. The required distribution at each other site must be the image of that same law along the tree. For these site probabilities and link constraints, this suffices mathematically. Draw once at the root and propagate. That fixes the joint law on the component too. Compare it with any further requirement on how the outcomes occur together. Uniform marginals can agree across every link yet allow no such draw. Around a loop requiring a bit to return flipped, its law returns unchanged but neither value does. Check separately whether participants can share the draw and act on it.

For a larger or infinite range give a formula or other grounds for the compatible choices across the required orbits. Existence on each orbit can leave both the simultaneous choice and its evaluation unresolved. Check further demands such as continuity separately. Pointwise choices on nearby orbits can be unrelated. Compare the cost of repeated use with a direct rule.

#### MATH.9:4.5 - Repair an obstructed choice



If there is no permitted answer at an input, check what excludes the candidates. If a proposed answer fails on transport, identify the transformed input and the restriction its transported value violates (§4.3). Try any remaining candidates before concluding that none works. Check which restrictions the task allows you to revise. To repair a failure caused by a symmetry that fixes the input but moves a proposed answer, look for an attribute that changes under that symmetry, such as a physical mark on one position. Establish that the chooser is allowed and able to use it in time. This can reduce the stabilizer. Include the attribute and its transformation in the new input, then check the fixed-output and orbit-admissibility conditions affected by that change under :4.2–4.3. The marked-cycle case below constructs such a rule.

A different output may retain the alternatives the input leaves open. When the full solution relation is preserved as in :4.1, returning A(d) respects its induced transformation. A uniform distribution on finite nonempty A(d) then does too, if a distribution is the requested result. Sampling a single value is a further calculation with its own randomness and comparison requirement.

An average is usable only when it belongs to the permitted output set and has the required transformation law. The mean of two opposite unit directions is zero, which fails a unit-direction requirement.

The receiving task may instead allow coordinate-dependent choice or a narrower input range. State that changed requirement and construct the corresponding rule. Adding distinctions or weakening a requirement is useful only when the resulting answer serves that task; C.11.DUA helps decide whether obtaining further input is worth its cost when that question is unresolved.

#### MATH.9:4.6 - Return the result and reopen its changed premise

Return the rule with its input range, permitted output and transformation law, or the obstruction that changes the choice problem. A known unique solution can return a smaller fixed-point calculation instead.

When a criterion, attribute or output changes, identify which stabilizers, fixed-output conditions and permitted answers at transformed inputs depend on it. A change of admissibility elsewhere on the orbit can invalidate the old choice even if the representative still permits it. Recompute the affected conditions and retain proofs whose premises still hold. Small perturbations can remove a tie and reverse a selected answer, so use the changed criterion when the choice depends on it.

Use FPF C.29 to establish what this mathematical result means for another subject. The obstruction for an abstract arrangement leaves available attributes and interventions in a real arrangement to that subject comparison.

### MATH.9:5 - Archetypal Grounding

#### MATH.9:5.1 - Select a cheapest position on a cycle

Four positions are arranged in a cycle with a given clockwise direction. A rule receives real costs c=(c0,c1,c2,c3) and must select one minimum-cost position. Relabeling by k moves position j to j+k modulo 4 and moves its cost with it. The selected position must move in the same way.

Take c=(1,3,1,3). Its minimizers are {0,2}. A half-turn leaves c unchanged but exchanges both permitted answers. Neither is fixed, so B(c) is empty. A deterministic rotation-equivariant selector cannot answer this input. Choosing the smallest coordinate label returns 0 both before and after the half-turn, whereas equivariance requires the result to move to 2.

Now supply a marked position m as part of the input. Choose, among minimizers, the one with least clockwise distance

`dist_m(j)=(j-m) modulo 4`,

using the values 0,1,2,3. The distances are distinct, so this gives one answer. Under joint rotation of costs, mark and position, `dist_(m+k)(j+k)=dist_m(j)`. The rule therefore respects rotation for every cost vector and mark.

With c=(1,3,1,3) and m=3, the distances of minimizers 0 and 2 are 1 and 3, so the rule selects 0. Rotating once gives costs (3,1,3,1), mark 0 and selected position 1. The same reasoning applies to every rotation.

For the unmarked input, returning {0,2} is a compatible set answer. If a probability distribution is wanted, assign probability 1/2 to each of those positions. Both alternatives retain the choice left open by the input.

Let the third cost be `1 − ε` or `1 + ε` for arbitrarily small `ε > 0`, keeping the other costs at 1, 3 and 3. The unique minimizing indices are 2 and 0 respectively. Both inputs approach the tie. Treat the four indices as distinct discrete outputs. Continuity there would require the same index throughout some neighbourhood of the tie. The two approaches force different indices however small the neighbourhood.

#### MATH.9:5.2 - Restrict a unique optimum by exchange symmetry

For nonnegative real allocations x1 and x2 with `x1+x2=10`, exchanging the two allocations preserves `J=x1²+x2²`. If the optimum is unique, the exchange must fix it. MATH.13 §5.1 establishes uniqueness for the minimum, giving `(5,5)`, and derives the two maxima that the exchange interchanges. The fixed point alone cannot tell you which problem you solved.

Change the cost to `x1²+2x2²`. Exchange no longer preserves it. Substitute `x2=10−x1` to obtain `3*(x1−20/3)²+200/3`. The unique minimum moves to `(20/3,10/3)`. For a more general way to vary the allocation within the constraints see MATH.10.

#### MATH.9:5.3 - Return a direction after geometric normalization

The input is an unordered pair P={-v,v} of opposite nonzero vectors in the plane. The requested answer is one of the two unit directions along its axis. Rotating the input should rotate the selected direction.

For P0={(-1,0),(1,0)}, a half-turn leaves the pair unchanged and negates every permitted unit direction. No permitted output is fixed, so a rotation-equivariant deterministic direction cannot be selected from this input.

The same failure appears in normalization. Both the identity and a half-turn map P0 to the same standard pair. Selecting (1,0) there and undoing those transformations returns opposite directions. The standard pair did not determine a direction of return.

Returning both directions, `{-v/|v|,v/|v|}`, is compatible with rotation when that set is the required output. Averaging them returns zero, whose length is zero rather than one.

Alternatively, mark one endpoint w in P and return `w/|w|`. Every rotation R preserves length, so `R*w/|R*w|=R*(w/|w|)`. The marked-input rule is therefore equivariant. It answers a question with additional supplied information, which the unmarked pair lacked.

#### MATH.9:5.4 - Choose a position despite an ambiguous normalization

Let the six permutations of positions 1, 2 and 3 act on the triples formed by permuting d0=(a,a,b), where a and b differ. An answer may be any of the three positions, and relabeling the triple must relabel the answer.

The transformations fixing d0 are the identity and the swap of positions 1 and 2. All three positions are permitted answers, but only position 3 is fixed by both transformations. Thus B(d0)={3}; choose y0=3.

For the input d=(a,b,a), two transformations normalize it to d0. The first, h1, swaps positions 2 and 3. The second, h2, sends positions 1 to 2, 2 to 3 and 3 to 1. Both carry the b entry to position 3 while placing the two a entries in the remaining positions.

Returning y0 uses their inverses:

`h1^-1(3)=2=h2^-1(3).`

For every permutation of d0, the transported answer is the position carrying b. This gives the rule on the entire three-input orbit. The stabilizer calculation makes the return independent of the normalizer even though the input initially permits three different answers.

### MATH.9:6 - Bias-Annotation

Finite cycles make an obstruction or a constructive repair cheap to display. Larger symmetry groups can make stabilizers, representatives or their transformations expensive to obtain. The rule's mathematical existence and a feasible evaluation procedure remain different contributions.

A symmetry claim also depends on what is supplied. Position names used only for coordinates differ from a distinguished mark the problem permits the rule to use. Keep that difference when translating a real selection problem into the mathematical input.

### MATH.9:7 - Conformance Checklist

- For symmetry, identify the permitted answers and both group actions. When using the more general links in :4.4, what forces each step from the root and what checks every other constraint?
- Each selected representative answer is fixed by the representative's whole stabilizer and transports to an allowed answer at every input of its orbit. Preservation of the full permitted-answer relation can establish transport for all candidates at once.
- When the result promises correspondence of the entire solution sets, that stronger correspondence has been established.
- Different transformations reaching the same input return the same answer.
- For a rule on the claimed range, the construction covers all its inputs, by a direct formula or by the required orbit choices. For an impossibility conclusion, an admitted orbit with no permissible stabilizer-fixed choice can exclude the entire rule.
- Any changed input, output type or choice requirement is reflected in the returned rule.

### MATH.9:8 - Common Anti-Patterns and How to Avoid Them

**Use coordinate order as an unannounced priority.** The cycle's smallest-label tie-break fails a half-turn. If the chooser can obtain a permitted priority in time, include it in the input and check the resulting rule. Return the alternatives if the task accepts a set. If the original choice is impossible, state why (§§4.2–4.5).

**Infer a symmetric optimum from a symmetric feasible set.** Check that the criterion is preserved too. Uniqueness then forces the optimum to be fixed. With several optima test which, if any, are fixed by all the input symmetries (§4.2).

**Normalize the input and discard the transformation.** An answer in source coordinates needs the inverse return. If several normalizing transformations remain, check that their inverse actions agree on the proposed output.

**Average valid answers into an invalid answer.** The zero mean of opposite unit directions is outside the required output set. Check whether the mean is permitted and transforms as required. Return a set only if it answers the question and respects the transformation law (§4.5).

**Call a compatible pointwise rule continuous.** Where continuity matters, compare answers as the input approaches a point along different allowed paths or sequences. In a metric space, different forced limits there exclude a continuous choice. Passing selected comparisons alone does not establish continuity.

### MATH.9:9 - Consequences

A fixed-output calculation can prevent work on an impossible selector and identify what information or output change would make it possible. Where a compatible answer exists, the orbit construction turns it into a reusable rule for related inputs.

Even at one representative, different admissible choices that pass the transport test can give different valid rules. Their evaluation cost, continuity and usefulness for a receiving task can differ even when each satisfies equivariance. Rule out any that violate a stated restriction. If a further choice matters in use, compare the remaining rules on the intended inputs, checking how their cost and sensitivity affect the next operation. Several can still serve.

### MATH.9:10 - Architectural Rationale

The stabilizer condition is necessary because transformations invisible at the input must leave a deterministic answer unchanged. This makes the transported value independent of the transformation used to reach an input. To extend a selector over the orbit, its transported values must also be allowed there. If every candidate fails either condition, the selector is impossible on that orbit. An answer satisfying both conditions gives the required extension.

MATH.8 generates solution families from an action. This method selects a compatible member and extends that selection across related inputs. When input symmetries preserve the permitted-answer set, its sole member must be fixed. Several permitted answers can also include an orbit-admissible fixed member.

A canonical input and a normalizing transformation are different outputs. Choosing the same input representative throughout an orbit is an invariant operation. Recovering an oriented answer additionally uses a transformation and its output action; :5.3 shows why that transformation may not be unique.

Orbit-by-orbit construction is preferable when its fixed-point test settles existence or produces a useful rule. A direct formula can avoid representative search. Set or distribution outputs answer different questions, and geometric continuity can require a construction beyond the pointwise rule.

### MATH.9:11 - SoTA-Echoing

**Question:** when does a symmetry-compatible deterministic choice exist, how can it be constructed, and which changed requirement resolves an obstruction?

[Milne, Group Theory v4.01, November 2025](https://www.jmilne.org/math/CourseNotes/GT.pdf), chapter 4 and exercise 4-1 with its solution, characterizes maps between transitive group actions through stabilizers. **Adopt** that mathematical relationship. The argument in :4.2-:4.4 develops it as a construction constrained by the permitted-answer set. [Mathlib's fixed-point action results](https://leanprover-community.github.io/mathlib4_docs/Mathlib/GroupTheory/GroupAction/FixedPoints.html), including MulActionHom.map_mem_fixedPoints, supply the corresponding necessary preservation property.

[Ma and colleagues, A Canonicalization Perspective on Invariant and Equivariant Learning, 2024](https://proceedings.neurips.cc/paper_files/paper/2024/file/702b67152ec4435795f681865b67999c-Paper-Conference.pdf), §2.1, distinguishes canonicalized inputs from a single equivariant group-valued canonicalizer, which can be obstructed at inputs with nontrivial stabilizers. **Adapt** this distinction in :4.3/:5.3/:10. It gives a concrete alternative to assuming normalization has selected a unique return transformation.

[Dym, Lawrence and Siegel, Equivariant Frames and the Impossibility of Continuous Canonicalization, 2024](https://arxiv.org/html/2402.16077), §2.2, separates orbit and group canonicalization and examines continuity; §6 retains stabilizer-related conditions when extending weighted constructions to equivariant outputs. **Adopt** the separate regularity question in :4.4. Their weighted-frame methods address additional geometric-learning requirements.

**Adapt** [Williamson and Shmoys, §13.3, p. 345](https://www.designofapproxalgs.com/book.pdf#page=345), on satisfying every permutation constraint. In :4.4 the input transformations supply the links. [Gao, Brodzki and Mukherjee, Proposition 2.1](https://arxiv.org/pdf/1610.09051#page=17) distinguish synchronising frames from consistent values carried in them. Requiring agreement on a whole frame can exclude a usable answer.

An arbitrary tie-break is cheaper but can fail the requested transformation law. A supplied direct rule with that law is preferable when it already works. The orbit construction earns its cost by revealing impossible outputs or generating a consistent rule.

Reopen when the input attributes, action, permitted answer, demanded regularity or available construction changes.

### MATH.9:12 - Relations

- **Uses MATH.8:** obtain the actions, input orbits and stabilizers. Use preservation of the full solution relation when established, or show that the selected answer remains permitted throughout its orbit.
- **Uses MATH.2:** check independence when a calculation is defined on identified inputs; the stabilizer argument supplies the concrete independence proof here.
- **Connects with MATH.7:** carry a computed answer through the appropriate inverse map, including its output interpretation.
- **Connects with MATH.13:** use the existing unique-solution and output-obstruction deductions; this method also constructs the compatible rule.
- **Uses MATH.10 when optimization remains:** construct admissible variations after symmetry has restricted a candidate.
- **Uses C.29 for another subject:** recover which supplied attributes and outputs the mathematical choice represents.
- **Uses C.11.DUA when further information has a material cost:** decide whether acquiring the distinction can improve the receiving choice.

### MATH.9:End
