## C.2.8 - `ExtractableStructuralInformation` — Structure This Reader Can Recover

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless explicitly marked informative.

### C.2.8:1 - Problem frame

Use this pattern when an explanation, pattern text, architecture account or another expressed description must make selected structure recoverable by a reader or observing system. You may be comparing two forms of the same account, deciding whether an added explanation exposes a missing dependency, or checking what an observer can extract with the available preparation and time.

**First useful move.** Name the relation or distinction the reader needs, identify the available account and its expression, and state the preparation, source access and budget that can change recovery. Compare what the reader can correctly recover under those conditions. A useful result can be two sentences: “Both accounts expose the dependency on a durable write. Only the second account exposes why the reporting replica was chosen; this is an author estimate for readers familiar with replication, with the same source access and three-minute budget.”

The primary subject is **extractable structural information**: how much selected structure this reader or observer can correctly extract from this episteme through this expression under the stated conditions. Here an *episteme* is the claim-bearing account; its *expression* is the arrangement of signs conveying those claims. A reusable *form* supplies rules that different expressions can follow. Two texts can follow the same form and arrange the same claims differently.

**What goes wrong if missed.** Complete sentences or a shorter explanation can hide a needed condition. An expert may supply it from memory, so a correct answer can conceal what the account failed to explain. Comparing readers with different preparation or assistance can then make one text appear to expose more structure.

**What this buys.** One common structural question across forms and readers. The author can identify an additional recoverable dependency, preserve a sufficient explanation, or name the missing source or prerequisite.

Use an ordinary reading correction directly when the missing relation is already clear and no structural comparison is needed. Use the applicable task or learning evaluation when the live question is performance, burden, retention or transfer. This pattern supplies the structural-information characteristic those evaluations may consume; it does not select an explanation-design method or a universal quality score.

### C.2.8:2 - Problem

How can an author or evaluator compare structural recovery while distinguishing the account, its expression, the reader and the conditions of extraction?

A diagram may make dependencies visible without changing the described system. An added prerequisite explanation may change the claims as well as their expression. Two complete accounts may expose different structures within a short reading budget. A successful response can also depend on help that was unavailable for another response. The comparison needs to preserve these differences while retaining one meaning for structural amount.

### C.2.8:3 - Forces

| Force | Tension |
| --- | --- |
| Common aspect and diverse uses | The same structural question applies to a human reading a method and a program inspecting a graph, while their admissible operations and evidence differ. |
| Explicit articulation and bounded extraction | A complete semantic form can still demand more reconstruction than the reader's budget allows. |
| Preparation and attribution | Prior knowledge enables decoding and inference, but it can also repair a defective account independently. |
| Structural gain and practical choice | More selected structure is the positive direction of this characteristic; the extra recovery may still cost more than the task warrants. |
| Comparable values and limits | Numbers help a declared comparison, while a changed denominator, unvalidated estimator or absent observation can make them misleading. |

### C.2.8:4 - Solution

#### C.2.8:4.1 - Recover the structural question

Use the structure given or work back from what the reader must do, decide or explain. Which distinctions and connections support that answer? Could readers recover every one and miss a condition that changes the answer or its grounds? Include the condition and its effect, such as reversing the order of two actions.

If readers must decide what to model, include what guides that choice. Even with a given model they may have to choose how to reason. Whose decision is it? Which way should they follow the dependency? What warrants the next operation? [The same structure can support different lines of reasoning](../06-cluster-a-iv-a---signature-stack-boundary-discipline/13-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe431---express-and-reconstruct-a-line-of-reasoning). Researchers can also select a family of structures without assigning task utility.

Identify the account and expression. What concepts, notation, operations, sources and help can this reader use? How much effort or computation is available? A qualification may point to evidence of preparation. Establish what knowledge the reader can use.

Compare the recovered structure or estimate with the source or criterion. What did each expression contribute? What was missing or supplied by prior knowledge or a return to source? Reuse sufficient current evidence. Seek a new reading where it could change the explanation or decision.

Stop when this answers the question. Resolve the selected structure and grounds for correctness before assigning an amount. For a decision on improvement use C.11.CRC and C.11, distinguishing extraction effort and task value.

#### C.2.8:4.2 - Characteristic and arity

**Tech name:** `ExtractableStructuralInformation`. **Plain name:** structure this reader or observer can extract. `ESI` is an abbreviation after the full name has been introduced.

This is a relation Characteristic under A.17, with arity three over the ordered tuple:

```text
(expressed episteme E, expression X, reader or observer O)
```

Its aspect is the amount of selected structure correctly extractable from E through X by O under stated comparison conditions.

E retains its C.2.1 identity. X is an independently identified `U.Entity`: the sign construction that expresses E, identified under its expression domain's formation and equality rules. If reading order affects the selected operation, those rules must preserve order as part of X. O is the specified reader or observing system. For distributed extraction, identify the observing system and how its participants' contributions produce the recovered structure. An estimate about a reader class states the relevant preparation and variation among its members; it does not treat the class as another individual reader.

Where notation helps, write `ESI_C(E, X, O)`. C fixes the selected structure, correctness criterion, relevant prior knowledge, usable operations, available assistance and tools, access conditions, budget and any other qualification that changes interpretation. These conditions qualify the characteristic of the tuple; they are not an additional bearer or a universal record kind.

E.24.PUB:4.1–4.2 distinguishes the expression X, reusable publication form F and carrier. When a comparison relies on F, identify its rules and how the selected X conforms to them. Several different expressions can follow the same F and yield different recovery results. A conclusion about a reusable form requires a stated selection of expressions and grounds for extending their results to that form. An unpublished draft can also supply X for an ESI comparison; identify the expression and available access directly.

Changing only expression can retain E. Adding, omitting or changing substantive claims can identify another episteme; use C.2.1 and the applicable source-to-target rule for that claim. In an explanation use, E.17.EFP's first screen distinguishes those branches when the difference matters. To isolate the effect of form, identify both expressions, hold the claims fixed and account for choices the form leaves open, including statement order (§5.3).

The presentation carrier belongs in the access conditions when rendering, resolution, searchability or availability affects extraction. Changing access can change the qualified result while E and X remain the same. Attribute that difference to the changed access conditions. Ordinary references to a page, diagram or file are sufficient when they identify the required account and expression without ambiguity.

#### C.2.8:4.3 - Correct recovery and the expression's contribution

Recover the relation’s participants, predicate, polarity, modality and consequential conditions by the stated source or criterion. Name differences directly for a qualitative comparison. To count, fix the unit and granularity. Relate edges to semantic relations before counting. Repetition in words, boxes or arrows adds no new relation.

A reader can correctly recover an unsupported assertion. To count warranted relations about the subject we need grounds in that subject. Credit a correction from memory to the reader. Prior knowledge also supplies vocabulary, notation and inference. ESI includes familiar structure the expression exposes. For attribution preserve the first response, actual help and returns to source.

**Does a clearer presentation leave the intended choice open?** A table may make two columns easy to compare and supply the choice of columns. To assess the comparison, credit what the reader recovers. To assess who found the distinction, [return to the work before the columns were supplied](../../library/reference/10-library-reference-9---open-ended-development-belongs-across.md#libraryreference9322---learning-to-choose-and-pass-on-a-way-of-reasoning). Improving one result can remove the occasion for observing the other.

#### C.2.8:4.4 - Positive direction and scale choice

Keep track of **which relations** the reader recovers correctly. Under comparable conditions ESI improves if the reader recovers every selected relation as before and adds another. If each adds something, keep the trade-off unless a justified scale resolves it. Equal counts may hide a decisive loss.

**What can I measure on the next reading?** Choose the required distinctions before seeing the responses. For each, find a change that matters and a nearby change that should leave the inference intact. Check the participants, direction, condition and consequence recovered. If the reader needs relations together, include the combined inference as a separate question. Count it once even when repeated.

**Who knows the question while choosing the material?** To assess one selection for several requests, keep it fixed as requests change (§5.3). A supplier choosing afresh each time may need less.

Count distinct relations established. With `s` established, `u` unresolved and `n > 0` required, the fraction lies between `s/n` and `(s+u)/n` before further constraints. Report false additions separately. A missing reply may settle delivery while leaving extraction unresolved.

Choose an order, count, fraction, nonnegative structural weighting or bit estimate. State what the units and weights mean. Changing the selected structure, granularity, denominator or weights changes the basis. Weighting by task utility gives a separate score. Declare the positive direction and use only operations valid for the scale (A.17/A.18). A missing required observation, denominator or criterion can leave the value open. Zero needs support.

For measurement use C.16 to connect tuple and measurand, scale, method and model, result and uncertainty. Qualitative comparisons and conditional designs need no human bit estimator.

#### C.2.8:4.5 - Reading results, estimates and robustness

Distinguish a design walkthrough, an observed reading and a formal estimate. What grounds this claim and under what conditions? Empirical claims about people need human evidence. An author can still make a conditional estimate.

**What does the response show?** Could a different relation or a supplied result explain it? Name the part established, what the reader missed and what remains unresolved. If the difference matters, locate the first choice where interpretations diverge. Look in the work itself. If necessary vary a premise and let the reader revise. This shows a new choice. To establish an earlier choice use evidence from that occasion. If either way serves, allow both.

For unaided recognition keep the first response before helping. For a cold reading use the publication, its prerequisites and the intended reader's background. You may supply case facts. Naming a relation can test application. Leave the choice open to test selection. Credit instruction added by the prompt to that help. Repair the publication (F.19) before crediting it with the instruction.

For each reader and expression record which distinctions they recovered. Compare expressions for equally prepared readers doing the same work with comparable access. To compare preparation, hold expression, work and access steady. If one reading teaches the next, compare first readings in similar groups or study the sequence as a lesson.

Recovering all four of four required relations attains the maximum for that reading. One success alone cannot establish reliability across readers. A failed attempt leaves untried alternatives open. Derive bounds from the procedure where possible. For transfer or robustness seek a derivation or comparison covering the variation. Obtain a further reading if commissioned or still needed. Success with help establishes only the assisted result.

#### C.2.8:4.6 - Relation to epiplexity and MDL

To estimate ESI by a coding model, map the episteme and expression to data D, the observer’s operations to a model class and the selected structure to what the model term measures. What survives the mapping (C.29)? How is prior knowledge given? Conditional program length may omit familiar structure the reader recovers.

Finzi et al.'s computational epiplexity selects a time-bounded probabilistic program by a two-part coding criterion. Writing D for the model's data variable gives:

~~~text
P* = argmin over P in P_T of ( |P| + E[-log2 P(D)] )
S_T(D) = |P*|
H_T(D) = E[-log2 P*(D)]
~~~

Ties favour the shorter program. Its length `S_T(D)` is the structural information, or epiplexity. The expected residual data length `H_T(D)` is the time-bounded entropy. Use the same prefix machine and coding convention. Each eligible program must sample its distribution and evaluate its probabilities within the bound. Give both sides the same declared prior information for a conditional comparison. Charge any decoding work the budget covers. Finding the program can cost much more than running it. [Finzi et al., v2, §§3–4](https://arxiv.org/pdf/2601.03220v2#page=10)

**Can I try only a few programs?** Separate program bits and expected data bits for each eligible candidate on one source. Minimise their sum over those tried, breaking ties as above. With known expectations this bounds the optimum sum from above. An untried program could improve it by spending more bits on either term and saving more on the other. The selected program length need not bound epiplexity from either side. An exact comparison over a finite catalogue settles its own optimum. For sampled losses report uncertainty.

Total code length, text length and model size alone cannot supply ESI. Compare descriptions directly where ordinary field methods suffice. Learning to recover a structure from a short call can shorten a rival account too (C.39.SMS §4.4). For programs on one source, equal expected data lengths cancel. Otherwise include their difference. Neither program length nor preference establishes comprehension. Predict which further relation this reader can recover on fresh material. Where does that prediction differ from one based on prior performance, time and help alone? Which errors would change what you teach or supply?

**Can we make a relation usable without adding facts?** A lesson record distinguishes choosing material from supplying criteria. Suppose the teacher or the learner can take either role. Who chose the cases (A)? Who supplied the criteria (B)? Did the same participant do both (S)? Allow all four possibilities. Knowing any two answers gives the third. Compare A and B, or use A and S to recover B. With more participants, “different” can leave several alternatives.

Write two bits before learning which question will be asked. Let the question alone determine which bit to read. Writing A and S instead of A and B makes S readable but leaves B out of reach in one read. Each field can settle at most one question. Any two answers can vary independently, so they need four distinguishable readings. For exact recovery of all three, keep a third field or enable the reader to use both together. Can the writer compute S? Check the match by lesson first.

**Which question should we make easy?** Suppose all four cases are equally likely. Draw a question independently with known probabilities. Score the assigned probability of the right answer by its negative base-two logarithm. Reading the answer permits zero loss. With either other answer alone both possibilities are equally likely, so the best predictor spends one bit. Replacing B by S therefore saves `Pr(S asked) − Pr(B asked)` bits per question on average.

Can any two binary fields do better than storing the two most requested answers? Two questions must share a field. Their answers together carry two bits of entropy. One field removes at most one bit. Their best expected log losses are the separate conditional entropies. These sum to at least the joint remainder ([chain rule and conditioning](https://web.stanford.edu/class/ee377/lecture-notes.pdf#page=22)). Weighting each loss by at least the smallest question probability gives that probability in bits as a lower bound. Storing the two most requested answers attains it.

**What would adding S do?** For the question about S, adding that field to A and B reduces the best one-read loss by one bit. That is [conditional predictive V-information](https://aclanthology.org/2021.emnlp-main.122.pdf#page=9) for predictors that read one field and can ignore extra inputs. For readers able to compare A and B the best loss is already zero. Neither figure measures epiplexity. A trained predictor may miss the optimum. Count encoding, learning and reading effort separately.

#### C.2.8:4.7 - Articulation, effort and useful change

C.2.4 rates explicit articulation. ESI can differ at the same AE level. Difficulty alone leaves articulation open. Compare extraction effort separately. Will recovering more displace more valuable work? Use C.11.CRC/C.11 for cost, protected results and value. An existing explanation may suffice. For changes consider C.37 for representations, A.6.3.NAR for narrative order and source recovery or the relevant instructional or domain method.

Stop when recovery answers the question. For capability (A.2.2:2.1), distinguish explaining a Method from using it with specified support. For learning, provision or misleading practice feedback use E.23.CDI:4.2.1. Does access to a source help more after practice? With access assured, is practice worthwhile? Compare separately (E.23.CDI §4.2.2).

### C.2.8:5 - Archetypal Grounding

#### C.2.8:5.1 - Architecture account in prose and a diagram

For a service engineer tracing dependencies, does adding a diagram make the same four architecture claims easier to recover? Compare the expressions against what the engineer must recover. The prose states:

> The API returns “stored” only after the Store confirms a durable write. Reports read a Replica updated from Store and may lag by five minutes. A synchronous report query to Store was rejected because report bursts must not delay request writes. If required report freshness becomes one second, reconsider the replica update design.

A second expression adds this diagram while retaining those four sentences:

```text
API returns "stored" <--only after-- Store confirms durable write
Store --source of updates to--> Replica --read by--> Reports
```

The reader is an engineer familiar with durable writes and replicas. Select these four relations:

- the acknowledgment dependency;
- the report-source/lag relation;
- the rejected alternative with its reason;
- the reconsideration condition.

Both expressions expose the same claims; the described architecture is unchanged. Compare recovery with the same three-minute budget and source access. The diagram's presence alone establishes no advantage.

“Reports read the Replica” locates the source. Someone following the diagram alone could say this without knowing why the designers rejected queries to the Store. To test discovery, leave the choice of what to investigate open. To test the reason directly, ask what failure the design was intended to prevent. Look for the link between report bursts and delayed writes.

Suppose readers demonstrate three relations with prose and four with the combined expression. Name the additional relation. Did readers see a source paragraph only before the second reading? Did the same reader see both versions? Assistance or prior reading could explain the difference.

**Can they use the relations together?** Tighten freshness to one second while bursts can still delay writes. Can the reader reopen the update design without assuming direct queries are safe? Changing only a decorative arrow colour should leave the decision intact. A reader might recover the trigger and the reason separately but drop the reason on reopening. The count of four would miss that loss.

The account gives a reason to reconsider and leaves the replacement architecture open. C.33 can record the recovered structure and where to return for that next question. Adding a prerequisite explanation for readers unfamiliar with replication changes the account if it supplies new claims.

#### C.2.8:5.2 - A technical pattern's explicit plan

In C.2.4 §13.2 a planner can recover who isolates Pump P-17, replaces the seal and restores service only after LT-9 passes (AE4 for the planning use). Can a dispatcher recover permission to restore service **as soon as** it passes? The plan leaves that open. A reader who keeps the prerequisite and reports this gap has read the dependency correctly.

To perform LT-9 a maintainer also needs the procedure. Compare which required test relations that reader can recover with the available access. Check actual performance separately.

#### C.2.8:5.3 - An observer with a two-statement budget

Account E gives four edges. Form F lists each directed edge once, one per line, in any order. Order belongs to the expression. Observer O reads the first lines up to a fixed budget, then returns every two-edge path supported by those edges. Start with a budget of two lines.

| Expression | Statement order | Paths recovered out of A→B→C and A→D→C |
| --- | --- | --- |
| X1 | A→B, B→C, A→D, D→C | A→B→C (1 of 2) |
| X2 | A→B, A→D, B→C, D→C | None (0 of 2) |

Changing the order can also give O just the other path. Which one will a successor need? If the writer knows and can choose the order, two lines suffice. If either path may be requested after reading stops and access ends, **even raising the budget to three lines cannot suffice**. Each path needs both its lines and they share none. With four lines, both expressions work.

In general, for this procedure and a list of required two-edge paths present in the account, mark every edge they use. Any adequate prefix must contain all the marks. A writer free to reorder can put those distinct edges first, so their count gives the minimum. If the writer has to preserve the order, read through the last required edge. If the observer can infer unreported facts, revisit necessity (C.2.7 §4.1.2).

These results follow from the reading algorithm. Human comprehension and a Finzi estimate need their own evidence.

#### C.2.8:5.4 - A whole-framework architectural rationale

A framework maintainer has several individual pattern-quality results and needs to decide what they establish about the framework as a whole. E.4.FPF:3–4 explains the different questions: E.21 evaluates a pattern; E.2.DA evaluates whole-FPF Pillar adequacy. The selected structure is this relation between the two scopes and the corresponding return.

For a reader who can already use those evaluation questions, the existing rationale and direct links may be sufficient. A less prepared reader may need the questions explained before the links are useful. An ESI comparison checks recovery of that scope distinction and next return under stated preparation and access. Counting the account's headings would not answer it.

### C.2.8:6 - Bias-Annotation

Selecting only easy or already familiar relations can make an account look strong while excluding what the receiving use needs. Derive the selection from that use or a declared research question before comparing expressions, and retain consequential losses.

Author familiarity can hide a prerequisite or make a correct expert response seem attributable to the text. Preserve actual help and source use when that distinction affects the conclusion. For a reader class, state relevant variation rather than treating one prepared reader as representative of everyone.

A coding model can privilege structure useful to its model class. Keep that selection and its correspondence visible when applying the estimate elsewhere.

### C.2.8:7 - Conformance Checklist

Use this checklist when a characteristic claim or comparison must be relied on or carried to another use. An ordinary local comparison may keep the same information in prose.

| Check | Required content |
| --- | --- |
| `CC-C.2.8-1` Aspect and arity | An ESI claim SHALL retain the episteme, expression and observer, with the selected structure and material comparison conditions recoverable. |
| `CC-C.2.8-2` Correctness | The claim SHALL state the relevant source or criterion and distinguish content recovery from a stronger warranted-world conclusion when that distinction matters. |
| `CC-C.2.8-3` Comparison | A claimed difference SHALL identify changed claims, expression, reusable-form rules, preparation, access, help, operations or budget where they can explain the result. |
| `CC-C.2.8-4` Scale | A numerical value SHALL name its scale, structural unit or denominator and method. Ordered scales SHALL retain the positive structural direction; missing basis SHALL remain distinct from zero. |
| `CC-C.2.8-5` Grounds | An observation, design estimate or formal-model estimate SHALL retain its grounds and their scope. When different readings permit the same answer, identify which selected relations the evidence supports. Prior-expertise correction and additional assistance SHALL be attributed separately where consequential. |
| `CC-C.2.8-6` Formal estimate | An epiplexity or other mathematical estimate used as ESI SHALL have the model correspondence required by :4.6; a claimed measurement SHALL satisfy C.16. |
| `CC-C.2.8-7` Distinct results | Amount SHALL remain distinguishable from articulation, extraction effort, task utility, evidence strength, learning and robustness. |
| `CC-C.2.8-8` Cold recovery | A publication-reading claim SHALL distinguish case facts from an explanation of the instruction supplied only by the test. |

### C.2.8:8 - Common Anti-Patterns and How to Avoid Them

| Observed or invited mistake | Repair |
| --- | --- |
| A fully articulated account is assumed equally recoverable by every reader | Retain its AE result and compare ESI for the selected reader preparation and budget. |
| The expert fixes false text, and the corrected relation is credited to that text | Preserve the initial answer and identify the correction supplied by expertise; repair the expression against its source. |
| Source-return links or a transfer test raise an amount score by their mere presence | Use source return as available support and transfer as its own tested result; compare the structure recovered under those conditions. |
| A missing denominator is scored as little structure | Return the missing comparison basis. Assign zero only when the declared scale and the result's grounds support it. |
| Fewer words, more boxes or a larger model are used as the structural measure | Identify the selected semantic structure and justify the representation or model correspondence. |
| A richer explanation is chosen despite a sufficient incumbent and no worthwhile gain | Compare the finite change's contribution and cost through C.11.CRC/C.11. |

### C.2.8:9 - Consequences

A shared characteristic lets an author compare forms without confusing them with the account's identity or the described architecture. It also lets a domain evaluation consume structural recovery while keeping its other results intact.

Account for material preparation, selection and access. A diagram, different order or prerequisite helps if it exposes worthwhile structure. For measurement or causal attribution use evidence suited to that claim. Reuse a result while its conditions hold. Reconsider it when the account, expression, form rules, selected structure, preparation, operations, help, access, budget or correctness criterion changes.

### C.2.8:10 - Architectural Rationale

Why three bearers? Fixing E and the form F still permits the two orders in §5.3. Fixing X still leaves open who reads it and how. Record E, X and O with those conditions. An advantage of one order need not extend to its whole form.

A plan can state a prerequisite completely without teaching a procedure. A diagram can reveal a dependency without settling a design decision. These cases separate articulation, structural amount and task adequacy. Even two estimates of structural amount, such as a path count and a coding estimate, need a justified correspondence and scale before their values can be compared.

### C.2.8:11 - SoTA-Echoing

The computational line in Finzi et al. supplies a bounded-observer structural-information model. Adopt its observer dependence and separation of structural amount from downstream task relevance; adapt its formal use through the correspondence in :4.6. A computational estimate does not by itself establish human reading or learning effects. [Finzi et al., v2](https://arxiv.org/pdf/2601.03220v2)

MDL supplies the historical model-selection background: compare a model's description with the data description it permits. A small adequate model may explain rich structure, so minimizing total code length and comparing extractable structural amount must retain their different questions. [Grünwald's MDL account](https://homepages.cwi.nl/~pdg/book/book.html)

For human explanation, current preparation-sensitive research supplies a different constraint. The 2025 expertise-reversal meta-analysis supports treating assistance and prior knowledge jointly, with variation by population and domain. Adapt that result as a requirement to qualify a relevant reader comparison, not as an ESI scale. [Tetzlaff et al.](https://doi.org/10.1016/j.learninstruc.2025.102142)

The two 2025 biochemistry populations showed different near-transfer sequencing effects and no significant sequence effect on far transfer. The useful implication is to identify the knowledge and task conditions tested rather than infer a universal instructional sequence from a general expertise label. [He, Fiorella and Lemons](https://link.springer.com/article/10.1007/s10648-025-09993-3)

[De Schipper and colleagues](https://doi.org/10.1186/s40536-025-00259-6) used records of interactions with a mathematics task to investigate solution strategies. Some groups were difficult to interpret. For an inference about how someone worked, compare the traces the proposed strategies could have left. A trace that both could produce can leave the choice unresolved.

At comparable effort, ordinary source-based reconstruction often answers which needed relation became available. Use it for that question. Select a coding estimate, repeated reading or transfer observation only when its distinct possible results can change the claim or next action. Reopen a model correspondence or empirical generalization when new evidence contradicts the qualified use.

### C.2.8:12 - Relations

- **A.17/A.18 and C.16:** arity, characteristic/scale legality and the measurement chain for a measurement claim.
- **C.2.1 and E.24.PUB:** identity of the expressed episteme and the distinctions among its expression, reusable publication form and presentation carrier.
- **C.2.4:** degree of explicit articulation and its receiving-use thresholds.
- **C.29:** choosing or transferring a mathematical representation, or resolving reliance beyond its supported correspondence, when that question remains for a formal structural-information estimate.
- **A.2.2:2.1 and E.23.CDI:4.2.1:** Method-relative capability and the acquisition or provision choice that can consume a recovered Method structure.
- **C.33:** captured and missing structure, sufficiency and source return for an architecture use.
- **A.6.3.NAR and E.17.EFP:** narrative construction and explanation-faithfulness uses that consume structural recovery.
- **C.11.CRC/C.11 and C.37:** marginal comparison and choice, and selection of useful representations.
- **F.19 and A.19.ECS:** precise recoverable instruction, and construction of a domain evaluation that may use this characteristic.

### C.2.8:End
