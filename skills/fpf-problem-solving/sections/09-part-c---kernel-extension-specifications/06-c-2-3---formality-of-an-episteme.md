## C.2.3 - Formality of an Episteme

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Formality assessment.

**One-line summary.** To assess formality, try interpreting, computing with or checking an expression. Establish which parts of that work its terms and rules specify precisely and which you still have to supply.

### C.2.3:1 - Problem frame

Use this when a reader, engineer or researcher must decide whether an expression is precise enough to interpret, compute with, combine or check, or what formalization would make that use possible. A research hypothesis, interface specification, controller model, decision policy and formal proof can all need this judgement, but they need different properties of expression.

Try taking the next step with what is written. A reviewer may need to decide which deliveries they can accept under an agreement. An interpreter needs rules for executing the instructions. A proof checker needs a statement and a derivation in its calculus. If an expression already suffices, use it. Readability, truth, empirical support, approval and permission to act call for their own judgements.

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

**Start with what the recipient must be able to do.** Locate the first point at which you have to supply a convention, choose an interpretation, devise an operation or fill in a step of reasoning. Look for the rule you used in the expression and the conventions its readers can rely on. To tell whether it matters, try another reading or operation that would fit without that rule. Follow both through to what the recipient could conclude, do or justify. If the commission specifies a form of proof or computation, check for that form even when another would give the same answer.

This gives you properties of expression to examine. Check the rest of the work in the same way, including how the parts fit together. A **formality profile** reports the relevant properties separately. Use a shorter assessment where it gives the recipient all they need.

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

**Compare the same work under the same conventions.** Trace each operation to the properties of the expression it relies on (§4). For each property, state how to tell whether the expression supplies it. If either version reveals a further property that matters to the work, check both for it. Identify which properties each supplies. To explain an increase in formality, show what has become more precise or explicit, for instance a rule the reader previously had to supply. If the rule was available all along in an agreed convention, moving it into the text can make it easier to find. If the convention itself changed, account for that change too.

For the selected properties, the second expression is more formal if it has every property the first has and at least one the first lacks. Order the sets of properties by inclusion. This partial order on sets gives a preorder on expressions. Two expressions can have exactly the same selected properties while making different claims. A specification can state the restriction that must hold in every reachable state but provide no way to simulate a run. A simulator can provide that procedure but omit the restriction. On these two properties the profiles are incomparable. An unknown result leaves the comparison open to the extent that it could change the order (A.19 §§5.1.3, 5.1.8).

Can one grade on a totally ordered scale support several checks by “at least” thresholds? Each higher threshold must accept a subset of the expressions accepted at every lower threshold. Two expressions that pass opposite checks and fail each other’s check therefore rule out such a grade. [C.29.PO §4.2.3](65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po423---can-several-decisions-use-thresholds-on-one-scale) gives the construction for nested checks and shows how to group the others.

A team can define a local ordinal scale by adding a test at each step and retaining all the earlier tests. For example, check for

- named objects and stable terms,
- in addition, explicit conditions specifying which results qualify, including what each predicate means,
- in addition, derivations expressed for the agreed obligations.

The last level includes the earlier criteria by declaration. Evidence of checking a proof is still assessed separately. State the scale, the rule for obtaining a grade from the profile, the domain and the conditions before using grades or thresholds. Compare teams’ levels only as far as their criteria support the same comparison.

**Distinguish an unsettled reading from a choice left to the practitioner.** Follow the rule into a task. Look for a decision someone might have to make once for the whole job or be free to make on each occasion. Try changing the performer, time or input on the second occasion where the other facts and rules allow the change. The action may occur many times even if the rule mentions it only once.

Keep the facts fixed and try the proposed arrangement under each reading. If one reading permits it and another forbids it, look for the source that settles the matter. Where the source itself delegates a choice, find out who may decide and when. A single, fully specified rule may permit several actions. The list of everything allowed under at least one plausible reading can look exactly like that freedom (§16.2).

To see which permissions are in doubt, try exercising each on the different readings. For a choice before clarification, check what is allowed under **every** reading still possible. Establish that at least one reading fits and that the alternatives you considered cover the relevant possibilities. Check the authority to act before clarification separately. Where a new rule is needed, take a choice on which the readings disagree to whoever can settle it.

[Refinement of a model](../08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness) asks a different question. Keep the interpretation and inquiry fixed. Compare what each model asserts and which answers it admits. A change in how we check the same restriction can preserve every admitted answer. Tightening the restriction can remove an answer without changing the notation. See §16.4 for a change in how the duration is supplied.

Arithmetic, averages and numerical differences are not licensed by an ordinal scale. Where a change is described as an increase in formality, identify the strengthened property or the established order that makes that claim meaningful. A new logic, extra subsystem or larger toolchain is not such a property by itself.

#### C.2.3:4.4 - What must the expression let the recipient do?

Describe what the recipient must be able to do. To verify that a controller respects a limit, the reviewer may need to recover the quantity, its units, the states concerned and the bound in each. To check a formal derivation, the reviewer also needs the premises and every necessary inference in the selected calculus. State any required evidence of successful checking separately. Under §4.3 a grade can stand for the properties the expression must have for this use. Permission to act has its own grounds.

Make the required expression conditions recoverable in normative content. Ordinary wording can suffice. Give the fuller assessment a comparison, assurance argument or automated use needs. Correcting an assessment can leave the expression intact. Improving the expression can leave the claim intact.

#### C.2.3:4.5 - Assess and improve an expression

1. Locate the claim or argument and try the next operation, such as interpreting, executing, combining or checking it. Check what the recipient needs to obtain and whether a rule or agreement prescribes how to produce or present it.
2. Trace the operation back to the meanings of the terms and the rules it uses. For each variable identify what it stands for, what values it may take and where a choice or a binding applies. Do this also where ordinary words carry the rule. Use §13 for distinctions that matter here.
3. Inspect the expression. State which needed properties it provides and where interpretation, an operation or an inference remains unspecified. Keep a proposed derivation separate from the result of checking it.
4. If the expression suffices, use it. Otherwise locate the first step the recipient cannot take or a choice on which the remaining readings disagree (§4.3). Look for an existing expression that serves. To repair the gap, express the distinction or supply the missing operation. Use C.19.2 to choose or configure a formal apparatus. Where no available operation suffices, [work back from the effect required at that step](106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need).
5. After the change, repeat the affected use, including any connecting inference. Preserve unchanged scope and support assessments unless their own grounds changed. If the repaired expression reveals a different claim or assumption, assess that change explicitly rather than calling it a purely notational improvement.

**What can you still work out after putting the formula into words?** Start from the work that led to the formula. If you have only the formula, take the question you now need to answer, or [start with the quantities and their allowed ranges](../08-part-b---trans-disciplinary-reasoning-cluster/34-b-5-tu---construct-a-use-of-an-unfamiliar-theory.md#b5tu41---choose-an-application-worth-constructing). Identify what is given, what ranges over the domain and what you can choose. Read the formula back as a claim about its subject. For an application, trace the inputs to what a practitioner can measure, choose or obtain in time. Follow the calculated result to the quantity or judgement the practitioner needs. If it gives a rule for action, try following it on paper with the means and information available then. For each choice, vary what the chooser cannot yet know. Do the words and the formula agree on which choices can depend on which facts (§13.5)? For a bound, compare what the words and formula allow at equality and on either side where the domain permits. For a limit on requests (§16.4), recover its scope, who may set it and what the recipient may do from the applicable policy or decision. Compare the recoverable choices and reasons with the source.

**From checking to devising.** Keep the known inputs fixed and work back through the test to what you can still choose. On a short list, cross out a choice if it cannot pass the test. Where choices depend on one another, check complete combinations. A single failed pairing can leave both options usable with other partners. For a finite list of lower and upper limits that apply together to one quantity, take the largest lower bound and the smallest upper bound when both kinds are present. If the lower exceeds the upper, no value will work. If they agree, test that value against every limit, including any strict ones. If they differ and the lower is smaller, their midpoint meets the numerical bounds. For whole units, round the lower limit up. If it is already an integer and equality there is forbidden, add one. Test this first possible integer against the upper limit. With only upper limits, try a value below the smallest limit. With only lower limits, try one above the largest. You can use the limit itself if every bound permits it. For whole units with a single upper bound or several, round the smallest one down and subtract one if it was an integer and equality is forbidden. For lower bounds use the upward rule above. Check the proposed value against the original test and the other restrictions on the job. If a further restriction rules it out, try the other values still allowed by the limits. One rejected candidate may leave the choice open. If you have yet to devise an option, [start from the effect you need](106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need). [Follow the argument in both directions](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr441---how-do-i-formalize-an-argument-and-get-a-usable-method-back). You can change how you devise methods even when the model and notation stay the same.

**Can the next developer change the method?** Start with a change the developer may have to make. Which old decision could become wrong? From what the developer will have before being told where to look, show how to detect the change and find that decision. If the available information could be the same when different revisions are necessary, identify what would distinguish them in time (FPF.Reference §16.8.4).

* Start with the same description for each reading. Trace the changed use or rule to the first step that could now give a wrong answer. Vary the inputs or operation there to propose a repair. Try each proposal under every reading still open. If every proposal fails somewhere, trace each failure to the input or operation that defeats it. Use those differences to devise a common revision and try it under all the readings. If the answer, the grounds needed or the action depends on the reading, check the intended use with the participants or the disputed rule with its author or the authority that can settle it. Supply the distinction if established or say which uses must wait (A.3.2.DE §4.1.1). When translating, try recovering that choice as well as the old answer.
* If the rule is clear, derive the changed procedure. Work out what the recipient can calculate from the available inputs. Find who could obtain those inputs, alter the procedure, run it and check the effect (A.3.1.QM §4.1.1). Where selection changes, look for a variant the old procedure could have missed that might pass the new test. Try to recover it from earlier work. If it never came up, try to produce it with the same procedure on other allowed inputs. If the generator itself excludes a needed variant, locate the rule that excludes it and check whether you may change it. Where permitted, try revising that rule. Follow the recovered or newly produced variant through the revised test (C.40 §4.2).
* Express the rule in terms a developer already uses to make changes. Try the revision using that expression. Keep access and permission the same for the comparison. For handover, establish which revisions the remaining access, permissions, help and skills support. For evidence of independent performance, look for earlier changes made on those terms. If the answer still matters and is open, observe who notices the need on a fresh change, what they try and what they can revise before showing how to fix it (E.23.CDI §4.2.2). If a new way of reasoning is needed, compare learning it with continued service before access ends (E.23.CDI §4.2.1). Attribute the revision to whoever made it.

**When can the supplier send the same report for two readings?** If the report alone must determine an answer, try each question the recipient may ask later. The same report can serve both readings only if each such question has the same answer for both. Consider a recipient deciding `x ≤ c` for any limit chosen later from a known set. Two values `x < y` require different reports exactly when some allowed limit lies in `[x, y)`. That limit accepts one and rejects the other. Without such a limit every allowed comparison agrees. For a finite list of limits report the least limit that accepts the value, or that none does. Every limit at least that high accepts it. This gives [one answer for each distinct set of verdicts](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer).

In common units, if limits are integers, the supplier can report `ceil(x)` whenever it can establish that integer. It is the least integer at least as large as `x`. Conversely, if the input is an exact integer, the recipient can compare it with `floor(c)`, the greatest integer no larger than `c`. If you round both to the nearest integer, two unequal values within one rounding interval look equal even when the input exceeds the limit. Check what the supplier can actually determine at equality ([C.29.2 §4.5](62-c-29-2---computational-formulation.md#c29245---resolve-accuracy-and-computational-limits-that-affect-the-use), §16.4 below).

### C.2.3:5 - Archetypal Grounding

Ask what the expression enables its recipient to interpret or do, and which property enables it.

A specification in controlled language can state a clear bound on a controller’s command. Typed invariants make its variables and condition explicit. An executable model enables simulation. A formal derivation can establish an invariant under declared plant assumptions. These contributions can be connected, but execution is not a required intermediate stage for every proof, and a proof does not establish the plant assumptions empirically. For example, a reviewer can read “in mode M the controller commands at most 0.06” as a bound on the command. A derivation for that output variable can settle the command limit in the model. To conclude that the fitted actuator stays within its travel limit, the reviewer also needs the plant response and the applicable initial conditions.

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
| One ladder for different capabilities | Execution, hybrid modeling and higher-order proof receive successively higher ranks. | Try the work with each expression. Identify what the recipient can interpret, compute or check with it. |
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
| Kuhn (2014), [A Survey and Classification of Controlled Natural Languages](https://aclanthology.org/J14-1005/), §§3–3.2 and the qualification at the end of §3.4. | Precision, expressiveness, naturalness and simplicity answer different questions. Section 3.1 separates recovering meaning from linguistic form and connecting symbols to the world. | PENS classifies languages. Here we judge a particular expression and recover the connection to the subject for the intended application. |
| Cengarle, Grönniger and Rumpe (2009), [Variability within Modeling Language Definitions](https://www.se-rwth.de/publications/Variability-within-Modeling-Language-Definitions.pdf#page=3), §§2–3. | One semantic mapping can assign a model a set of systems. Different mappings for the same syntax introduce another kind of variation. | To distinguish freedom to choose from uncertainty about the rule (§4.3), also establish who can make the choice in the work. |
| Amster et al. (2026), [claimcheck](https://arxiv.org/abs/2610.17358), §§3 and 7, preprint. | Recover what a formal statement guarantees without supplying the intended meaning, then compare the two accounts. | A test of translation can miss a loss that happened before anyone wrote the specification. For that question go back to the original work (§4.5). |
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

To express a predicate, give its arguments and their domains, including types and units where they matter. State what has to be true of the participants for the claim about them to hold. For one value that must serve every instance, look for a member of the intersection of the admissible sets. With a finite nonempty family of finite lists, start with one list and cross out any entry missing from another, matching by identity. When the value can vary by instance and the choices are independent, nonemptiness of each set settles existence for finitely many instances. To give a selection, obtain a member of each set. On the finite lists above you can take the first entry on each nonempty list once you have ruled out empty lists. If choices constrain one another, check that a permitted combination exists (§16.2). To guarantee a workable choice in practice, also check what the chooser can tell in time. Across instances still indistinguishable at that choice, seek one permitted response that works throughout. Where several participants choose, check their rules together (C.32.LCA §4.4). In a formula show where each variable is bound and how the terms are interpreted. With that meaning you can investigate consistency and consequences. The truth conditions alone may leave you without a procedure to decide the question or a proof of the claim.

#### C.2.3:13.6 - Executable semantics

Give the rules by which the interpreter proceeds and say what the inputs and outputs mean. Distinguish these rules from a **denotational semantics**, which assigns mathematical meanings to the expressions and shows how the meanings of the parts determine that of the whole. For a deterministic program the meaning may be a partial function from inputs to outputs, with no value for an input on which it runs forever. Other tasks may require modelling failures, possible traces or several permitted results. For a promised computation, establish that the recipient can supply the inputs, complete the computation and use the output (§16.4). A run alone supplies no general invariant. A proof may need no execution.

#### C.2.3:13.7 - Coupled formalisms

A hybrid controller model can relate discrete transitions to continuous evolution; another account can connect several formal subsystems. State their shared meanings and interconnection obligations. Additional formalisms introduce relations to establish, not an automatic increase in rigor. Assess whether the whole preserves the properties its intended use needs.

#### C.2.3:13.8 - Formally expressed derivation

A derivation states how its conclusion follows from declared premises under an identified calculus. Inspect the essential inferential steps, including their connection to the stated conclusion. A checked derivation in higher-order logic can satisfy this need without translation into dependent type theory.

#### C.2.3:13.9 - Properties expressed in types and proof terms

A dependent type can express a property of a program or mathematical object; a term can carry a derivation of that property under the calculus. Recover the exact proposition, assumptions and term. Distinguish that expression from evidence that the required checker accepted it. Its usefulness may include preventing a particular invalid construction or connecting a program to its specification.

#### C.2.3:13.10 - Higher equalities and univalent foundations

When a question needs relationships among equalities or a particular treatment of equivalence, name those structures and the foundation used to express them. This can change the available construction or proof. It does not strengthen every unrelated invariant or make simpler formal foundations inadequate.

#### C.2.3:13.11 - Keeping the distinctions together

A useful assessment explains which of these contributions cooperate. A limit stated in controlled language can be related to a formal invariant and an executable model, with a derivation connecting the model to the invariant. The links carry claims of their own. Check the required link when its meaning or assumptions change; do not infer the whole connection from the presence of all three documents.

### C.2.3:14 - Assessing formality in practice

#### C.2.3:14.1 - First-pass questions

1. Which claim, declaration or argument must be understood, executed, combined or checked?
2. Are its terms, domains and interpretation sufficient for that operation?
3. Are the required predicates, operations and inference steps expressed?
4. Which calculus and assumptions matter, and what checking result is available when required?
5. Would changing the expression property change the receiving result, or would it only add unused apparatus?

#### C.2.3:14.2 - Short assessment

A short assessment names the subject, required properties, observed basis and consequential gap. For example: “The interface condition gives typed inputs and outputs and an explicit postcondition. The procedure has executable semantics. The preservation of this postcondition across the retry branch is not expressed.” Check the retry. If a retry can violate the postcondition, try revising the procedure. If the postcondition itself is in doubt, check it against the intended use and any applicable rule. Obtain agreement for changes to promised results. Prove the postcondition only for the procedure and assumptions the argument covers.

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

**From prose through pseudocode to a program and its proof.** “All chapters need a responsible editor.” The publisher has a complete, finite, nonempty list of chapters and a complete list of eligible editors for each. One editor could take several chapters. The publisher wants to know whether it is possible to cover the book. Try a first chapter that only Anne can take and a second that only Ben can take. The answer turns on whether the same editor must take both. Locate that choice in the publishing agreement or take this split assignment to whoever can decide. Seeing one editor successfully handle an earlier book would not settle it.

Suppose the rule allows a separate appointment for each chapter and no choice limits another. Try to assign the chapters. An empty list leaves a chapter uncovered. Otherwise take the first eligible editor on each list. That works because appointing someone to one chapter leaves all the other lists available. For the narrower question of feasibility, pseudocode can now say “For each chapter, return no if its list is empty. After the loop return yes.” The reader needs to know that returning ends the procedure.

For a tuple `eligible` of ordinary Python tuples, one per chapter, the expression `all(len(editors) > 0 for editors in eligible)` computes the verdict. With the usual built-ins, the length test denotes nonemptiness. The whole expression denotes the conjunction of those tests. Evaluation finishes on the stated finite data with sufficient resources. An assignment supplies a member of each list. Conversely, choosing the first member as above constructs an assignment whenever the expression returns true. This is a proof in words of the equivalence under the stated assumptions. Expressing the proof in a calculus and obtaining a successful check of that expression are further contributions.

On the two lists naming only Anne for one chapter and only Ben for the other, the program returns true. Suppose one editor must take the book and eligibility for each chapter suffices for the whole assignment. Start with the first chapter’s list. For each remaining chapter cross off every editor missing from its list, matching each editor by identity across lists. Anyone left can take the book on these assumptions. An empty remainder rules out a common editor. When different editors are allowed, a single editor is still allowed if eligible for every chapter. So the plans allowed by this policy are exactly the plans that fit at least one of our two readings. Only the policy settles the publisher’s freedom to use the split assignment. If an editor can take just one chapter, two chapters with only Anne on both lists expose a different missing constraint.

Here the prose supplies a construction the Boolean program omits. The program supplies execution rules the note omits. They can be used together. Check the connection too. Treating a list that has yet to arrive as an empty list can turn a lack of information into a false refusal.

#### C.2.3:16.3 - Safety controller

A controller and plant model express discrete transitions, continuous evolution and the obligations connecting them. A proof of an invariant in higher-order logic can satisfy a requirement for an explicitly derived invariant under those assumptions. A checked dependent-type development can satisfy the same requirement. Choose between adequate options by compatibility, available proofs and application cost through C.19.2; there is no general requirement to replace HOL with a supposedly higher foundation. If the plant-assumption evidence is weak, retain that limitation even when the derivation is fully checked.

#### C.2.3:16.4 - Decision policy

A request meets the time budget if its planned duration is at most thirty minutes. For plan *p* with nonnegative real duration write `meetsBudget(p) iff plannedMinutes(p) ≤ 30`. To automate that check, start by finding out how the service gets the duration. To change the ceiling later, check which comparisons the service can still make.

For plans specified in whole seconds *s*, compare *s* with 1,800. For a revised limit of *c* rational minutes compare *s* with `floor(60c)` (§4.5), using arithmetic that can hold the operands and result. A failure at 30 minutes settles failure at 29. A pass leaves both 29 and 30 minutes possible. A service retaining *s* and accepting new limits can settle that question.

If instead the service rounds to the nearest second, 1,800 can represent both 1,799.9 and 1,800.1 seconds. The same program now accepts a plan the policy rejects. For a whole-second limit, ask the supplier to round the original duration **up** instead. The rounded duration exceeds the limit exactly when the unrounded duration does.

What if the supplier guarantees only an interval containing the duration and can give any such interval of the requested positive rational width? Even arbitrarily narrow replies cannot guarantee an exact answer for every real duration (C.29.2 §4.5). Seek a different comparison or agree how to handle undecided cases. Changing what counts as acceptable needs a policy decision.

Return to the plan. Trace the input to the estimate on the request or to the start and finish records. Inspect which field the service uses even when the values agree. Try planned and elapsed times on opposite sides of the limit. Identify who can notice the difference and reopen the calculation. The formula can look the same while its meaning changes. Meeting the time budget is only one condition for eligibility. Permission to proceed is separate.

#### C.2.3:16.5 - Proof-bearing algorithm

An algorithm's dependent type states a length-preservation property, and its term expresses a derivation under the chosen type theory. Inspect the property and term, then recover the required checking result. A separate HOL proof of the same stated property may be equally sufficient for the recipient. If a new task instead requires reasoning about higher equalities or a specific univalent construction, check whether the chosen apparatus can express those operations or provide the specified construction. The earlier derivation retains its rigour for the question it settled.

#### C.2.3:16.6 - Executable ML recipe

A training-and-evaluation recipe declares the inputs, parameters, operations and output interpretation needed to repeat a run. This supplies executable meaning. It does not express a proof of generalization merely because the harness is sophisticated. If the receiving use needs an empirical performance estimate, obtain the corresponding observations and inference. If it needs a formal property of the procedure, state and derive that property under a suitable model. The two continuations repair different gaps.

### C.2.3:17 - Guidance for developing and examining expressions

#### C.2.3:17.1 - For authors

Try to do the reader’s work with the proposed account. At the first point where you have to choose a meaning or supply an operation or inference, show how the reader could obtain it from what they have then. Where the readings change the answer, the grounds or who can choose what, look for the rule or observation that settles the difference. Distinguish uncertainty about the rule from a choice it leaves open (§4.3). Give the alternatives where the reader is free to choose. An early informal expression may already suffice.

#### C.2.3:17.2 - For reviewers

Trace one needed conclusion to its grounds. Read each predicate in the terms of the subject. For a rule about work, say which participants would have to do what and when. Identify where the expression or its stated conventions fix the meaning, conditions and connections needed for the inference. If they do not, try another interpretation that fits. Repeat for the other conclusions in scope. Verify claimed checks. Distinguish a missing expression, a missing proof, weak evidence and a reading difficulty. Each calls for a different repair.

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

Recover what the old rank was meant to protect. Reuse an adequate assessment. For any changed basis revisit the affected properties and conclusions. To explain an earlier rank, state the criteria used. Where a rule or agreement prescribes a rank, replace it with explicit criteria or a justified threshold only if authorised to make that change.

#### C.2.3:19.3 - Boundary to language-state facets

C.2.4 governs articulation explicitness, C.2.5 governs closure degree, C.2.6 recovers source and use claims, and C.2.7 governs the representation-factor readings. C.2.LS brings selected results together in an optional profile. A formality assessment can refer to these results when relevant, but must not relabel them as steps of one rigor scale.

### C.2.3:End
