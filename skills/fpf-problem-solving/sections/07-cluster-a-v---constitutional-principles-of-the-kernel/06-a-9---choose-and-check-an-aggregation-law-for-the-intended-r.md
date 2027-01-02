## A.9 - Choose and Check an Aggregation Law for the Intended Result

> **Status:** Stable

### A.9:1 - Context

**Use this when** you need to combine inputs, choose what to send for a later combination or check a proposed change to the calculation. Which law gives the intended result under the conditions of use? Which property must the calculation preserve? The same input values can support different operations: component success probabilities combine differently for “both succeed” and “at least one succeeds”. Reordering functions can change their result even when the notation looks like an ordinary fold.

The first useful result is a justified combining law with its applicable conditions, a supported limited result or bound, retained separate inputs, or the missing premise. Reuse an adequate domain law and its current applicability result without creating another A.9 record.

**Non-use boundary.** B.1 governs whole/part construction, C.29 governs mathematical representation and correspondence, and ULSAM performs an explicitly selected CHR fold over admitted measures. None supplies one universal aggregation algebra. Use their results when they already answer the question; A.9 supplies only the unresolved law-selection or property check. Composition of functions or Methods does not require a measured quantity merely to enter this pattern.

### A.9:2 - Problem

| Failure | Practical consequence |
|---|---|
| An operation is chosen from the numbers alone. | A sum, minimum or product answers a different question from the one the receiver needs. |
| A roll-up hides dependence, overlap or interaction. | Repeated evidence is counted as independent, or component claims are promoted to an unsupported whole claim. |
| Reordering or repartitioning is assumed harmless. | Ordered Methods or numerical computation return a different result. |
| Failure of an aggregation model is treated as a new whole. | A repairable model premise is confused with the independent identity question. |

### A.9:3 - Forces

| Force | Tension |
|---|---|
| Simple operation, faithful meaning | A compact formula must still express the intended result under the subject model. |
| Reuse, changed conditions | Retain a justified law while reopening the dependence or applicability premise that changed. |
| Local work, combined result | Parallel or separate computation helps only when its recombination preserves what the receiving use needs. |
| Useful answer, incomplete basis | A bound or separate inputs can be a better answer than an unsupported scalar. |

### A.9:4 - Solution — Select the Law Before Relying on Its Result

1. **Name the intended result and operands.** State the recipient’s question about the combination, which inputs contribute and any proposed operation. Does the decision require an exact value, a threshold judgement or a particular calculation as a deliverable? For reliability, specify which combinations of component outcomes count as success for the whole. One rule requires all components to succeed. Another requires at least one. For a composed Method or function, retain the intended order and participant meanings.
2. **Recover the subject model and conditions.** Trace what each input contributes and where two contributions might share a source or affect one another. For a success report, trace the signal back to the events that can trigger it. Try losing one input and then several together where the conditions permit. A shared power supply can disable both probes even if the probes never affect each other. Check for such dependencies, overlaps, interactions, grouping and numerical conventions where they change the result. For quantities, also recover the Characteristic, Scale and any applicable units. Recover measurement conditions when measured values are used. Use C.29 when the representation or its correspondence to the subject is unresolved; mathematical notation alone is not that correspondence.
3. **Select a justified law.** Use the domain source or Method that supports this operation for this result. Reuse its current applicability judgment when adequate. If the source gives only the model, express the intended result in terms of what can happen together. Use the relations in that model to derive a calculation or bound from the available inputs (§4.1). If the grounds still fall short, identify the missing relation, information or argument.
4. **Check the property the move needs.** Derive it for the allowed inputs and changes of order or grouping. A bound needs a model that warrants it. For numerical reproducibility, decide whether to preserve an exact value, the same bits or an error bound. For a guarantee, explain why the argument covers every permitted calculation. Use a warranted test for the claim it can settle (§4.1).
5. **Return the warranted answer to the decision.** Apply the law or bound justified by the available conditions. For an “at least” threshold, a lower bound at or above it establishes a pass. An upper bound strictly below it establishes a failure. If the available grounds still allow both outcomes, identify the missing distinction. Give an exact value when the question calls for it and the evidence fixes it. If a condition changes, reopen the conclusions that used it. Pass a selected CHR measure fold to ULSAM. Use B.3 for a claim requiring assurance.

Describing the choice does not perform the fold, establish parthood or authorize reliance. No additional record is needed when the law, inputs, conditions and answer are already recoverable in the working account.

#### A.9:4.1 - Select Only the Relevant Property

| Property or legacy code | Question and applicability |
|---|---|
| Singleton base case — **IDEM** | If the construction has this requirement, does a one-element input return the corresponding element? This differs from algebraic idempotence `x ⊕ x = x`. Repeated sources need their own dependence treatment. |
| Reordering — **COMM** | Commutativity permits swapping the two inputs to one operation. Can you realise the proposed reorder by such swaps alone? If it changes which inputs combine first, check the new grouping too. Exchanging inputs says nothing by itself about statistical independence. |
| Repartitioning or moving computation — **LOC** | Do the declared decomposition, recombination and numerical conditions preserve the required result? Exact arithmetic and floating-point implementations may answer differently. |
| Weakest-part bound — **WLNK** | Does the specified result and dependency model justify this bound? A bound need not be the exact result, and it is not a cap on every aggregate. |
| Monotonicity — **MONO** | Under which input/output order and side conditions can improving an input not worsen the result? Interactions can defeat the proposed claim. |

**Can I combine local results and let the original inputs go?** Write the required answer in terms of the inputs. Replace each local expression by the result the group will send. Simplify using the relations between inputs. Can the recipient evaluate what remains with the other information available in time?

To test an exact answer, take any two allowed combinations giving the recipient the same information. The answer must agree. If it always does, [any compatible combination gives the answer](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer). For a short finite list, keep one answer for each attainable combination of reports and local information the recipient will have in time. For a large calculation, check the time and storage the simplified expression needs. If answers differ, try retaining a distinction available to one of the senders and repeat the comparison. If only the threshold matters, stop as soon as a bound settles it. A separate request for the value or for the calculation still stands. If the result must combine again, include every permitted continuation in the question.

**What does each group need to send?** Fix the conditions known to all. Suppose finitely many groups each send one report based only on their own inputs. All combinations of those inputs are possible and the recipient must recover the exact answer from the reports alone. Take one group. For each possible local input, work out how the answer depends on the other groups’ inputs. Treat this as a function or, for small finite sets, a row of answers. Give different rows different reports. Otherwise, at a column where they differ, all reports would agree and the recipient could not choose the right answer. Identical rows can share a report. Where feasible, agree on a representative input for each distinct row and send its identifier. To see why this works, replace one group’s input at a time by its representative. Each replacement preserves the answer, so the recipient can calculate with just the representatives.

If inputs are linked, intermediate replacements may be impossible. A shared constraint can force several inputs to change together. Compare whole combinations giving the same reports. Include anything the recipient learns independently in time. Suppose this information and the possible inputs are unaffected by the choice of reports. To design reports for a small finite list of allowed combinations, mark each pair that requires different answers and that the recipient’s other timely information would leave indistinguishable. At least one sender must distinguish that pair. Assign each such pair to one sender whose own inputs differ across it. If a pair has no such sender, these sources cannot supply the answer. For each sender, join the two local inputs of every assigned pair. Give each local input one report from that sender’s available list, using different reports at the ends of every link. Try other assignments and label choices if the lists run out. Any working scheme would supply such an assignment, since some sender’s report must differ for every marked pair. Conversely, the reports now separate every marked pair. For each possible combination of reports and other information, list the allowed inputs that could give it. They agree on the answer, so the recipient can use any one of these combinations of inputs to compute it. This search assumes reliable timely delivery and freedom to set each sender’s report as a function of its own input. Check any further restrictions before using it.

**How often will the combination work?** Define a trial of the whole and what counts as success in it. For a finite nonempty group of components let `pᵢ` be their individual chances of success on those trials. Under mutual independence, all succeed with probability `∏ pᵢ`. At least one succeeds unless all fail, giving `1 − ∏(1 − pᵢ)`.

With only those individual probabilities, the chance of at least one success lies between `max pᵢ` and `min(1, Σ pᵢ)`. The union includes each event and counting separately counts overlaps again. Both limits are possible. Here we are free to choose any joint distribution with these marginals. For a particular assembly, retain any further restrictions on joint outcomes (see “What overlap would settle the question?” below). Choose a point uniformly on a circle of circumference one. Each event occurs when the point falls in its arc of length `pᵢ`. Start all arcs together to nest them, or lay them end to end, continuing round for any remainder. To bound the chance that all succeed, apply the same bounds to the union of failures and subtract from one, reversing the limits.

**What overlap would settle the question?** For two events, add their probabilities and subtract the probability of both to count their union once. More generally, assign a probability to each set of components that could succeed together while all the others fail. Include the empty set if all can fail. Require nonnegative values summing to one. Equate each known probability to the sum over the sets in which its event occurs. Add the probabilities of precisely those sets that meet the chosen success rule. [Eliminate the known contributions](../09-part-c---kernel-extension-specifications/30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution) or minimise and maximise the desired sum under the joint constraints. If no distribution fits, revisit the model and the evidence. If two distributions give opposite verdicts, look for a set of successes on which they put different probabilities. Could you observe that combination? Impose what you could learn, including uncertainty, and repeat the bounds for each possible report.

**Can I move the calculation?** Start with the operation that uses the value. How much error can it tolerate, and when is the value needed? Allow for transmission and computation. Try combinations of error and delay that can occur together, including a missing update where possible. Check the effect against the required result. In a feedback loop, derive the next input from the response to what the receiver actually uses then. Follow its consequences through the [closed loop](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions). To establish that two calculations are parts of one control Method, identify the procedure that combines them (B.1.5). Check whether the allocation describes the installation, proposes a change or groups functions for analysis.

For example, a station controller sends a pump speed setpoint to a drive. The drive corrects its output using sampled speed. Will both the reference and the reading still arrive in time at the new location? A bound on tracking error depends on how the controller, drive and pump respond together under that timing and the operating conditions.

#### A.9:4.2 - Keep Whole Reidentification Separate

If observations defeat a law's premise, reopen the model, applicability conditions and resulting claim. B.2 is needed only when the current question also concerns whether the existing whole still satisfies its identity rule. A failed aggregation model alone neither identifies a new whole nor establishes a Meta-Holon Transition.

### A.9:5 - Archetypal Grounding

These six cases are constructed model checks, not empirical performance reports. Read each row from the intended result through its model to the warranted answer.

| Intended result and stated model | Selected law, result and limit |
|---|---|
| Total of disjoint exact resource contributions 2 and 3 on one additive quantity scale | Addition gives `2 + 3 = 5` under B.1.6. No weakest-part cap applies to this total; exceeding either part creates no new whole. |
| Probability that both independent components succeed, with probabilities .9 and .8 | The joint-success model selects multiplication: `.9 × .8 = .72`. A minimum would not calculate that probability. |
| Probability that at least one of those same independent components succeeds | The alternative-success model selects `1 - (1-.9)(1-.8) = .98`. Identical marginals and unchanged components support a different law because the intended event changed. |
| Apply `f(x)=x+1` first and then `g(x)=2x` on the reals | `g(f(x))=2x+2` differs from `f(g(x))=2x+1`. Keep the order; no Characteristic or measurement Scale is required for this function-composition claim. |
| Reorder or repartition disjoint exact additive resource contributions | Exact addition permits the stated reorder and regrouping. That argument establishes neither arbitrary floating-point regrouping nor independence of repeated-source evidence. Check the numerical and source conditions when they matter. |
| Independence is no longer warranted. The decision requires a joint success probability of at least .70, with success probabilities .9 and .8 over the same trials. | The two failure probabilities are .1 and .2. The probability of either failure is at most their sum, .3, so both succeed with probability at least .70. Accept that threshold. Joint success is at most .8, so a threshold of .85 would fail. The earlier .72 and .98 calculations for joint and alternative success lose their independence premise. |

A data logger records a pair exactly when both probe reports arrive in the sampling window. An indicator lights exactly when at least one arrives. For independent arrivals the first two reliability calculations give the chances of a record and a light on the same trial.

For the additive construction, the singleton base case returns 2 from the one-element input `[2]`. It does not claim `2 + 2 = 2`. Nor does writing the same observation twice create two independent observations.

In the reliability case without an independence assumption, if the failures are disjoint, joint success is .70. If the .1 failures are all among the .2 failures, it is .80. Both arrangements have the stated marginals. A threshold of .75 therefore remains undecided from those marginals alone. The subject is the same assembly throughout.

### A.9:6 - Conformance Checklist

| ID | Requirement | Purpose |
|---|---|---|
| **CC-A9-1** | Name the intended result, inputs and the subject conditions that justify the law or bound used to answer the question. Add Characteristic, Scale and any applicable units for the quantitative branch; recover measurement conditions when it uses measured values. | Recover what the result means without excluding non-quantitative composition. |
| **CC-A9-2** | Select only the property needed by the current action and supply its applicable argument or warranted test. Distinguish singleton identity from idempotence and repeated-source handling. | Avoid a compulsory universal algebra. |
| **CC-A9-3** | Claim order or partition independence only under the model and recombination/numerical conditions. | Preserve lawful sequential or parallel composition. |
| **CC-A9-4** | Use a weakest-part bound only for a result and dependency model that justify it; distinguish a bound from a calculated value. | Prevent both unsupported optimism and a false universal cap. |
| **CC-A9-5** | Return the conclusion warranted for the intended use. If a proven bound settles the threshold, give that decision. If the requested value or decision remains open, give the useful conclusion and the premise still needed. Reopen a conclusion when its supporting condition fails. | Answer a threshold decision even when the exact aggregate remains unknown. |
| **CC-A9-6** | A claimed Meta-Holon Transition satisfies B.2's existing-whole comparison and the candidate whole's identity rule. | Keep reidentification independent of a model failure. |

### A.9:7 - Consequences

The practitioner can explain why the chosen operation answers the question and what would defeat it. A combined result remains usable only while the stated model and conditions apply. Lawful reordering or repartitioning can support distributed calculation.

The cost is recovering the domain meaning, dependencies and any property required by the action. A sufficient existing law can make this cheap. When its basis is absent, a qualified bound or retained inputs preserves useful information and exposes the missing premise. Whole recognition uses A.1; use B.2 for a remaining whole-reidentification question.

### A.9:8 - Rationale

A common Γ notation locates a construction but cannot choose between joint success, alternative success, additive accounting and ordered composition. Those results have different laws even when some inputs or symbols coincide. Selecting the receiving meaning before the operation prevents a syntactically valid calculation from answering the wrong question.

Checking only the needed property also keeps the burden proportionate. A request to reorder exact additive contributions requires a different argument from a safety bound or a floating-point reproducibility claim. Retaining that distinction preserves a supported result while a different property remains unknown.

### A.9:9 - Relations

| Pattern | Contribution and boundary |
|---|---|
| A.1 and B.1 | Identify the whole, parts and construction when those are the subjects; they supply no universal aggregation algebra. |
| A.7 | Keeps the mathematical operation, its subject, performed Work and claims about its result distinct. |
| A.8 | Tests a proposed durable U-kind's universal-core placement only when that separate admission question is live. |
| C.29 | Governs the mathematical representation and its subject correspondence; domain theory supplies the application law. |
| A.19.CN, A.19.CHR and A.19.ULSAM | CN records the selected characteristic basis and aggregation claim; ULSAM operates the selected CHR fold under its own admissibility and scale rules. A.9 settles an unresolved choice or needed property before reliance. |
| B.1.5 and B.1.6 | Supply Method-composition and resource-accounting rules for those uses. |
| B.3 | Supplies assurance when the receiving claim requires it. |
| B.2 | Governs whole reidentification independently of aggregation-law failure. |

### A.9:10 - Application situations

Use the method to decide how to combine inputs or which local results will suffice for that combination. Such choices arise in resource combination, joint or alternative reliability, control composition, numerical regrouping or ordered Methods. Use the subject source for the intended result and its applicability.

### A.9:11 - SoTA-Echoing

**Practice question.** Which law, and which property check, preserve the intended result when dependence, order or numerical interpretation matters?

The selected line separates the subject model from the permitted computation. For the reliability branch, the NIST/SEMATECH *e-Handbook*, [§8.1.8.2, series model](https://www.itl.nist.gov/div898/handbook/apr/section1/apr182.htm), and [§8.1.8.3, parallel model](https://www.itl.nist.gov/div898/handbook/apr/section1/apr183.htm), supply competing laws with their independence and failure-event assumptions.

**Adopt** the event-first choice for the non-repairable or first-failure models above. [Endre Boros, *Polynomially computable sharp probability bounds*, PDF pp. 13–19](https://rutcor.rutgers.edu/Boros.pdf#page=13) gives the Fréchet bounds and Hailperin’s formulation by sets of events. Section 4.1 derives the limits and uses the same unknowns to find what a further joint observation would have to distinguish. Listing sets can take exponential space. Use a sufficient bound directly.

For computation, [MPI 5.0, §7.9.1, Reduce](https://www.mpi-forum.org/docs/mpi-5.0/mpi50-report/node132.htm), supplies the practical comparison. Its reduction contract permits regrouping under associativity and, where applicable, reordering under commutativity. It also recognizes that floating-point addition can change under those freedoms and advises enforcing an evaluation order when the application requires it. The source supplies both a parallel-reduction default and an explicit-order alternative, not proof that a caller's domain operation has the assumed properties.

**Adapt** this contract distinction in §4 step 4 and the `LOC` question. Given the same operands and required result, check all changes of order and grouping that the proposed reduction permits. A tree reduction can serve when the properties or error bounds warrant the required result. An explicit ordered fold is the stronger answer when a particular evaluation order is part of the required result. It preserves that result at the possible cost of parallelism; it does not become the most accurate summation algorithm merely by fixing order. **Reject** treating acceptance by a reduction interface as evidence that rearrangement is harmless.

For a constructed binary64 calculation with round-to-nearest, ties-to-even, `(10^16 + (-10^16)) + 1` yields `1`, while `10^16 + ((-10^16) + 1)` yields `0`. The inputs, two additions and operand order are the same; grouping alone changes the answer. If the receiver requires the left-associated result, the second calculation fails that requirement. If a justified receiving tolerance permits both, this example alone does not forbid regrouping. Both candidates can be compared from the same operands and result requirement before choosing an implementation.

Reopen the selected law when the intended event or dependence model changes. Reopen only the affected computation claim when the numeric representation, allowed error, grouping or order changes. A stronger reduction method matters when it preserves the required result with a preferable cost; its speed alone does not establish the domain law.

### A.9:End
