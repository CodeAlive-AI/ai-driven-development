## NOT.4 - Construct Transformations of Expressions That Preserve Their Use

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### NOT.4:1 - Problem frame

**Use this when** an expression is difficult to read, derive from or change, and you need a rule for turning it into a more useful expression without losing the consequence on which the work relies. Examples include naming a repeated construction, exposing a hidden intermediate step, regrouping a diagram, or replacing a long sequence by an expandable abbreviation.

Start with the reader operation the transformation must support. Construct the manipulation from the expression’s formation and interpretation rules. State where it applies and establish what it preserves. Deliver the rule when this settles the commission. Where the reader needs a particular transformed expression, produce it under those conditions. The inquiry can also establish why the proposed transformation fails.

The reader needs the notation's interpretation and the subject laws used in the manipulation. NOT.2 supplies grouping and reference rules; NOT.3 supplies interpretation and reading operations. Elementary arithmetic and ordered sequences suffice for the worked cases. More specialized laws can be supplied by a collaborator.

Apply an existing transformation directly when its rule and conditions already answer the question. Use this method when that rule must be constructed, extended or repaired. A change of notation calls for NOT.5's translation and recovery work. Constructing an effective interpreter or compiler calls for CMP.12. Choosing a different physical process or working method requires the corresponding subject methods as well as a way to express the change.

### NOT.4:2 - Problem

How can a notation provide useful transformations whose applicability and preserved consequences remain understandable when the expression or its context changes?

A visually simpler expression can hide a necessary distinction. Reusing a name can bind an occurrence that previously referred elsewhere; combining repeated signs can combine two actions that were meant to occur separately. A valid equality may hold only under a local assumption. Without those conditions, a transformation can preserve one displayed answer while changing the work it is supposed to support.

### NOT.4:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Easier use and retained distinctions | A compact or regular expression can discard information needed by another operation. |
| Local manipulation and surrounding context | Replacing a part must respect the names, connections and assumptions supplied by its surroundings. |
| One useful result and a reusable rule | A successful instance supports that instance; a rule for a family needs an argument covering that family. |
| More alternatives and search cost | Keeping several equivalent forms can enable a later move while increasing the work of finding and comparing them. |
| Meaning and execution | Equal mathematical values can come from computations or actions with different effects and costs. |

### NOT.4:4 - Solution

**Choose the use to preserve → construct the manipulation → establish its conditions and consequences → supply the justified rule or the transformed expression the reader needs.**

#### NOT.4:4.1 - Choose the operation and the observations to preserve

Identify the expression, its interpretation and the next operation that should become easier. The aim may be to see a shared construction, carry out an inference, change one definition, or recover a step in a sequence. A shorter expression is useful only insofar as it helps such work.

What does the next user have to recover or do? Distinguish obtaining a value from recovering how it was obtained. If someone must change a shared part later, preserve which occurrences depend on that part even when the current values agree.

If the expression directs work, check what will actually happen. Reusing the result of an operation can suppress another occurrence of that work. Compare the inputs, observations and effects required on each occasion (§5.1). CMP.12 develops the corresponding question for execution. For a purely mathematical reading, equality of values under the stated interpretation may suffice.

#### NOT.4:4.2 - Build a rule from the structure causing the difficulty

Follow the reading or edit to the first point of difficulty. Try supplying the disputed grouping, reference or intermediate inference separately. If the reader still lacks an input or a way to use it, return to NOT.3 before attributing the difficulty to the expression. Propose a manipulation using the available constructors and interpretation laws. For repeated subexpressions, try a named definition and references to it. For a long regular sequence, try an abbreviation with a defined expansion. To expose an inference, try expanding a definition or introducing an intermediate expression justified by a subject law.

Describe the matched form and its replacement, including which parts may vary. Preserve the surrounding expression and the connections through which it uses the replaced part. A diagram rule needs the relevant input and output places, not only similar-looking boxes. NOT.2 supplies those structural distinctions.

Where can you define a repeated expression once? Trace each input to its binding at each use. Choose a scope that reaches those uses and a place where the definition gets the right inputs each time it is evaluated. If a local input varies, you can keep the definition within that input’s scope so the value is computed afresh there. To move the definition outside, pass the input at each use if the notation allows it. To avoid capturing a reference, choose a fresh name or rename a conflicting declaration together with just the occurrences it binds. Check separately which evaluations can share a result (§5.1).

For a growing rule family, construct several candidates and reuse previously established laws. Automatic enumeration or an AI proposal can help generate candidates. For each rule you use, establish why it holds under the interpretation or use a derivation from established rules. The search and validation algorithms belong to the applicable computational methods; this method determines the notation operation they must realize.

#### NOT.4:4.3 - Establish where replacement preserves the needed consequence

Interpret the matched form and the replacement under the same allowed inputs and context. Follow the meaning of their parts and composition far enough to obtain the required agreement. Use a known law where its premises hold; derive the missing law when that is the unresolved mathematical contribution. MATH.17 and MATH.18 supply operations-on-operations and interpretation reasoning.

Where did you establish each condition of the rule? At each occurrence check what the names refer to, whether both operations are defined and which connections must retain their order. If a condition follows from taking a branch, use it only where that branch is known to hold (§§5.1, 5.3–5.4).

**May I replace this part here?** Start with the use of the whole expression. Follow it inwards. Which values, references, effects and conditions does each enclosing operation need from its parts? Work back out. Show that the replacement supplies what the immediate operation needs, so its result still meets the next demand. Repeat to the outside. A difference hidden by this particular enclosure can be harmless here. A reusable rule needs the argument for every enclosure it admits.

For a shared part, follow all its uses together. Replacing two reads by one can change their relation even when either read alone gives an admissible value. For a loop, show that the needed agreement holds at entry, survives each pass and supports the same required exits and effects. Include termination when the work depends on it.

**May I leave a repeated correction until the end?** Compare correcting before every step and once at the end with correcting only at the end. Take a correction `N` that can be made whenever proposed and leaves a corrected record unchanged. Give both runs the same finite sequence of instructions. Each step `f` includes its inputs and has a definite outcome on a given record. We require the same availability of each step and the same final corrected record. For now, nobody uses an intermediate display or depends on a separate effect.

Start from the admitted records. Include the records reachable by the steps and corrections, continuing from the new records too. For every such `x` and every proposed `f`, check that the step is permitted and feasible on `x` exactly when it is on `N(x)`. If the user must distinguish a refusal from a practical obstacle, compare those verdicts separately. Wherever the step is available require

`N(f(x)) = N(f(N(x)))`.

If we may start at any of these records, try any instruction and stop after one step, the comparison itself proves necessity. For sufficiency consider any two records with the same corrected form. Both agree with that form on step availability. After the same available step their results correct to the result of acting on that form and correcting again. Inserting the correction itself leaves the agreement intact. Repeating the argument proves it for any finite sequence. We can even omit some intermediate corrections and keep others (§5.5).

**What if only certain sequences occur?** A failing test outside the promised work need not matter. Start both runs at each admitted start. Advance the records together through each permitted next instruction, correcting at the proposed places in one run. Compare the required verdicts on the way and the corrected records at every possible finish. Carry each reachable pair forward with its remaining instructions. A difference at a compulsory intermediate step may disappear before the first permitted finish.

If a participant chooses the next operation, include the observations and alternatives they need at that point. Can they still recognise the choice, act in time and obtain the required effects? Follow every choice the work leaves open (§5.5, NOT.8 §4.4). To design a different operation on a summary, use NOT.5 §4.4.

For a single bounded use, a direct derivation can suffice. For every expression in a family, establish the corresponding general argument. A separating case can refute the proposed rule; agreement on examples alone establishes a family-wide law only if the examples cover the family. Choose additional checking when uncertainty about the rule can change its permitted use.

#### NOT.4:4.4 - Construct and use the transformed expression

For a commission to construct a transformation rule, establish what may be replaced and why the replacement preserves the required consequence in every admitted context. To deliver a transformed expression, match the rule to the selected expression, instantiate its varying parts, satisfy its side conditions and reconnect the replacement to its surroundings. Carry out the reading or edit as well when it is part of the commission.

For a claim about the work saved, compare the relevant operations before and after. A named definition can remove repeated edits while adding reference-following. An expanded derivation can be longer while making a missing inference accessible. If only the combination supports all the required operations, keep both forms and make the connections usable through the intended changes (NOT.6). If one form suffices, compare the gain from the second with the cost of adopting it, switching between forms and maintaining their correspondence ([NOT.1 §4.5](10-not-1---choose-the-distinctions-and-operations-a-notation-mu.md#not145---compare-the-work-enabled-and-the-work-displaced)).

If the new form loses information needed to continue, restore that information or narrow the claim to the uses it still supports. Retaining a link to a derivation or an expandable definition can be enough.

#### NOT.4:4.5 - Challenge the condition most likely to fail in reuse

If reuse is intended, vary a binding, assumption, input class or observation that might affect the result. Derive what the rule still preserves and where its grounds cease to apply (§§5.1, 5.3). A derivation that covers the promised range can settle the question directly.

**How much must I keep between steps?** Suppose the records and possible instructions form finite sets. The record and instruction determine availability, any required verdict and output, and the successor for each available step. The record must suffice on its own for any finite continuation. Group records by the corrected result due if we stop now. For each instruction split a group if its members give different required verdicts, differ in availability or lead on success to different groups. Split also when a step must return different outputs, even if the successor records belong to the same group. Repeat with the finer groups until none splits. Only finitely many splits are possible. To apply this test to a finite part of a larger record, check that the part, the instruction and any other inputs you retain determine the required responses, the next value of the part and any updates the rest of the record needs (§5.5).

Each separation has a witness. Stop now, try one instruction, or follow that instruction by the test that already distinguished the successor groups. Thus no two surviving groups can share a mark for this task. Conversely, a group determines the report, the required verdicts and outputs and the next group for each available step. Keep one mark per group if the user can assign and update it in time. With other evidence or a narrower choice of continuations fewer marks may do (§5.5, NOT.5 §§4.4–4.5).

If a transformation is to run automatically, give CMP.12 the admitted expression structures, matching and replacement rules, and observations to preserve. An algorithm for repeatedly applying rules also needs a search strategy and a stopping condition. The availability of several valid rewrites does not imply that applying them in arbitrary order terminates or finds the most useful form.

#### NOT.4:4.6 - Retain a useful rule or a useful set of forms

Keep the rule, the conditions that matter to its use and a recoverable reason for the preserved consequence. A short explanation beside a simple rule is enough when no larger account is needed. Reopen the affected rule when its interpretation, allowed context or required observation changes.

For a commission to apply the rule to one expression, an adequate transformed expression can complete the work. When committing to one form repeatedly blocks other useful transformations, retain alternatives and defer the choice. Equality saturation is one computational way to represent many equivalent forms and select from them. It requires a suitable expression theory, valid rules, a selection criterion and resource limits. If parts perform actions, follow the effects through the selected expression. Two attractive parts may require opposite orders for the very same actions. For a finite combination, list all the actions, identifying occurrences shared by several parts. Combine the ordering constraints from all the parts. Choose an occurrence with no remaining predecessor, put it next in the sequence and remove it from consideration. Repeat until you finish or no choice is possible. A cycle rules out that combination. Alternatively, restrict the search to transformations known to preserve the required order. In either case check timing and resources where they matter. If one ordering fails, other permitted orderings may still work.

Compare retained forms by the work they support, using NOT.1's comparison and NOT.7's redesign where needed.

### NOT.4:5 - Archetypal Grounding

#### NOT.4:5.1 - Name a repeated construction without capturing another input

A reader wants to see and change the repeated construction in `(x + 1) * (x + 1)`. The expression denotes ordinary integer arithmetic with a fixed input x. Introduce a local definition: `let v = x + 1 in v * v`. Here `let` gives v the value of its defining expression within the following body.

At x = 3 the original expression gives `4 * 4 = 16`. The new one first obtains v = 4 and then the same result. For any integer x, substituting v's definition recovers the original expression. To change the repeated construction to x + 2, change the one definition. At x = 3 the new value is 25. Expansion shows that both occurrences received the change.

**What if the input changes within the expression?** Sum `(x + 1) * (x + 1)` for x = 1 and x = 2. One local definition suffices, as in `sum(x, 1, 2, let v = x + 1 in v * v)` (NOT.2 §5.1). The two terms use v = 2 and v = 3, giving 13 in all. Outside the sum, x would lose its local binding. If functions are available, you can instead define `f(t) = t + 1` outside and use `f(x) * f(x)` inside. The calls share a definition. Each still receives the x of its own term. Changing + 1 to + 2 in either definition changes the sum to 25.

Now use a larger expression `u + (x + 1) * (x + 1)` with external inputs u = 10 and x = 3. Introducing `let u = x + 1 in u + u * u` is wrong: it turns the external u into a local reference and produces 20 instead of 26. A fresh v gives `let v = x + 1 in u + v * v`, which produces 26. The repair changes the binding choice, not the arithmetic law.

Now replace each occurrence of the whole factor `x + 1` by a fresh sensor read. Two reads may return 4 and 5, whose product is 20. Reusing the first value twice gives 16. Sharing a value preserves the arithmetic result when the input is fixed. To consolidate observations, establish that the intended use permits it.

#### NOT.4:5.2 - Compress a sequence while preserving its order

A notation describes ordered cues A and B. The sequence `A; B; A; B` is to be shortened without changing the order of cues. Define `repeat 2 { E }` to expand into two copies of the entire finite sequence E, preserving its order. Then:

```text
A; B; A; B  ->  repeat 2 { A; B }
```

Expansion returns A, B, A, B. The third cue remains A. A reader changing B in every repeated unit can now change it once in the repeated body. If only the final B must change to C, expand or separate that occurrence: `A; B; A; C`. The earlier abbreviation no longer expresses the intended two identical units.

The tempting form `repeat 2 { A }; repeat 2 { B }` expands to A, A, B, B. It preserves counts but changes the third cue to B. Counts are insufficient for the selected ordered reading. No rule for exchanging cues was supplied.

This notation states cue order. If intervals, accents or bodily actions distinguish the repetitions, retain those distinctions in E or choose a different abbreviation. The order-preservation result alone supplies no claim about those further observations.

#### NOT.4:5.3 - Keep a cancellation inside the condition that permits it

For real x, consider `if x != 0 then x/x else 0`. Only the selected branch is evaluated. Within the first branch, division is defined and the quotient is 1, so the expression can become `if x != 0 then 1 else 0`.

At x = 2 both expressions return 1. At x = 0 both return 0 without evaluating the quotient. More generally, the two branches cover all real inputs and give the same result in each. Replacing the whole expression by 1 would fail at zero. Replacing an unrelated occurrence of x/x outside that guarded branch would also need its own domain condition. The useful transformation follows the local assumption through its scope. This is the scope test in §4.3.

#### NOT.4:5.4 - Reconnect an ordered pair after removing two swaps

A diagram carries an ordered pair of integer values on two wires: port 1 carries a and port 2 carries b. A swap exchanges the two values. Its output is (b, a); a second swap restores (a, b). Replace the two swaps by straight connections preserving port numbers. This argument holds for every integer pair.

The enclosing operation subtracts port 2 from port 1. In compact diagram notation:

```text
(1:a, 2:b) -> swap -> swap -> subtract(1, 2)
(1:a, 2:b) -> straight     -> subtract(1, 2)
```

Both forms return a - b. The replacement makes the source of each subtraction input directly traceable. If the replacement's outgoing wires are accidentally crossed, the enclosing operation instead receives (b, a) and returns b - a. Inputs (5, 2) then give -3 instead of 3; inputs (2, 5) give 3 instead of -3. Retaining two ports without retaining their correspondence loses the required use.

The diagram describes pure value operations, and the enclosing operation consumes only the ordered pair. That interpretation justifies this replacement in its context. Physical wire length or signal delay would be additional observations requiring a different preservation argument.

#### NOT.4:5.5 - Decide when to discard part of a duration

A machine log keeps elapsed minutes. The report calls for the number of whole hours in the total. Correction rounds the accumulated duration down to a whole hour. When every addition is a whole number of hours, each increases the corrected total by exactly that number. By §4.3 the clerk can round before each addition or only at the end. If the clerk must also decide at each handover whether fewer than ten minutes remain to the next full hour, a display of whole hours cannot distinguish 45 minutes from 55. Keep the minutes available at handover even though the report can wait.

Now allow additions of fifteen minutes. Starting from 50 minutes and adding 15 gives one whole hour. Rounding before the addition gives zero. The single step refutes the earlier permission. If the order were to count whole hours in each session separately, the clerk could start at zero and add the whole hours of each session. Two half-hour sessions would contribute zero, while the total-duration report would show one hour.

What must the clerk carry forward if the log may start at any whole minute and the clerk may add any number of fifteen-minute periods, one at a time? Keep the complete hours and the number of complete quarters in the remaining minutes. Each addition advances that count by one, carrying an hour after four. The leftover minutes stay below fifteen and never change that carry. For the same hour count, any two different quarter counts can be distinguished. Add just enough quarters to bring the larger to the next hour. The smaller still falls short. All four quarter counts can occur for any given whole-hour total, so four marks in addition to that total suffice and fewer cannot work without further information. The argument in §4.5 applies to the finite set of remainders when the step must also report each carry. Each carry updates the whole-hour total separately. The same record would be insufficient for a request to sound an alarm at the exact minute the next hour is reached. Starting at 45 or 50 minutes gives the same mark but leaves 15 or 10 minutes to go.

### NOT.4:6 - Bias-Annotation

A familiar algebraic identity can be applied under a different interpretation without notice. Integer or real arithmetic, finite machine arithmetic and effectful actions can admit different replacements. Recover the interpretation that the expression uses before transferring a rule.

The preference for a short final expression can hide the operation a learner or collaborator needs to recover. Retain an expandable or explanatory form when it enables that work. Conversely, keep a fluent compact form when repeated expansion only adds effort to an already understood operation.

### NOT.4:7 - Conformance Checklist

When the proposed transformation needs checking, examine the questions that bear on its intended use.

- Is the reading or edit to improve stated, together with the consequence to preserve?
- Can the matched structure, replacement and their connection to the surrounding expression be recovered?
- Do references, local assumptions and side conditions remain valid at each place where the rule is used?
- Does the preservation argument cover the stated family, or is the conclusion limited to the instances examined?
- For a commissioned expression or edit, does the result support its intended use? For a reusable rule, do its construction and grounds cover the expressions and contexts in which it may be applied?

- If a repeated correction is deferred, what makes the same next steps possible and preserves the final result? Who needed an earlier observation? If information is retained between steps, what determines its next value? Which continuations actually require it?
- If a condition essential to reuse is changed, what restricts the rule or still justifies the result? A boundary case or a derivation under the stated conditions can establish the answer.
- Can the work stop with this result, or does a stated further use justify retaining or searching additional forms?

### NOT.4:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| Choosing a fresh-looking spelling without checking its scope | Trace each occurrence to its binding before and after the change. Rename the declaration and only what it binds. Keep outside references free of capture (§4.2, §5.1). |
| Sharing repeated signs that denote distinct actions | Retain the distinct executions or observations unless their consolidation preserves the needed behavior. |
| Keeping counts while changing order | Expand the sequence rule and inspect the ordered result; :5.2 separates these observations. |
| Promoting a branch-local equality to a global rule | Carry the assumption to each permitted use, as in guarded cancellation. |
| Treating one equality check as a rule for every context | Establish the context-sensitive argument, or keep the conclusion at the checked scope. |
| Applying transformations indefinitely because each is valid | Choose the needed form or use a bounded search with a stopping and selection rule. |

### NOT.4:9 - Consequences

The notation gains a usable way to derive, expose or change expressions. A reader can apply the rule, recognize a failed condition and preserve a useful earlier form when the new one supports different work.

Constructing the rule costs interpretation and sometimes a mathematical argument. More forms can improve choice while making reading, search and maintenance harder. Preserving one consequence leaves other observations to their own conditions; widening use can therefore require retaining additional structure.

### NOT.4:10 - Architectural Rationale

Transformation rules are operations on expressions with an interpretation. Their useful content includes both the replacement and the conditions under which it preserves the relevant consequence.

Mathematical construction and computational realization supply different contributions. MATH.17 and MATH.18 establish laws for the transformed operations and interpretations; CMP.12 makes a translation or evaluator effective. The present method constructs a notation-level manipulation for an intended reading or edit. It can be used manually, in an editor or in an automated transformation.

The retained observation determines the strength of the rule. Identifying expressions by the same value can discard a derivation, evaluation order or history that another use needs. Selecting that equivalence and respecting it in surrounding constructions makes the limitation explicit. A richer needed result calls for a richer interpretation or another retained form.

### NOT.4:11 - SoTA-Echoing

| Source and contribution | Adoption and limit |
| --- | --- |
| Piedeleu and Zanasi, [An Introduction to String Diagrams for Computer Scientists](https://arxiv.org/abs/2305.08768), §§2 and 6.1 | Adopt rewriting relative to declared structural laws and matching that respects the expression's boundaries. Their graphical rewriting constructions concern specified categorical structures; an arbitrary diagram does not inherit those equations. |
| Willsey and colleagues, [egg: Fast and Extensible Equality Saturation](https://arxiv.org/abs/2004.03082), POPL 2021, §§2.2, 4 and 5 | Use the distinction between committing to one rewrite and retaining equivalent forms for later selection. Conditional rules and binding analysis show why syntax matching alone can be insufficient. An e-graph relies on supplied valid equations; its compact storage does not establish those equations or guarantee affordable saturation. |
| Hou, Laddad and Hellerstein, [Towards Relational Contextual Equality Saturation](https://arxiv.org/abs/2507.11897), 2025 work in progress, §§1–3 | Retain the distinction between context-local and general equality in :4.3. The proposed contextual reasoning still has implementation and cost questions; it supplies no completed general engine here. In §5.3 cancel only where the guard ensures that the divisor is nonzero. |
| Pal and colleagues, [Equality saturation theory exploration à la carte](https://arxiv.org/abs/2609.14527), 2026 extended preprint, §6.3.1 and §8 | Rule generation can combine guided search and LLM proposals with separate validity checks and derivability from prior rules. The study remains domain-specific; its discussion leaves conditional rule inference partly open. Plausibility alone does not establish the soundness of a generated rule system. |
| Flatt and colleagues, [Efficient Extraction for Effectful E-Graphs](https://arxiv.org/pdf/2609.31887#page=2), 2026 preprint, §1 | Their extraction method distinguishes alternatives by the sequences of effects leading to their parts. In §4.6 check that one order works for the whole selection. The algorithm relies on its representation of effects and makes a greedy cost choice. It gives no general cheapest ordering for an arbitrary diagram. |

**Choice of method.** Prefer a directed, justified manipulation when one known operation needs a better expression. An automated search that retains many forms becomes useful when early commitment repeatedly prevents later improvements and the expression theory admits such search. Equality saturation addresses that alternative. Its cost and supplied validity conditions still matter; the current [egglog scheduling tutorial](https://egraphs-good.github.io/egglog-tutorial/04-scheduling.html) shows why deriving a needed condition before expanding alternatives can avoid wasted work. Reopen the choice when the number of interacting rules or repeated uses makes the small direct route inadequate.

Before rewriting, check which bindings, order, branch assumptions and port connections the surrounding expression uses.

**When to correct (§§4.3, 4.5, 5.5).** Checking the present value alone misses distinctions a later operation can expose. We adapt the one-step completeness equation of Giacobazzi, Ranzato and Scozzari, [Making Abstract Interpretations Complete](https://www.math.unipd.it/~ranzato/papers/jacm00.pdf#page=14), Definition 3.2(i). They use closure operators on complete lattices and can use different ones on input and output. Here a step acts on a record we can correct again, so we use the same correction on both sides. The direct argument for finite continuations needs a repeatable correction that leaves its results fixed. It includes feasibility and separates final agreement from decisions along the way. Splitting groups takes extra work but can tell us exactly what to retain when early correction fails. Reconsider that expense when the permitted operations, intermediate observations or available records change.

### NOT.4:12 - Relations

| Pattern | Contribution to the working method |
| --- | --- |
| NOT.1 | Supplies the operation to improve and the comparison of work enabled and displaced. |
| NOT.2/.3 | Supply expression structure, binding, interpretation and reading operations. |
| MATH.17/.18 | Construct operations on operations and establish the interpretation or composition laws used by a transformation. |
| CMP.12 | Constructs an effective interpreter or translation and relates source and target execution where automation is needed. |
| C.2.8 | Characterizes what a prepared reader can recover from the transformed expression; a formal equality alone does not establish reader accessibility. |
| NOT.5/.6 | Develop translation between schemes and coordination of retained complementary representations. |
| NOT.7/.8 | Develop reader-operation redesign and temporal or embodied notation where those are the affected demands. |

### NOT.4:End
