## NOT.3 - Give Expressions an Operative Interpretation

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### NOT.3:1 - Problem frame

**Use this when** a notation can form expressions, but its users lack a clear way to obtain the consequence those expressions are supposed to support. A legend may explain the signs while leaving the reader to invent how to combine, inspect or manipulate them.

Start with one question an expression should help answer. Give its relevant parts an interpretation, supply the operations needed to read them together, and follow that reading to a result. A useful first result can also be a located gap: a value, interpretation rule or reader capability that must be supplied before the question can be answered.

An **operative interpretation** here connects what an expression stands for with what a prepared reader can do to obtain a needed consequence from it. Reading can involve calculation, inspection of a diagram, rule-based manipulation or enactment. The operations and preparation depend on the intended reader.

The designer needs the intended subject account and the operations on which the reading depends. The first example uses elementary Boolean reasoning, explained in the case; the temporal example uses addition and interval comparison. A machine implementation is a further construction when required.

Use an existing interpretation directly when it already supplies the needed reading. A.6.3.RT.OE addresses building an operative expression under an available scheme. Use the present method to develop or repair the scheme's interpretation and its reading operations. NOT.2 addresses missing grouping, binding and connection rules.

### NOT.3:2 - Problem

How can a notation's interpretation give its intended reader a usable way to obtain a consequence, while keeping the conditions of that consequence recoverable?

Assigning names to marks can leave their combined use unexplained. Assigning a mathematical meaning can specify an answer without providing a way to obtain it. A familiar reader may bridge either gap from experience while a new reader cannot tell which operation is missing.

### NOT.3:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Meaning and obtaining | An expression can denote a result that the available reader cannot compute or recognize. |
| Local rules and whole expression | A reading of each component must account for their composition and context. |
| Useful tacit skill and recoverable preparation | A trained perceptual or manipulative operation can be efficient but unavailable to another reader. |
| Several reading routes and one required consequence | Different routes can expose different structure or cost different effort while agreeing on the intended answer. |
| Represented condition and actual occurrence | A model can imply a result without establishing that the described situation obtained. |

### NOT.3:4 - Solution

**Choose what the reader must obtain → interpret the parts and their composition → construct the reading operations → derive the required answer or establish the procedure for the promised expressions → retain its conditions of use.**

#### NOT.3:4.1 - Choose what the reading must produce

State the question, the expression and the information available outside it. Identify what would count as a useful result. Examples include the value of a formula, a permitted next action, whether two intervals overlap, or a consequence of a diagram's relations.

Distinguish obtaining the expressed answer from establishing its use in the subject matter. Reading an interval from a schedule can answer what is planned; establishing what happened requires relevant observations and grounds for interpreting them. The interpretation should identify which question it answers.

Specify the reader's available operations. It may be reasonable to presuppose arithmetic, following a visible connection or a trained movement. Expose a less familiar operation if the intended reader could otherwise mistake its absence for a defect in the expression. A short prerequisite explanation can suffice; a capability that requires practice belongs in the appropriate learning method.

#### NOT.3:4.2 - Interpret components, composition and context

For the parts used by the question, specify what they denote or instruct and how their combination is interpreted. Include grouping and reference rules from NOT.2. An arrow may supply an input to an operation, express a precedence condition or prescribe a movement; try each plausible reading on a use that separates them. An ordering alone can leave the second operation free to use a different input. For an existing scheme, check its convention and evidence of use. If designing the scheme, choose the role that lets the reader perform the required operation.

Give the interpretation of a compound expression in terms that permit its use. For a compositional mathematical scheme, interpret the parts and then apply the corresponding operation to their interpretations. MATH.5 and MATH.18 develop that construction and its preservation questions. When context contributes to interpretation, include the relevant context among the inputs.

**When can the reader stop early?** Keep the observations already made. Allow every reading of the observed parts and every completion of missing or unread parts consistent with those observations and the rules. Use a bound, a logical implication or the composition rule to find what they settle together. For an exact answer there must be at least one such completion and all must give that answer. For a decision it can suffice that one available action works throughout. If no completion fits, revisit the inputs or the interpretation. If the required answers conflict or the acceptable actions have no common member, compare the completions that make the difference. Inspect what can distinguish them and repeat. If no such evidence is available, give the common consequences and leave the stronger question open.

#### NOT.3:4.3 - Construct the reading operations

Work back from the result to a step the reader knows how to perform. Locate its inputs in the expression or the available context. If an input itself needs deriving, repeat for that input. Then follow the proposed reading forwards, checking how the reader recognises when to apply each rule. For each indispensable step, identify what is inspected or changed and how the next step uses what was obtained. The procedure may reuse an established method rather than explain that method again.

For a formula, this can mean resolving a parameter, evaluating selected subexpressions and combining their values. For a diagram, it can mean identifying a boundary, following the admitted connections and applying the corresponding inference. For a performed notation, it can mean recognizing a cue and executing a learned action. Choose operations that the reader can perform under the stated conditions.

Before omitting the rest, check what reading it would do. An acquisition, notification or required check can still matter after the value is known. If a reading changes what the next one will encounter, follow the permitted execution order and compare the effects too (CMP.12, MMP.22 §4.3).

**What reasoning can I recover?** Start with the conclusion. Find which premises and rules would license each step. Carry the same earlier choices through all the steps that depend on them. An assumption made inside one alternative can justify a step there. Outside that branch, keep the conclusion conditional until you can establish the assumption, justify the conclusion independently or cover every other possible branch with grounds for the same conclusion. To revise a premise, retrace the dependent steps and seek another surviving justification before withdrawing the conclusion (§5.1). See [C.39.SC §4.3](../../../sections/09-part-c---kernel-extension-specifications/108-c-39-sc---track-structural-coordinates-in-reasoning.md#c39sc43---carry-the-grounds-across-the-turn) for connected steps and [§4.4](../../../sections/09-part-c---kernel-extension-specifications/108-c-39-sc---track-structural-coordinates-in-reasoning.md#c39sc44---return-with-what-the-branches-warrant) for results from several branches.

If several arguments fit, give what each would warrant. To attribute a route to a participant, look for a record that distinguishes the routes at the point of choice. Which alternatives were still live then? For an earlier proposal, check whether it had been set aside and whether anything brought it back before the choice. Ask what the participant then had to find and what the notation or someone else had supplied. [A.6.3.RT.OE.LR §4.1](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr41---what-would-count-as-getting-the-line-back) develops the reconstruction. B.5.RC and B.5.RA help with unfamiliar constructions and arguments. A trained reader may use a rule fluently. To change it, establish what it preserves (NOT.4).

If a mathematical interpretation leaves the required obtaining procedure unavailable, name that remaining problem. CMP.12 constructs effective evaluation when the expression's operations admit it; other CMP methods can help construct the needed algorithm. Denotation alone does not establish computability or affordability. For a human reading, identify the cues the reading rule uses and the skill it presupposes. Derive the result for someone who can use those cues and that skill (§4.3). For reliance on a particular person, check the evidence of their preparation and access.

#### NOT.3:4.4 - Perform the reading and locate where it depends on additional knowledge

For a requested reading, start with the expression and the inputs actually available. Derive what they settle for this question. For a reading procedure, establish how its rules produce the required interpretation throughout the permitted family. At a step that cannot be performed, distinguish a missing input, an undefined interpretation and an unavailable operation. These lead to different repairs.

Check the result against what the subject permits. Several different next actions may all qualify. Trace an inadmissible answer to the inference that produced it. Repair the rule, the reader’s preparation or their access as appropriate. An unsettled subject question returns to the relevant practice.

When more than one reading route is offered, decide what agreement the recipient needs. A relation between the operations can establish agreement across the admitted cases. Where that relation is in doubt, use a case that could distinguish the routes. A route that returns only the final value may lose a dependency another operation needs.

#### NOT.3:4.5 - Change one condition that matters to the interpretation

When the order, context or intended question can vary within the promised use, determine which changes affect the answer and how the rules handle them. A changed expression can expose a missing rule. For a request about one fixed expression, return its reading once the available premises determine it.

For a formal family, a general argument can establish that the reading operations implement the interpretation across that family. MATH.18 supplies interpretation-preservation questions; CMP.12 supplies executable translation and evaluation. For human or embodied use, C.2.8 can characterize what the prepared reader recovers and distinguish an expert walkthrough from observed use. Choose further checking when it can change the interpretation or permitted reliance.

#### NOT.3:4.6 - Keep the operative reading available to its users

Provide the interpretation, the indispensable reading operations and their prerequisites where the intended user can find them. A legend, one worked reading and a reference to a known method may be enough.

Stop when the required consequence can be obtained at the declared scope, or when the missing contribution and the next way to obtain it are clear. Retain a slower explanatory route alongside a fluent route when users need to learn, justify or change the operation. A further notation redesign belongs to NOT.7 if the reading works but imposes avoidable difficulty.

### NOT.3:5 - Archetypal Grounding

#### NOT.3:5.1 - Turn a condition diagram into a reading procedure

A team designs a notation for combinations of conditions. Labels `P`, `Q` and `R` refer to conditions with supplied truth values. An `ALL` enclosure holds exactly when every enclosed condition holds. An `ANY` enclosure holds exactly when at least one enclosed condition holds. The conditions are stable while the expression is read, and reading them has no side effects.

Consider:

```text
ALL {
  P
  ANY { Q R }
}
```

The legend defines the operators, but a new reader still needs a way to apply them to a nested expression. Supply this reading procedure: resolve each condition label from the given inputs; evaluate the innermost enclosure; replace it by its Boolean result; continue outward.

With `P = true`, `Q = false` and `R = true`, the inner enclosure is true because R is true. The outer enclosure combines true with true, so the whole condition holds. This result concerns the supplied conditions. Establishing their truth for a particular project is separate work.

A second route examines only values that can still change the answer. For `ALL`, one false child settles the result as false; for `ANY`, one true child settles it as true. With the same inputs, the reader checks P, then Q and R, and obtains the same result. If P changes to false, the outer `ALL` is false without inspecting Q or R. The stable, side-effect-free condition premise makes this omitted reading legitimate.

Now change the inner operator from `ANY` to `ALL` while keeping the original inputs. The inner result becomes false and therefore the outer result becomes false. We applied the same interpretation rules to the changed expression. Replacing a label without resolving its value would leave a different gap: the input is missing, not the nesting rule.

The two reading routes expose a choice about obtaining the answer. They agree on these Boolean results; one shows every intermediate value, while the other can avoid work. A user who also needs all intermediate values should retain the first route or extend the second to produce them.

With P false and the values of Q and R not supplied, the whole expression is still false. The value of `ANY { Q R }` is still open. One true input would settle it. To conclude it is false from the individual values, we need both to be false. A request for the input values themselves needs both.

Now let P, Q and R all be true. Either inner operator gives a true result. Withdraw the evidence for Q. With inner `ANY`, P and R still justify the conclusion. With inner `ALL`, we need grounds for Q too. Even a record of the first expression and its true result would leave open whether the reader inspected R. A trace of the tests actually made could settle that question.

#### NOT.3:5.2 - Recover what an interval notation means before using it

A signal plan contains the pair `(2, 4)`. The notation designer must say whether the second component is an ending time or a duration. Under the first interpretation, the planned active interval is `[2, 4)`; under the second it is `[2, 6)`. Half-open intervals include their start and exclude their end.

Choose `(start, duration)`. Give the reader two operations: add duration to start to obtain the end, then test whether a queried time is at least the start and less than the end. At time 5 the planned signal is active, because `2 <= 5 < 6`. If duration changes from 4 to 2, the new end is 4, and the signal is inactive at time 5.

The pair's two numeric entries did not establish this interpretation by themselves. The chosen convention and the comparison procedure make the answer obtainable. A timeline can support another reading by locating the queried point against a drawn interval, provided its scale and endpoints carry the same values.

This answers a question about the plan. To determine whether a device actually emitted the signal at time 5, look for a recording of the device output. Check that it covers time 5 on the same clock or with a known conversion, allowing for timing uncertainty. A command log alone may still be consistent with a failed emitter. The notation can retain that observation or a model of the device, but the planned interval alone supplies neither.

### NOT.3:6 - Bias-Annotation

Expert familiarity can conceal a reading step. A fluent reader may move from a symbol to a consequence without noticing the convention or skill used. Recover that step when it changes what another reader needs to know or be able to do.

The opposite bias treats every interpretation as a complete algorithm awaiting transcription into code. A mathematical meaning can leave an obtaining problem unsolved, and a practiced perceptual operation can lack a suitable machine realization. Keep these different contributions visible when allocating work among agents.

### NOT.3:7 - Conformance Checklist

When the interpretation needs checking, ask the following questions at the scope of the proposed use.

- Is the consequence to be obtained distinguishable from the subject claims on which it depends?
- Do the used parts, their composition and relevant context have an interpretation?
- Can the intended reader identify and perform the indispensable reading operations, or locate the missing input or capability?
- For a reading procedure, do its rules and available premises justify the promised result? For an account of what a reader actually recovered, which indispensable inferences did that reader make with the available help?
- If a premise is withdrawn, which conclusions still follow? What distinguishes the argument offered now from the one used on the occasion?
- Does a consequential change lead to the corresponding new result or to a located interpretation question?
- If several routes are offered, is their agreement or difference established for the observations the user needs?

### NOT.3:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| A legend names signs but leaves composition unused | Work back from the consequence to the operations the reader can perform on the parts and their connections. Supply the missing rule for combining them and follow the reading to its result (§§4.2–4.3). |
| Treating a denotation as an available computation | Identify the operation that obtains the denoted answer and its conditions, or return the missing algorithmic problem. |
| Hiding a learned reading skill | Explain the operation or name the preparation needed to perform it. Trace what follows with that skill and access. For a consequential doubt about a particular reader, check available evidence of their work before seeking a new observation. |
| Reusing a shortened reading after its premise changes | Recheck which observations it preserves. Short-circuit reading in the first case presupposes stable conditions without reading effects. |
| Reading a plan as a report of events | Obtain the observations needed for the event claim; the signal schedule alone states what is planned. |

### NOT.3:9 - Consequences

The notation acquires a path from expression to a useful consequence. Users can distinguish a missing input from a missing rule or capability and can allocate those contributions among the contributors able to supply them.

Providing an operative interpretation can require more work than defining symbols. Several reading routes may be worth retaining because users need different intermediate results or have different preparation. A successfully performed small case supports that use; wider claims need the corresponding argument or experience.

### NOT.3:10 - Architectural Rationale

The interpretation connects representation with work. It identifies the meaning relevant to a question and the operations through which a reader can obtain a consequence.

The separation between interpretation and obtaining preserves generality. MATH.18 can establish a mathematical interpretation. CMP.12 can construct an effective evaluator under its algorithmic conditions. NOT.3 asks what reading the notation is to support and supplies the missing connection for its intended user. It can therefore include a manual or embodied route.

Several useful readings may expose the same structure differently. Choosing among them can change the work needed to recover an answer or the intermediate structure made available. This is one reason to design notations around operations, and the intermediate results a user needs.

### NOT.3:11 - SoTA-Echoing

| Source and contribution | Adoption and limit |
| --- | --- |
| Macbeth, [Seeing How It Goes: Paper-and-Pencil Reasoning in Mathematical Practice](https://doi.org/10.1093/philmat/nkr006), 2011, opening discussion and treatment of Peirce's alpha graphs, historical foundation | Adopt the distinction between recording an answer and working through signs to obtain or expose reasoning. Her different readings of a graph motivate retaining useful reading routes. Their mathematical case does not establish equal accessibility to every reader. |
| Dutilh Novaes, [Mathematical Reasoning and External Symbolic Systems](https://logiqueetanalyse.be/archive/issues221-224/221/04dutilh.pdf#page=7), 2013, pp. 51–52 and [p. 58, note 24](https://logiqueetanalyse.be/archive/issues221-224/221/04dutilh.pdf#page=14), historical foundation | Practice with a physical abacus precedes mental use in the account of *anzan*. Place value can ease calculation with symbols. Other systems allow calculation too. Ask what the user can do with the signs and what preparation that takes. A learning advantage or transfer to another kind of agent needs separate evidence. |
| Piedeleu and Zanasi, [An Introduction to String Diagrams for Computer Scientists](https://arxiv.org/abs/2305.08768), mathematical syntax/semantics account | Use compositional interpretation when the notation and target operations admit it: the whole interpretation follows the specified combination of parts. This offers a formal alternative to a merely demonstrated reading. The required obtaining procedure and the reader's access still depend on the intended use. |

**Choice between approaches.** If a known formal interpretation and an available evaluator already answer the question, use them. When the difficulty is obtaining the consequence from a new notation, the present method supplies that route and locates its tacit requirements. A trained reading can be useful before a full formal calculus exists; a broader preservation or automation claim can justify constructing that calculus through the mathematical and computational suppliers.

### NOT.3:12 - Relations

| Pattern | Contribution to the working method |
| --- | --- |
| NOT.1/.2 | Supply the required operations and the formation, reference and connection rules. |
| A.6.3.RT.OE | Constructs an operative expression when the scheme and reading operations are already available. |
| MATH.5 and MATH.18 | Construct and compare mathematical interpretations, including consequences preserved through composition. |
| CMP.12 | Constructs an effective interpreter or meaning-preserving translation when the obtaining problem is algorithmic. |
| B.5.RC and B.5.RA | Recover the construction or argument needed when a reading contains an unfamiliar step. |
| NOT.4 and NOT.5 | Develop use-preserving transformations and translations once the relevant interpretation is available. |
| NOT.7 and NOT.8 | Develop an easier reading or a temporal or embodied notation where the available route remains difficult. |
| C.2.8 | Characterizes recoverable structure under the reader's preparation, access and effort conditions. |
| C.29 and B.5.MPC | Connect an interpreted mathematical consequence with its physical subject and the work needed to use it. |

### NOT.3:End
