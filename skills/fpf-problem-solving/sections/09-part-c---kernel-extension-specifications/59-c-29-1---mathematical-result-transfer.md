## C.29.1 - Mathematical Result Transfer

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.29.1:1 - Problem frame

**Use this when** you have two mathematical accounts of a working situation, or a proposed change of representation, and want to carry a result from one to the other. The difficulty is whether the correspondence preserves the operation, distinction or condition on which that result depends. For example, can you tell from a stock total whether you can reserve an item? Can you calculate a route’s cost from its summary? Would a change of coordinates simplify a coupled calculation while preserving the result?

Mathematical Lens Use, C.29, covers choosing a mathematical account and returning its consequence to a working question. Within that broader use, this pattern develops transfer of a mathematical result: construct the correspondence, compare the relevant operations, and obtain a consequence that survives the change. The work is to establish when a result obtained in one account can serve as an answer or premise in the other.

**What changes in practice.** Identify what the inputs to a familiar formula represent and check whether its conclusion still holds after the change. A first useful result can be an equality, a sufficient bound or two allowed cases that look the same in the new account yet give different answers. To answer the original question in both cases, you have to tell them apart. How much more would you need to know? A single comparison may suffice. You may also be able to answer a narrower question with the information you have.

For example, suppose there is one item on hand. Can you reserve it? That depends on whether someone has already reserved it. The stock total is one in either case. With any number of items on hand, you can tell whether you may reserve one more by comparing the quantity reserved with the total. If you keep just the total and the yes or no, can you update the answer as reservations come in? Section 5.1 shows how to tell when you need to know how many items remain available.

**Ordinary non-use boundary.** Use a familiar result directly when the correspondence and its conditions are already established for the present use. A symbol rename or conversion under an established notation rule normally needs only A.6.3.RT. If the mathematical object or result is still missing, construct it in the relevant mathematical practice; C.29 helps choose the account and B.5 helps organize the missing reasoning. Transfer cannot provide an absent theorem by itself. If the mathematical relation is established but its physical interpretation or execution remains unresolved, use B.5.MPC to connect those contributions.

Be able to identify what the source quantities mean and follow the operation being transferred, or obtain its explanation from a suitable mathematical contributor. The worked cases explain their elementary constructions.

Start with the proof, calculation, model, summary or proposed mapping you have. You can use it directly without repeating the choice of lens or filling in a full lens card.

### C.29.1:2 - Problem

A useful change of representation alters which distinctions are visible and which operations are easy. That is also why it can alter an answer.

Agreement on object names or on a few numerical examples does not establish agreement of operations. An update can change the source while leaving a proposed summary unchanged. A summary can combine histories that permit different next steps. A transformed equation can be correct on represented inputs but be applied to other inputs that have no source counterpart. Even an exact change of coordinates can be followed by a lossy projection that no longer answers the original question.

To reuse the result, the practitioner constructs the correspondence, recovers the result's dependencies, and compares the operations in the direction of use. When exact transfer fails, the same work should reveal whether an added distinction, a smaller domain or a weaker conclusion is sufficient.

The central question is: **what can be concluded in the receiving account, and returned to the working question, from the correspondence that has been established?**

### C.29.1:3 - Forces

| Force | Working tension |
|---|---|
| Easier calculation vs retained distinctions | A smaller representation may make calculation possible while removing the variable or history needed by the answer. |
| Reuse vs reconstruction | Reusing a proof saves work, but only its applicable assumptions and preserved steps support the transferred conclusion. |
| Forward consequence vs returned action | Every source action may have a receiving representation while some receiving actions have no source realization. |
| Exactness vs useful approximation | Equality is convenient; a justified bound may answer the question with less retained information. |
| Local comparison vs extended use | One update can agree while later composition fails because the summary omits a condition for the next operation. |
| General method vs subject knowledge | The transfer comparison recurs across mathematics and applications; the algebra, order, geometry or physical law still comes from its subject. |
| Recoverable reasoning vs recording cost | Another user needs the correspondence and qualifications that affect the result, but a short derivation often carries them without a separate form. |

### C.29.1:4 - Solution

**Recover the intended conclusion and its source → construct the correspondence → compare the relevant operations and their conditions → determine what merged cases can still answer → derive the exact or bounded consequence → return it, or repair the lost connection.**

The arrows show dependencies. An existing map or proof can supply several steps. A counterexample can send the work back to the choice of representation. A sufficient bound can end the inquiry before an exact answer is constructed.

#### C.29.1:4.1 - Recover the result and the direction in which it will be used

Start with the receiving question. Say what is to be determined and what difference the answer makes: whether another reservation is allowed, the cost of a chosen route, the least possible route cost, or a temperature bound at a specified time. These questions can concern the same objects and require different retained information.

Recover the source result together with the ingredients that produced it:

- the allowed inputs and the meaning of their quantities;
- the operations or relations used in the inference;
- the premises and operation conditions on which the conclusion depends.

Use an existing derivation when these ingredients are available. If an explanation gives only a final formula, recover the missing construction or argument through B.5:4.2 and B.5:4.3. The transfer comparison begins once the required source step is clear enough to reproduce.

Then name the direction of use. There are several common possibilities.

| Intended use | Correspondence to establish |
|---|---|
| Represent a source result in another account | Source inputs and steps have receiving counterparts, with the needed conclusion preserved. |
| Calculate in another account and answer about a source input | The receiving calculation, applied to that input's representation, returns the sought source quantity or a justified bound on it. |
| Choose a receiving solution and carry it back as an action | The selected receiving solution has an allowed source counterpart, and the returned counterpart has the claimed properties. |
| Transfer a theorem to an entire receiving domain | The theorem's premises and inference steps survive, and the domain claimed in the conclusion is covered. |

The last two uses are stronger than mapping source cases forward. Keeping the direction explicit prevents an answer about a relaxed problem from becoming an unsupported action recommendation.

#### C.29.1:4.2 - Construct the correspondence from the required distinctions

Choose a source domain X and a receiving domain Y. Construct a map F from the allowed source cases to their receiving representations. Explain its action in the working terms before relying on its notation: F(n,r) = n − r retains available stock and forgets the separate totals; a route endpoint summary forgets which route was taken.

A correspondence can use several maps. An operation may take one kind of input and return another, so its input map and output map can differ. For an operation with several inputs, establish which tuples are allowed in the source. If inputs describe constituents of one whole, ask what makes them parts of the same admissible arrangement. Map those combinations into the receiving account. Taking all combinations of the separate summaries can introduce arrangements with no source counterpart. A guarantee proved on this larger set holds on the represented subset when the property carries back. To return a feasible arrangement, recover one compatible source combination with the required properties. Where the intended account relates one case to several possible representations, use that relation explicitly. Selecting one representation for each source case defines another construction; establish that the selection supports the intended conclusion.

Construct the correspondence by asking what the receiving question needs. Identify a candidate variable, relation or operation that carries that information. Compute its value on source cases. Determine which cases it combines. Try to express the receiving operation using only what remains. If an omitted quantity still appears in the expression, see whether it cancels. If changing it can change the result while the summary stays the same, find which cases you need to distinguish (§4.4). You may be able to retain a comparison or a difference in place of the quantity itself.

For a change of coordinates, construct the inverse when the receiver needs the complete source state. For a summary, identify the source cases compatible with each receiving value. It can give the exact answer to one question while leaving other properties open. Moving from a part to its whole changes what the account describes. To compare levels of abstraction of models, fix the question and interpretation and compare the possibilities each model admits for it (B.5.MR). For the transfer of a particular conclusion, establish the direction and the property it uses.

Keep the domain visible. A division requires a nonzero denominator; a square-root substitution may impose a sign choice; a route may exist only for certain endpoints or histories. A map justified on one part of X supports conclusions on that part. A receiving value outside F(X), the set of represented source cases, needs a further argument before it is used as a source possibility.

The first result of this step is a usable correspondence with an explained meaning. It may be a formula, a small table, a diagram, or an already defined mathematical map. Its form follows the work.

#### C.29.1:4.3 - Compare performing and representing in both orders

For a source operation U and a proposed receiving operation V, carry out two constructions on the same allowed input:

1. Perform U in the source account, then represent its output.
2. Represent the source input, then perform V in the receiving account.

With input map F and output map G, the exact comparison is:

~~~
G(U(x)) = V(F(x)).
~~~

Read this as an equality of the outcomes relevant to the question. The letters can denote numbers, states, paths or other mathematical objects. For a state update with the same representation before and after, G is F. Use different maps when input and output representations differ.

Derive the equality from the definitions or use an applicable preservation theorem. Numerical examples can discover an error or make the relation understandable. For a general claim, establish the comparison throughout its declared domain. Exhaustive enumeration can establish a claim about a specified finite domain when every permitted case has been included.

Also compare where each operation is available. For a forward representation of a source operation, every source step used by the claim has a defined receiving counterpart. If the receiving account is to decide whether a source step is allowed, its answer agrees with the source condition for the represented case. If a receiving action is to be returned to the source, construct an allowed source action with the required outcome.

An equality on inputs where both sides happen to be defined leaves those availability questions open. This matters in reservations and in routes with restricted continuations.

For a sequence of operations, follow the intermediate representations. If each step has the required correspondence and passes an allowed intermediate result to the next, composing the equalities transfers the sequence. If a later operation depends on a distinction discarded earlier, the stepwise construction exposes where the summary has become insufficient.

An invertible coordinate change offers a constructive route. Given F and its inverse, define the receiving update by V = F ∘ U ∘ F⁻¹ on the represented domain. This definition yields the commuting comparison there. If V was proposed independently, compare it with this expression. A bijection between states alone does not determine whether that proposed update agrees.

The same comparison can relate transformed inputs and outputs within one model. Set V = U, choose F for the input transformation and G for the output transformation: G(U(x)) = U(F(x)) means that transforming a result agrees with applying the operation to transformed inputs. This is equivariance. Invariance of a quantity q under F means q(F(x)) = q(x). To obtain another solution of the original fixed problem by such a transformation, establish that its defining data and conditions are preserved. When the data change, carry that change into the receiving problem.

Always name the transformation whose effect is being compared. Relabelling two components can preserve a quantity which the time update changes. To establish preservation during evolution, compare q(U(x)) with q(x) for that update.

##### C.29.1:4.3.1 - Can we filter before comparing alternatives?

A service may offer only alternatives that pass a test. Can you still identify **all the alternatives that pass and are undominated in the full set**? Ask what could disqualify one of the alternatives you see. Could discarding the failures remove every alternative that outranks a passing one?

Take a finite set S with a strict partial order of dominance. Let M(S) be the set of maximal members, those that no other member of S dominates. Keep all of them, even on different branches. Let P be the set of alternatives passing a fixed test. Use the same test outcomes and the same pairwise order in both computations. If a path through an omitted member established dominance, retain that comparison.

* Compare first, then filter. The answer is M(S) ∩ P.
* Filter first, then compare. The answer is M(S ∩ P).

The first set lies inside the second. Removing alternatives cannot give a surviving maximal member a new dominator. **For this set S, the answers agree exactly when each passing member dominated in S has at least one passing dominator in S.** A passing member with a passing dominator drops out either way. One dominated only by failures becomes an extra result when you filter first.

**When may we change the method for future sets?** Suppose each alternative keeps its test outcome and each pair keeps its order, including incomparability, in every subset. If passing always carries over from a member to every alternative that dominates it, the answers agree on every subset. Where every subset can occur, this condition is necessary too. Take just a passing member and a failing dominator. Only filtering first returns the passing member.

If only certain sets can occur, the pair alone may be impossible. If the test or dominance depends on the other alternatives present, removing them may change a verdict or undo that comparison. In either case establish the condition for S over the permitted sets, using the test outcomes and order for each set. Check that the service actually preserves the test outcomes and comparisons among the alternatives it returns.

For example, consider three revisions in a chain. Each supersedes all earlier ones. The first and third pass. The second fails. Both methods select the third today. At the earlier decision with just the first two revisions, filtering first would have retained the first. Comparing first would have left none after filtering.

**What must the service supply?** For the original question, even M(S ∩ P) suffices if it is complete and each entry tells you whether anything in S dominates it. Remove every entry so marked. The inclusion above proves that nothing required is missing.

**How much must the next developer be able to recover?** Hold the original set S and its order fixed. Suppose a stricter test retains only some of the former passers, and you can apply it to the old answer. If dominance is judged against all of S, apply the stricter test to the old answer M(S) ∩ P. No other alternative can enter that answer. A test that admits former failures can require going back for them.

If the developer needs the maximal members **among those still passing**, an earlier loser can return. Which groups could the new test retain? Suppose you know the former passers and can request the maximal members of any subset by naming that subset. The ability to answer every such request reveals the entire order on the former passers. Request any pair. A sole survivor dominates the other. Two survivors are incomparable. Conversely, knowing that order suffices to answer every such request. The developer may be able to reconstruct the comparisons from other records. For a narrower family of tests, use §4.4 to find which distinctions the answers actually require.

#### C.29.1:4.4 - Determine whether a merged representation defines the answer

Suppose the source question has answer q(x), and you want a receiving function g with:

~~~
q(x) = g(F(x)).
~~~

Such a g is well-defined on F(X) exactly when all allowed source cases having the same representation give the same answer:

~~~
F(x₁) = F(x₂)  implies  q(x₁) = q(x₂).
~~~

If g exists, both source answers equal g of the same receiving value. Conversely, if the source answer is the same for every case represented by y, define g(y) to be that common answer. Choosing another representative then changes nothing.

First try to express q in terms of the retained variables. If the unwanted variables disappear, the expression gives you g. Otherwise try to find two allowed cases with the same summary and different answers. One such pair rules out g. Ruling out all such pairs proves that g exists. A partial search that finds none leaves the question open.

**What extra information would suffice?** Take the cases that give the same summary. Sort them by their answers to the question. To recover q, you can leave all the cases in any one group together. Two cases in different groups have to be distinguishable, since giving the same answer for both would be wrong in at least one. For a yes or no question, even a long list of possible histories splits into at most two groups. What could you tell about the histories on one side that rules out all those on the other?

**How could you obtain that distinction?** If you still have the inputs, try computing the answer now and keeping it. If you have only traces of the original work, take two cases that still fit and would give different answers. Where do the cases differ? Who could have observed that difference or recorded a consequence of it? Try each possible finding. Which accounts of the work would it leave open? For a finding you already have, check that at least one account fits and that every account that fits gives the same answer. For a procedure that promises an answer every time, repeat the test for every finding that could occur, including a missing reading if that is possible.

**To choose what to record**, look for pairs you would still confuse. For each pair with the same summary and different answers, could the two cases also give you the same extra evidence? If so, revise what you collect or limit what you claim. If no such pair remains, all cases compatible with any one report agree on q. Two readings together can distinguish cases even if neither can do so alone. Compare the combinations that can actually occur. [SIE.5 §4.1.1](../../dpfs/engineering-dpf-suite/sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) shows how to do this with records of earlier work.

**What could I leave out because I will learn something later?** I can make one mark now. When I give an exact answer I will still have the mark and whatever report has reached me by then. I know which reports are possible with each observation. I cannot influence what I will receive. Count silence as a possible report if I might hear nothing. Suppose I have a finite table of what I can observe now, which report I might receive and what answer would be right in each case. The mark can depend only on what I see now. The mark does not affect the report or the answer.

1. Try keeping the entire observation. Can the same observation and report require different answers? If so, nothing I can mark from that observation alone will suffice.
2. Take two observations. Could the **same later report** accompany either and require different answers? If so, separate them now. Find all such pairs.
3. Give the observations marks that separate every such pair. To read back, take all rows compatible with the mark and the report. When you find a matching row, use its answer. If any two gave different answers, step 1 or 2 would have caught them. When no row fits, check the record and assumptions.

Suppose the full observation and the report suffice. Draw an edge between each pair of observations that need different marks. The marks form a **proper colouring** of this graph. Each valid rule for marking gives such a colouring and conversely. If you can assign marks freely, the smallest number you need is the graph's chromatic number. For a proposed limit, try assigning marks without putting the same one at the ends of an edge. If you get stuck, try revising earlier assignments. A successful assignment gives an upper bound on the number of marks needed. To prove a lower bound, rule out all smaller assignments. For instance, five observations with an edge between every pair need five distinct marks.

For a worked example with a later source note see [NOT.5:4.5](../../dpfs/foundational-thinking-dpf-suite/not/14-not-5---translate-between-notations-while-tracking-lost-dist.md#not545---repair-the-loss-needed-by-the-work). If your next action affects which report you get, try the comparison under each available action ([C.39:4.3.4.1](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394341---which-question-can-i-afford-to-leave-until-later)). If several answers are acceptable, take each possible combination of mark and report. Find an answer that works for all the rows that fit both. With the same mark, a different report can call for a different answer ([MATH.2:4.3.1](../../dpfs/foundational-thinking-dpf-suite/math/15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change)).

**What if you have to update the summary?** Take two cases with the same summary. After the same operation, allowed in both cases, do they still give the same summary? If you have to report which operations are available, check that these agree too. For a prediction several steps ahead, check which results can follow from each starting case.

**Which distinctions will matter later?** Try a sequence of operations allowed in both cases. Could the answer you need at some point differ even though you have received exactly the same information along the way? To guarantee the right answer in both cases you would have to distinguish them at the start. A fresh observation that reliably tells the cases apart in time can change what you need to retain.

If you have to decide whether the next operation is allowed, a difference in availability matters. If you only record the effects of operations already performed, it may be harmless. [MATH.2 §4.3.1](../../dpfs/foundational-thinking-dpf-suite/math/15-math-2---treat-objects-as-the-same-while-preserving-operatio.md#math2431---find-the-coarsest-classes-that-preserve-answers-after-every-change) shows how to find the smallest number of groups of states you need to distinguish for the following task. You learn the starting state, which can be any state in the model. From then on you learn only the names of the operations performed. **At the start and after every step**, you must answer the specified questions exactly and report which operations are available. The sets of states and operations are finite. Each available operation takes the current state to a single next state.

**Can I write the next note from the one I kept?** I may be working alone, replacing a note each time I learn something. If I design each note from the full history, my second design can require something I have already erased.

Ask what you must still be able to do after erasing the earlier note. Imagine making a table with one row for each possible beginning and a column for each way the input could continue. Enter the required final answer in each cell. With a complete table, a row is an instruction for answering from the remaining inputs. Give identical rows the same mark. When the next input arrives, keep only the columns starting with it. Drop that input from the column headings. The answers that remain form a row in the next table. Use the mark for that row. You need never recover the earlier inputs.

**Example of two limits that cannot be met together.** A tester learns the product version, then the test mode, then the reading. At each of the two breaks the tester can keep just one mark, chosen from a limited set. At the second break it replaces the first. The rule is known throughout. The tester must return the specified code after the reading. A dash means the combination cannot occur.

| Version | Mode | Code for reading 0 | Code for reading 1 |
|---|---|---|---|
| A | 0 | 0 | — |
| A | 1 | — | — |
| B | 0 | — | 1 |
| B | 1 | — | 1 |
| C | 0 | 1 | — |
| C | 1 | 0 | 0 |

Allow only two possible marks at the first break. Keep C separate and group A with B. With enough room at the second break, use a mark for the combination of first mark and mode. Together with the reading they give the answer. Now impose the two-mark limit only at the second break. Keeping the version until then lets you record the final code as soon as you learn the mode. The codes in each row agree wherever a reading is possible.

Impose both limits. Mode 0 and reading 0 force A apart from C. Mode 1 and reading 1 force B apart from C. So the first mark must group A with B. After mode 0 that group needs the instruction “copy the reading”. C in mode 0 needs “return 1” when the reading is 0. C in mode 1 needs “return 0” for either reading. No two of those instructions can share a mark. The first two disagree at 0, the first and third at 1, the last two at 0. Three marks suffice at the second break since the A or B group in mode 1 can use “return 1”. The tester can therefore choose where to provide a third mark while designing the procedure. Once the tester has erased the version, enlarging the first note comes too late.

**How to design all the updates together.** Use the following finite test for a known number of inputs in a fixed order. Each input has finitely many values. Which sequences are possible is known and independent of your actions. Each possible sequence requires one exact final answer. At each step you know the step, the previous mark and the new input. You can use any deterministic rule based on them.

1. List the full input sequences. For each impossible sequence temporarily enter any answer from the finite answer set. Leave the required answers intact. Treat an unobserved combination as possible unless you have grounds for excluding it.
2. At every break form the rows described above from **that same completed table**. Include every beginning, even one that cannot occur. Count the distinct rows at each break.
3. If all counts fit, use those rows to construct the updates. Otherwise try another filling. To rule out the proposed limits, exclude every filling.

Why does this settle the question? For a completed table, different rows give different answers on some common continuation, so they require different marks. Conversely the row update attains all the counts together. Any working rules can be extended arbitrarily to inputs they never encounter. Running those rules on every full sequence gives one of the fillings in step 1. Two beginnings with the same mark must then give the same answers on all continuations. So some filling must fit if the rules exist.

To compare allocations of memory, keep the counts for each filling as a list in the order of the breaks. Cross out a list when another needs no more marks at any break and fewer at some break. In the example this leaves two choices, (2, 3) and (3, 2). The cost of making an update may also matter. These counts tell you only what must fit between updates.

For one break this recovers the colouring test. Within each colour, fill the blanks alike wherever no answer was required, using the required answer of another row of that colour whenever one exists in the column. For several breaks the best fillings chosen separately may disagree. If you also have to report what can happen next, include that demand before merging rows.

**What if you can choose any one acceptable action?** For a reachable summary y, take the source cases compatible with y and consider the actions allowed and sufficient in each. To return one action with a guarantee on y, choose one the recipient can carry out successfully in every such case. The complete sets of acceptable actions may differ. Even if every pair of cases shares some action, the whole group may have none in common. If the work permits a decision after further information arrives, construct the rule at that later decision point using what its performer can then know and do. MMP.8:4.2–4.3 develops that formulation. When only the mathematical existence of a choice was asked for, the corresponding existence argument can suffice.

Distinguish defining a value on a merged class from changing the question. “The cost of this route” requires the chosen route's cost. “The least cost among these routes” combines several costs by taking a minimum. The second is a new, potentially useful function; it does not make the first independent of its representative.

##### C.29.1:4.4.1 - Which groups should we count to test a later threshold?

You can observe the outcome of each case now. Later you will have only group totals. Which totals will let you answer all the questions you expect? Start from the cases each question covers and how many successes would suffice. If someone will need to identify a failed case, a count alone may leave that work open.

Suppose you can establish the complete finite population and know which cases belong to each group under consideration. Each case succeeds or fails once. All combinations of outcomes are possible. Choose the groups to report before seeing the outcomes. Each report gives the number of successes in its group. For each later question, identify the target group and the threshold, from one success to the size of that group. We want the correct verdict for **every** possible report.

**When each case contributes to exactly one group**, start with all cases together. Take the target groups in turn. Whenever a target includes some but not all members of a group you have made, split that group into those inside the target and those outside. Keep the final groups and their counts. Each target is a union of whole groups. Add their counts without counting any case twice.

Could you make fewer groups? Suppose one reported group mixes a case inside a target with a case outside it. Give just one of the two cases a success. Set the number of successes among the remaining target cases to one below the threshold. Exchange the two outcomes. Every reported count stays the same and the verdict changes. This rules out **every** partition that joins two cases the construction separated. It also explains why you can stop splitting. The target questions treat the cases left together alike.

**When a case can contribute to several groups**, try counting successes directly for each target. This can save counters when many combinations of group memberships occur. Check again if someone later combines two targets.

**Example of what overlapping counts can lose.** A test service keeps the overall count of passes and separate counts for night tests and weekend tests. There is one afternoon test and one night test on a weekday, and one of each on the weekend. These three totals let the developer check any minimum pass count for all tests, for night tests or for weekend tests. A partition for those questions would need four groups. Can the next developer apply a rule requiring at least two passes among tests run at night or on a weekend, counting each test once?

| Which tests passed? | All passes | Night passes | Weekend passes | Passes at night or on a weekend |
| --- | ---: | ---: | ---: | ---: |
| Weekday afternoon and weekend night | 2 | 1 | 1 | 1 |
| Weekday night and weekend afternoon | 2 | 1 | 1 | 2 |

The last column shows the answer sought. The service reports only the three counts in the middle. For the three tests in the target group we can always tell whether at least one passed. Check whether the night count or the weekend count is positive. We can also tell whether all three passed. Both the night and weekend counts must then be two, and that suffices. A threshold of two is the one we can miss. If we count passes on weekend nights as well, we can add the night and weekend counts and subtract that overlap once.

**How to find the thresholds at risk with any proposed totals.** Try exchanging which cases succeed while keeping all the reports unchanged. A single swap can miss a loss like the one above.

1. Give each case one of three marks, A, B or blank. Keep markings for which each reported group has as many A as B. Compare a history where all the A cases succeed and all the B cases fail with one where those outcomes are reversed. Every reported total stays the same. The blank cases keep their outcomes.
2. Count A and B in the target group of size `k`. Skip ties. Name the larger count `a` and the smaller `b`, exchanging the letters if necessary.
3. This exchange can reverse the verdict “at least `h` successes” exactly when `b < h ≤ k − b`. For a counterexample stop at one such marking. For a guarantee rule out all such markings. For a small population you can try every combination of marks.

**Why this works.** Place the same `x` successes among the blank target cases on both sides. The two target counts are `a + x` and `b + x`. There are `k − a − b` blank target cases. The lower count cannot fall below `b`, and the higher cannot exceed `k − b`. For any threshold in the stated range choose `x = max(0, h − a)`. If `h ≤ a`, this takes no blanks. Otherwise `h − a` fits among the blanks because `h ≤ k − b`. The larger count reaches the threshold and the smaller falls short. Conversely, take any two histories with the same reports. Mark as A the cases that succeed only in the first and as B those that succeed only in the second. Each reported group must balance. If the verdict differs, the test will find a marking that explains why.

**Use the failure to design the record.** Find a group you can observe that contains unequal numbers of A and B. Adding that count defeats this exchange. Try the other exchanges too. If you can replace a count, recheck the questions it served. Compare the work of updating several counts with keeping one count per part of the partition. The fewest groups in a partition need not give the cheapest arrangement.

**For a report you already have**, look for one history that fits the totals and all other known facts. If none fits, check the data and assumptions. Otherwise try to reverse its verdict while keeping those facts fixed (§4.5). Even a design without a guarantee can settle today’s decision.

**For a guarantee when outcomes constrain one another**, check every report that can occur. Equivalently, rule out every pair of allowed histories with identical reports and opposite verdicts. In either task, if you use the marks, consider every balanced marking and all compatible ways to fill in the blank cases, including those outside the target. Give each blank case the same outcome in both histories. The choice of `x` in the proof supplies one witness under unrestricted outcomes. The constraints or actual totals may require a different `x`.

Both checks assume you know which cases the report must cover. F.12 §6.1 shows how to investigate a change in what you can observe. When eligibility is uncertain, follow each unresolved fact into both the count of successes and the population size (F.12 §6.2).

#### C.29.1:4.5 - Derive the consequence in the strength that survives

Derive the receiving consequence from the comparison.

For an exact calculation, substitute the represented inputs and derive the receiving output. When returning an answer, express it in the quantity originally asked for. For a transported derivation, identify which premises and inference steps are covered. For example, an identity built from compositions of the compared operations gives the corresponding receiving identity on represented inputs. If a proof also uses order, division or an existence premise, establish how that contribution applies in the receiving account. A quantified claim depends on the cases over which it ranges.

A map that combines source cases can erase differences; equality of their images does not establish equality of the original cases. A receiving domain can contain cases outside the map's image; a result proved only for represented cases does not cover those additional cases. Use an inverse, a separate argument, or a narrower conclusion when the receiving claim requires it.

When the exact queried value is not determined, construct the values compatible with the retained information. For a represented value y, these arise from source cases satisfying F(x) = y and the stated premises. Prove a lower bound L(y), an upper bound U(y), or another relation that holds for all those cases. The resulting interval can answer a threshold question even when it cannot identify one value.

For the threshold q ≤ b, an upper bound U(y) ≤ b establishes the threshold for every compatible case. A lower bound L(y) > b excludes it for every compatible case. When L(y) ≤ b < U(y), the enclosure alone leaves the answer open for one unspecified case. Its bounds can include unattainable values. To establish that the retained information cannot decide the threshold for that case, exhibit a compatible case meeting the limit and another exceeding it, or prove both outcomes are possible. C.16.IR applies this test to quantities inferred from readings. A single permitted case above b already refutes a guarantee that every case meets it.

Preserve the domain, units and relevant time of the comparison. A bound for one sampled instant can settle the decision for that instant. To guarantee a condition throughout a period, also establish what can happen between samples.

A relaxation offers another useful transfer. Let S be the allowed source solutions, let T be receiving solutions, and suppose every solution in S has an image in T with the same cost. If the receiving account permits additional solutions, minimizing there can give a lower bound on the source minimum. When the minima exist:

~~~
min over T of receiving cost ≤ min over S of source cost.
~~~

The reason is that the receiving search includes a cost-preserving image of every source option. Maximization gives an upper bound under the analogous assumptions. An optimal receiving solution that has no source counterpart still supports the bound; it does not supply a feasible source plan. A returned plan requires an allowed source witness. If the plan must be usable in an actual operation, establish that the proposed performers can carry out its steps and handoffs with the access, capability and resources available to them. A budget decision may need less than an optimum. For minimization, any feasible source plan at or below budget establishes feasibility. A proven lower bound strictly above budget excludes every plan. If a lower bound equals the budget, establish that the source permits a plan at that cost before promising delivery. Even an infimum can be approached by feasible costs without being attained.

Where the comparison is approximate, derive the error relation for the needed operation and propagate it through later steps. For example, if a later scalar operation h satisfies |h(a) − h(b)| ≤ K|a − b|, with K ≥ 0, on the relevant interval, an input error at most ε contributes at most Kε at its output. Any additional error introduced by computing h is added to that contribution. Adding the errors of successive steps without accounting for amplification can understate the final error.

##### C.29.1:4.5.1 - How many groups do two separate reports need to prove a limit on a sum?

Suppose two specialists each report an upper bound on one contribution to a sum. Adding the bounds is safe, even if the two largest contributions cannot occur together. If the sum is too high, ask what you could establish by matching the reports to the same cases before adding. This can settle the question without improving either contribution.

For example, two successive operations must finish within 10 minutes. For one kind of job the operations take at most 7 and 2 minutes respectively. For another the bounds are 3 and 6. With no further delay, each kind permits a proof of completion within 9 minutes. Using just the two overall bounds gives 13. Could both teams make a single division of the ten minutes that their bounds justify? To cover the first reported bound we must allow the first team at least 7 minutes on the first kind of job. On the second kind we can allow it at most 4. For this proof we must keep the two kinds separate. The teams may already work fast enough without consulting a label.

**Derive the groups from the required proof.** Use a finite list covering the required cases. For each case let `a` and `b` be the two upper bounds, expressed on the same additive scale, and let `L` be the common limit. In each group we will use only the largest reported `a` and the largest reported `b`. We can choose the groups freely and the bounds remain valid under regrouping.

* How high an allowance `x` can we give the first contribution while leaving enough for the second? We need `a ≤ x` and `b ≤ L − x`. Each case therefore allows the closed interval `[a, L − b]`. If any interval is empty, even a separate report for that case fails to prove the limit from these bounds. The actual sum may still meet it (§4.5).
* A group works exactly when all its intervals contain a common point. Any such point covers the largest first bound and leaves room for the largest second bound. Conversely, if those two bounds add up to at most `L`, the largest first bound is such a point.
* Among the remaining intervals, choose the smallest right endpoint. Put every remaining case whose interval contains that point into one group. Repeat until no cases remain. Keep the interval that supplied the endpoint each time.
* Why is this enough to prove a minimum? Every interval left after a choice starts strictly to the right of that point. The intervals you kept are therefore pairwise disjoint. Each needs a different group. You constructed exactly that many.

**Return to the reports.** Both specialists must be able to justify their bounds for the same groups. For fixed reporting categories, check the intersection within each actual category. A minimum over freely chosen groups does not show that anyone can supply the grouping. A direct bound on the sum can require less reporting. If the groups guide action, also check what the performer can distinguish when deciding (C.39 §4.3.4). For a new limit or a new partner, recompute the intervals. If only group maxima survived, a split may require returning to the original work.

**Which bounds should I keep for a later calculation?** Suppose a later report can tighten each contribution across *all* the original cases. It gives upper bounds `u` and `v`, one for each contribution. Each old pair `(a, b)` still applies to its case. Update it to `(min(a, u), min(b, v))`. Add within each row and take the largest sum. This can beat using only the new report (FPF.Reference §16.5.5).

If you need to reproduce that calculation for any later pair of limits, keep one copy of each distinct row for which no other distinct row is at least as large in both entries. A row you omit cannot give a larger sum after the update than a retained row that bounds it in both entries. In a finite list, following successive increases always reaches such a retained row.

Could you keep fewer original rows? For any retained row, try its own two entries as the later limits. It gives their full sum. Every other distinct row falls short in at least one entry and the other is capped. Omitting this row would change the calculated bound. This proves necessity among subsets of rows when every such query is allowed and the exact result of the calculation is wanted. A single threshold test may need less. If someone must explain a particular case or a later change can invalidate a row, keep the identities and grounds needed for that work.

For example, add a third kind of job with bounds (4, 4) to the example above. It can share a group with (3, 6) for the ten-minute proof. Saving only that group's maxima gives (4, 6). Later bounds of 4 and 6 for every job give updated upper sums of 6, 9 and 8 minutes respectively. With the other group holding (7, 2) alone, the grouped calculation still gives 10. Keeping just enough for today's proof can prevent tomorrow's comparison against nine minutes.

#### C.29.1:4.6 - Return a sufficient result or repair the failed correspondence

Return the conclusion together with the assumptions that change its use. A short calculation can contain the complete transfer. When a recipient or a later use needs to recover the reasoning, preserve the source result, correspondence, comparison and conclusion in the smallest adequate form. C.29:4.4 supplies recording options when a receiving use calls for them.

If the comparison fails, use the failure to choose the next construction.

| What the comparison reveals | Useful next move |
|---|---|
| An omitted variable changes the needed answer | Find which cases with the same summary give different answers (§4.4). Try retaining a comparison that separates them, or keep the variable if that is easier. |
| The receiving operation admits a step unavailable in the source | Retain its enabling condition, restrict the receiving operation, or use the enlarged problem only for the bound it supports. |
| Two representatives give different values | Change the representation or ask for a class property, such as a minimum or interval, and establish that new property's use. |
| Agreement holds only on part of the domain | State and use that restriction if it includes the intended cases; otherwise seek another correspondence. |
| A missing source premise prevents the comparison | Recover or establish that premise before repairing the receiving calculation. |
| A sound bound is too broad for the decision | Try a direct comparison or a tighter bound from the available premises. If compatible cases give different decisions, identify the observation or source condition that could separate them. |

After a repair, repeat the affected comparison and the later steps that depend on it. Keep conclusions whose premises and correspondences remain applicable.

Stop when the exact consequence or bound answers the working question. A located failure can also settle the immediate question: “This summary cannot determine availability; retain reserved stock or use available stock.” If the missing contribution is a physical model, a measurement relation, a numerical method or a new proof, name that contribution and return to its practice. B.5.MPC handles the wider coordination when several of those contributions must agree.

### C.29.1:5 - Archetypal Grounding

The following constructions use stated mathematical models. Their conclusions show what follows from those models and correspondences. Applying them to a store, transport arrangement or thermal system also depends on the relevant accounting, compatibility or physical premises.

#### C.29.1:5.1 - Transfer a reservation update to available stock

**Situation and question.** A reservation account stores the quantity on hand n and the quantity reserved r. Both are integers, with 0 ≤ r ≤ n. We may reserve one item if n − r ≥ 1. The only changes during the period we consider are reservations of one item at a time. Can we use a smaller display to tell whether we can make the next reservation and to calculate its effect?

The source reservation update is:

~~~
U(n,r) = (n,r+1), defined when n−r ≥ 1.
~~~

Start with the proposed display H(n,r) = n, labelled “available.” The allowed states (1,0) and (1,1) have the same display, one. In (1,0), another reservation is allowed; in (1,1), it is not. Thus availability is not a function of H alone. Moreover, a permitted reservation leaves H unchanged, whereas the amount still reservable decreases.

The total still tells us how many items are on hand. To answer **only whether one more reservation is allowed now**, we could keep one extra mark. While we still know n and r, mark yes if r < n and no otherwise.

**Can we use the mark again after a reservation?** Suppose we have to update the display ourselves. After the initial display, we receive only a notice for each reservation, with no new stock figures. With two items on hand and either zero or one reserved, the display reads “2, yes” in both cases. After one reservation we can reserve another item in the first case only. We need a distinction that the mark lost.

**How many distinctions will we need?** Take any two accounts with different numbers of items available. Reserve one item at a time in both until the smaller supply runs out. Both accounts permit this sequence. Only the account with the larger supply permits another reservation. If the smaller supply is zero, the answers differ at the outset. So the display has to distinguish every possible amount still available.

**Can we now drop the on-hand total?** For the reservation task, try showing only the available stock F(n,r) = a = n − r. The update on this display is V(a) = a − 1 for integer a ≥ 1. Compare updating the account and then reading the display with updating the display directly.

~~~
F(U(n,r)) = F(n,r+1) = n−(r+1)
          = (n−r)−1 = V(F(n,r)).
~~~

The operation conditions also agree: U is defined exactly when F(n,r) ≥ 1, which is the condition for V. After an allowed update, 0 ≤ r + 1 ≤ n and a − 1 ≥ 0, so the result remains inside each account's domain.

For n = 5 and r = 2, the source becomes (5,3), and the display moves from 3 to 2. After k reservations, the same reasoning gives available stock a − k, for integer 0 ≤ k ≤ a. Each intermediate reservation is allowed; the next reservation at k = a is not.

**Returned result.** Available stock is sufficient to decide and update this reservation operation. It does not determine n and r separately: (5,2) and (7,4) both give a = 3. If the next question asks how many items are reserved, retain that distinction. If the next operation is shipment or cancellation, recover its definition and compare it separately. Correct transfer of the reservation equation does not establish that a physical stock count is accurate.

#### C.29.1:5.2 - Separate route cost, minimum cost and a relaxation bound

**Situation and assumptions.** Two routes p and q go from A to B, with costs 1 and 4. A route r goes from B to C, with cost 2. These are the only elementary routes considered, costs add when routes are composed, and initially either p or q may be followed by r. The question is the least cost from A to C.

First examine a coarser, different question: whether A can reach B. Both p and q answer yes. A summary that records only their endpoints can answer this reachability question. It cannot define “the cost of the route” by choosing a representative: choosing p gives 1 and choosing q gives 4.

To answer the least-cost question, construct a different operation. Take the minimum over alternatives, and add the cost of a permitted continuation. In the stated case:

~~~
cost(p followed by r) = 1 + 2 = 3
cost(q followed by r) = 4 + 2 = 6

min(1+2,4+2) = min(1,4)+2 = 3.
~~~

The equality holds because the same continuation is available after both alternatives and adds the same amount. For arbitrary finite costs a and b and common continuation cost c, adding c preserves their order, so min(a+c,b+c) = min(a,b)+c. This explains why the lower-cost prefix can be retained for this continuation. The source witness p followed by r has cost 3.

**Change the compatibility premise.** Now r is allowed only after q; taking p consumes a permission needed for r. The two arrivals at B have the same location but different permitted continuations. The allowed complete route is q followed by r, with cost 6.

The arithmetic min(1,4)+2 = 3 still holds. Its use as the attainable minimum fails because its selected prefix p cannot be followed by r. Equality of locations did not preserve route composition.

Repair the state at B by retaining whether the continuation permission remains. Let p arrive at (B,0) and q at (B,1). Only (B,1) has the r transition to C. Minimizing over the allowed complete routes in this expanded account yields 4 + 2 = 6. Returning q followed by r supplies an allowed source witness.

There is also a useful result from the coarser account. With the permission restriction removed, every allowed source route remains available at the same cost. The relaxed minimum of 3 rules out a source route within a budget of 2. For a budget of 4, the lower bound alone is inconclusive. The permission rule and the stated complete list of routes show that the only permitted complete route costs 6. At a budget of 6, q followed by r is feasible in the model. To offer it for an actual trip, check who can take each leg and whether the handoff at B preserves access to r. A courier authorized only as far as B can hand over to another authorized for r if both can do their part in time and the complete route stays within budget.

**Returned result.** Endpoint reachability, the cost of a selected route and the minimum over compatible routes are different questions. Retain history only insofar as it changes future compatibility or cost. When a coarser account is cheaper to use, its lower bound may still answer the receiving question without constructing the optimal source route.

#### C.29.1:5.3 - Change temperature coordinates, then choose what can be forgotten

**Situation and physical meaning.** Consider two bodies with equal, constant heat capacity C > 0, each represented by one uniform temperature, T₁ or T₂. The bodies exchange heat only with each other. For one chosen sampling interval, stipulate a heat transfer from body 1 to body 2 of Q = αC(T₁ − T₂), with fixed 0 ≤ α ≤ 1/2. Negative Q means transfer in the opposite direction. Temperature differences use kelvins; temperature values below are expressed in degrees Celsius.

This is a supplied discrete model. Equal heat capacities and the opposite heat changes give:

~~~
T₁' = T₁ − Q/C = (1−α)T₁ + αT₂
T₂' = T₂ + Q/C = αT₁ + (1−α)T₂.
~~~

The range of α makes each new temperature a convex combination of the old temperatures, without reversing which body is warmer. The model does not prescribe the continuous temperature history inside an interval.

The working question is whether the warmer body's modeled temperature is at most 60 °C after two intervals. Direct iteration is possible. A coordinate change can also expose which information the answer needs.

Construct the coordinates:

~~~
m = (T₁+T₂)/2
d = (T₁−T₂)/2

T₁ = m+d
T₂ = m−d.
~~~

The inverse recovers both temperatures. Thus (m,d) loses no distinction between admitted temperature pairs. Substitute the source updates and compare:

~~~
m' = (T₁'+T₂')/2 = (T₁+T₂)/2 = m
d' = (T₁'−T₂')/2 = (1−2α)(T₁−T₂)/2 = (1−2α)d.
~~~

The receiving operation preserves the mean and scales the contrast. It is a simpler expression of the same discrete update. Equal heat capacities explain the physical significance of the preserved mean: the two heat changes cancel. The warmer temperature is M = max(T₁,T₂) = m + |d|.

**Relabelling and evolution.** Let S(T₁,T₂) = (T₂,T₁) swap the bodies, and let U denote the update above. Equal heat capacities and the shared α give S(U(T₁,T₂)) = U(S(T₁,T₂)): both sides equal (αT₁+(1−α)T₂, (1−α)T₁+αT₂). The same update therefore applies after the swap. The warmer temperature M is invariant under S. It changes under U: for α = 1/4, (20,80) becomes (35,65), so M falls from 80 °C to 65 °C. Preservation of the mean during that update follows from the separately derived identity m′ = m.

Now consider discarding d and retaining only m. The identity update m' = m is still exact, but the warmer temperature is no longer determined. The states (0,100) and (50,50) both have m = 50. For α = 1/4, the first becomes (25,75), then (37.5,62.5); the second stays at (50,50). They give opposite answers to the 60 °C threshold question after two intervals. Mean preservation alone is insufficient.

For α = 1/4, the contrast halves each interval. Starting from (20,80) gives this trajectory:

| Sampling instant | T₁ in °C | T₂ in °C | m in °C | d in K | M in °C |
|---|---:|---:|---:|---:|---:|
| Initial | 20 | 80 | 50 | −30 | 80 |
| After one interval | 35 | 65 | 50 | −15 | 65 |
| After two intervals | 42.5 | 57.5 | 50 | −7.5 | 57.5 |

**A bound on the contrast suffices after two intervals.** Suppose the individual temperatures are unknown, but m = 50 °C and |d₀| ≤ 30 K are known. Repeatedly applying the receiving update yields dₖ = 2⁻ᵏd₀. Therefore:

~~~
50 °C ≤ Mₖ ≤ 50 °C + 2⁻ᵏ × 30 K.
~~~

Temperature differences are added to a temperature on the same scale. At k = 1, an initial pair of (20,80) gives a maximum of 65 °C and refutes a 60 °C guarantee covering all compatible pairs. An initial pair of (50,50) stays at 50 °C, so for one unknown pair the retained information leaves the answer open. At k = 2 the upper bound is 57.5 °C. Every compatible pair now meets the 60 °C limit at that sampling instant.

If an exact maximum is wanted, retaining (m,|d|) is sufficient under this symmetric update. The sign of d is needed only for questions distinguishing which body is warmer. Retain the distinction needed by the question, rather than restoring both coordinates automatically.

**Returned result and return condition.** The bound answers the stated question at the second sampling instant under the supplied model. It does not assert that the bodies were always below 60 °C: the initial pair (20,80) was not. Unequal heat capacities, external heat exchange or a changed transfer rule require a new update and a new comparison. Establishing that this discrete model predicts a pair of bodies requires physical and measurement work; B.5.MPC connects that work to the mathematical result.

#### C.29.1:5.4 - Return a rational result from a real-number construction

A calculation accepts positive rational settings x and needs `|x² − 2| ≤ 0.01`. If a rational candidate is already supplied, substituting it can settle this question. The following construction uses an available positive real root of `x² = 2` to obtain a rational candidate.

The inclusion of the rationals in the reals retains their equality, order, addition and multiplication. The larger domain also contains limits of rational sequences that have no rational limit. This supplies new mathematical objects without merging distinct rational inputs. The needed return is still a rational setting satisfying the original inequality.

Compute rational bounds:

~~~text
1.414² = 1.999396 < 2
1.415² = 2.002225 > 2
~~~

Squaring is increasing on the positive reals, so the root lies between those endpoints. Choose the rational setting `x = 1.414` and check the requested result: `|x² − 2| = 0.000604 ≤ 0.01`. The returned setting and its error calculation answer the original question. C.29.2 develops a procedure when obtaining such bounds requires one.

Now change the requirement to a rational setting with `x² = 2`. Suppose `x = p/q` is in lowest terms, with integers p and nonzero q. Then `p² = 2q²`, so p is even. Substituting `p = 2r` shows that q is also even, contradicting lowest terms. The real root therefore has no rational counterpart. Return that obstruction; the requester can retain a tolerance or change the allowed number domain.

The extension supports a useful approximation and an existence argument in the larger domain. Which result can be returned depends on the requested property and the allowed source settings.

### C.29.1:6 - Bias-Annotation

**Bias toward convenient summaries.** Aggregates are easy to display and compute. Test them against the receiving question by constructing cases with the same aggregate and different answers. In the thermal case, the mean is sufficient for mean evolution and insufficient for the maximum.

**Bias toward familiar structure.** A recognized matrix, graph or algebra can make a proposed correspondence feel established. Recover the represented participants and operation conditions before applying its theorem. The route graph needs permission state when permission changes continuation.

**Bias toward exact answers.** Insisting on reconstruction of every source detail can hide a cheaper sufficient answer. Derive a bound over the compatible cases and compare it with the decision threshold. If the bound crosses the threshold, a tighter argument may still settle it. Establish which threshold outcomes the compatible cases can actually attain before claiming that both are possible.

**Bias from machine-generated fluency.** An AI can produce a plausible mapping and a correct algebraic simplification while omitting the premise that connects them. Ask a contributor for the domain, operation comparison and returned conclusion. Use subject expertise to assess an unfamiliar proof; a persuasive explanation does not settle its premises.


### C.29.1:7 - Conformance Checklist

These checks concern a claimed use of mathematical transfer. Recognition of a promising representation starts the work; the comparison and argument establish what conclusion it supports. Select the checks that apply to the claimed use.

| ID | Check and action |
|---|---|
| CC-C29.1-1 | The account SHALL state the receiving question and direction of use. If the same result is used as both a bound and a source action, explain the additional source witness for the latter. |
| CC-C29.1-2 | The transfer argument SHALL identify the source inputs, relevant operations and premises, including operation conditions that affect the conclusion. Recover a missing source rule before relying on its transfer. |
| CC-C29.1-3 | The account SHALL define the correspondence on the domain used by the conclusion and explain the meaning of its relevant values. A conclusion outside the represented domain needs a further argument. |
| CC-C29.1-4 | An exact operation-transfer claim SHALL be supported by the comparison in C.29.1:4.3 over its stated domain. Include availability or return conditions when the receiving use depends on them. |
| CC-C29.1-5 | For each reachable summary, an exact answer recovered from it SHALL equal the requested value in every source case it represents. For one guaranteed action, justify a choice that meets the requirement in every case compatible with the information available to its performer. A bound or a set of possibilities needs the corresponding coverage argument. |
| CC-C29.1-6 | A bound or approximation claim SHALL explain why it covers the allowed cases, the direction of its inequality and the subsequent error propagation needed by the receiving use. |
| CC-C29.1-7 | A returned receiving solution claimed to be feasible in the source SHALL identify an allowed source counterpart with the stated properties. For a route promised to actual performers, these include the access and capabilities its steps require. A relaxation optimum alone supplies no such counterpart. |
| CC-C29.1-8 | The returned conclusion SHALL retain its answer-changing assumptions and distinguish the result obtained from the further work still needed. A physical application includes the physical premises; a changed premise reopens the dependent comparison. |

A complete argument about a mathematical model establishes its stated conditional consequence. Confidence that an observed system satisfies the premises, or that an implementation performs the operation, comes from the corresponding subject work.

### C.29.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | How it changes the answer | Repair |
|---|---|---|
| “The numbers match in both formulas.” | Matching sampled values can conceal different domains or operations. | Derive the comparison for the claimed domain, or limit the conclusion to the cases established. |
| Naming an on-hand total “available” | The name conceals reserved stock; the same display permits and forbids a reservation. | Construct n − r and compare the update and its condition. |
| Choosing a convenient representative | The chosen route's cost is assigned to a summary that also represents other costs. | Establish independence or define the intended class operation, such as minimum over compatible routes. |
| Transferring arithmetic while dropping availability | The cost 1 + 2 is correct for a route composition that is unavailable. | Restore the permission or history needed for composition; otherwise use the relaxed minimum only as a bound. |
| Reversing a many-to-one map without justification | Equal receiving values are treated as identical source states or as a unique source action. | Retain a distinguishing quantity or construct an allowed source witness for the result. |
| Treating one preserved quantity as a complete state | Correct mean evolution is used to infer an unresolved maximum. | Express the query in retained variables and bound or restore the missing contrast. |
| Rejecting every inexact transfer | A sufficient threshold bound is discarded because it is not a reconstructed value. | Compare the justified bound with the decision. |
| Treating physical interpretation as another algebraic equality | A correct thermal derivation is taken to validate its exchange law for bodies. | State the model's physical premises and establish their application through physical and measurement work. |

### C.29.1:9 - Consequences

**Useful consequences.** A transferred result comes with the correspondence that makes it usable. A failed transfer becomes a mathematical finding: two merged cases disagree, an operation lacks a counterpart, a domain is uncovered, or a bound is insufficient. Each finding suggests a repair that is narrower than discarding the whole account.

The method also makes productive simplification possible. Available stock omits separate totals while preserving reservation behavior. A route relaxation omits compatibility while providing a lower bound. Mean and contrast simplify a thermal update, and a bounded contrast suffices for a later threshold decision.

**Costs.** Recovering operation conditions and proving a comparison can take more effort than repeating a calculation in the source account. For a small one-off calculation, direct derivation may be cheaper. A useful summary can also require richer state than expected when later operations depend on history.

**Remaining limits.** The pattern does not supply the domain theorem, physical law, numerical algorithm or implementation correctness that a transfer uses. It can expose a missing premise and make that next contribution precise.

### C.29.1:10 - Architectural Rationale

#### C.29.1:10.1 - Why operations, conditions and questions are considered together

A result comes from a construction and the premises it uses. Mapping the named objects alone leaves open what happens to that construction. Comparing the two orders identifies the requirements for transfer.

Operation conditions belong to this comparison because partial operations are common in practice. A reservation consumes availability. A route continuation consumes or requires permission. Removing the condition can enlarge the receiving problem even while preserving the arithmetic of every allowed source step.

The receiving question determines which preservation is useful. Reconstructing a complete state, preserving a selected query and obtaining a bound have different mathematical requirements. Making that choice early avoids both retaining unnecessary detail and losing a decisive distinction.

#### C.29.1:10.2 - Why representative independence is constructive

When a summary merges cases, try expressing the answer in terms of what remains. Two cases with the same summary and different answers expose a necessary distinction. Several different observations may supply it. The test in §4.4 shows which distinctions suffice for the question at hand. A later operation can expose a further difference, as in §5.1.

An invertible coordinate change supports complete reconstruction of a source state within its domain. Many useful transfers need less. Requiring an inverse for available stock would defeat the purpose of the summary. Conversely, a map's usefulness for one query does not establish that nothing has been lost. Query-specific preservation states the useful result without that stronger claim.

This also explains why changing the question can be a mathematical repair. The cost of a represented route may be undefined while the minimum over the represented routes is well-defined. That new minimum still needs its own composition and feasibility argument.

#### C.29.1:10.3 - Why the method allows inequalities and returns

Exact preservation is one strong route to result reuse. Sound inclusion and bounds are another. If an account covers more possibilities than the source, a claim holding for all those possibilities also holds for the covered source possibilities. An apparent bad case in the larger account may require refinement before it becomes a source counterexample.

The method uses that asymmetry to retain useful consequences. A relaxation bound can settle a cost threshold even when the relaxed optimizer cannot be returned. A temperature interval can settle a sampled threshold without identifying both temperatures.

Returns therefore follow the failed dependency. The practitioner can refine a state, restrict a domain, recover a premise or ask a weaker question. The unaffected mathematical work remains available.

#### C.29.1:10.4 - Why expression construction and joint reasoning remain distinct

A.6.3.RT helps construct an expression in a representation language suited to the operation. Defining m and d is such an expression move. Deriving their inverse and update equations establishes the mathematical transfer addressed here. The notation makes that derivation easier to perform and inspect; it does not determine its truth.

C.29 supplies the broader choice and use of a mathematical account. B.5.MPC connects a mathematical result with physical interpretation, computation and execution when the working question requires all of them. This pattern contributes the mathematical comparison inside that work and can also be used independently.

A contributor can construct the correspondence, derive an identity or search for a conflicting pair. The receiving practitioner still needs enough understanding of the domain, operation and conclusion to use the result or request the missing argument. B.5:4.5 and B.5.MPC:4.8 explain how to divide such contributions without losing the shared question.

### C.29.1:11 - SoTA-Echoing

The working problem is reuse of mathematical consequences across accounts at a cost justified by the receiving question. Established mathematical lines supply complementary methods: preservation of operations, coverage of possible results by a sound abstraction, and extension to a domain in which a needed construction is available.

| Source and applicable contribution | Comparison at comparable effort | Adopt, adapt and limit |
|---|---|---|
| Brendan Fong and David I. Spivak, *Seven Sketches in Compositionality* (consulted 2018 version), §3.3.2 and §2.5.3. Functors preserve identities and composition; the route constructions distinguish composition from choice among alternatives. [Primary text](https://arxiv.org/pdf/1803.05316). | Comparing corresponding operations is stronger than analogy by shared shape. A categorical formulation repays its setup when many objects and composable maps recur; a short elementary derivation can be cheaper for one reservation update. | **Adopt** preservation of the relevant operations. **Adapt** it as the two-order construction and route comparison in C.29.1:4.3 and C.29.1:5.2. Use categorical machinery when the objects and laws warrant it; this pattern does not require every working account to be presented as a category. |
| Patrick Cousot, *Abstract Interpretation: From 0, 1, To ∞*, §2. Its abstract operations cover the possible concrete results represented by their inputs. [Author's text](https://pcousot.github.io/publications/CSV-2023-cousot.pdf). | Exact reconstruction retains more information; a sound abstraction can establish a property with less information but can leave a question undecided. Testing selected cases is cheaper in some settings but does not establish coverage of all permitted cases. | **Adopt** coverage as the reason a bounded abstract result supports a concrete conclusion. **Adapt** that reasoning to C.29.1:4.5's compatible cases and bounds. General abstract-domain construction and program-analysis algorithms remain in their mathematical and computational practice. |
| A. Yu. Khrennikov, *Introduction to Quantum Information Theory* (in Russian) (2008), pp. 66–68. The passage constructs real numbers and a Hilbert space by completion. | Keeping only the starting domain avoids extra objects but can leave a needed limit unavailable. Completion retains an embedded copy of the starting domain and supplies those limits; returning a source result still requires its allowed form. | **Adapt** this explanatory contrast in C.29.1:5.4's rational-setting construction. The example and its parity argument are this pattern's worked synthesis. In physical modeling, relate the resulting mathematical quantities to the preparations and observations for which the model is used. |
| H. S. Witsenhausen, [*The zero-error side information problem and chromatic numbers*](https://ieeexplore.ieee.org/document/1055607/) (1976). N. Charpenay, M. Le Treust and A. Roumy, [*Side Information Design in Zero-Error Coding for Computing*](https://doi.org/10.3390/e26040338) (2024), Definition 4. | Reconstructing the entire source can take more distinctions than computing one answer. A report that distinguishes two inputs may remove the need to separate them in advance. | **Adapt** the graph construction in §4.4 to one finite observation and one report. Count distinct marks. Rates for blocks of observations and guarantees allowing error call for other bounds. |
| [Beate Bollig, *On the Minimization of (Complete) Ordered Binary Decision Diagrams*, p. 4](https://eccc.weizmann.ac.il/report/2014/167/download/#page=4) and [Florian Renkin et al., *Effective Reductions of Mealy Machines*, Definitions 5–7 and Theorem 1](https://arxiv.org/pdf/2206.10228#page=5). | A single colouring can save space at one break. Repeated updates also require compatible successors. Ordered diagrams relate retained distinctions to functions of the remaining variables. Machine reduction treats groups and their successors together. | **Adapt** these grounds in §4.4 for one exact final answer and a separate limit at each break. The filling argument there works for a fixed finite input length. It can require many trials and does not minimize the cost of performing the updates. |
| Jan Chomicki, [*Preference Formulas in Relational Queries*](https://cse.buffalo.edu/~chomicki/papers-tods03.pdf#page=22) (2003), Theorem 6.4, and [*Semantic Optimization Techniques for Preference Queries*](https://cse.buffalo.edu/tech-reports/2005-22.pdf#page=15), Theorem 4. | Testing the returned set can settle one decision. A rule for moving a selection ahead of the operation that retains undominated records (winnow) must cover the permitted inputs. | **Adapt** the commutation test in §4.3.1. Respect restrictions on the sets that can occur. The fixed-set test, the repair with marks and the use of later requests to recover the order follow from the arguments given there. |
| Aleksandra Slavković, Xiaotian Zhu and Sonja Petrović, [*Fibers of multi-way contingency tables given conditionals*](https://doi.org/10.1007/s10463-014-0471-z) (2015), abstract. They study tables compatible with constraints and bounds on their entries. | For totals already in hand, compare the compatible tables. Before choosing which totals to retain, we want to rule out every ambiguity that could reverse a later decision. | **Adapt** the question about compatible tables. The exchange argument in §4.4.1 derives the threshold test directly for unrestricted binary outcomes and given group memberships. |
| X. Rival and L. Mauborgne, [*The Trace Partitioning Abstract Domain*](https://www.di.ens.fr/~rival/papers/toplas07.pdf#page=16), §4. A. Gyárfás, [*Combinatorics of Intervals*](https://citeseerx.ist.psu.edu/document?doi=4f2ed6734dc86f75cd6839187c88e5392128ff6b&repid=rep1&type=pdf#page=6), Theorem 2.1 (Gallai). | Keeping cases separate before computing bounds can preserve a conclusion lost by merging. A full account for every case may cost more than the decision needs. | **Adapt** the separation of traces to reports about the same cases. **Use** the interval transversal theorem for the minimum in §4.5.1. The derivation of the intervals relies on the additive limit and the specified report form. |

The pattern's synthesis is the practitioner sequence connecting these obligations to the intended answer: construct the map, compare operations and availability, establish independence or coverage, and return the consequence. The reservation, route, thermal and rational-setting constructions derive their claims from their stated premises. The cited sources supply reusable mathematical lines, not evidence that a physical or organizational application satisfies those premises.

A direct proof in the original account remains an alternative. Prefer it when it is simpler than establishing and maintaining a transfer. Reconsider a chosen summary when a new query needs a distinction it omits, when composition introduces a new condition, or when a tighter justified bound changes the decision. Reopen the mathematical work affected by that change.

### C.29.1:12 - Relations

| Pattern | Direct contribution and use |
|---|---|
| **C.29 - Mathematical Lens Use** | Supplies selection of a mathematical account and the general correspondence-and-return method. C.29.1 specializes its operation-transfer contribution. C.29:4.4 supplies recording options for a use that needs a recoverable account. |
| **B.5 - Canonical Reasoning Cycle** | B.5:4.2 and B.5:4.3 recover or construct the source contribution and its argument. B.5:4.4 uses the consequence or revises the question when a transfer exposes a missing premise. |
| **A.6.3.RT - Representation Transition: Change Representation of the Same EntityOfConcern** | Constructs expressions and compares representations and the operations they support. This pattern establishes the operation, representative and result comparisons used to carry a mathematical consequence through such a change. |
| **B.5.MPC - Connect Physical, Mathematical and Computational Reasoning** | Uses this mathematical transfer within a connected physical account, mathematical construction and computation. It supplies the wider coordination when physical premises, execution or observation remain unresolved. |
| **A.3.3 - U.Dynamics: State-Space and Transition-Law Episteme** | Supplies state and change descriptions when the transferred operation is an update or a prediction. The transfer here compares a proposed summary with that specified evolution; choosing the physical evolution remains subject work. |
| **C.16 - Measurement & Metrics Characterization (MM‑CHR)** | Supplies the measurement construction when obtaining a discriminating observation is the selected repair. A mathematical bound on values compatible with an indication still depends on the applicable measurement relation. |

### C.29.1:End
