## C.2.3 - Formality of an Episteme

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Formality assessment.

**One-line summary.** Formality concerns how explicitly and precisely an episteme's content is expressed. Select the needed properties of terms, constraints, operations and inferences. A profile preserves their separate meanings.

### C.2.3:1 - Problem frame

Use this when a reader, engineer or researcher must decide whether an expression is precise enough to interpret, compute with, combine or check, or what formalization would make that use possible. A research hypothesis, interface specification, controller model, decision policy and formal proof can all need this judgement, but they need different properties of expression.

The first useful move is to name the expression and the operation it must support. A reviewer may need unambiguous acceptance conditions; an interpreter needs an execution rule; a proof checker needs a statement and derivation in its admitted calculus. This assessment identifies the needed repair without requiring a more elaborate formalism for every task. Use an already sufficient expression directly. Readability alone is a different question; truth, empirical support, organizational approval and permission to act retain their own grounds.

### C.2.3:2 - Problem

“More formal” can hide several different changes. A document can acquire a clear structure without fixing its ambiguous terms. A precise specification can be non-executable. An executable program can omit the property its user needs established. A checked proof in one logic need not become stricter when translated into another logic. Ranking these changes on one ladder can reject adequate work and reward an irrelevant change of notation or tool.

Composition adds a further difficulty. Several precisely expressed claims can be connected by an informal inference. Their presence does not make that whole argument a formal derivation. Conversely, an informal observation used as empirical evidence does not make the separately stated mathematical claim less precisely expressed. Without an explicit assessed expression and support relation, “the least formal part” can refer to the wrong object.

The practical problem is therefore to establish which expression properties the receiving operation needs, which are present, which must change and how those properties survive combination or translation.

### C.2.3:3 - Forces

| Force | Tension |
| --- | --- |
| Readability and precision | Familiar prose can communicate efficiently; formal syntax and semantics can enable operations that prose does not define. |
| Shared comparison and different uses | Common property meanings permit comparison; different uses can require different combinations of them. |
| Exploration and assurance | An early conjecture can be useful before its interpretation or proof is complete; a stronger use needs the missing contribution. |
| Notation and meaning | Different calculi can express the same required property; they can also differ in assumptions, expressiveness and available proof techniques. |
| Constituent and whole | Formal constituents help only when their meanings and the connections required by the whole are also established. |
| Sufficient explanation and assessment burden | A short assessment can settle an ordinary use; repeated comparison or automation may need a declared characteristic basis. |

### C.2.3:4 - Solution - Assess the required properties of expression

Formality is assessed on a named expression of an episteme's content. Establish what its next use requires, recover the relevant interpretation and inferential relations, and inspect the expression against those requirements. Keep independent properties distinct. A shared profile makes their combination visible; a local summary is useful only when its declared criteria preserve the distinctions the receiving use needs.

#### C.2.3:4.1 - Subject and representation of the assessment

**F** in an account with G and R assesses the expression of a claim, declaration, model or argument. Identify the parts and connecting inferences in scope. There is no global atomic `U.Formality` or universal `F0...F9` scale.

For example, “The budget condition has units, a typed variable and an explicit predicate. Its adequacy for this project remains to be argued.” For repeated comparisons or automated checks, give a profile if the recipient needs one (§14). This assessment is itself an episteme. A `formalityRef` points to it and its basis.

In a CharacteristicSpace each Characteristic has its own Scale and slot (A.18, A.19). Keep the interpretation, calculus and assumptions available. Distinguish a low reading from one missing or unknown.

#### C.2.3:4.2 - Place beside G and R

A named assurance argument may consume F alongside G or R under B.3. The notation `[F,G,R]` is a view of distinct assessments, not automatically a point in one numeric space.

- F concerns expression properties. G concerns applicability or claim scope.
- A derivation expressed in a calculus is part of the assessed content. Evidence that a particular checker accepted it supports that checking claim. Confidence in the checker, its assumptions and the resulting conclusion belongs to the relevant assurance argument.
- A fully expressed empirical claim can have weak or missing empirical support. Formal validity under stated premises and applicability to the world answer different questions.
- Mapping loss is assessed for the receiving use. Any effect on R needs its B.3/C.2.2 basis; an ordinal CL label supplies no automatic penalty.
- A notation, carrier or rendering change preserves the assessment only when it preserves the expression properties on which that assessment rests.

#### C.2.3:4.3 - Comparison and local ordered summaries

For an ordered comparison declare the domain and rule. Align the assessed properties, meanings and conditions first. **Which requirements does each expression meet?** For that question, order the satisfied sets by inclusion, keeping uncertain readings open (A.19 §§5.1.3, 5.1.8). A specification can give the required invariant but no simulation procedure. A simulator can supply that procedure but omit the invariant. The profiles are incomparable in this order. A particular use may need one property or both. The comparison does not rank the languages.

Can one grade on a totally ordered scale support several checks by “at least” thresholds? Each higher threshold must accept a subset of the expressions accepted at every lower threshold. Two expressions that pass opposite checks and fail each other’s check therefore rule out such a grade. [C.29.PO §4.2.3](65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po423---can-several-decisions-use-thresholds-on-one-scale) gives the construction for nested checks and shows how to group the others.

A local ordinal summary is possible when its levels have nested criteria. For example, one team's specification-expression scale can require:

- named objects and stable terms;
- those conditions plus explicit acceptance predicates and their interpretation;
- those conditions plus expressed derivations for a specified set of obligations.

The last level includes the earlier criteria by declaration. Its proof-checking evidence is still assessed separately. State the exact scale, mapping from the profile, domain and conditions before using its levels or a threshold. Another team’s levels are comparable only to the extent that their criteria support the same comparison. When the expressions are used as models, B.5.MR asks a different question. For a fixed inquiry and interpretation, which answers does each model admit? Rewriting a ceiling of thirty minutes as an equivalent predicate can make it executable while admitting exactly the same durations. Lowering the ceiling to twenty minutes can exclude a previously admissible duration in the same notation.

Arithmetic, averages and numerical differences are not licensed by an ordinal scale. Where a change is described as an increase in formality, identify the strengthened property or the established order that makes that claim meaningful. A new logic, extra subsystem or larger toolchain is not such a property by itself.

#### C.2.3:4.4 - Requirements for a receiving use

State the receiving condition in terms of what the recipient must do. For example, “The invariant has explicit types and semantics, and every inference needed for this proof is expressed in the selected calculus.” If checked validity is required, specify that evidence separately. A grade may abbreviate the expression condition under §4.3. Permission to act has its own grounds.

Make the required expression conditions recoverable in normative content. Ordinary wording can suffice. Give the fuller assessment a comparison, assurance argument or automated use needs. Correcting an assessment can leave the expression intact. Improving the expression can leave the claim intact.

#### C.2.3:4.5 - Assess and improve an expression

1. Identify the exact claim or argument and the next operation: interpretation, execution, combination or checking. Name the required result and any applicable binding requirement.
2. Recover the terms, domains, variable bindings, constraints, operation meanings and inferential connections needed for that operation. Section 13 supplies common distinctions, not a mandatory assessment form.
3. Inspect the expression. State which needed properties it provides and where interpretation, an operation or an inference remains unspecified. Keep a proposed derivation separate from the result of checking it.
4. Test the receiving condition. A sufficient expression ends this inquiry. Otherwise find two readings the recipient must treat differently, or locate the first operation the recipient cannot carry out. Can we obtain an expression that already serves? If we need to change it, express the distinction or supply the missing operation. Use C.19.2 when a formal apparatus needs choosing or configuring. Where the available operations leave a gap, [work back from the effect required at that step](106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need).
5. After the change, repeat the affected use, including any connecting inference. Preserve unchanged scope and support assessments unless their own grounds changed. If the repaired expression reveals a different claim or assumption, assess that change explicitly rather than calling it a purely notational improvement.

**Can the next developer change the method?** Start with a change the developer may have to make. Which old decision could become wrong? Before showing how to fix it, see what alerts the developer and what they try (FPF.Reference §16.8.4).

* Hold the description fixed. Do two interpretations leave no change that serves both? Find who can settle which applies. Supply the distinguishing condition (A.3.2.DE §4.1.1). When translating, try recovering that choice as well as the old answer.
* If the rule is clear, derive the changed procedure. What can the recipient calculate from the inputs actually available? If the procedure exists, who can alter it, obtain what it consumes, run it and check the effect (A.3.1.QM §4.1.1)? Where selection changes, try recovering an excluded variant. If it never arose, can the same procedure produce it under other allowed inputs? Change the generator where its own rules exclude the variant. Follow the variant through the revised test (C.40 §4.2).
* Would another expression let the developer construct the revision with familiar operations? To compare expressions, keep access and permission the same. For handover, see who notices the need and can make a fresh change with the access, permission and help that will remain (E.23.CDI §4.2.2). If a new way of reasoning is needed, compare learning it with continued service before access ends (E.23.CDI §4.2.1). Attribute the revision to whoever made it.

**Which distinctions must a supplier preserve for later decisions?** The recipient will decide `x ≤ c` from the report alone, for any limit chosen later from a known set. Two values `x < y` require different reports exactly when some allowed limit lies in `[x, y)`. That limit accepts one and rejects the other. Without such a limit every allowed comparison agrees. For a finite list of limits report the least limit that accepts the value, or that none does. Every limit at least that high accepts it. This gives [one answer for each distinct set of verdicts](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer).

In common units, if limits are integers, the supplier can report `ceil(x)` whenever it can establish that integer. It is the least integer at least as large as `x`. Conversely, if the input is an exact integer, the recipient can compare it with `floor(c)`, the greatest integer no larger than `c`. If you round both to the nearest integer, two unequal values within one rounding interval look equal even when the input exceeds the limit. Check what the supplier can actually determine at equality ([C.29.2 §4.5](62-c-29-2---computational-formulation.md#c29245---resolve-accuracy-and-computational-limits-that-affect-the-use), §16.4 below).

### C.2.3:5 - Archetypal Grounding

Ask what the expression enables its recipient to interpret or do, and which property enables it.

A controller requirement in controlled language can state a clear bound. Typed invariants make its variables and condition explicit. An executable model enables simulation. A formal derivation can establish an invariant under declared plant assumptions. These contributions can be connected, but execution is not a required intermediate stage for every proof, and a proof does not establish the plant assumptions empirically. For example, a reviewer can read “in mode M the controller commands at most 0.06” as a bound on the command. A derivation for that output variable can settle the command limit in the model. To conclude that the fitted actuator stays within its travel limit, the reviewer also needs the plant response and the applicable initial conditions.

A research conjecture can gain stable terminology, explicit predicates and an expressed argument. Each change removes a particular obstacle to examination. A mathematical conjecture may remain non-executable and unproved while being fully precise about what is conjectured.

### C.2.3:6 - Bias-Annotation

The pattern favors recoverable expression properties over a universal prestige ranking. This makes a comparison more explicit but can be unnecessary for an already adequate ordinary use. Keep the assessment as small as that use permits. Do not replace one compulsory score with a compulsory inventory of every possible property.

### C.2.3:7 - Conformance Checklist

- `CC-F-1` An assessment relied on in use **SHALL** identify the assessed expression, selected properties and their grounds. Normative content **SHALL** make its necessary expression conditions recoverable; a universal F value is not required.
- `CC-F-2` A local ordinal summary **SHALL** declare its scale and mapping. Arithmetic over its levels is invalid unless a separately justified quantitative scale is established.
- `CC-F-3` A claim of greater formality **SHALL** name the strengthened property or declared order. It **SHALL NOT** imply greater truth, trust or scope by itself.
- `CC-F-4` Status, maturity or tool labels **MUST NOT** substitute for the assessment of expression properties.
- `CC-F-5` A subdivision of a local formality scale **SHALL** retain the criteria for the level it subdivides. Comparing levels on different scales requires a basis that preserves the meaning of the properties being compared.
- `CC-F-6` A composite assessment **SHALL** cover the essential content and inferences of the named whole. It **SHALL NOT** inherit a property from constituents without the composition preserving that property.
- `CC-F-7` Implementations **MUST NOT** average unrelated formality properties or local ranks into an undeclared score.
- `CC-F-8` Changes in G, R or CL **SHALL NOT** change an expression assessment unless its own grounds change.
- `CC-F-9` Transport **SHALL** preserve a formality assessment only when its relied-on properties and interpretation are preserved. A receiving rewrite that changes claim content, EntityOfConcern or the effective reference scheme has its own episteme identity under C.2.1.
- `CC-F-10` Translation and bridge limitations **SHALL** remain explicit for the receiving use. Assess assurance effects under their governing models.
- `CC-F-11` Assigned properties **SHALL** be supported by the terms, predicates, semantics, derivations or other assessed content. A claimed checking result needs its own evidence.
- `CC-F-12` A named notation, prover, calculus or execution harness **SHALL NOT** by itself establish the required expression property or a successful check.
- `CC-F-13` Publication and approval status **MUST NOT** substitute for formality.
- `CC-F-14` A policy consuming formality **SHALL** state the required properties, or a justified threshold on a named local scale, and keep separate assurance and authority conditions explicit.
- `CC-F-15` Language-state facets **MUST NOT** be hidden inside a formality rank. Each Characteristic used in a space retains its own Scale and slot.

### C.2.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What it looks like | Repair |
| --- | --- | --- |
| Status leakage | Approved content is assumed to have a precise interpretation. | Inspect the terms, conditions and inferences needed for the use. |
| Tool prestige | A prover or fashionable foundation is named in place of a demonstrated property. | Inspect the expression and the relevant checking evidence. |
| Appendix inflation | A formal annex is used to describe the whole argument as formally derived. | Assess the essential connecting inferences as well as the annex. |
| One ladder for different capabilities | Execution, hybrid modeling and higher-order proof receive successively higher ranks. | Separate their contributions and test the receiving requirement. |
| Profile as one Coordinate | Several characteristics are concealed inside one atomic F slot. | Declare a slot for each Characteristic or use an ordinary structured assessment. |
| Assessment replaces improvement | A larger scorecard is produced while a necessary predicate remains unstated. | Supply the missing expression and repeat its receiving use. |

### C.2.3:9 - Consequences

| Benefit | Trade-off and response |
| --- | --- |
| Adequate expressions remain usable across different formal traditions. | Comparison needs shared property meanings, not only matching numbers. |
| Formalization work targets the obstacle. | The recipient must state the operation and result that matter. |
| Composite arguments expose missing connections. | The assessment must include the relevant whole and its essential inferences. |
| Expression, scope and support remain distinct. | A concise assessment sometimes needs more than one sentence; it need not become a universal form. |

### C.2.3:10 - Rationale

Formality matters because an expression can make interpretations, operations and inferential commitments available for shared examination. The properties that enable these uses are related but not identical. A formal specification can define what is required without giving a procedure; a procedure can run without expressing a proof of the required property. A richer logic can express additional distinctions without improving an already sufficient statement of an ordinary invariant.

A profile preserves these relations without pretending that every pair has one overall order. Declared local chains remain economical when their criteria are nested. Comparison then rests on the receiving operation and preserved meaning. Composition follows the same reasoning: a whole must supply the connections its result depends on, while evidence about the world retains its separate role.

### C.2.3:11 - SoTA-Echoing

| Source and scope | Contribution used here | Limit of the transfer |
| --- | --- | --- |
| Kuhn (2014), [A Survey and Classification of Controlled Natural Languages](https://aclanthology.org/J14-1005/), §§3–3.2 and the qualification at the end of §3.4; established classification basis. | Precision, expressiveness, naturalness and simplicity answer different questions. Even the paper's ordered summaries are deliberate simplifications rather than an overall quality ranking. | PENS classifies languages. It does not directly rate an individual episteme, and its classes are not imported as F values. |
| ter Beek et al. (2024; volume edition 2025), [Formal Methods in Industry](https://doi.org/10.1145/3689374), §§1–2.2; contemporary account of industrial formal methods. | Formal specification, verification, execution and different verification techniques have distinct roles. Formal reasoning can apply to a non-executable specification; tool choice depends on the question and available support. | The discussion principally concerns computing systems. The profile and transdisciplinary receiving-use rule here are FPF's construction, not a scale claimed by that survey. |
| [Isabelle overview](https://isabelle.in.tum.de/overview.html), maintained tool documentation, including its HOL and LCF account. | A higher-order environment supplies formal statements and checked reasoning with substantial reusable libraries. | The availability of these capabilities does not establish that a particular submitted expression or proof has passed its required checks. |
| [The HoTT Book](https://homotopytypetheory.org/book/), authors' description of univalent foundations; foundational source. | Univalence and higher inductive types change what can be expressed and how mathematical reasoning is organized. | A different foundation is not a higher universal formality rank. Its relevance depends on the needed structures and admitted assumptions. |

These sources support distinctions among capabilities and formal bases. They do not establish a total order from prose through execution to successive schools of logic. Apply the assessment method above to the expression and use at hand; consult the sources when their particular language or apparatus is in question.

### C.2.3:12 - Relations

- **Uses:** A.18 and A.19 for declared Characteristics, Scales, profiles represented in spaces and any order overlay.
- **Coordinates with:** C.2 and C.2.2 for epistemic composition and assurance; B.3 when an assurance argument consumes the assessment.
- **Coordinates with:** C.2.LS, A.16 and C.2.4–C.2.7 for language-state properties that retain their own meanings.
- **Uses:** C.19.2 when selecting or configuring a formal apparatus is the missing practical contribution; C.39 when a way to obtain the result must be developed.
- **Coordinates with:** F.9 for a cross-context transfer whose mapping and limitations affect the receiving expression.

### C.2.3:13 - Distinctions for describing expression

The following descriptions identify common contributions. They are neither mutually exclusive classes nor consecutive levels. Select only distinctions needed by the receiving operation.

#### C.2.3:13.1 - Unstructured prose

Free natural language may leave vocabulary, assumptions and connections unstable. It can still preserve an observation or start an inquiry. Identify the ambiguity that obstructs the next use before requiring a more elaborate form.

#### C.2.3:13.2 - Scoped notes

A note can identify its topic and use terms consistently while leaving criteria informal. Naming the subject helps interpretation; it does not by itself formalize a predicate or narrow claim scope. Assess scope separately.

#### C.2.3:13.3 - Structured outline

A coherent section structure helps readers find claims and their grounds. Placeholder criteria can remain inside a complete outline. Editorial organization is useful, but inspect what the filled content defines.

#### C.2.3:13.4 - Controlled narrative

Constrained prose can stabilize interpretation and state acceptance or refusal conditions. This may be sufficient for a competent reader's decision. Automatic interpretation needs an additional mapping or semantics when the prose itself does not supply one.

#### C.2.3:13.5 - Explicit predicates and constraints

Typed entities, bound variables, units where applicable, domains and an interpretation make a predicate recoverable. The claim's consistency or consequence can then be examined under the declared semantics. A written formula with undefined symbols does not supply this contribution; an explicit predicate need not be executable or proved.

#### C.2.3:13.6 - Executable semantics

State how the interpreter proceeds and what its inputs and outputs mean. For a promised result establish that the recipient can supply the inputs, complete the computation and use its output (§16.4). A run alone supplies no general invariant. A proof may need no execution.

#### C.2.3:13.7 - Coupled formalisms

A hybrid controller model can relate discrete transitions to continuous evolution; another account can connect several formal subsystems. State their shared meanings and interconnection obligations. Additional formalisms introduce relations to establish, not an automatic increase in rigor. Assess whether the whole preserves the properties its intended use needs.

#### C.2.3:13.8 - Formally expressed derivation

A derivation states how its conclusion follows from declared premises under an identified calculus. Inspect the essential inferential steps, including their connection to the stated conclusion. A checked derivation in higher-order logic can satisfy this need without translation into dependent type theory.

#### C.2.3:13.9 - Properties expressed in types and proof terms

A dependent type can express a property of a program or mathematical object; a term can carry a derivation of that property under the calculus. Recover the exact proposition, assumptions and term. Distinguish that expression from evidence that the required checker accepted it. Its usefulness may include preventing a particular invalid construction or connecting a program to its specification.

#### C.2.3:13.10 - Higher equalities and univalent foundations

When a question needs relationships among equalities or a particular treatment of equivalence, name those structures and the foundation used to express them. This can change the available construction or proof. It does not strengthen every unrelated invariant or make simpler formal foundations inadequate.

#### C.2.3:13.11 - Keeping the distinctions together

A useful assessment explains which of these contributions cooperate. A controlled requirement can be related to a formal invariant and an executable model, with a derivation connecting the model to the invariant. The links carry claims of their own. Check the required link when its meaning or assumptions change; do not infer the whole connection from the presence of all three documents.

### C.2.3:14 - Assessing formality in practice

#### C.2.3:14.1 - First-pass questions

1. Which claim, declaration or argument must be understood, executed, combined or checked?
2. Are its terms, domains and interpretation sufficient for that operation?
3. Are the required predicates, operations and inference steps expressed?
4. Which calculus and assumptions matter, and what checking result is available when required?
5. Would changing the expression property change the receiving result, or would it only add unused apparatus?

#### C.2.3:14.2 - Short assessment

A short assessment names the subject, required properties, observed basis and consequential gap. For example: “The interface condition gives typed inputs and outputs and an explicit postcondition. The procedure has executable semantics. The preservation of this postcondition across the retry branch is not expressed.” Check the retry. If it can violate the postcondition, revise the procedure or reconsider the requirement with its owner before trying to prove preservation.

For repeated comparisons, use the same property meanings and conditions for every candidate. A compact profile can record them. Add a local rank only when its declared mapping preserves the distinctions used by the comparison.

#### C.2.3:14.3 - Typical improvements

- Replace unstable terms with explicit definitions and consistent references when interpretation is blocked.
- State a necessary acceptance condition as a predicate with its types, applicable units and meaning when it must be evaluated or reasoned about.
- For a computation, give the procedure and establish that the input representation supports its operations and stopping test (C.29.2 §4.5).
- State the relations and obligations joining formal subsystems when the whole must be analysed.
- Express the missing derivation when the result depends on a conclusion from premises, then obtain the checking evidence required for that use.

These changes can occur independently or together. Describe the property changed; use a local rank difference only when the named scale gives it meaning.

### C.2.3:15 - Composition and interaction

#### C.2.3:15.1 - Essential-content and connection rule

Identify the assessed episteme's expressed claim or argument and its compositional support relation. A property of the whole requires the relevant properties of its essential content and of the inferences that connect it. A machine-checked annex does not make an informal connecting inference machine-checked. Listing common constituent properties is also insufficient when the composition can fail to preserve them.

External evidence has a different role. A typed claim supported by an informal observation can retain its explicit predicate and interpretation while its empirical warrant remains weak or unresolved under B.3. If the assessed subject is instead the whole argument, include its essential observation-to-conclusion inference in that assessment. Do not take a minimum over every external source in an evidence chain.

A minimum can abbreviate an upper bound on a local ordered scale only when all assessed parts use that scale and the composition rule establishes the bound, including the connection. A minimum alone does not prove that the whole meets that level; additional joining obligations may remain. Without that basis, inspect the needed properties directly.

#### C.2.3:15.2 - Relation to G

Formality concerns expression; G concerns applicability or claim scope. Making an assumption explicit can reveal that the claim applies less widely than expected. Record that scope correction separately from the improvement in expression. A precise claim can still have broad scope.

#### C.2.3:15.3 - Relation to R

An explicit expression can make a claim easier to test or its derivation easier to check. It does not create empirical support. A checked formal argument establishes its conclusion under the admitted premises and calculus; applying that conclusion to the world additionally needs the relevant interpretation and evidence. Assess freshness, corroboration and mapping limitations under their assurance models.

#### C.2.3:15.4 - Relation to CL and Bridges

A Bridge may expose loss or mismatch across contexts. Preserve that limitation for the receiving use. Reuse a formality assessment only if the properties and interpretation on which it relies survive the transfer. A receiving rewrite that changes claim content, EntityOfConcern or the effective reference scheme identifies a new episteme under C.2.1; assess the expression of that episteme. A changed carrier alone does not require a new assessment.

### C.2.3:16 - Worked examples

#### C.2.3:16.1 - Research hypothesis

A short note proposes a scaling law with stable terms and acceptance conditions in prose. That can be enough to decide which measurement to attempt. Writing the relation with explicit variables, units and parameter conditions enables a quantitative comparison. The expression becomes more determinate in those respects; the fit to observations remains a separate question. A poor fit is not repaired by making the same formula typographically more formal.

#### C.2.3:16.2 - Interface specification

An interface specification declares preconditions, postconditions and invariants with their types and interpretation. It can be used to compare designs before an implementation exists. A faithful executable reference model adds the ability to run scenarios. A running implementation that omits the postcondition does not dominate that specification: the two expressions supply different contributions. To claim conformance, connect the implementation behavior to the required postcondition and supply the needed argument or test.

#### C.2.3:16.3 - Safety controller

A controller and plant model express discrete transitions, continuous evolution and the obligations connecting them. A proof of an invariant in higher-order logic can satisfy a requirement for an explicitly derived invariant under those assumptions. A checked dependent-type development can satisfy the same requirement. Choose between adequate options by compatibility, available proofs and application cost through C.19.2; there is no general requirement to replace HOL with a supposedly higher foundation. If the plant-assumption evidence is weak, retain that limitation even when the derivation is fully checked.

#### C.2.3:16.4 - Decision policy

A policy says that a request exceeds budget if its planned duration exceeds thirty minutes and meets this condition otherwise. For plan *p* with nonnegative real duration write `meetsBudget(p) iff plannedMinutes(p) ≤ 30`. This fixes the budget condition. **How can we automate it and later change the ceiling?**

For plans specified in whole seconds *s*, compare *s* with 1,800. For a revised limit of *c* rational minutes compare *s* with `floor(60c)` (§4.5), using arithmetic that can hold the operands and result. A failure at 30 minutes settles failure at 29. A pass leaves both 29 and 30 minutes possible. A service retaining *s* and accepting new limits can settle that question.

If instead the service rounds to the nearest second, 1,800 can represent both 1,799.9 and 1,800.1 seconds. The same program now accepts a plan the policy rejects. For a whole-second limit, ask the supplier to round the original duration **up** instead. The rounded duration exceeds the limit exactly when the unrounded duration does.

What if the supplier guarantees only an interval containing the duration and can give any such interval of the requested positive rational width? Even arbitrarily narrow replies cannot guarantee an exact answer for every real duration (C.29.2 §4.5). Seek a different comparison or agree how to handle undecided cases. Changing what counts as acceptable needs a policy decision.

Return to the plan. Has the input changed from planned to elapsed time? Who can notice and reopen the calculation? The formula's printed shape can survive a change in meaning. A budget verdict supplies only one eligibility condition. Permission to proceed is separate.

#### C.2.3:16.5 - Proof-bearing algorithm

An algorithm's dependent type states a length-preservation property, and its term expresses a derivation under the chosen type theory. Inspect the property and term, then recover the required checking result. A separate HOL proof of the same stated property may be equally sufficient for the recipient. If a new task instead requires reasoning about higher equalities or a specific univalent construction, it changes the apparatus requirement. That new requirement does not retrospectively make the earlier sufficient derivation less rigorous.

#### C.2.3:16.6 - Executable ML recipe

A training-and-evaluation recipe declares the inputs, parameters, operations and output interpretation needed to repeat a run. This supplies executable meaning. It does not express a proof of generalization merely because the harness is sophisticated. If the receiving use needs an empirical performance estimate, obtain the corresponding observations and inference. If it needs a formal property of the procedure, state and derive that property under a suitable model. The two continuations repair different gaps.

### C.2.3:17 - Guidance for developing and examining expressions

#### C.2.3:17.1 - For authors

What ambiguity, unspecified operation or missing inference prevents the intended use? Repair that contribution, keeping its link to the question. An early informal expression may already suffice.

#### C.2.3:17.2 - For reviewers

Inspect the actual argument, its terms, predicates, semantics and connections. Verify claimed checks. Distinguish a missing expression, a missing proof, weak evidence and a reading difficulty. Each calls for a different repair.

#### C.2.3:17.3 - For integrators and assurance leads

Identify the properties a receiving operation uses and check their preservation across connections. Reuse an adequate local scale, align differing scale meanings and retain the applicable scope, evidence, authority and language-state conditions.

### C.2.3:18 - Glossary and notation

- **Formality assessment (F).** An assessment of selected properties of an episteme's expression, with its subject, interpretation and basis recoverable.
- **Formality profile.** A structured account of those selected properties; when represented in a CharacteristicSpace, each Characteristic has its own declared slot.
- **Local ordered summary.** An explicit mapping from such assessments to a named ordinal scale whose levels have justified nested criteria.
- **Change in formality.** A change in an assessed property or in a justified order, not a numerical difference between unrelated labels.
- **Essential content and inference.** The content and connecting reasoning required by the assessed whole under its named composition relation; external warrant is assessed separately.
- **Example notation.** `F: explicit typed invariant; derivation not supplied`, or a threshold on a declared local specification-expression scale.

### C.2.3:19 - Reusing an earlier assessment

#### C.2.3:19.1 - Recover the assessed meaning

Use an earlier F4 or F8 label to find the assessed expression, criteria and grounds. Recover the explicit predicates, operations, derivations and any checking evidence directly.

#### C.2.3:19.2 - Reuse a sufficient result

Recover what the old rank was meant to protect. Reuse an adequate assessment. For any changed basis revisit the affected properties and conclusions. Replace a rank by explicit criteria or a justified threshold only within the authority to change that requirement.

#### C.2.3:19.3 - Boundary to language-state facets

C.2.4 governs articulation explicitness, C.2.5 governs closure degree, C.2.6 recovers source and use claims, and C.2.7 governs the representation-factor readings. C.2.LS brings selected results together in an optional profile. A formality assessment can refer to these results when relevant, but must not relabel them as steps of one rigor scale.

### C.2.3:End
