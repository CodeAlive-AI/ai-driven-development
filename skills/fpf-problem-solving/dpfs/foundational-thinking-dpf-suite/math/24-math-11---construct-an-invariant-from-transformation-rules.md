## MATH.11 - Construct an Invariant from Transformation Rules

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### MATH.11:1 - Problem frame

Use this pattern when a mathematical construction can take many steps and you need a relation that survives every allowed step. Such a relation can rule out a proposed result, constrain a search or derive a formula for a quantity that the steps accumulate.

Here an **invariant** is a function whose value is unchanged by each allowed transformation. The method constructs that function from the transformations. It starts with a small family of expressions, derives conditions on their coefficients and uses the resulting expression in a proof. Conserved weighted totals, polynomial relations and residues provide different ways to carry out that construction.

**First useful move:** write one allowed change, substitute it into a candidate expression and calculate what changes. Derive coefficient conditions that make the change vanish, then include the remaining allowed rules. Once preservation holds for all permitted changes, the expression and proof can answer a request for an invariant. If the question concerns a proposed state, use the invariant at the relevant starting and proposed states.

The reader needs substitution, elementary algebra and the arithmetic used by the example. The polynomial branch uses collection of like terms and linear equations; the residue branch explains arithmetic modulo two. An available invariant can be used directly after checking that it fits the allowed transformations. When a short explicit sequence already answers the question, constructing an invariant may add no useful result.

### MATH.11:2 - Problem

Trying more sequences can leave a reachability question unresolved. A proposed formula may hold in the first few calculations but fail at a later step or a different branch. Guessing that an unweighted total stays constant can also fail when a rule replaces two units of one kind with three of another.

The difficulty is to obtain a relation from the rules and explain why it survives sequences of arbitrary finite length. A useful relation must then answer the question: a constant function is always preserved, but cannot distinguish a reachable proposal from an impossible one.

The result is a constructed invariant with its preservation argument and a consequence for the stated task. A failed search within the chosen expression family can instead identify a reason to change that family or try another method.

### MATH.11:3 - Forces

| Force | Tension |
| --- | --- |
| Short calculation and unbounded sequences | One substitution can establish what every step preserves, but only when it covers all allowed steps. |
| Simple expression and useful distinction | A small expression family is cheap to search, while its invariants may leave the target question undecided. |
| Mathematical rule and implementation | Integer, real and modular arithmetic can preserve different expressions under similar-looking updates. |
| Necessary condition and construction | Different invariant values prove impossibility; equal values can leave ordering and enabling conditions unresolved. |
| General preservation and one starting state | An identity valid for every input is reusable, while a reachable set can satisfy further relations. |
| Stable reasoning and changed operations | A changed start may require only a new value; a changed transformation can invalidate the preservation proof. |

### MATH.11:4 - Solution

**Specify the transformations → choose expressions → derive preservation equations → solve and verify → use the invariant → revise the affected part.**

#### MATH.11:4.1 - Specify the states, steps and requested consequence

Let X be the mathematical state set, and write x → y when one allowed step takes x to y. Retain every condition that enables a step and every component of the state that its calculation uses. A rule may be given as y=T(x) with a condition on x, or as a relation allowing several possible successors.

Identify the allowed state set and the target question. A law of preservation can be requested for any starting state. Name a particular initial state when it enters the conclusion. You may need to exclude a state b, derive the value of an accumulated quantity after a stated number of steps, or restrict the candidates worth searching.

For an invariant I, the required preservation statement is:

`x → y implies I(y)=I(x).`

It concerns each allowed step. When several rules or branches are available, each needs that equality. If X describes an external process, use C.29. To rule out an outcome, check that the model covers every relevant way the process can change, including outside additions and losses. To realise a proposed sequence, check instead that each step can be made under the conditions left by its predecessors.

#### MATH.11:4.2 - Choose a small expression family

Look at what the transformations add, remove or combine. For states represented by counts x1,...,xn, try a weighted total:

`I(x)=w1*x1+...+wn*xn`.

The unknown weights let different kinds contribute differently. For additive changes x → x+d, the change in that total is `w1*d1+...+wn*dn`.

Start with a quantity the answer uses. Look for expressions whose changes under the same update could cancel the terms in its change. For a running sum s with an increment linear in n and a counter n advancing by one, try s together with n and n². Their changes include 1 and `(n+1)^2−n^2=2*n+1`. To recover s, look for coefficients that cancel the changes and let you solve for s in the chosen arithmetic. Write a candidate as `I(x)=c1*p1(x)+...+ck*pk(x)`, where the expressions pi are chosen and the coefficients ci are unknown.

A known invariant, a calculated short sequence or an equation needed at the target can suggest these expressions. Choose only as large a family as the next question warrants. A larger polynomial degree adds unknowns and substitution work.

Choose the value arithmetic too. If the question concerns a remainder, calculate modulo the relevant integer. For integer counts, try one count or an integer-weighted total. Look for a divisor greater than one common to every permitted change in that quantity. Check whether it also divides the difference in that same quantity from the start to the target. If it does not, remainders modulo that divisor separate them. That can preserve a distinction which an ordinary rational-valued linear expression misses.

#### MATH.11:4.3 - Derive and solve the preservation equations

For every rule T, calculate `I(T(x))-I(x)` in the chosen arithmetic. Require it to be zero wherever that step is allowed.

For a rule given as a relation, use `I(y)-I(x)` on its allowed pairs. A finite relation supplies one equation per pair; a supplied parameterization gives expressions to substitute. If neither is available, obtaining a usable description of those pairs is the missing construction.

For additive count changes, this gives one linear equation on the weights per change. Solve the equations jointly. If all weights must be zero, this family supplies no distinguishing weighted total.

For polynomial updates and a rational-coefficient polynomial family, expand the difference and collect like monomials. Setting every resulting coefficient to zero gives a linear system in the unknown ci. Solving it constructs polynomial identities that preserve I for every input. On a state set or enabled region smaller than the full polynomial domain, this identity test is sufficient but can be stronger than the preservation required. A relation valid only on the reachable states may therefore need another construction.

For example, let X={0,1}, T(x)=x² and I(x)=c\*x+d. Requiring the polynomial identity `c*(x²-x)=0` over all rational x forces c=0. On X the two allowed pairs are 0→0 and 1→1; checking them admits I(x)=x. Starting at 0, this invariant excludes 1. Here inspecting the allowed pairs produces a useful invariant within the same linear family.

**How can we choose the free coefficients?** For a small linear system over the reals or rationals, choose an equation and solve it for one coefficient whose multiplier is nonzero. Keep the expression for that coefficient. Substitute it into all remaining equations and restrictions. When you seek to distinguish one start from one target, substitute it into the difference of their proposed invariant values too. Repeat while a pivot is available. A false constant equation rules out the branch. Otherwise consider the remaining free values. If no further restrictions apply and you need a nonzero affine difference, first set all free values to zero. A nonzero result suffices. If the result vanishes, try setting one free value with a nonzero multiplier in the difference to one. This makes the difference nonzero. If the constant term and every multiplier vanish, no solution distinguishes that pair. With restrictions, check which joint choices are allowed. Recover the other coefficients in reverse order. Each substitution works both ways because the eliminated coefficient had exactly one value for any fixed choice of the others. With rational weights on rational quantities, there is a shortcut if the only restrictions on weights are homogeneous linear equations. To distinguish a start from a target, set the difference of their weighted totals to one. Any distinguishing weights can be divided by that nonzero rational difference. They remain rational and the equations still hold. For an irrational difference the division can take us outside the allowed weights. Use the test for a nonzero difference instead. If several independent solutions are useful, keep them together as a tuple of invariants. A constant solution can be discarded for a target-separation question because it has the same value at every state.

If a tool proposes coefficients, substitute the resulting expression into the original rules. This confirms the identity and the arithmetic to which it applies. A few numerical trials can reveal an error; a proof for all allowed steps needs the corresponding algebraic argument or an exhaustive finite check.

#### MATH.11:4.4 - Prove the consequence for a sequence

Let a=x0 → x1 → ... → xm be any finite allowed sequence. Preservation gives:

`I(xm)=I(xm-1)=...=I(x0)=I(a)`.

Equivalently, use induction on the number of steps: the zero-step state has value I(a), and one more preserving step keeps that value.

Now use the relation. If `I(b)≠I(a)`, no finite allowed sequence reaches b. If an invariant equation determines an output quantity from other known quantities, derive that output under the equation's conditions. When several invariants are retained, every component must agree. To interpret a conserved expression as a particular quantity in the work, establish how its terms, weights and units correspond to that quantity (§5.1).

For a set of initial states, compare the target's invariant value with the values of I on that set. To exclude the target by this comparison alone, its value must differ from each starting value. For several invariants compare their tuples at the same start. Matching each component at a different start need not give a match.

#### MATH.11:4.5 - Resolve what equality leaves open

If the target and start have the same invariant value, the invariant has supplied a necessary condition. To claim reachability, construct an allowed sequence or use a theorem that supplies one under the remaining conditions.

Inspect a failed continuation. A rule may be irreversible, lack the required input units or require an order the invariant ignores. Refine the state or expression when that can answer the question. MATH.1 constructs paths with their intermediate conditions; MATH.8 generates a family when the available transformations form the relevant symmetry action.

When the coefficient calculation yields only constants, state the family exhausted. Before expanding the family, ask whether any function unchanged along every step could separate these states. Try joining them by a chain of permitted steps read in either direction. Equality of values goes both ways even on a one-way step. Along such a chain every invariant agrees. Conversely, mark all states so connected to any allowed start. The mark is itself unchanged on every step, since either end of the step connects the other to the same start. An unmarked target is therefore separated. With a finite table use the search in MATH.1 §4.3, following each listed step both ways for this test. To test reachability itself follow only its permitted direction. Changing from linear to polynomial expressions or from rational values to residues can change what is found within the chosen family of expressions. General polynomial-invariant search has its own algorithms and scope conditions; it is worthwhile when the simpler construction leaves a consequential question open.

Stop with the established formula, impossibility result, useful restriction or identified next construction. A request for one of these results need not expand into finding every invariant.

#### MATH.11:4.6 - Retain the construction through a change

For a changed start, check preservation over all newly reachable transitions and compute the new initial value. A changed target can be tested by the same invariant within the established domain.

For a changed rule, check the old invariant on all transitions now possible. If it fails, rebuild the equations from the rules still allowed and solve again. Removing transitions alone preserves old invariants and can admit new ones.

A change of arithmetic, rounding or retained state can change the algebra itself. Recompute the affected identity before using its consequence. MATH.7 can transport the expression through a reversible representation; MATH.2 addresses an identification that must preserve a requested operation or answer. B.5.RR follows the changed mathematical result through a larger argument.

### MATH.11:5 - Archetypal Grounding

#### MATH.11:5.1 - Derive weights for an exchange construction

States are triples (a,b,c) of nonnegative integer counts. Two rules are allowed:

- Replace two A units with three B units when a≥2: `(a,b,c) → (a-2,b+3,c)`.
- Replace one B unit with one C unit when b≥1: `(a,b,c) → (a,b-1,c+1)`.

Starting with four A units, can the construction end with exactly five C units and nothing else?

The unweighted count changes under the first rule. Try `I(a,b,c)=α*a+β*b+γ*c`. The two differences are `-2*α+3*β` and `-β+γ`. Their joint equations have the solution `(α,β,γ)=(3,2,2)`, giving:

`I(a,b,c)=3*a+2*b+2*c`.

Every allowed step preserves this value. The start (4,0,0) has value 12; the target (0,0,5) has value 10. The target is impossible under the stated rules, however many steps are attempted.

The same invariant helps formulate a useful alternative: six C units have value 12. They are attainable. Apply the first rule twice to obtain (0,6,0), then the second rule six times to obtain (0,0,6). This sequence supplies the contribution that equality of the invariant alone left open.

Now start at (0,3,0) and ask for (2,0,0). Both values are 6, but the first rule cannot create A and the second only consumes B to create C. Thus the requested target is unreachable. Adding the reverse exchange `(a,b,c) → (a+2,b-3,c)` when b≥3 makes that target reachable in one step. Its invariant change is `2*3-3*2=0`, so the old invariant survives while the reachability answer changes.

For a material or operational application, interpret the counted kinds and allowed exchanges before using this mathematical result. These weights give a constant weighted count under the two rules. To read it as mass, check the mass per unit of each kind against the ratio 3:2:2 and supply the scale. To read it as monetary value, check the corresponding valuation and when it applies.

#### MATH.11:5.2 - Derive an accumulated sum from an update

A construction starts at `(n,s)=(0,0)` and repeatedly applies:

`(n,s) → (n+1,s+n+1)`.

The question is what s will be when n has reached a chosen nonnegative integer. The new term added to s depends on n, so try `I(n,s)=a*s+b*n^2+c*n+d`.

Substitution gives:

`I(n+1,s+n+1)-I(n,s)=(a+2*b)*n+(a+b+c)`.

Set `a+2*b=0` and `a+b+c=0`. Choose `a=2`, `b=-1`, `c=-1` and `d=0`. The resulting invariant is `I(n,s)=2*s-n^2-n`. It starts at zero, so every state reached by the update satisfies:

`2*s=n^2+n`, hence `s=n*(n+1)/2`.

After three steps, (3,6) satisfies it. The proposed state (3,7) has invariant value 2 and cannot result from these updates.

The same relation can be used with a different start. Starting at (2,10) gives invariant value 14, so later states satisfy `2*s-n^2-n=14`. One step produces (3,13), which satisfies that changed equation. The preservation proof is unchanged.

Now change the update to `(n,s) → (n+1,s+2*n+1)`. Substitution into the old invariant gives change `2*n`, so the old formula fails in general. Reusing the same candidate family gives equations `2*a+2*b=0` and `a+b+c=0`. Choose `a=1`, `b=-1`, `c=0`: the new invariant is `s-n^2`. From (0,0), it gives `s=n^2`.

These constructions use integer arithmetic without overflow. They also use the update as a simultaneous substitution: the expression for the new s contains the old n. An implementation that increments n before evaluating that expression would need a different calculation.

#### MATH.11:5.3 - Change the value arithmetic to find a parity obstruction

The state is an integer n. Allowed steps add 2 or subtract 2. Starting at zero, can the construction reach 1?

A rational-valued linear candidate `I(n)=a*n+b` changes by `2*a` under addition of 2. Requiring zero forces a=0, leaving only constants in this family.

Instead take `I(n)=n mod 2`, with values 0 and 1. Both +2 and -2 preserve the remainder. The start has remainder 0 and the target remainder 1, proving impossibility.

Here the necessary condition also leads to a construction. For any even target n=2k, use k additions of 2 when k≥0, or -k subtractions of 2 when k<0. Thus the reachable states are exactly the even integers. The invariant and the explicit sequence establish the two directions of that statement.

Adding the steps +1 and -1 destroys this parity invariant: 0 can now move to 1. Every integer becomes reachable by repeated unit steps. The earlier two-step rules and their parity calculation remain correct, but no longer cover all allowed steps.

### MATH.11:6 - Bias-Annotation

A familiar conserved total can be imposed before examining the transformations. Deriving its weights from each rule makes the assumed conservation testable. A small search can also encourage the claim that no useful invariant exists; retain the searched expression family and arithmetic when interpreting its failure.

An easily generated invariant may have little value for the target question. Compare its values or use its equation to obtain a consequence before investing in a larger repertoire.

### MATH.11:7 - Conformance Checklist

For the construction and use at hand:

1. The state set, every allowed transformation and any initial condition used in the conclusion are recoverable.
2. The candidate expression family and its value arithmetic are stated.
3. The preservation equations cover all allowed rules, with any stronger polynomial-identity requirement visible.
4. The constructed expression satisfies those equations. For an initial-value claim, it gives the stated value on the specified starting state.
5. The finite-sequence argument supplies the reach of the conclusion.
6. To prove impossibility by this invariant, show that the target value occurs at none of the allowed starts (§4.4). To establish reachability, give a sequence or a sufficient theorem.
7. A failed invariant search retains the family and scope searched.
8. Changes to initial data, target, transformations or arithmetic reopen the corresponding calculation.

Recognition can begin with one rule and a useful candidate expression. Assurance of a general consequence examines the preservation and sequence argument on which that consequence depends.

### MATH.11:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| Assuming an ordinary total is preserved by an exchange with unequal counts | Derive weights from the contribution of each rule. |
| Checking only one branch of a construction | Include every allowed branch in the preservation equations. |
| Inferring reachability from equal invariant values | Supply a sequence or a theorem that also resolves enabling and ordering conditions. |
| Calling a constant-only coefficient result proof that no invariant exists | Retain the exhausted family; change expressions or arithmetic when useful. |
| Treating a polynomial identity search as complete for a restricted reachable set | Check preservation on the stated set using a description of its allowed steps. |
| Using a mathematical identity after changing update order or arithmetic | Substitute the implemented rule and recalculate the affected relation. |

### MATH.11:9 - Consequences

A small equation system can replace an unbounded search for an impossible construction. The resulting relation can also derive an output formula or narrow the next construction to candidates consistent with it.

The method's cost depends on the chosen expressions and substitutions. Weighted totals are often inexpensive; polynomial expansion can grow quickly. When an invariant leaves the consequential question open, a constructive path or a different mathematical method may be the better next move.

### MATH.11:10 - Architectural Rationale

The preservation question is local to a transformation, while the useful conclusion concerns any finite composition of transformations. The sequence argument joins those scales. Deriving the expression from the rules supplies the missing step in the advice to “find an invariant.”

Unknown coefficients turn a family of guesses into equations. Weighted counts expose exchange ratios; polynomial terms expose accumulation; residues retain divisibility information. The examples use different arithmetic but the same question: what function stays unchanged, and what does that prevent or determine?

An invariant usually compresses the state. Equality of its values can forget irreversible directions or unavailable inputs, as the exchange example shows. To prove reachability, supply an allowed sequence or a theorem that ensures one exists. Conversely, different values can close an impossibility question without reconstructing every sequence.

These are mathematical constructions even when their states represent programs, resource transformations or physical models. Their interpretation and use in another subject need the correspondence and premises of that subject. Mathematical construction, subject interpretation and implementation can be divided among contributors while preserving those dependencies.

### MATH.11:11 - SoTA-Echoing

For deriving a condition valid after arbitrarily many steps, **adopt** the induction-based Invariant Principle in Lehman, Leighton and Meyer's *Mathematics for Computer Science*, §5.4.3. Compared with inspecting more executions, :4.4 uses one preservation proof to cover every finite sequence. This pattern constructs an invariant function; the book's principle also covers broader preserved predicates. Stop when the resulting relation answers the question, and reopen if an allowed transition changes. [MIT text](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).

For constructing polynomial expressions from update rules, **adapt** Bayarmagnai, Mohammadi and Prébet's *Algebraic and Algorithmic Methods for Computing Polynomial Loop Invariants*, §5, Corollary 5.4 and Algorithm 6. The adopted move substitutes an expression with unknown coefficients and solves the resulting linear equations. It improves on unstructured guessing in :4.2-:4.3 and the sum construction in :5.2. The source's stronger algorithms distinguish invariant form, initial-value conditions and search space. Here the polynomial-identity construction has its stated scope; a restricted reachable-set question can require a different method. Reopen when a richer family or specialized algorithm obtains a more useful relation at acceptable cost. [Extended paper](https://arxiv.org/html/2412.14043v2).

For count transformations, **adapt** the conserved linear expression described by Gopalkrishnan in *Autocatalysis in Reaction Networks*. The weighted-exchange derivation in :5.1 makes such a quantity available instead of assuming an unweighted total. Equal values still require a reachability construction. To apply a chemical-network result, check its premises for the modeled network, including the counted kinds and permitted reactions. A changed exchange rule reopens the weight equations. [Author's account](https://johncarlosbaez.wordpress.com/2013/10/11/autocatalysis-in-reaction-networks/).

The three worked constructions and their changed conditions are derived here.

### MATH.11:12 - Relations

- **MATH.1** constructs permitted paths and retains intermediate state; **MATH.4** constructs witnesses by induction. This pattern constructs a preserved function and uses induction to obtain its consequence.
- **MATH.2** forms identifications under retained operations. Equal invariant values give a possible identification, whose adequacy for another operation remains a separate question.
- **MATH.5** extends a supplied generator assignment through composites. This method instead solves for an assignment that transformations preserve.
- **MATH.7** transports an expression with its structure through a bijection. **MATH.8** generates solution orbits; an invariant can rule out membership but need not distinguish all orbits.
- **B.5.RA** recovers the resulting argument; **B.5.RR** revises its affected dependencies; **B.5.QD** develops the next question from its obstruction or formula.
- **C.29** connects the mathematical result to another subject. **C.11.DUA** helps decide whether a larger invariant search would change the next useful action.

### MATH.11:End
