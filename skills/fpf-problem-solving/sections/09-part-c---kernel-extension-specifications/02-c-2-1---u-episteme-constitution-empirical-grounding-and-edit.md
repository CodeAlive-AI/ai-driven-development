## C.2.1 - `U.Episteme`: Constitution, Empirical Grounding, and Edition Relations

> **Type:** Pattern
> **Status:** Stable
> **Normativity:** Normative except where a section is explicitly marked informative

**Plain name.** Episteme constitution.

**Use this pattern when.** You are developing, using or changing an account and need to recover what it says, how its claims can guide work, or what a change affects. Use the common method in :4.0, then the identity, grounding or edition branch needed for the question. A pump specification with a changed pressure threshold carries different claims. Publishing the same claims about the same pump under the same interpretation in another file preserves the episteme.

**First useful move.** Establish what the account must help its recipient understand or do. Recover the relevant claims, their subject and interpretation; write or draw what is understood when the account is still developing. A corrected sentence, an interpretable table or a justified answer about a changed dependency can finish the task. Section :4.0 connects these moves; :4.1.1 gives the identity comparison when needed.

**One-line summary.** A `U.Episteme` is a claim-bearing holon identified by exact claim content, one exact EntityOfConcern, and the effective `ReferenceScheme` that makes the claims interpretable about that entity. Changing any of these three discriminators identifies another episteme. The representation language can be shared by records whose effective rules differ. A document-specific convention for an empty cell can alter the claims a reader may use even where both readings are admitted by the language (E.5.2.L:4.1).

**Primary working reader and viewpoint.** The engineer or researcher comparing, revising, teaching, grounding or publishing that knowledge object. The working concern is to reidentify it through those uses and locate a change when it occurs.

**Primary governed object and architecture.** One `U.Episteme` and its `EpistemeConstitutionRelation`, `EpistemeEmpiricalGroundingRelation` and `EpistemeEditionRelation`. The EntityOfConcern of the episteme is the entity its claims concern; for a pump specification, it is the pump, while C.2.1 governs the specification's identity.

**What goes wrong if missed.** The reader confuses a whole account with selected claims, its subject or its expression; a shared filename can also hide changed claims or interpretation.

A theory, model, specification, proof or diagnosis can be an episteme when the selected object is that claim-bearing whole. A diagram can carry such claims too. When the task concerns its layout or the calculations available through its notation, use the publication or representation branch in :4.0.

**Not this pattern when.** When the account and its grounds already suffice, use the subject's direct method to inspect or change what the account describes, carry out the work or perform the calculation. Open C.2.1 when interpretation, episteme identity, grounding or a change in the account leaves the receiving use unclear. A separately inspected classification assertion has its own claim content, subject and scheme; its criterion remains under `A.1` or `C.3.2`, with `E.24.UK` used for public U-kind admission.

### C.2.1:1 - Problem Frame

FPF treats an episteme as a holon, not as a document class or a filled record. It is a claim-bearing whole about an EntityOfConcern under an effective reference scheme. Carriers, notations, and admissible operations can differ; the identity question is what makes this one episteme and what changes it.


The core constructive question is whether a `ClaimGraph`, `U.Entity`, and effective `ReferenceScheme` stand in the relation that makes the claim content interpretable and evaluable as claims about that entity. When they do, their selected organization yields an epistemic characteristic of the whole: the resulting holon can be used as one defeasible or deductive body of knowledge. That characteristic is not supplied by any one participant alone.

Any `U.Entity` can participate as the EntityOfConcern. An episteme can therefore concern another episteme or itself without changing the constitution relation.

Different representation regimes can support different operations. Make the representation and its admitted operations explicit when the current use needs them. Identify the episteme by its claim content, EntityOfConcern, and effective ReferenceScheme.

### C.2.1:2 - Problem

Without one direct episteme ontology, several practical failures recur.

1. **Carrier and episteme collapse.** A PDF, database row, proof script, dashboard, or neural-model file is treated as the knowledge holon. File replacement is then reported as epistemic change even when claim content, EntityOfConcern, and interpretation are unchanged.
2. **Subject drift.** A specification or model keeps one label while the entity it concerns changes. Comparison and evidence use then combine claims about different entities.
3. **Interpretation drift.** The same tokens or graph are read under different designation, measurement, or evaluation rules while users assume one unchanged episteme.
4. **Neighboring-relation collapse.** Grounding holon, viewpoint, view, claim scope, model-use structure, evidence, edition, and publication become optional fields of one omnibus record. Their different obtaining and identity rules disappear.
5. **Representation-first ontology.** Tuple components, graph nodes, schema fields, and database keys are treated as actual relation participants or subject identity discriminators merely because a tool exposes them.
6. **Agency leakage.** An episteme or its claim graph is said to perform Work. Systems perform Work; the claim content can guide or constrain it.
7. **Dependent-kind identity fork.** A method description or view is assigned another identity merely because the pattern for that kind supplies a membership condition. The same episteme can then appear twice, and a viewpoint or method-description use can be mistaken for a change of knowledge object.

The familiar Symbol-Concept-Object triangle can still introduce the difference among expression, meaning, and subject. It cannot serve as the ontology because it suppresses reference scheme, grounding, viewpoint, evidence, and the distinction between a relation and a representation of that relation.

### C.2.1:3 - Forces

| Force | Tension |
| --- | --- |
| Readability vs precision | Ordinary use needs a short statement of what an episteme says and concerns; load-bearing use needs exact identity and direct relations. |
| Holon identity vs relation-occurrence identity | The same three participant identities reidentify both the episteme and its constitution-relation occurrence, but the episteme is the knowledge holon and the relation occurrence is the obtaining organization among those participants. |
| Shared episteme identity vs dependent-kind membership | The C.2.1 identity triple identifies every `U.Episteme`. Patterns for dependent kinds may recognize the same individual as a `U.MethodDescription`, `U.View`, or another admitted dependent episteme kind by a stable membership condition; they do not add a second identity. Grounding, viewpoint, scope, and publication stay in their neighboring relations. |
| Recursion vs circular justification | Epistemes may describe epistemes, including themselves, while an assurance path terminates in separately governed evidence and evaluation relations. |
| Representation variety vs ontology stability | Text, diagrams, formal calculi, learned representations, and interactive tools differ operationally, while representation identity remains distinct from the governed-object identities. |
| Explicit relation distinctions vs usability | The complete set of direct relations, declaration epistemes, assertions, publications, and representations remains recoverable without forcing every engineer to publish a signature, card, or occurrence description for an ordinary claim. |

### C.2.1:4 - Solution

Begin with the work the account must support and use :4.0 to develop, interpret or revise it. When comparison requires episteme identity, `EpistemeConstitutionRelation` identifies what it says, its exact subject and its effective interpretation. The later branches supply grounding, edition and dependent-use judgments at the precision the receiving work needs.

**Local episteme mantra.** *Recover what the recipient needs to understand or do. Connect the claims, their subject and interpretation with the grounds and expression that let the recipient use them. Follow a change to the results that depended on it. Compare exact episteme identity through claim content, EntityOfConcern and effective reference scheme when that comparison matters; otherwise repair the affected expression, relation or use and finish at the useful result.*

The mantra is a recall aid. Section 4.0 explains the common method; sections 4.1–4.9 supply constructions and change rules. Section 4.10 is a later reference for relation and neighboring-object distinctions.

#### C.2.1:4.0 - First-use completeness questions

##### C.2.1:4.0.1 - When this helps

Use this guidance when you are preparing, using or changing an account and need to know what its content says, how another person or system can use it, or what a change affects. A useful first result can be a corrected sentence, an interpretable table or an answer about which earlier conclusion needs reconsideration.

Begin with the work the account must support. Someone may need to understand a mechanism, compare two options, assess a proposed use, check a stated limit or perform a calculation. Establish enough of that use to judge the account's adequacy. A familiar task can already supply its purpose. Developing an account can also expose a question that was previously unclear.

The general approach is to connect the claims about the subject with the grounds for checking or using them, the expression through which the recipient recovers their meaning, and the operation the recipient needs to perform. When one changes, follow the affected connections. The following sections explain those connections and give the Methods for working with them.

If the account and its use are already clear, perform the subject work directly. Open the additional distinctions when they resolve an uncertainty about meaning, preservation, expression or availability.

##### C.2.1:4.0.2 - Knowledge work: claims, grounds and what recipients can do

Developing knowledge can involve writing an account, establishing grounds for its claims and learning to use its distinctions. Different participants can do these things. A team may deliver a well-supported conclusion that its recipient can use immediately. To establish that the recipient acquired an ability, examine the recipient’s own work.

An **episteme**, E of kind `U.Episteme`, is an organized claim-bearing whole about an identified subject. A condition can qualify an assertion, a premise can support a conclusion, and an exception can limit a rule. These connections make it possible to examine and use the claims together. In FPF, the exact claims G, their subject T and their effective interpretation R identify E. The next section explains those constituents and participants.

A **kind** classifies independently identified entities by a membership criterion. `U.Episteme` is one such kind; E is a member. A.1 and C.3 govern that distinction. A specialized kind such as `U.WorkPlan` adds its own membership condition while retaining the identity of the same episteme.

In a request to “revise this knowledge,” establish which result needs revision. If the team means its account of the pump's operating range, identify E and the claims that need correction. If it means the pressure-limit premise used by a calculation, identify that selected claim content. If the team instead needs technicians to recognize when the limit applies, the intended change concerns what those people can do. The appropriate action follows from the subject of the request.

Knowledge engineering can retain hypotheses, disputed assertions, known errors, proposed criteria and statements of what a rule prescribes as identifiable epistemes. They remain available for testing, comparison and correction. When a practice calls a claim established knowledge, recover the claim and the grounds and conditions under which the practice relies on it. Episteme identity alone supplies no judgement about that reliance.

Check a claim about what a source prescribes against that source. Establish which edition applies to this work and how to check compliance before using the prescription for acceptance (§6). To assess a proposed lower limit, trace what the permitted values must enable or prevent. Check the whole admitted range. Checking the boundary alone can suffice if it is attainable and you can show that it is a least favourable case. Once the limit is given, checking where the measured values fall relative to it is a separate task (§9.10).

An early report can state an intention, predict a consequence under that proposal and record a commitment already made. Which of those claims would survive a change of plan? Retain the proposal that made the prediction applicable. Recover which commitments still bind and what the report itself set in motion ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). The earlier intention remains available for a historical question. To establish actual performance, recover what happened.

For a claim about ability, identify the work, whose performance is at issue and the conditions under which they must perform it. A technician who can explain a pressure limit may rely on a colleague to select the limit for a changed condition. Their combined performance can meet a team’s commission. To assess the technician’s independent selection, use evidence from occasions on which that choice was theirs. A.2.2 supplies the ability-and-fit comparison.

The common work is to maintain the connections: observation and reasoning inform the claims; an expression makes those claims recoverable; a person or system uses them in a particular operation; the operation and its consequences can expose a need to revise the account or its use. The following sections explain how to follow those returns.

##### C.2.1:4.0.3 - Recover what the account says

Read enough connected material to recover the claims and the relations that change their meaning. Identify the subject of those claims and how names, quantities and modal expressions are interpreted. The same numerical string can state an observed value, a proposed value or a required limit. Check the heading, the instructions for making the entry and the step that uses the number. Did a technician read it from a gauge, did a designer propose it or was it adopted as a limit? Look for the reading, proposal or decision the author cites. If more than one reading remains possible, say what remains unclear.

When developing an account, start with the work the account must support. Its recipient may need to carry out an operation, reconstruct what happened, decide between alternatives or explain a result. If its content is yours to choose, work back from that use to the claims and connections it requires. When the subject has relevant constituents, ask which of them could change the answer. Which premises or exceptions belong in the account about them? For a conclusion about simultaneous operation, check that the claims about the parts hold under the conditions of that operation. For a comparison across configurations, establish a common basis for the features at issue. A decision can also be justified under rival accounts if it follows under each. An account can omit a distinction when that preserves the answer and the grounds its recipient needs. C.39.SA:4 helps choose the composition scales and model distinctions for this purpose.

Write or draw what is already understood when doing so can expose a missing condition or connection. Obtain grounds for a missing fact, revisit an unsupported inference and improve the expression where the intended claim cannot be recovered. These repairs can be needed together. C.2.4 explains progressive articulation. A.6.3.RT.OE explains how to construct an expression that supports the next operation.

Once the claims are determinate, compare an account through the C.2.1 constitution:

- **Claim content:** what is asserted, including consequential conditions, qualifications and relations among claims.
- **EntityOfConcern:** the particular subject those claims concern.
- **Effective reference scheme:** the designation and interpretation rules actually used to understand the claims about that subject.

These are semantic discriminators. For this whole, the subject T is an independently identified `U.Entity` serving as EntityOfConcern. Claim content G and effective rules R are abstract `U.Entity` individuals under C.2.1:4.1.1. G is the semantic constituent containing the interpreted claims; it is not a second name for the whole E. For reusable typed uses, C.2.1:4.1.2 supplies the ranges `NonemptyClaimContent` and `EpistemeInterpretationScheme`. Those declared ranges are not public U-kinds named `U.ClaimGraph` and `U.ReferenceScheme`.

A file boundary is useful for finding material, while the selected claims and their organization determine the account being compared. Several files can express one account; a file can contain several independently identified accounts. When only a claim or a subgraph is needed, select that constituent explicitly. When a new episteme is constituted about it, the selected content becomes the EntityOfConcern of that new episteme.

If a word, sign or reference still permits materially different readings, retain that uncertainty and obtain the missing interpretation before relying on the disputed conclusion. Where exact constituent identification matters, C.2.1 supplies `NonemptyClaimContent`, `EpistemeInterpretationScheme`, `ClaimContentDesignation` and `SchemeDesignation`. Ordinary writing needs only the explanations and references sufficient for its actual use.

**Using an episteme as a model.** Identify the account by its claim content, EntityOfConcern and effective interpretation. Say what you plan to establish from it and [how to make and justify that inference](../08-part-b---trans-disciplinary-reasoning-cluster/32-b-5-fm---construct-a-model-for-the-question.md#b5fm43---build-relations-that-can-produce-a-consequence). An account can itself be the subject. For a conclusion about the source account, keep the derived account fixed and vary what the original could say under the derivation rules (B.5.FM §4.3). To establish what happened, seek evidence about that occasion or show what the established facts imply. To predict what will happen, follow the provision to whoever could act on it. What would secure its execution, prevent a departure or allow a different course? Compare what happened under comparable conditions if known. Check which of those conditions still hold. For a guarantee, rule out departures that defeat the conclusion or limit the claim (§9.4).

If the inference concerns the episteme’s own EntityOfConcern, use that same subject. If you apply the account by analogy to another entity, keep its original subject and establish the grounds for transfer. A.1.1 governs its named, bounded uses with a holon.

**Using a physical specimen or watching a performance.** The specimen or performance can serve as a model in its own right ([B.5.FM §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/32-b-5-fm---construct-a-model-for-the-question.md#b5fm43---build-relations-that-can-produce-a-consequence)). A wind tunnel model interacts with the flow. The report describes what happened under particular conditions. Identify that account separately. The specimen can be the EntityOfConcern of one report and the GroundingHolon for selected claims about a different system when the empirical relation in §4.3 holds. To recover a repeatable method from performances, use A.3.1.MR.

##### C.2.1:4.0.4 - Connect the claims with their subject and grounds

**What is this claim about, and why rely on it?** Identify the subject first. Then follow the claim to the observation, derivation or decision that bears on it. A description of a proposed test can tell you what to look for even if no one has run it.

* **Empirical grounding.** For a proposed test, specify what you would observe, measure or affect. For a finding, recover the actual observation, measurement, intervention or test. How does its outcome bear on the interpreted claim? Identify the participating whole. The **GroundingHolon** is the `U.Holon` H in that empirical relation. `GroundingHolonSlot` is its declaration position. The subject can be a general Method while a system in one trial supplies H.
* **Coverage.** Which claims did the test reach? A test in one pressure range can ground claims for that range. Fatigue life needs its own grounds. A mapped observation can support or refute a claim.
* **Derivation.** Recover the interpreted premises and inference under the stated rules. For application to a real system also establish the correspondence between model and subject and the empirical premises.
* **Binding limit or prescribed action.** Identify the rule, decision or undertaking that gives it force, whom it covers and when. Compare the relevant value with any binding limit. For a prescribed action, establish whether it was carried out on those terms. Check both when both apply.

An **evidence account** is an episteme that reports a result, observation or argument offered for a target claim. Identify which claim the report supports, challenges or limits, and why (A.2.4). Recover how it was produced, where it came from and the conditions for relying on it (A.10). A report may name the wrong specimen. A later use may fall outside the conditions an unchanged report covers. The test and the report about it can change independently. Use C.2.6 when the recipient needs an assurance judgement. An ordinary explanation may already supply the connection.

**From a supplied claim to a possible larger account.** Who might have used the finding, and for what? Follow a reference into the calculation, explanation or decision. If none is given, look for a step that requires the reported quantity or relation and check its inputs and sources. What does its author assert about which subject? How did the author interpret the finding? The argument may take it as a premise, cite it as evidence for a premise or merely report that someone made the claim. Reconstructing what follows leaves open which grounds the author actually used.

Work back from the conclusion. To offer one feasible option, show how it could deliver the intended result with the means available and within the applicable limits. Under a total order, to offer a best option also rule out every better alternative. With a partial order an unbeaten option can have incomparable rivals. To claim a greatest option, show that it is at least as good as every alternative ([C.29.PO](65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po41---state-and-test-the-relation)). A change can affect that second argument while leaving the option feasible.

**What would a check settle?** Take each answer the recipient could have by the decision time, including no reply if possible. Keep together all circumstances still possible with that information. Can the recipient justify and carry out one choice throughout that group? A check guarantees a decision if the recipient can do this for every answer and can use the check and the resulting rule in time. If the argument stops, locate the difficulty. For each possible course of events in the group, find what a choice must achieve and what the rules allow. Look for incompatible results or restrictions, missing means of acting or a gap in the grounds the recipient could give. [C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer) derives a choice of check when several premises are in doubt. If the recipient needs the larger account, supply the reasoning for the conclusion and its limits.

Where several accounts contribute, identify each contribution, for example a necessary premise, an independently sufficient argument or a limit on applicability. Preserve material conflicts. Distinguish further observations from more reports of one observation. Use B.1.3 to assemble the argument under the intended interpretation and C.2.1 to identify the resulting account and its sources.

##### C.2.1:4.0.5 - Recover what description names in the situation

“Description” is ordinary wording whose referent depends on the passage. In “revise the description of the pump's operating range,” it can name the episteme E carrying those claims about the pump T. In this use, description and episteme designate the same individual. The word gives no additional membership test.

The technical term `U.Episteme` gives the claim-bearing whole one reusable constitution and identity rule across descriptions, plans, theories and other accounts. That rule lets a practitioner compare the same account across files and expressions, distinguish changed claims from changed presentation, and retain the original plan for comparison after performance. Where ordinary “description” already designates that whole, there is one individual with two contextual designations. An additional description kind would need a positive membership condition that changes a real classification or use; the different word supplies none.

To understand what this description says, recover G: for example, the operating range, its conditions and the stated relation between pressure and flow. To understand what it concerns, recover T, the EntityOfConcern. To check an empirical claim, recover the appropriate claim-to-world mapping and H. This separates three questions: which episteme is being revised, what its claims say, and what grounds their use.

The intended action can select another object. “Shorten this description to fit the card” may concern an expression and the meaning that it must preserve. “The description on page 2 is unreadable” can concern the printed signs or the wording. Name that object when the difference affects the repair. Treating every occurrence of the noun as the same technical kind would conceal the actual work.

A WorkPlan can describe intended work. Its plan character comes from its intended coordination claims, horizon and plan-item organization under A.15.2. The intentions keep their own temporal perspective after execution or cancellation. A plan for Monday's pump inspection can remain the same episteme on Tuesday and supply the baseline for a later comparison. A report that the inspection occurred has other claims and its own grounds. Both can be called descriptions in ordinary language.

Similarly, a MethodDescription states claims about an identified Method as a way of doing. Its specialized membership comes from A.3.2's subject and claim criterion. The word description supplies no additional general superclass between these specialized kinds and U.Episteme. Their different names alone establish no mutual exclusion.

In **describing** something, identify the work performed: observing relevant features, composing claims, choosing an expression, or communicating an already available account. The performed work and the resulting episteme or expression have their respective identities. The action may use an existing episteme without changing it.

When the same account is used to choose a pump, compare a measured pressure with a specified limit or teach a maintenance procedure, name that operation and the claims it relies on. There is no need to put these overlapping uses into exhaustive “describing” and “non-describing” classes. If the task is specifically to provide a characterization for a concern, state what the recipient needs to learn about the subject. Choose and judge the claims by how well they answer that question.

A viewpoint can provide shared requirements for that account. **Specification use** adds another question: which stated conditions are to be checked, by what means, for what use and with what authority when authority matters. Recover the tolerances, comparison rules and relevant viewpoint that affect that judgement. An account can describe a required condition, explain why it matters and supply a criterion for checking compliance. Each contribution is understood through its claims and use.

##### C.2.1:4.0.6 - Choose the concern and check viewpoint conformance

A **viewpoint** states requirements for an account: which subjects and concerns it covers, what information is required and what forms, omissions and consistency conditions are allowed. A reader can use those requirements to ask whether a particular account is suitable for that concern.

In FPF, the viewpoint P is itself an episteme containing these fixed requirements; E.17.0 classifies that same individual as `U.Viewpoint`. Distinguish P from the convention or rule collection it defines when a receiving operation uses the rules as its argument. An ordinary self-contained P can concern the target kind to which its requirements apply. A separate structured organization of conventions is needed only when independently maintained components and their relations are part of the actual viewpoint problem. E.17.0 explains both cases.

A **view** is that same episteme E, classified as `U.View` when its conformance to a viewpoint P obtains under E.17.0. To establish this, recover the subject of E, the applicable requirements in P and the corresponding claims or other admissible evidence for each requirement. Determine whether the coverage, interpretation and permitted omissions meet P. The same E can satisfy several viewpoints.

An author can write a suitable view directly or derive an account from an earlier source. These paths answer different questions. E.17.0 establishes conformance; A.6.3 establishes the claimed relationship between source and derived content. Use both when both relationships matter.

Trace the recipient’s question to the claims and comparisons they need. Select a viewpoint whose coverage and conventions let them recover those claims and make those comparisons. A question such as “What is the pump's maximum pressure?” can often be answered directly. A team repeatedly exchanging safety accounts may need a maintained viewpoint so that every recipient can depend on the same coverage.

##### C.2.1:4.0.7 - Construct an expression and choose its organization

Here a particular **expression** X is the identified sign construction, an entity in its selected notation domain, that can be read or processed under applicable conventions. A filled table has selected entries and relationships between them. Its reusable empty layout specifies where entries can go. To recover the table's assertions, the recipient needs the entries together with the interpretation of the headings, units and relationships. When exact expression identity matters, select the construction being compared and its rules: for example, a character sequence or a typed table with defined entries. Copies can supply the same construction through different carriers. A different wording can preserve the claims while changing that expression.

Start from the operation the recipient must perform. Choose an expression that makes the required distinctions available. Then recover its meaning and compare that meaning with the source or the developing account. Inspect consequential omissions and added connections. Try the intended operation with the expression. A.6.3.RT.OE develops these construction steps; A.6.3.RT governs a change between expression schemes and its preserved and changed content.

In a **representation** use, an identified entity stands for an identified subject or selected content under a correspondence. The entity keeps the kind and identity supplied by its own domain. Establish what represents what, the correspondence between relevant elements and relationships, and the interpretation under which the intended operation is warranted. Follow each step back to the subject. Can the end of one operation supply the start of the next under the same arrangement? Check what the representation omits that could defeat the proposed conclusion (§4.0.11). Use C.29 for additional grounds when a question about choosing, transferring, or relying on a mathematical representation remains unresolved.

An expression can represent a subject and express claims about it. Those are different relations of the same construction. For example, a table's rows can correspond to passages, while its entries assert their widths. The correspondence explains what the rows stand for; the interpreted entries explain what the table claims.

When **presentation** means an arrangement for a recipient's encounter, identify the actual order, grouping, emphasis and access provided in the expression. When it means the presenting activity, identify the performed work. These meanings do not require an additional entity between the expression and its carrier. Choose that arrangement from what the recipient must understand or do. Show a qualification where it constrains the claim the recipient will use. A presentation can be prepared for a discussion before public release. E.17 supplies the publication-facing application, including the condition of preserving the accepted source claims when that is the task.

A **publication form** F supplies reusable organization rules selected for expressing material in a publication. F is the rule collection; an episteme defining those rules and an expression following them are independently recoverable objects. A card layout can require a subject, a value, its unit and a qualification. A particular filled card supplies the actual selections. When the form is reusable, distinguish the rule from its particular application: two cards with values 0.3 and 0.4 can follow the same layout and express different claims.

Use the form where it helps the recipient recover the account. An ordinary sentence can already be a sufficient expression. Machine processing may require a particular encoding and interpretation, with no separate human presentation task.

##### C.2.1:4.0.8 - Repair the conventions when an available expression is insufficient

A familiar notation can already support the operation. When its conventions leave an important distinction unexpressible, a reference ambiguous or a reading operation undefined, design the missing contribution.

Start from the recipient's subject question and identify the distinction, referent or reading operation that the available conventions leave unresolved. Try the job with the same message. Vary a condition it leaves out and work out what the recipient could still do. For a missing fact, try two cases that call for different answers. If any one acceptable action will do, try a proposal and look for a case it fails. More than two cases may together defeat every common choice (§4.0.4). To rule out a common action, cover all the available alternatives. If the recipient must remain free to choose, show how to recognise and take each promised option ([NOT.1 §4.2](../../dpfs/foundational-thinking-dpf-suite/not/10-not-1---choose-the-distinctions-and-operations-a-notation-mu.md#not142---find-cases-whose-difference-changes-the-work)). State the differences in the practitioner’s terms and try to convey them under the candidate rules. If no permitted expression gives this recipient enough to proceed, supply the missing distinction or retain an accessible source that provides it. You now have a test for a proposed notation. Try the job with it and check whether the recipient can recover the distinctions needed to proceed.

Next define how the expression is formed. Identify the relevant constructors and their operands, the rule for grouping them and the referent of each consequential name. Give the interpretation of their combination and show how the recipient obtains the needed consequence. A legend that explains each sign can be sufficient for a familiar construction; a new composition also needs its reading operation.

Test a change that can affect the interpretation. Reusing one measured value twice differs from performing two successive measurements. A shortened expression must preserve whichever operation the account actually specifies. A correct formal transformation needs the applicable interpretation and its conditions; a reported observation retains its own history.

For translation, construct the target from interpreted source parts and relationships. Perform the target operation and return its answer to the original subject question. Check whether the translation merges source cases that the receiving operation must distinguish. Preserve a lost distinction when the receiving operation depends on it, using a richer target or a defined return to the source. A translation can remain sufficient for a narrower question.

When complementary representations stay in use, establish their shared referents and the rules connecting their contributions. Before propagating an edit, establish what it changes. A revision can correct a report, propose a target, change a model parameter or alter only the display. For a limit or a prescribed action, check who may change it and which uses the change covers. Recompute a derived prediction when its parameter changes. Retain an independently recorded observation so that the difference can inform the subject inquiry. Resolve conflicting change demands as a subject decision.

This construction gives us a convention we could use.

**Which operation did an earlier expression call for?** Find where someone would have used the result. From the quantities or claims they needed there, try working back to an operation on what the writer could have had. How would the writer have recorded its inputs and result? Check the proposed operation and the recording rules together against the wording, the definitions then in force and any surviving records.

**Can every recorded result agree and the readings still differ?** Let `d` read an entry as a quantity, `f` act on that quantity and `d⁻¹` record the result. Suppose this coding works both ways. We can observe `d⁻¹(f(d(x)))` for each input entry x. For any reversible change t of interpretation, try reading by `t ∘ d` and operating by `t ∘ f ∘ t⁻¹`. The new recording rule first undoes t. The changes cancel at both ends. Every output entry stays the same.

What constrains the reading independently? A change of names can be harmless when we can carry every use across with it. With the direction of motion fixed on a machine, counting in the opposite direction and reversing the command could preserve the numbers while moving the machine the wrong way. The zero mark alone would not distinguish those readings. Look for a movement whose direction was established independently and see how the scale recorded it.

Try changing the operation and the way of recording it together, even when some information has been lost and there is no inverse. Could they produce the same entries every time yet call for a different calculation or action in the work? More entries of that kind cannot decide between them. Seek a link to the subject that would differ, such as an independently identified input, or a rule for making the entries that you can establish from the original instructions. Carry each remaining reading into the next use ([NOT.3 §4.2](../../dpfs/foundational-thinking-dpf-suite/not/12-not-3---give-expressions-an-operative-interpretation.md#not342---interpret-components-composition-and-context)). A common consequence may settle that use while the earlier convention or the author’s actual choice remains open (§4.1.1).

For a larger notation-design problem, FPF Library's **Notational Engineering DPF** develops these methods further: NOT.1 derives the needed distinctions; NOT.2 fixes formation and reference; NOT.3 gives operative interpretation; NOT.4 develops transformations; NOT.5 handles translation and loss; NOT.6 maintains complementary representations. For difficulty performing the reading operation see NOT.7. For signs that depend on timing or movement see NOT.8. Bring the resulting expression, rule or located limitation back to the account being developed. A.6.3.RT and A.6.3.RT.OE provide the direct construction when available conventions suffice.

##### C.2.1:4.0.9 - Provide an expression and identify what carries it

A **carrier** is the physical or digital entity from which the expression can be recovered under the relevant access and interpretation conditions. Which identity matters? A second printed sheet is another carrier. Overwriting can preserve the file object. Changing even one byte gives a different fixed snapshot. Check what a pathname or URL actually locates.

Recover the expression from the relevant state of that carrier using the applicable decoding or reading conventions. The same screen can display several expressions in succession. If you lose that state, look elsewhere for evidence of what was available then.

**Publication** here means continuing availability of a selected account through a particular expression and carrier to a declared audience for a stated use. Can the recipient obtain that expression and recover the required content? Check conformance to a chosen publication form where it matters.

Placing a file or granting access contributes to availability. For claims of actual access, interpretation or reliance, establish what the recipient obtained, understood or used. Which publication did they receive, for example the HTML text or the spreadsheet for calculation? Both can express the same episteme. Conversely, several publications in one release can convey distinct epistemes. To relate them, return to their claims (§4.0.4).

##### C.2.1:4.0.10 - Follow changes to the results that depend on them

Locate the change. Which judgements relied on the changed claim, and which on the way it was established? Follow the dependence in both directions (§4.0.4). A common source can put several grounds in doubt together without making the facts it reported depend on one another. Recover the [remaining arguments](01-c-2---epistemic-holon-composition.md#c243---composition-γ_epist-and-propagation). When replacing an observation, establish which time and conditions the new observation covers.

* **Meaning.** Changing the interpreted claims, their subject or the effective reference scheme changes episteme identity. Reconsider the inferences that used what changed. For example, taking a blank to mean zero where it meant unknown changes the interpretation. Dropping a qualification can strengthen a claim.
* **Grounds.** New external evidence can change the warrant for the same claim (C.2.6). Changing the grounds asserted within the account changes its content.
* **Expression and access.** A labelled table can preserve the meaning of prose yet change what the recipient can do. Check the complete claims, conventions and affected use. A font change can be harmless if the font plays no part in meaning or use. Check what a new carrier bears and who can obtain the expression when access changes.
* **Viewpoint.** Recheck conformance when a viewpoint changes. Selecting another existing viewpoint changes which comparison to make.

E2 is a **later edition** of E1 if it follows E1 in the edition order (§4.5), its revision actually used E1 as a source and it meets the continuity rule. The rule specifies what must remain, what may change and which departures count as a fork, translation, retargeting or independent reconstruction. To publish or cite E2, identify E2 with its claims, subject and interpretation. To establish how it continues E1, check `EpistemeEditionRelation(E1, E2)` (§4.5).

For an ordinary correction, stop once the meaning is clear and you have reconsidered the affected use. Explain consequential changes far enough for recipients to know what they can rely on.

##### C.2.1:4.0.11 - What a further check must establish

Apply §§4.0.4 and 4.0.7 to the same evidence. For one feasible solution, show that it meets the conditions. To identify an unbeaten solution, also rule out every better feasible one. If the recipient needs a greatest solution, show that it is at least as good as every feasible alternative, including any whose relation to it is uncertain (§4.0.4). Where that is open, vary the doubtful inputs together within the evidence. Look for two possibilities calling for different answers. Which available check could tell them apart in time? For each possible finding, including an inconclusive one, could the remaining uncertainty still reverse the comparison? Distinguish a shared source of uncertainty from a constraint on how the inputs can vary together. See §9.10 for the comparison.

##### C.2.1:4.0.12 - Read the relationships

The arrows below name relations between selected objects. They show how to interpret the connections, rather than an order of stages.

~~~mermaid
flowchart LR
    E["E: U.Episteme"] -->|"has EntityOfConcern"| T["T: U.Entity"]
    E -->|"satisfies requirements of, when established"| P["Viewpoint"]
    X["Particular expression"] -->|"expresses under interpretation rules"| E
    X -->|"conforms to, when established"| F["Reusable form or convention"]
    C["Carrier in its relevant state"] -->|"makes recoverable"| X
    E2["Later episteme"] -->|"is, by the edition rule, a revision of"| E
    Q["Selected empirical claims in E"] -->|"mapped to the relevant outcomes of"| O["Observation or test"]
    O -->|"involves"| H["H: U.Holon in the grounding relation"]
    V["Evidence account: U.Episteme"] -->|"supports or challenges under a stated inference"| Q
~~~

Constitution connects the claims, subject and effective interpretation into E. View membership classifies that same E by established conformance to P. Expression relates X to the claims recovered from it. Form conformance relates X to reusable organization rules. Bearing relates a carrier's state to the recoverable expression. Edition continuity relates two epistemes through actual revision and its continuity rule. The grounding branch connects designated empirical claims with observations or tests involving H; the evidence branch states what an account contributes to a claim's support. The selected claims in the drawing are part of E's content, not an extra constituent of its identity.

Publication combines the availability conditions involving E, X, the carrier, the audience and the intended use. To find the next needed Method, start from the unresolved relationship: C.2.1 for constitution or edition, E.17.0 for viewpoint conformance, A.6.3.RT and A.6.3.RT.OE for expression, and E.24.PUB for publication. The general path is complete when the reader has the account and the assurance needed for the current work.

An **ontic**, of kind `U.Ontic` under E.24, is a connected ontology unit. It coordinates a primary subject kind, the identity or recognition rule for entities of that kind, and the minimal relation set needed by named dependent uses. `EpistemeOntic` joins `U.Episteme` with constitution, grounding, edition, viewpoint-conformance and publication relations. It supplies their common basis while the pattern for each relation retains its own predicate. An episteme describing that ontic is another claim-bearing object, with the ontic as its subject.

##### C.2.1:4.0.13 - Identify the next necessary relation

When the receiving question requires exact episteme identity, answer the following three questions. They are identity questions, not fields to fill. When the answers are still being developed, :4.1.1 connects the writing work in C.2.4:4.6 to the resulting constitution judgment.

| For the identity comparison, ask | Exact object recovered |
| --- | --- |
| What is being claimed? | the exact claim content carried by one `ClaimGraph` |
| What exact entity do those claims concern? | one identified `U.Entity` participating as the EntityOfConcern |
| Under which designation and interpretation rules are the claims read, and, where the claims use them, which measurement, comparison, or evaluation rules apply? | the effective `ReferenceScheme` |

If the task needs only the episteme's identity, stop after the three answers. Otherwise state the concrete receiving use. Ask for an unresolved uncertainty or choice only when that use is a real inquiry or decision.

Open a row below only when its first column names the reader's next sentence or action. Each positive answer adds an independently governed object or direct relation; none adds another slot or identity discriminator to the episteme.

| Open this row when the next sentence or action is... | Recover | Subject pattern |
| --- | --- | --- |
| A claim or relation must cite the exact constitution occurrence, not merely say that the episteme exists. | one exact obtaining `EpistemeConstitutionRelation` occurrence, reidentified by the participant triple; designate it when an epistemic receiver needs a reference, or use the occurrence itself as a participant when another direct relation is the receiver | C.2.1:4.2.3 and `A.6.REL` |
| A reader must cite one exact claim inside one exact episteme edition, rather than the whole episteme. | one `ClaimAddress`: an exact episteme-edition reference plus an intrinsic claim identity declared by that edition's exact ClaimGraph. If no such identity resolves uniquely, the requested address is unresolved | C.2.1:4.2.5 |
| A typed interface needs replaceable interpretation rules or exact content, or must recover that value from an addressable episteme. | the receiving range, exact constituent value and any required designation/resolution; keep membership separate from successful use | C.2.1:4.1.2 and :4.2.6 |
| An observer must inspect designated empirical claims against current observation, intervention, measurement, or test relations involving one exact holon. | one exact `EpistemeEmpiricalGroundingRelation` occurrence, its covered claim subgraph, claim-to-world mappings, and grounding holon; recover supporting evaluation or evidence use separately | C.2.1:4.3 and the direct observation, intervention, measurement, test, evaluation, or evidence pattern |
| A named describing use selects a viewpoint that changes what the reader must read or check. | one exact `U.Viewpoint` episteme P and the named describing use that selects P; keep the episteme, its EntityOfConcern, the use, and P distinct | `E.10.D2` and `E.17.0` |
| A team will validate an episteme for specification use before relying on it. | the exact episteme, checkable claims, and a named means capable of checking those claims for the stated use (§6); preserve or update the named describing-use viewpoint only when that selection affects reliance | `E.10.D2` and C.2.1:6 |
| A classification assertion must say that this episteme conforms to a viewpoint and is a `U.View`. | one exact obtaining `EpistemeViewpointConformanceRelation` between this episteme and at least one exact `U.Viewpoint` episteme | `E.17.0` |
| A reader must establish how source claims license receiving claims, or recover which source an actual production used. | for a viewing claim, the independently identified source and receiving epistemes and the rule licensing the receiving claims; for a production-history claim, the actual source-use facts | `A.6.3` for same-EntityOfConcern licensing; `A.15.1` for an asserted Work occurrence and `A.10` when its source-use account must be replayable; `E.17.0` separately for view membership |
| A reader must decide whether a claim applies under the conditions of a proposed use. | the claim’s `U.ClaimScope` and the A.2.6 membership predicate tested on the proposed `U.ContextSlice` | `A.2.6` |
| A calculation or interpretation must use one selected organization of model use. | one exact `BoundedModelUseStructure` and the relation through which the receiving assertion or use selects it | `A.1.1` and the direct receiving-use pattern |
| A reader asserts that an established cross-context Bridge is or is not suitable for a proposed use. | one ordinary C.2.1 assertion episteme whose EntityOfConcern is that exact Bridge and whose ClaimGraph states the proposed use, direction, correspondence rule, loss tolerance, and polarity; recover reliance and any use that actually happened separately | C.2.1:4.2.3 for claim identity; `F.9` for the Bridge; `A.10` for ordinary evidence reliance; `B.3` only when a named assurance claim is at issue; the direct receiver pattern for any actual use |
| A decision or inference must cite support links among the claims. | the exact `JustificationGraph` content that carries those dependencies | C.2.1:4.4; use `A.10` when the source-to-use account must remain replayable, and `B.3` only when a named assurance claim is at issue |
| A decision or evaluation will accept, reject, or withhold reliance because of evidence. | the exact evidence-use relation and the grounds needed for the claim and use; evidence storage alone is insufficient | `A.2.4` for the evidence-use relation and the direct pattern for the claim; `A.10` when its source-to-use account must remain replayable; `B.3` when a named assurance claim is at issue |
| Reviewers must inspect or revise a classification judgment as an independent claim-bearing object. | one classification assertion episteme about the exact candidate, plus the exact governing criterion | C.2.1:4.2.3 with `A.1` or `C.3.2`; `E.24.UK` only for public U-kind admission |
| A reader must establish that a later episteme continues an earlier one as an edition. | one exact `EpistemeEditionRelation` occurrence, with the source use and continuity rule required by its predicate | C.2.1:4.5 |
| A reader must compare informational models by refinement or abstraction. | the models' interpreted assertions and the answers their admissible completions yield for the same inquiry. Test feasibility and preservation. To call one model more concrete or more abstract, also establish a strict difference. | B.5.MR |
| An account must assert that particular Work occurred. | identify the actual performer and admit the dated Work independently; if the account also attributes it to an assignment, test that attribution separately | `A.13` and `A.15.1`; `F.6` only for the stated attribution |
| A publisher must make one selected episteme edition available to a declared audience for a bounded use. | the exact publication occurrence, expression and independently identified carrier, with reusable form conformance when needed | `E.17` and `E.24.PUB` |
| A user will calculate, infer, navigate, or inspect through a representation whose available operations matter. | the chosen representation, the conventions for interpreting it, the operations and the correspondence needed for that use | the applicable representation pattern; `A.6.3.RT` for a same-EntityOfConcern transition; `C.29` only for an unresolved mathematical-lens choice, transfer or reliance question |
| One receiving System must select, decline, or co-use candidate results of different kinds as representations for the same exact action or decision. | one C.37 use-bounded representation-selection account; keep each direct subject result, optional A.2.4 first-use classification, A.10 reliance path when material, and receiving result separately governed | `C.37` |


Leave the table when no row applies. For identification, a sentence giving the claims, EntityOfConcern and effective reference scheme can suffice. Return to the work the account must support (§4.0.1). Do not complete the table as a record. Use section 4.10 only when a later sentence or action actually needs the full relation and neighboring-object reference.

#### C.2.1:4.1 - Identify the episteme by its constitution

The shared C.2.1 identity of one `U.Episteme` is:

```text
<claim content, EntityOfConcern, effective ReferenceScheme>
```

`claim content` is the identity-bearing `ClaimGraph` carried as the episteme's constitutive claim structure. To choose the one `U.Entity` this account will concern, finish the recipient’s question in their own terms. What must they learn about which thing? Try stating the answer about that thing, then about another participant. Which answer would justify the next step? Check how the practice identifies that subject, including what could change while it remains the same. When recovering an existing account, take the author’s selection from the claims, designations and framing of the whole. If several subjects still fit, keep the possible identifications separate. A new use may select a different subject for a new account. Its ClaimGraph may also designate other independently governed entities as participants in relational, comparative, negative, counterfactual, or modal claims.

When the subject is an admitted relation kind, an already individuated obtaining relation occurrence, an admitted collection-as-whole, or another independently identified joint entity, that object may be the EntityOfConcern. Several participant designations do not by themselves constitute such an object. A negative or counterfactual relation claim can designate the relation kind and its participants in the ClaimGraph without requiring an obtaining world-side occurrence.

Split the ClaimGraph only when it combines independent subjects in a way that makes the selected EntityOfConcern untruthful or breaks the intended identity or comparison use; do not split merely because one predicate connects several participants. The reusable predicate-definition boundary is stricter: before publication, name one truthful EntityOfConcern and state what the definition claims about it. If no such single concern can be selected, remain at local compound-claim level.

The effective `ReferenceScheme` supplies the designation and interpretation rules needed to read this ClaimGraph as claims about this EntityOfConcern. Add measurement, comparison, or evaluation rules only when the claims' meaning uses them. The corresponding measurement or evaluation entities and relation occurrences remain under their direct patterns.

A theorem read under a formal vocabulary and calculus needs designation and interpretation rules; it needs measurement or evaluation rules only if its meaning uses them. A pump specification can set a clearance limit in millimetres. Does it define that limit through a particular measurement procedure or acceptance rule? Include the rules that give the claim its meaning. Keep the actual measurement and evaluation separate.

Changing any identity discriminator yields another episteme. Changing a carrier, layout, rendering, publication occurrence, evidence item, viewpoint assignment, or model-use setting does not by itself yield another episteme. The pattern for a dependent episteme kind may recognize the same individual as a member through its stable membership condition, but it does not add another identity discriminator. `A.3.2` governs `U.MethodDescription` membership; `E.17.0` governs `U.Viewpoint` and `U.View` membership through fixed predicates over already identified epistemes. `A.6.3` governs an optional viewing construction between source and receiving epistemes, not view membership. If any work or construction changes claim content, EntityOfConcern, or effective reference scheme, those changed C.2.1 discriminators identify the resulting episteme, not the dependent-kind label.

This identity is constructive. The claim graph and reference scheme are epistemic constituents; the EntityOfConcern remains an independently governed entity related through aboutness and reference. When `EpistemeConstitutionRelation` obtains, their organization yields the capacity to function as one interpretable whole that carries a claim. The relation occurrence and the resulting episteme are distinct but reidentified from the same three discriminators.

##### C.2.1:4.1.1 - Obtain the content, recover its interpretation, and compare a change

Writing can help obtain the content before it is a finished knowledge object. Following C.2.4:4.6, put the cue or earlier expression beside a proposed claim. Recover what it is about, what is asserted, and the conditions that make that assertion meaningful. Compare the proposal with the observations and reasons that prompted it; use the subject's Method when a missing distinction requires further investigation. Keep unresolved alternatives visible when they affect the next use. A note or partial card can support this work before its content satisfies the episteme-constitution predicate.

**Recover the whole asserted content.** `ClaimGraph` names the semantic claim content organized as a whole: the claims, their participants and predicates, polarity, conditions, and the asserted relations among claims. Include quantification, modal force, and grounds asserted as part of that account where they change what it says. A field named `claim` may carry only part of this content. A graph representation can express it, but graph nodes and edges have the identity of that representation. An episteme describing this content is another object, with the described content as its EntityOfConcern. A separately obtaining justification or evidence relation remains separate unless the account also asserts something about it.

**Recover the effective rules.** `ReferenceScheme` names the rules that actually govern designation and interpretation of this content about its EntityOfConcern. Recover what the expressions designate and how their combinations, qualifications, and inferential uses are read. Include measurement, comparison, or evaluation rules only where the claim's meaning uses them. A document describing those rules is an expression of the scheme; a rule elsewhere in that document enters the effective scheme only when it governs this account. A citation can identify the rules when its selected content is unambiguous; otherwise state the missing rule. An unresolved choice between materially different readings leaves that part of the constitution unresolved.

**Individuate content and rules before assigning a kind.** A body of interpreted claim content and a collection of operative rules are abstract `U.Entity` individuals under A.1:4.1. For the content, the discriminator is the complete selected claims with their interpreted meanings and asserted organization; for the rule collection, it is the operative rules with their application domains and interpreted dependencies. These discriminators identify the individual independently of the text, graph, document or episteme through which a reader obtains it. Giving those claims or rules under an unambiguous interpretation can designate the individual directly; :4.2.6 also permits designation through an episteme edition and selection. Different such designations can return the same individual. Changing any of these identity discriminators identifies another content or rule collection; an expression change that preserves them does not.

This individuation and reference basis permits the content or rules to be an actual relation participant or the EntityOfConcern of an episteme about them. Neither a slot assignment nor a classification judgment supplies that basis. Entity status alone establishes no holonhood, episteme membership or obtaining relation. When the needed interpretation or identity remains unresolved, preserve the partial written result and recover the missing distinction before using it as a participant. That limit on the use does not prevent writing from helping obtain the content.

C.2.1 identifies R by its operative semantic rules, their application domains and interpreted dependencies. A notation's conventions can supply those rules, the means of expressing values under them, or both. The word convention therefore does not decide which identity changes.

**The boundary.** A convention belongs to the effective R when it supplies a rule needed to determine what the account's designations refer to, what its predicates and combinations mean, or how its qualifications, modalities or inferential commitments are interpreted. Its semantic rule, domain and dependencies enter the rule-collection comparison. A convention implements an expression of an already determined account when it maps signs or arrangements to the same already identified semantic values and leaves those rules, domains and dependencies intact. The corresponding mapping must be recoverable; calling a change a translation or rendering establishes none of its preservation conditions.

Apply this distinction to the actual meaning-bearing dependency. A layout rule that places one already identified value beside its label can implement expression only. A spatial rule that makes adjacency mean causation supplies semantics and belongs to R when the account uses that meaning. A fixed parser can recover an already defined semantic value from a serialization; a parser rule that changes the value, relation or interpretation cannot be omitted from the comparison simply by placing it in software. The same notation can have both kinds of convention.

Establish the interpreted rules before comparing the change. Do not redefine the source R after seeing the target so that equality becomes automatic. An alternative spelling of a rule is compared as an expression of that rule. An added semantic rule, a changed application domain or a changed interpreted dependency changes R. Two different rule collections can agree on a selected calculation, or even have a proved equivalence for a bounded use; that result does not identify the complete rule collections. When the semantic correspondence cannot be established, retain the useful partial comparison and leave E identity unresolved.

**Why T and R still contribute when G is interpreted.** G supplies what this account asserts, including the meanings of its predicates and participants. It does not by itself select which participant is the EntityOfConcern of the whole. The same relational content about pump P and valve V can support an account about P or an account about V when each selection is truthful; C.2.1 distinguishes those whole accounts by T.

Likewise, one interpreted assertion need not determine the full operative rule and domain under which it is stated. Rules that agree on the values used in one assertion can differ on another admissible input. R retains the actual semantic rules and dependencies needed for interpretation and reuse. It is compared independently of the assertions selected into G. Neither difference turns T into a constituent or makes R another description episteme.

The cases below fix the relevant assumptions before judging identity:

| Change | What must be compared | Identity consequence |
|---|---|---|
| “Pump P has clearance 0.4 mm” is laid out as a labeled row, using the already defined subject, characteristic, quantity and qualification meanings | Recover the same interpreted assertion and the same semantic rules; the table arrangement only binds those existing values | X changes if its expression domain distinguishes the two constructions. G, T and R can all remain, so E remains |
| A table's operative missing-value rule changes from “blank means unknown” to “blank means zero” | The account's interpretation explicitly depends on that rule. Compare its domain and the meaning of affected entries, including entries with no observed value | R changes; affected claims in G can change as well. Agreement on the nonblank entries does not preserve E |
| A lossy conversion writes 0 where the source explicitly said “unknown,” while both accounts retain the same already fixed meanings for zero and unknown | The conversion changes the expressed assertion; it does not change either semantic meaning | G changes and E changes even though R can remain. This is a different cause from revising the missing-value rule |
| “0.4 mm” is written “400 micrometres” under a scheme already interpreting both units through the same quantity system and exact conversion | Compare the quantity, asserted precision or interval, rounding policy and all qualifications; the conversion must preserve them | The same quantity claim and R can remain. A different number of printed digits alone does not settle this judgement |
| A target requires a new unit interpretation, rounding policy or differently interpreted dependency | Compare that operative semantic rule and its application domain, not just the resulting displayed value | A changed R identifies another E even if one answer or displayed number coincides |
| A predicate name is replaced by an already interpreted alias or translated designation | Resolve both designations to the same predicate meaning and preserve every effective rule, domain and dependency | A change of spelling can preserve R and E. Introducing a different predicate criterion or domain changes R; a cross-scheme equivalence warrants only the correspondence it establishes |

Full identity uses semantic equality of the actual constituents and T. It neither uses byte identity nor identifies distinct schemes merely because they answer one question alike. A source-preserving expression can be constructed under A.6.3.RT or A.6.3.RT.OE without constituting another E. A B.1.3 compilation whose target scheme S differs from the source R instead returns an episteme identified with S and the resulting claim content. The preserved-content and reliance judgements still have their own scope.

**Choose the precision the receiving work needs.** Express the claim and rules well enough to perform the named comparison, interpretation, or revision. Ordinary prose, a diagram with a clear interpretation, or a partial written comparison can be sufficient. Add a C.3.2 classification only when the receiver needs a membership, substitution, or quantified-range judgment; identify the candidates and criterion for that particular classification. Classifying whole epistemes does not establish a kind for each of their constituents. Section :4.2.1 governs a receiving use that specifically needs typed constitution participants.

**Judge identity separately from admissibility and use.** For full episteme identity, compare the complete claim content and its semantic organization, the EntityOfConcern, and the effective interpretation rules. Supply the correspondence that makes the preserved claims and their conditions recoverable on both sides. In a formal subject, the declared semantics and a proof or exhaustive comparison may supply it. In ordinary language, use the subject's distinctions and stated bounds to compare what each account commits to; expose an ambiguity that prevents the comparison. Agreement on selected questions establishes only that bounded agreement. A conservative derivation may omit content and therefore does not by itself establish full identity.

Changing what the account asserts, including any grounds it states, changes its content even if the principal sentence remains. A change in external support alone leaves that content intact. Choosing a different interpretation rule changes the effective scheme even if all signs remain. Making an already determined meaning easier to recover can preserve both; adding a previously unsettled condition or commitment requires a new identity judgment. When only part of the account has been compared, preserve that partial result without asserting equality of the whole. There is no general procedure here for deciding equality of arbitrary natural-language meanings.

**Reconsider what depended on the changed value.** Use :4.8 to locate the change. A :4.2.5 ClaimAddress continues to designate its claim in the original episteme while the edition reference resolves and that ClaimGraph declares exactly one claim with the intrinsic identity. To use corresponding content in another episteme, establish the claim-to-claim correspondence and resolve an address in that episteme; the old address remains an address in the original episteme. Changed claims or interpretation can defeat a proposed transfer of empirical coverage, an A.6.6 claim selection, or a predicate evaluation. Retest the affected viewpoint-conformance, edition-continuity, or receiving-use conclusion under its own rule. Reuse an unaffected part only with the correspondence and conditions that support that reuse. A different expression or carrier with the same complete content, EntityOfConcern and effective scheme leaves episteme identity intact, while its suitability for the receiving action still needs that action's criterion.

##### C.2.1:4.1.2 - Declare the range needed by a receiving interface

Use an exact value directly when the receiving question concerns that value alone. A fixed-scheme operation can put its rules in the operation declaration, as in B.1.3. A reusable typed interface with a variable argument or replaceable participant needs a range: the receiver must be able to distinguish an eligible replacement from an expression that merely looks similar. State that distinction before choosing a type name.

For the recurring interpretation and claim-content uses below, the following declarations identify two C.3 kind individuals over the abstract entities individuated under :4.1.1. The candidate domains retain the distinction between those entities and their documents, graph representations or describing epistemes. Each row supplies the candidate interpretation and membership rule of its C.3.2 KindSignature; no context-slice-dependent extension is needed for these content-fixed individuals.

| Kind individual and candidate domain | Operative membership condition | Value identity and relevant boundary |
| --- | --- | --- |
| `EpistemeInterpretationScheme`: abstract rule-collection entities, identified with their application domains | The collection contains rules determining designation or interpretation of claim expressions: what a designation refers to, how a predicate or combination is read, or how a qualification or inference contributes to the claim's meaning. Its rule domains and imported semantic dependencies belong to the identified collection. | Identify a value by the operative rules, their domains and interpreted dependencies. A collection prescribing only font, page placement or file encoding is a non-member. A document describing a scheme is not the rule collection. A precisely specified partial scheme can be a member while lacking a rule needed by a particular receiver. |
| `NonemptyClaimContent`: abstract content entities, identified as collections of interpreted claims and their selected semantic relations | The collection contains at least one claim with its participant and predicate meanings, polarity, qualifications and asserted interclaim relations. A whole ClaimGraph or an exact nonempty semantic subgraph can satisfy this condition. | Identify a value by that content and semantic organization under the declared interpretation. An empty collection is a non-member. An uninterpreted graph, a carrier and an episteme about the content are not candidates of this content-entity domain. False, conflicting or insufficiently supported claims can still be members. |

Under these candidate interpretations, `EpistemeInterpretationScheme` is a subkind of `U.Entity`, and `NonemptyClaimContent` is a subkind of `U.Entity`. C.3.1's criterion-entailment branch applies: every member must have the independent semantic identity and reference basis in :4.1.1 and therefore satisfies A.1:4.1. A.6.5 can use either range as an entity ValueKind; actual participation still requires the receiving relation's predicate to obtain.

Recover the candidate independently of the classification. C.3.2 first checks that the proposed candidate is a value in the stated domain; then it judges membership as true, false or unknown. Missing knowledge of a needed rule or content relation leaves that judgment unknown. It does not turn a known document into a rule collection, nor turn an unidentified expression into a fully identified value.

For scheme identity, compare the actual rules and domains, including the dependencies that determine their meaning. A restatement can preserve the scheme when an explicit alignment preserves those rules; agreement on a few outputs cannot establish that identity. A changed interpretation rule or domain identifies another scheme even if its name and document remain. For content identity, apply :4.1.1 to the whole selected content. Two designations from different source editions may return the same content under the same scheme. Source, acceptance, currentness and witness qualifications attached to a designation do not enter the designated semantic base merely because they accompany it, as in A.6.6. When the selected content itself asserts such a fact, that assertion belongs to the content being compared. A change of graph encoding preserves content only when the interpretation supplies the complete correspondence; graph shape alone supplies none.

The kinds themselves continue when their candidate domains and operative membership distinctions remain the same under C.3.1's comparison. Rewording the declaration or citing it from another pattern need not create another kind. Replacing the semantic rule/content criterion with the presence of a schema label would create another classification distinction. A change of one member's rules or claims instead identifies another value; it need not change the kind.

These declarations supply a shared range for the receiving interfaces that cite them. A.1.1 uses `EpistemeInterpretationScheme` for its coherence participant R; A.2.6, A.19.CPM and A.19.SelectorMechanism use it for a bound scheme argument. A.6.0's R7/R8 predicates use `NonemptyClaimContent` for exact dependent content and semantic bases. Reusing one criterion preserves the same meaning of admissible input across those interfaces. A receiver adds any narrower language, semantic-domain or representation condition its operation actually needs; that condition does not become another kind merely because another pattern states it. A recurring independently different classification requires its own C.3 declaration.

**Test replacement in the receiving use.** Resolve the proposed value, check the declared range and any narrower input conditions, then apply the receiver's own predicate or operation law. An eligible scheme need not interpret every actual input. Two eligible schemes need not be equal or admit a meaning-preserving translation. An eligible content value need not be a sufficient basis or an actually used premise.

Missing interpretation stops the dependent operation; a false subject predicate remains a different result. For a cross-scheme use, establish the required correspondence, F.9 Bridge and bounded-use assertion where the receiving rule requires them. To rely on that Bridge-use assertion, recover the A.10 evidence-provenance path and RelianceDisposition for the same bounded use; add B.3 only when a named assurance claim is at issue. Membership supplies none of these results.

Retest dependent bindings and conclusions when the resolved value or a used rule changes. Reuse unchanged content only with its established correspondence and applicability. Keep the old value and its qualified conclusions available instead of rewriting them as statements about the replacement. These bounded C.3 declarations do not admit public `U.ReferenceScheme` or `U.ClaimGraph`; E.24.UK governs any separately needed durable U-kind proposal.

#### C.2.1:4.2 - Govern the core direct relation

**Tech name:** `EpistemeConstitutionRelation`.

**Plain reading:** these claims, under this reference scheme, are claims about this entity and together constitute one episteme.

##### C.2.1:4.2.1 - Participants and the shared reusable-declaration rule

To test the constitution predicate, identify three entities of kind `U.Entity`, one under each participant meaning. The content and rule collection have the independent semantic identities given in :4.1.1; the EntityOfConcern has its own subject-governed identity. Recover each before judging whether the relation obtains:

| Relation-participant meaning | What identifies the entity under that meaning |
| --- | --- |
| constitutive claim content | the abstract content entity identified by its complete semantic content and organization under :4.1.1; a selected graph representation supplies an expression, not its identity by itself |
| EntityOfConcern | one entity independently identified under its subject's rule |
| effective reference scheme | the abstract rule-collection entity identified by the designation and interpretation rules governing this account, with their domains and dependencies, under :4.1.1 |

This is sufficient for a direct constitution judgment with values. A reusable typed interface has an additional question: which candidates may replace a participant under its declared range? For that use, A.6.5 requires a complete SlotSpec with an independently governed ValueKind and designation mode. State the candidate domain, membership criterion, identity rule, and applicability needed by the receiver; use C.3.2 for a local classification and E.24.UK for a proposed public U-kind. Carrying the designation ByValue does not remove the membership requirement.

For reusable designation of the EntityOfConcern, `EpistemeConstitutionRelationSignature` declares `EpistemeConstitutionRelation` as its subject and `U.Entity` as the ranged kind for that participant. Its vocabulary includes the relation designator and the SlotSpec below; its laws are the obtaining and participant-determined identity rules in :4.2.2. Its applicability is the reusable designation and typing of the EntityOfConcern in a constitution assertion or description whose claim content and effective rules are recovered under :4.1.1. This declaration's own claim content, relation-kind EntityOfConcern, and effective FPF interpretation identify one declaration episteme; these subject, range, vocabulary, laws, and applicability contents satisfy A.6.0's `U.Signature` predicate.

| SlotKind | Relation-participant meaning | ValueKind | refMode |
| --- | --- | --- | --- |
| `EntityOfConcernSlot` | entity the claims concern | `U.Entity` | `U.EntityRef` |

Use this SlotSpec for the EntityOfConcern designation in A.6.REL:5.5 or B.2:5.1. An eligible designation must resolve to an independently identified entity; that typing alone does not establish that the claims concern it or that the constitution predicate obtains. The other two participants remain necessary constituents. Section :4.1.2 supplies bounded C.3 ranges for a receiving typed use; this EOC declaration does not thereby acquire further SlotSpecs. A use that additionally needs `ClaimGraphSlot` or `ReferenceSchemeSlot` must select the range appropriate to its participants and complete its declaration under A.6.5. If the available range does not cover that use, establish the missing criterion before claiming the stronger interface. E.24.UK:4.2c separately retains the public U-kind questions. A card field or tuple position acquires none of this declaration meaning by its label alone.

The separately needed `EpistemeEmpiricalGroundingRelationSignature` and `EpistemeEditionRelationSignature` remain declarations over the governed episteme and holon kinds stated in :4.3 and :4.5. Each declaration is first a C.2.1 episteme: its own claim content declares the relation, its EntityOfConcern is that direct relation kind, and its effective scheme gives those declarations meaning. The A.6.0 predicate judges that same individual's `U.Signature` membership; `RelationSignature` is its relation-facing use, with no second identity.

A complete declaration states its relation-kind designator, the SlotSpecs required by its typed use, direct predicate, occurrence identity, applicability, and any actual dependencies or provided names. A manifest may expose those dependencies or names when a consumer needs them. A readable one-off assertion needs neither a signature nor a manifest; assertion wording does not make its relation obtain.

##### C.2.1:4.2.2 - Obtaining and occurrence identity

`EpistemeConstitutionRelation` obtains exactly when the effective reference scheme supplies a coherent designation and interpretation of the claim graph as claims about the EntityOfConcern, and the three participants are constitutively organized as one claim-bearing whole whose claims can in principle be evaluated under that scheme. Merely placing three designations in a card does not make the relation obtain.

The relation occurrence is participant-determined by the `<ClaimGraph, EntityOfConcern, ReferenceScheme>` triple. The same triple cannot constitute two distinct `U.Episteme` instances under the shared C.2.1 identity rule. Recognition of that individual as a dependent episteme kind adds a membership judgment under the dependent kind's subject pattern, not another constitution occurrence or discriminator. A tuple may represent the triple, but tuple order and storage keys contribute nothing to identity.

The episteme and the relation occurrence are not identical. The relation is the obtaining organization among the three participants. The episteme is the knowledge holon constructively identified through that organization and its ability to carry a claim as a whole.

##### C.2.1:4.2.3 - Ordinary assertion, classification assertion, and explicit occurrence use

An ordinary assertion can state that claim content concerns an entity under a scheme without explicitly naming a relation occurrence. For every direct predicate, keep four jobs separate:

- The pattern for that predicate defines participant meanings, the obtaining predicate, applicability, and the occurrence-identity rule.
- The current case supplies the facts that satisfy or fail that predicate.
- The assertion carries affirmative or negative polarity.
- A separately governed evaluation or evidence-use judgment assesses support for the assertion and the limits of reliance when the receiving use needs it.

When a receiving relation or claim needs the exact constitution occurrence, inspect the current ClaimGraph, EntityOfConcern, and ReferenceScheme facts against C.2.1's predicate. Only after those facts satisfy the predicate may the participant-determined identity rule individuate the occurrence for designation. The assertion, designation, occurrence, case facts, and reliance judgment remain different objects.

Each classification judgment has one pattern governing its criterion. `A.1` governs constructive recognition of a candidate as an instance of an already admitted holon kind. `C.3.2` governs a local-kind membership judgment. `E.24.UK` governs the ontology-level decision that admits a public U-kind; it does not classify a project candidate. None of these judgments is a direct admission relation created by C.2.1.

When project work needs a classification judgment as a separately reviewable claim, identify one claim-bearing episteme whose exact EntityOfConcern is the candidate entity. For an admitted holon kind, its claim content states affirmative or negative polarity for the exact classification predicate, names the kind, cites the `A.1` constructive criterion and any kind-specific criterion, designates the direct part-relation occurrences used in the assessment, and cites any evidence-use relations needed to make support for the classification and the limits of reliance inspectable for the declared use. For a local kind, identify the candidate, local kind, selected `KindSignature` edition, context slice and judgment governed by [C.3.2 §6](16-c-3-2---kind-intent-membership-judgment-and-extension.md#c326---admissibility-and-one-candidate-judgment). Assert or deny membership when that judgment settles it. A report that the check returned `unknown` affirms an outcome of the check and leaves membership open. Distinguish `not-applicable` and unresolved applicability before evaluating membership. Keep the basis for reliance separate. A value classification inside another claim can remain claim content of that episteme instead of fabricating a value-shaped EntityOfConcern.

The assertion does not create the candidate, admit a U-kind, or make the candidate change kind when an FPF host is renamed or republished. For example, the assertion that Pump #37 satisfies the constructive `U.System` criterion may be revised when evidence changes, while Pump #37 and the criterion it satisfies retain their independently governed identities.

Calling a listed collection a holon on a card expresses an affirmative classification claim. That label alone leaves reliance unresolved for any use that requires `A.1` to recover the exact constituents and grounded part relations, their constructive assembly, the whole's reidentification rule, actual compatibility with a governed larger-assembly construction, a composition-grounded characteristic of the whole, and the already admitted holon kind with its kind-specific criterion. The card form supplies none of those facts and does not make the classification predicate true.

**Will this Bridge serve my purpose?** For an established F.9 Bridge `b`, specify what you propose to compare, substitute, translate, publish or otherwise do (`u`), the direction `d`, the use-specific correspondence rule `r` and the semantic loss you can tolerate `t`. Leave suitability open until you have grounds for an answer (F.9 §4.2). An assertion that `b` is or is not suitable has `b` as EntityOfConcern. Its ClaimGraph affirms or denies that `b` is suitable for precisely `<u,d,r,t>`. To check the content, try reading the same entry as saying that this use has been proposed. What in the expression or its interpretation would settle which claim you have? Someone can propose a transfer even when it would lose a distinction the recipient needs. Its effective ReferenceScheme makes the designations, rule and tolerance interpretable. The exact `<ClaimGraph, b, effective ReferenceScheme>` triple identifies the assertion. Changing `u`, `d`, `r`, `t`, or polarity changes the claim content and therefore the assertion episteme, not fixed Bridge `b`. Use familiar wording or notation for this local claim. It introduces no public U-kind, universal use relation or durable CamelCase name. Reopen F.18 only if an independent later use actually needs a reusable name.

An affirmative bounded-use assertion is one premise for that use; it is neither permission nor proof that the use occurred. A negative assertion leaves an otherwise obtaining Bridge in place. Use A.10 to classify ordinary bounded reliance on the exact evidence-provenance path: `pass` supports only the named use, `degrade` supports only its named narrower use, and another disposition supplies no support for the attempted use.

Use B.3 only when a named assurance claim about this bounded use is at issue. That assurance result remains separate from the Bridge-use assertion and adds assessment Work, System, Method, assignment, bindings, witnesses, or a reusable note only when the assurance use depends on those identities. A domain rule may require an assurance claim for a consequential use, but neither consequence nor a display creates the claim. Neither the A.10 nor B.3 branch authorizes the use. If the use occurred, recover the Work under A.15.1, assertion episteme under C.2.1, publication occurrence under E.17, direct relation under its domain predicate, operation application under A.6.1, or another result under its own pattern.

##### C.2.1:4.2.4 - State rule-content and subject assertions

In ordinary prose, cite the PatternID and state the concrete contribution: what the cited content defines, constrains, tests, distinguishes, or helps the practitioner do. This readable branch is normally sufficient. For example, “use A.1 to test constructive holon recognition” states the needed contribution.

When it is unclear whether the edition matters, compare the applicable rule and its scope in each candidate source. Follow any difference through the claims that rely on it (§4.0.10). Identify the exact defining or constraining episteme edition or ClaimGraph only when its identity matters for interpretation, migration, conflict analysis, publication, dependency repair or reuse. Then identify the subject, predicate or constraint, polarity, exact defining content, case facts, and only the scope, time, scheme, or bounded-use qualifications that change the assertion. Do not fabricate an assertion episteme merely to avoid an ordinary pattern citation.

To establish actual use of a definition or constraint, follow A.6.0 §4.6a. For `derivedUsingRuleContent(dependentContent, baseContent)`, identify the derivation claim and establish that the derivation used the exact nonempty base subgraph as a formal premise under the declared rule or application. For `evaluatedAgainstRuleContent(dependentContent, baseContent)`, identify the criterion-selection claim and establish from the bounded evaluation or its governing record that this base was selected as the criterion for evaluating that content. Consultation, influence, quotation, provenance, evidence, evaluation Work, and later sufficiency do not by themselves establish either predicate.

An E.4.PFR row is optional and opens only for a named framework-maintenance, edition-impact, comparison, publication/dependency-repair, or refresh receiver. It represents an already identified assertion; it creates neither the assertion nor a pattern-owner fact.

##### C.2.1:4.2.5 - Address one claim inside an exact episteme edition

`U.EpistemeRef` is the admitted RefKind for designating one already identified `U.Episteme`. Under the effective reference scheme of the receiving assertion or description, its resolution method returns exactly one episteme satisfying the C.2.1 identity rule. A value that resolves to none or more than one is unresolved. The reference, its token or serialization, the resolution act, and the episteme remain different objects. Retargeting the reference designates another already identified episteme; it does not revise either episteme.

Use the reusable C.2.1 value `ClaimAddress` only when a receiving claim or work item needs one exact claim inside a larger ClaimGraph:

```text
C.2.1 ClaimAddress ::= <
  exactEpistemeEditionRef: U.EpistemeRef,
  intrinsicClaimIdentity: identity declared by that exact ClaimGraph
>
```

The second component is not a printed node label interpreted by the episteme's general ReferenceScheme. It is a claim identity that the exact ClaimGraph itself declares and preserves across its admissible representations. Resolve the edition first, then require that its ClaimGraph contains exactly one claim with that intrinsic identity. Resolution fails when the edition is unresolved, the identity is absent or non-unique, or the token belongs only to one rendering or serialization.

Two ClaimAddress values are equal only when they resolve the same exact episteme edition and the same intrinsic claim identity in that edition. Reusing the same visible token in another edition does not preserve the address. An `EpistemeEditionRelation` also does not preserve it by itself; a receiving migration rule must state any claim-to-claim correspondence it uses.

If the needed claim lacks a stable intrinsic identity, no such address is available. A heading, row number, file location or display token cannot supply one. Where the use permits, cite the whole episteme or constitute the claim as its own C.2.1 episteme.

`C.2.1 ClaimAddress` designates claim content carried by the exact edition. It is neither a U-kind nor a RefKind, turns no claim content into a `U.Entity` or another `U.Episteme`, and carries none of the claim content itself. Use `U.EpistemeRef` for the whole episteme and the admitted reference kind for an independently identified entity or relation occurrence.

##### C.2.1:4.2.6 - Resolve a constituent designation to its exact value

Use a constituent designation when the receiving work needs to recover content or rules from an addressable episteme instead of carrying them by value. Ordinary writing can continue with the expressions and rules available in :4.1.1; it need not create a reference or a finished episteme merely to fit these forms.

```text
C.2.1 ClaimContentDesignation ::= <
  exactEpistemeEditionRef: U.EpistemeRef,
  selection: wholeClaimContent | intrinsic semantic selection declared by that ClaimGraph
>

C.2.1 SchemeDesignation ::= <
  exactEpistemeEditionRef: U.EpistemeRef,
  selection: effectiveScheme | schemeDefinedBy(intrinsic semantic selection)
>
```

Resolve the exact episteme first under :4.2.5. For `ClaimContentDesignation`, recover its whole claim content or the uniquely declared selection, retaining the selected claims' semantic qualifications and selected interclaim relations. A single intrinsic claim can use a :4.2.5 ClaimAddress as the selection. A subgraph selection must likewise be declared by the exact ClaimGraph and resolve uniquely across its admissible representations. A row number, heading or diagram position alone supplies no such identity. Without that selection, use the content by value, a whole citation or a separate episteme where permitted. A required selection within this edition remains unresolved.

For `SchemeDesignation`, `effectiveScheme` selects the rules governing the source episteme itself. `schemeDefinedBy` selects content that defines one exact rule collection, with its domain and semantic dependencies; interpret that defining content under the source episteme's own effective scheme. A document can describe a different scheme from the one under which the document is read. A mention, name or example of a scheme is insufficient to select all of its rules. Follow an imported rule only through its exact source and interpretation; an unresolved or circular definition with no independently recoverable rules does not resolve the scheme.

Resolution succeeds only when the exact edition, selection and interpretation determine one value. Preserve an unresolved result when the source is absent, selection is ambiguous or a required rule is missing; do not silently choose the latest edition or a nearby document. The receiving interface then checks its declared range and use conditions under :4.1.2. Resolution alone establishes neither membership nor successful use.

These are composite designation values, not new U-kinds or RefKinds. Use an explicit designation field, such as `claimContentDesignation` or `schemeDesignation`, with the applicable C.2.1 form; an A.6.1 `ByRef` argument can specify this resolution method while keeping the resolved value as its argument range. The admitted `U.EpistemeRef` inside the form retains its own referent range. Two designations are the same designation only when they select the same constituent through the same exact episteme edition and selection. Different designations can resolve the same semantic value. Retargeting changes the designation and requires resolution again; it changes neither the old episteme nor the old value.

**Apply the distinctions together.** A declaration D describes a rule set S in ordinary mathematical prose, while S declares a propositional language with material implication and the inference rule that permits `q` from `p` and `p => q`. Selecting D's `effectiveScheme` returns the rules for reading D; selecting the exact content that defines S returns S. A formatting-only stylesheet is an identified rule collection but fails `EpistemeInterpretationScheme` membership. An exact partial S can pass membership and still leave `unless` uninterpreted in a proposed input; a consuming operation requiring that interpretation stops.

For an A.1.1 comparison, let R be the complete S and let M and E have the same effective S. Here the actual participant R is S, the abstract rule collection described by D. R passes the declared range; the coherence claim still requires its independently admitted predicate P to hold for the exact M and E content. Changing the interpretation of `=>` while retaining the signs yields another R and requires a new coherence judgment, including the bridged branch if its conditions now apply. Reprinting D while preserving its complete defining content changes no R.

For an A.6.0 basis use, let the exact dependent content be `q` and the selected base be the two claims `p` and `p => q`, under the stated inference rule. Both are `NonemptyClaimContent`. The base can be sufficient for deriving `q`, but R7 actual use additionally needs the identified derivation claim that used those premises. Replacing the base with the single claim `p` preserves membership and loses that sufficiency under the stated rule. Adding an asserted new reason to the dependent account changes its content even if the field still displays `q`. Two exact editions that designate the same unchanged base under S provide two source qualifications of that semantic base, not two bases merely because the addresses differ. An episteme asserting that this two-claim base is sufficient for deriving `q` under S can take that exact abstract content entity as its EntityOfConcern. That assertion has its own claim content and effective scheme; it does not replace the base it concerns.

#### C.2.1:4.3 - Add empirical grounding through its own relation
**Tech name:** `EpistemeEmpiricalGroundingRelation`.

**Plain reading:** these designated empirical claims of this episteme are inspectable through exact observation, intervention, measurement, or test relations involving this grounding holon.

C.2.1 uses **explicitly designated partial coverage**. For one candidate grounding occurrence, select one exact claim subgraph `C` from the episteme's already constitutive ClaimGraph. `C` may include formal claims but must contain at least one empirical claim. The occurrence says that every empirical claim in `C` is grounded; it says nothing about empirical claims outside `C`. For full empirical coverage by this occurrence, `C` must contain every empirical claim in the episteme. Several occurrences can jointly cover the claims if their current mappings together cover all of them. Keep each mapping with its own holon. Purely formal epistemes or selected claim subgraphs fall outside this relation's applicability; their formal derivation and any assurance remain under their applicable rules.

For every empirical claim in `C`, state a concrete claim-to-world mapping under the episteme's effective ReferenceScheme to independently governed direct observation, intervention, measurement, or test relation occurrences involving the exact grounding holon. Identify the outcome or quantity that bears on the claim and trace how the observation, intervention, measurement or test obtains it. For a prediction derive what would be observable under those conditions. When assessing support, compare the result with what the claim implies, using the applicable inference rule. For a claim about the earlier state, work through what the test itself could have changed. One measurement involving the same holon cannot ground an unrelated claim.

The selected claim subgraph is by-value predicate content drawn from the episteme's ClaimGraph; it is not a third world-side relation participant, another episteme constituent, or a new U-kind. An assertion about grounding designates that subgraph and the claim-to-world mappings but creates none of the mapped occurrences.

Applying the declaration rule in 4.2.1, `EpistemeEmpiricalGroundingRelationSignature` is one declaration episteme whose exact EntityOfConcern is `EpistemeEmpiricalGroundingRelation`; the same individual has `U.Signature` membership and relation-facing `RelationSignature` use only under `A.6.0`. Its complete declaration includes the covered-claim-subgraph rule, obtaining predicate, maximal-continuous-interval identity rule, applicability, actual dependencies and provided names, and these participant SlotSpecs:

| SlotKind | Relation-participant meaning | ValueKind | refMode |
| --- | --- | --- | --- |
| `GroundedEpistemeSlot` | episteme containing the exact covered claim subgraph | `U.Episteme` | `U.EpistemeRef` |
| `GroundingHolonSlot` | exact holon involved in the mapped observation, intervention, measurement, or test relations | `U.Holon` | `U.HolonRef` |

`EpistemeEmpiricalGroundingRelation` over participants `(E,H)`, with `covered=C`, obtains exactly while exact covered claim subgraph `C` contains at least one empirical claim and every empirical claim in `C` has a current claim-to-world mapping to the required independently governed direct observation, intervention, measurement, or test relation structure involving `H` under E's effective ReferenceScheme. Every mapped relation required by that coverage must obtain. An exact direct evaluation relation counts as part of the empirical test only when the mapping states its concrete use in that test; otherwise evaluation and evidence can support or challenge an assertion about grounding but are not its world-side base.

One occurrence is identified by `<episteme, exact covered claim subgraph, grounding holon, maximal continuous interval during which the complete coverage predicate is true>`. Evidence of when coverage ended can refine a description that left its end open. If the earlier description asserted coverage beyond that date, revise the assertion. Demonstrated failure of any required mapping followed by restored complete coverage yields another occurrence.

Evidence or evaluation availability alone establishes neither obtaining nor nonobtaining and proves no temporal gap.

- If the complete coverage predicate is known to obtain, grounding continues without a stored report or work log.
- If it is known not to obtain, the relation does not obtain.
- If its truth is unknown, an affirmative grounding assertion has unresolved reliance for the declared use; that posture is not a third world-side grounding state.

The grounding holon need not be identical to the EntityOfConcern. One method-description episteme may have one grounding occurrence for a claim subgraph mapped to exact enactment work and another for a different claim subgraph mapped to the system whose behavior was observed. Each occurrence names its own `C`, `H`, and mappings. Sharing one grounding holon makes comparison inspectable but proves neither the same subject, the same claim content, nor coverage of any unlisted claim.

#### C.2.1:4.4 - Keep neighboring uses under their direct relations

| Current distinction | Relation or object to use | Why it stays outside the core constitution relation |
| --- | --- | --- |
| classification judgment or assertion needed as a separate claim-bearing object | the `A.1` recognition judgment for an admitted holon kind or the `C.3.2` membership judgment for a local kind; one C.2.1 episteme when a receiving review treats the judgment as a separate claim-bearing object | the governing criterion states the membership condition; the classification judgment evaluates the candidate under it; the assertion carries that judgment but neither creates the candidate nor admits the kind |
| claim scope | exact `U.ClaimScope` and its A.2.6 membership semantics | scope delimits where claims hold; it does not identify every episteme |
| concern-bearing viewpoint use | one exact `U.Viewpoint` episteme P selected for one named describing use | selection states the concern under which the description is used; it neither establishes conformance nor enters episteme identity |
| view | the same episteme individual recognized as `U.View` when an exact `EpistemeViewpointConformanceRelation` to at least one exact viewpoint episteme obtains | conformance, source-to-receiving construction, current-use selection, publication, form, and carrier remain different relations or objects |
| bounded model use | optional relation to one `BoundedModelUseStructure : U.Structure` under A.1.1 | model-use organization can qualify interpretation without becoming a universal identity component |
| justification structure | exact `JustificationGraph` content | inferential relations remain distinct from claims about them; when the account asserts those relations or their grounds, those assertions belong to its G under :4.1.1 |
| evidence use or assurance for a claim | the exact evidence-use relation and applicable grounds; when a source-to-use account must remain replayable, the descriptive A.10 path, independently established relations and local `RelianceDisposition`; when a named assurance claim is at issue, the exact B.3 `AssuranceResult` or its non-positive disposition | evidence and assurance can support, narrow, or stop reliance on the claim while the episteme's identity remains fixed |
| publication | exact publication occurrence and any selected reusable publication form under E.17 and E.24.PUB | making an edition available does not constitute or reidentify it |
| presentation carrier | an independently identified physical or digital `U.Entity` under its own identity rule | actual bearing of X under E.24.PUB leaves episteme identity governed by its G/T/R triple |
| representation and admissible operations | the representation’s interpretation, selected elements and operations used for the represented episteme, with any required correspondence or transition governed through :4.0 | a change of interpretation or admitted operations can change the available work |

Names ending in `Slot` are admissible here only as SlotKinds inside the exact `RelationSignature` governed by the neighboring direct relation pattern. A card or other episteme form carries participant designations in ordinary fields; it does not acquire SlotKinds by using similar field labels. None of those neighboring SlotSpecs belongs to `EpistemeConstitutionRelationSignature`.

#### C.2.1:4.5 - Relate distinct episteme editions explicitly

**Tech name:** `EpistemeEditionRelation`.

**Plain reading:** this later episteme continues this earlier episteme as an edition under one applicable continuity rule.

`EpistemeEditionRelation` has exactly two direct participants. Applying the declaration rule in 4.2.1, `EpistemeEditionRelationSignature` is one declaration episteme whose exact EntityOfConcern is `EpistemeEditionRelation`; the same individual has `U.Signature` membership and relation-facing `RelationSignature` use only under `A.6.0`. Its complete declaration includes the direct predicate, participant-determined identity, applicability, actual dependencies and provided names, and these SlotSpecs:

| SlotKind | Relation-participant meaning | ValueKind | refMode |
| --- | --- | --- | --- |
| `EarlierEpistemeSlot` | exact episteme continued by the later edition | `U.Episteme` | `U.EpistemeRef` |
| `LaterEpistemeSlot` | exact episteme that continues the earlier edition | `U.Episteme` | `U.EpistemeRef` |

The relation obtains only when all of these conditions hold:

1. the earlier and later C.2.1 identities differ and the revision respects their order in the history of editions. Check the direction even across branches that share identities.
2. the authoring of the later episteme actually used the earlier episteme as the source for this revision, whether the authoring was individual or distributed;
3. one applicable edition-continuity policy or rule states which claim, EntityOfConcern, and effective-reference-scheme features must be preserved, which may deliberately change, and what counts as continuation for this episteme family;
4. the exact preserved and deliberately changed features satisfy that rule;
5. no failure condition in that rule classifies the case as a fork, translation, retargeting, or independent reconstruction instead.

Work, an enacted Method, provenance, and change results supply case facts. Their labels do not make continuity true. C.2.P may recover the source expression and source-to-revision use; the direct change patterns supply exact changed features. If the continuity claim separately consumes a first-existence fact, apply the shared boundary in 4.9. A missing required rule or fact blocks only that positive edition claim.

One occurrence is identified by the exact `<earlier episteme, later episteme>` pair. Two revision Work occurrences do not create two edition occurrences for the same pair. The relation is acyclic. An established path from the proposed later identity to the earlier one rules out this direction. An order of the affected identities respected by each link establishes acyclicity without enumerating paths. Restoring a previous identity by revision Work does not reverse the edition link. A renamed file, later publication, shared title, bare provenance edge, or Method named “revision” establishes no occurrence.

When comparing these epistemes as models, use B.5.MR to establish refinement or abstraction for the receiving inquiry. That comparison uses their interpreted assertions and admitted answers. It can hold between independently produced models; conversely, a later edition can correct an earlier assertion without preserving it.

Several edition occurrences form a lineage structure only when a receiving use depends on their organization. A separately identified edition collection remains under A.14; collection membership does not establish continuity. `PhaseOf` may describe one unchanged episteme over a proper interval but does not connect two different C.2.1 identities.

When claim content, EntityOfConcern, or effective reference scheme changes, the later object is another episteme. Apply `A.6.4` separately when the current claim is effect-free retargeting between epistemes with different EntitiesOfConcern; retargeting alone does not establish edition continuity. A changed publication form alone identifies neither another episteme nor an edition relation.

#### C.2.1:4.6 - Keep descriptions, cards, publications, and representations downstream
The organized claims expressed by a filled card can constitute an episteme when G, T and R are recoverable. The particular signs and arrangement supply expression X; reusable arrangement rules can supply F; a selected graphical or tabular construction can represent its subject through an identified correspondence. Use C.29 when a mathematical-lens choice, transfer or reliance question remains. Identify the object selected by the actual question.

When a card or other form designates the participants of one direct relation, its field labels may correspond to SlotKinds in that relation's `RelationSignature`, and its field values may be by-value designations or references of the declared refModes. The form is not a filled direct relation occurrence; supplying fields does not make the predicate obtain or provide occurrence identity.

In a relational assertion, the claim graph designates the entities under their respective participant meanings and affirms or denies the direct predicate. The direct pattern defines that predicate and the occurrence-identity rule; current case facts determine whether the predicate is satisfied or failed. For a forecast, scenario, counterfactual, permission, or another claim family, name its governing pattern rather than using one common catch-all field. When explicit evaluation is needed, judge support for or refutation of the assertion under its direct rule or receiving evaluation. Use `A.10` when the declared use needs a replayable source-to-use account and bounded reliance judgment. An affirmative assertion may designate an occurrence only after the case facts satisfy the predicate and the direct identity rule individuates that occurrence; a negative assertion creates no failed world-side occurrence. In a relation-occurrence description episteme, the EntityOfConcern is that exact already individuated occurrence. The assertion and description retain their own C.2.1 identities. Their forms do not by themselves supply case facts or the occurrence-identity rule, or establish obtaining; evidence supporting the case conclusion and any constitutive contribution are governed separately by the relevant evidence and direct-relation rules.

A designator designates an already recoverable referent. A governed reference resolves to that referent under an effective reference scheme.

For publication, `E.17` and `E.24.PUB` govern the occurrence that makes a selected episteme available through one exact expression and carrier to a declared audience for a bounded use. A reusable form constrains the expression when selected. Plain **published episteme** names the episteme's contingent participation in that occurrence. Its C.2.1 identity stays fixed before, during and after that availability relation.


One completed inspection card shows why the distinctions matter. Its filled claims can identify one episteme; its reusable layout can be a publication form; its paper sheet or file can be a presentation carrier; and a publication occurrence can make the selected card episteme edition available to the maintenance team. None of those uses makes the others identical.

Republishing the same claims about the same subject under the same effective scheme with another form or carrier preserves the episteme. Changed claim content, subject or effective scheme identifies another episteme. If the account also needs the rendering Work, use the conditional Work branch in :4.0.

A tuple can represent the identity triple and a graph or hypergraph can represent claim, justification, dependency, or relation structure. Use `C.29` for an unresolved mathematical-lens choice, transfer or reliance question. `ClaimGraph` names the semantic content being represented; `JustificationGraph` names the separately governed inferential organization. Nodes and edges in a selected graph remain representation elements. An explicit correspondence can relate one selected representation element to an independently recovered object, but it neither identifies the two nor makes the representation element a participant of the represented direct relation.

#### C.2.1:4.7 - Preserve description and meta-description recursion

When a review describes an account, identify what that account concerns. The review’s subject is the account itself (§9.4). These two constitution relations have different triples and identify different epistemes when the account and its subject differ.

An episteme may describe itself when its own identity remains recoverable. Self-reference never closes an assurance argument by itself. Each justification or evaluation path terminates in independently governed evidence, observation, or formal derivation rather than in a cycle of claims that cite one another.

An episteme used as a description is admitted for specification use only when the :6 conditions are satisfied: checkable claims and a named means capable of checking the claims for the stated use (C.2.1 §6). If the relying use selects a viewpoint, name that describing use and preserve or update its exact selection only when the selection affects reliance. Formal notation alone does not grant specification use or change the episteme's kind.

#### C.2.1:4.8 - Locate the change before updating episteme identity

| Observed change | Disposition |
| --- | --- |
| claim content, EntityOfConcern, or effective reference scheme changes | identify another episteme; test a claimed edition continuity under `EpistemeEditionRelation` and a claimed model refinement or abstraction under B.5.MR; use `A.6.4` for a retargeting that satisfies its own predicate; new identity alone establishes none of those relations |
| the explicit empirical-claim coverage predicate begins to obtain, ceases to obtain, or is restored | evaluate `EpistemeEmpiricalGroundingRelation` continuity for the exact covered claim subgraph and grounding holon; do not change episteme identity unless a core discriminator also changed |
| an evidence item, evaluation report, evidence store, or work log becomes available or unavailable without an established change in the complete claim-coverage predicate | revise only the separately governed support, warrant, confidence, evidence-use relation, or receiving-use reliance posture that changed; the mapped direct relations still determine world-side grounding and occurrence continuity: known complete coverage continues, known coverage failure remains nonobtaining, and uncertainty about coverage gives an affirmative grounding assertion unresolved reliance rather than a third world-side state |
| candidate episteme E or viewpoint episteme P changes | identify the changed episteme under C.2.1, then test the new exact E/P pair under `E.17.0`; for fixed E and P, conformance cannot change because of evaluator, evidence, project, publication, or current use, so state any changing adequacy or evaluation as a separate claim |
| one named describing use selects one already identified `U.Viewpoint` episteme P | update only that use's exact viewpoint selection; the selection creates no context object, selects no view, and establishes neither conformance, `U.View` membership, nor episteme identity |
| claim scope changes | update the exact `U.ClaimScope` and its A.2.6 membership semantics. If the account itself asserts a different condition, identify the changed content under §4.1.1. A separate revision to where a reader may rely on it can leave the account intact |
| selected bounded model-use or multi-view structure changes | update the exact collection or structure relation and re-evaluate affected interpretation claims; do not infer another episteme or view family automatically |
| publication form, carrier, rendering, audience, bounded use, or publication occurrence changes | identify the exact E.24.PUB change. Check what the intended recipient can now recover and do (§4.0.10). A publication change alone establishes neither view membership nor episteme succession |
| mathematical or tool representation changes | use `A.6.3.RT` for a same-EntityOfConcern representation transition, or the applicable direct transition pattern for another transition; use `C.29` only for an unresolved mathematical-lens choice, transfer or reliance question |

#### C.2.1:4.9 - Hand episteme transformations to their subject patterns

**Shared identity-inception boundary.** Work or transformation can explain how an entity came about, but C.2.1 by itself establishes neither when that entity first existed nor that the work caused its inception. Open this boundary only when a current receiving claim asks whether a new entity began. Then use the subject's direct inception rule: its pattern defines the predicate and identity rule, and current case facts must satisfy them. If no such rule is recoverable, return one `missing-governor` blocker naming the entity or candidate basis, available case facts, required inception predicate, and receiving use. When the current question is only changed episteme identity, form, representation, view, or publication, do not open this boundary.

When inception is attributed to Work, apply **A.15.PROD:4.5**. Begin with the subject's exact `productIdentitySpecification` and its named applicability predicate or filled local claim for the candidate basis, subject context, and boundary. Then recover actual Work effects and the declared Work-to-change and change-to-identity bases, locate the earliest satisfying `inceptionBoundary` and identify the Work whose effects first met the rule. When several independently admitted occurrences jointly did so, establish their individual and combined contributions to the same edition. Designate the resulting entity only on the after-side of that boundary and retain the exact specification and applicability basis used for the claim. For attribution to a single `identityClosingWork`, establish that occurrence and, if it is composite, its work-part relations. Missing work-part grounds limit that composite attribution.

A.6.2-A.6.4 define episteme-to-episteme morphing, source-to-receiving viewing construction, and retargeting. Identify every source and receiving episteme independently under C.2.1 before testing the exact transformation relation. Each transformation pattern states which identity discriminator is preserved or changed and names the exact correspondence, reinterpretation, or retargeting relation on which it relies. When a possible Bridge between exact F.17 cells is at issue, use F.9 to test whether that relation obtains. If the morphism relies on that Bridge for a proposed use, identify a separate C.2.1 assertion with the Bridge as EntityOfConcern. Does its ClaimGraph affirm or deny suitability for the required `<u,d,r,t>` (§4.2.3)? Check which finding the transformation needs. Then recover the A.10 evidence-provenance path and RelianceDisposition for that same bounded use, adding B.3 only when a named assurance claim is at issue; none of those facts makes the morphism application occur. Categorical function, mapping, or tuple notation creates no direct relation occurrence.

For an A.6.3 source-to-receiving viewing construction, the two identified epistemes have the same EntityOfConcern, and the receiving claims are licensed under the viewing rule by the source together with any additional named sources and admitted facts that rule requires. Claim content or the effective scheme may be restricted without changing that subject. `E.17.0` alone judges whether the receiving episteme conforms to an exact viewpoint and therefore has dependent `U.View` membership. Direct authoring or query generation can yield a candidate episteme without an A.6.3 construction, and neither route creates a multi-view family. For retargeting, the EntityOfConcern changes and the case names the exact domain correspondence, retargeting rule, or relation on which it relies. An F.9 Bridge is additional only when the case separately asserts a semantic relation between exact F.17 local senses from different semantic contexts and the F.9 predicate obtains. For a same-EntityOfConcern representation transition, use A.6.3.RT; the represented episteme may remain unchanged while the way it is represented and the available operations change.

#### C.2.1:4.10 - Relation and neighboring-object reference

| Current object | FPF kind or relation | Subject pattern |
| --- | --- | --- |
| `U.Episteme` | one knowledge holon with identity `<claim content, EntityOfConcern, effective ReferenceScheme>` | C.2.1 |
| `EpistemeConstitutionRelation` occurrence | the obtaining direct relation among the exact claim graph, exact EntityOfConcern, and effective reference scheme that constructively identifies one episteme | C.2.1 and `A.6.REL` |
| `EpistemeEmpiricalGroundingRelation` occurrence | the direct relation between one identified episteme and one exact grounding holon for one exact covered claim subgraph containing at least one empirical claim, while every empirical claim in that subgraph has a current mapping to the required observation, intervention, measurement, or test relations involving that holon; evidence or evaluation may support or challenge the assertion. Count an evaluation towards the test only through its stated role in that test (§4.3) | C.2.1 and the governing observation, intervention, measurement, test, evaluation, or evidence patterns |
| classification assertion episteme needed as a separate claim-bearing object | a claim-bearing episteme whose EntityOfConcern is the exact candidate and whose claim content states a classification judgment under the exact governing criterion: `A.1` for an admitted holon kind or `C.3.2` for a local kind | C.2.1 for assertion identity; the pattern governing the criterion for the judgment; `E.24.UK` only for public U-kind admission |
| `EpistemeEditionRelation` occurrence | the direct historical continuation relation between one exact earlier episteme and one exact later episteme; order of the identities, exact source use, the applicable continuation policy or rule, and the preserved and deliberately changed claim, EntityOfConcern, and scheme features decide whether it obtains; Work, Method, provenance, and change facts supply case facts only; apply the shared 4.9 inception boundary only when that separate fact is consumed | C.2.1, coordinated with `C.2.P`, A.3.1, A.3.4, and C.2.1:4.9 only for a separately current inception claim |
| `EpistemeConstitutionRelationSignature` | the declaration episteme for reusable EntityOfConcern designation under :4.2.1, with `EntityOfConcernSlot`, `U.Entity`, and `U.EntityRef`; typed replacement of claim content or effective scheme needs additional independently governed ranges and SlotSpecs | C.2.1:4.2.1, `A.6.0`, and `A.6.5` |
| `EpistemeEmpiricalGroundingRelationSignature` or `EpistemeEditionRelationSignature` | one C.2.1 declaration episteme whose EntityOfConcern is its direct relation kind; A.6.0 judges same-individual `U.Signature` membership, and `RelationSignature` is its relation-facing use with the complete semantics and SlotSpecs stated in :4.3 or :4.5 | C.2.1 for declaration identity, `A.6.0` for membership and reusable vocabulary, and `A.6.5` for SlotSpecs |
| `SlotSpec` | one declaration-content component of an identified complete `RelationSignature` | `A.6.5` |
| assertion or description episteme | a claim-bearing episteme that states or describes one of the direct relations | C.2.1 and the pattern governing the claim or description |
| `U.MethodDescription` | the same `U.Episteme` individual when A.3.2 recognizes one admitted `U.Method` as its exact EntityOfConcern and its claims, interpreted under the effective `ReferenceScheme`, make at least one substantive claim about that method as a way of doing; mention, bibliographic metadata, or approval alone does not establish membership, and adequacy for a receiving use is evaluated separately | C.2.1 for episteme identity; `A.3.2` for dependent-kind membership |
| `U.View` | the same `U.Episteme` individual when it conforms to at least one exact `U.Viewpoint` episteme; formally, when `EpistemeViewpointConformanceRelation(E,P)` obtains for that pair | C.2.1 for episteme identity; `E.17.0` for dependent-kind membership; `A.6.3` only when source-to-receiving construction is current. Conformance of E to P, that construction, current-use selection, and publication remain separate. |
| describing-use viewpoint selection | one named describing use selects one already identified `U.Viewpoint` episteme through an exact reference; it selects no view | `E.10.D2` and `E.17.0` |
| multi-view collection or organization | an exact C.13 collection only when a receiving use depends on the plurality as a collection, and an exact A.22 `U.Structure` only when that use additionally depends on organization among those views | `C.13`, `A.22`, and the direct organizing relations |
| cross-view correspondence, consistency, realization, trace, or change-impact claim | one exact direct subject relation under its own governor; a C.2.1 episteme may assert or describe it, but a heading, edge, carrier, or E.17 publication invents no relation | the pattern governing that relation; if it is missing, return a missing-relation blocker naming the participants, required predicate and use, and missing governor |
| publication occurrence | the occurrence that makes one selected episteme edition available to a declared audience for a declared bounded use | `E.17` and `E.24.PUB` |
| publication form | reusable rules for forming or arranging expressions; an expression X meets them through form conformance | `E.17` and `E.24.PUB` |
| presentation carrier | independently identified physical or digital entity C whose actual state or realization yields exact X | `E.17` and `E.24.PUB` |
| mathematical representation | a mathematical representation used for the stated modeling or reasoning purpose | the applicable mathematical or representation pattern; `C.29` only for an unresolved mathematical-lens question |

This reference table keeps the neighboring objects and relations visible after the application method. Ordinary prose names only the current object and its direct relation. A sentence such as “Model M concerns Pump P under Scheme S” is sufficient until another use needs explicit empirical grounding, a classification assertion, occurrence identity, edition continuity, publication, or representation correspondence.

### C.2.1:5 - Semantic triangle as a didactic projection  *(informative)*

The Symbol-Concept-Object triangle is a teaching projection, not the episteme ontology.

| Triangle corner | C.2.1 projection | What the projection suppresses |
| --- | --- | --- |
| Symbol | selected representation elements and any publication carrier | conventions for reading or using the representation, admitted operations, publication occurrence, and correspondence to the episteme |
| Concept | `ClaimGraph` interpreted under an effective `ReferenceScheme` | claim scope, justification, viewpoint, and edition relations |
| Object | exact EntityOfConcern and any current `EpistemeEmpiricalGroundingRelation` | the difference between what claims concern and the holon through which they are empirically inspectable |

A triangle diagram may be used to introduce expression, meaning, and subject if its caption says that it compresses the C.2.1 episteme ontology. Its corners and arrows are representation elements. They supply no SlotKinds, direct relation occurrences, or identity rules.

This limitation matters in practice. A proof-assistant term, wiring diagram, clinical chart, learned embedding, or verbal explanation can all occupy the Symbol corner while supporting different operations and different losses. Those questions belong to the patterns for choosing and transforming representations (C.37 and A.6.3.RT); one geometric picture does not answer them.

### C.2.1:6 - Description and specification-use boundary  *(normative)*

In a claim-bearing-result use, “description” designates episteme E, a `U.Episteme` identified by its claim content G, EntityOfConcern T and effective ReferenceScheme R. The word supplies no additional subtype criterion or relation. For a comparison of the claims alone, identify G; for a correction to wording or layout, identify the expression and the meaning it must preserve. Section :4.0.5 explains how to recover the intended object from the actual use.

When these values affect the current description use, keep them recoverable:

| Value | Meaning | Identity status |
| --- | --- | --- |
| `entityOfConcernRef` | designation of the exact EntityOfConcern in the description episteme's constitution relation | its resolved exact EntityOfConcern, not the reference value or designation, is C.2.1 identity-bearing |
| effective `ReferenceScheme` | rules by which the description claims refer to and can be checked against that entity | C.2.1 identity-bearing |
| `viewpointRef`, when current | governed reference resolving to the exact `U.Viewpoint` episteme selected for this describing use under E.17.0 | use qualifier outside episteme identity; work that changes an identity discriminator identifies another episteme independently |
| `claimScopeRef`, when current | designation of the exact `U.ClaimScope` under A.2.6 | claim-use qualifier |
| `modelUseStructureRef`, when current | designation of one independently selected `BoundedModelUseStructure : U.Structure` | optional interpretation qualifier, not a context root |


For specification use, recover all applicable conditions:

1. the exact description episteme and its C.2.1 constitution;
2. checkable claims, invariants, criteria, or acceptance conditions in its ClaimGraph;
3. a named harness, validation, conformance, measurement, or evaluation relation capable of checking those claims for the stated use;
4. when viewpoint selection affects reliance, the named describing use and its exact selected viewpoint are preserved or explicitly updated.

State the notation, comparators, tolerances and measurement rules the check depends on. The specification can be tried against a proposed criterion before anyone adopts it. For a claim that the criterion governs this party’s acceptance decision, establish the applicable agreement, rule or authorized decision and its scope. A signature or publication can establish adoption where the governing rule gives it that effect. The claims and means to check them still determine what can be tested.

Specification use does not create another episteme identity. A revision that changes ClaimGraph, EntityOfConcern, or effective ReferenceScheme identifies another episteme under C.2.1; a changed harness, evaluation result, publication, or relying use changes its own neighboring object or relation.

E.10.D2:4.1.3 applies these conditions to a proposed `...Spec` name.

Self-description uses the same rule. If an episteme describes itself, its EntityOfConcern designation resolves to that episteme. If a review episteme describes it, the review episteme has the first episteme as EntityOfConcern and its own claim content and reference scheme.

### C.2.1:7 - Episteme morphing, viewing, and retargeting  *(normative)*

C.2.1 governs episteme identity discriminators and neighboring relations. A.6.2-A.6.4 govern transformations between epistemes.

#### C.2.1:7.1 - Effect-free episteme morphing

For a morphism from episteme `X` to episteme `Y`, state by value:

1. which of claim content, EntityOfConcern, and effective reference scheme are preserved, restricted, bridged, or changed;
2. any exact viewpoint selected for the named use, and any empirical-grounding, claim-scope, model-use, evidence, or representation occurrences that the arrow rule reads or compares; name only those dependencies and the endpoint facts it uses; the arrow changes none of those occurrences and makes none obtain or cease;
3. how claims in `Y` correspond to or are licensed by `X` and any additional sources or admitted facts required by the named morphism rule, the exact correspondence or retargeting relation governed by that pattern, and any `F.9` Bridge that governs cross-context sense use when current.

The morphism declaration and its mathematical arrows are different objects. The declaration is a C.2.1 episteme, normally an A.6.0 FormalSubstrate signature, whose EntityOfConcern is the local mathematical family and whose claim content declares vocabulary, laws, and applicability. One arrow `f : X -> Y` is a local mathematical object identified inside that substrate by its exact endpoints, arrow rule or designator, and declared formal equivalence.

The mathematical statement `f : X -> Y` names no execution. When an exact operation application is current, A.6.1 separately identifies its argument and result bindings. For any precise performed-Work claim, use A.13 to identify the actual performer and A.15.1 to admit the dated Work independently. If that claim must also identify the assignment under which the Work was performed, check that relation separately through F.6. Identify the affected or newly constituted episteme, its C.2.1 discriminators, and any production or change relation under their direct governors. The same arrow may be used in several applications, and an arrow may relate already existing epistemes. No bare result, generic Work result, or universal production relation follows from an arrow or declaration.

A claim that one arrow is suitable for one exact use is another C.2.1 assertion. Its complete claim content names the arrow, use, conditions, and polarity. Evidence and reliance qualify that assertion; they do not identify the arrow or operation application.

#### C.2.1:7.2 - Epistemic viewing

`A.6.3` governs a viewing construction between independently identified source and receiving epistemes with the same exact EntityOfConcern. Under its declared rule, the receiving claims are licensed by the source together with any additional named sources and admitted facts that rule requires; claim content or the effective reference scheme may be restricted. The relation can hold between already existing epistemes and does not establish their production history. It neither grants `U.View` membership nor performs work. Direct authoring and query generation can identify receiving epistemes without a viewing claim; any claim that their production used an earlier source needs its own historical grounds.

`E.17.0` independently asks whether one fixed receiving episteme E conforms to one fixed viewpoint episteme P; formally, whether `EpistemeViewpointConformanceRelation(E,P)` obtains. Only an obtaining relation gives the same E dependent `U.View` membership. A system may perform viewing, query, authoring, or rendering work, but neither that work nor an A.6.1 result position grants `U.View` membership or supplies C.2.1 identity.

Empirical grounding continues only while every mapped direct relation required by the receiving episteme's exact covered claim subgraph obtains. Changing publication, current use, evaluator, or evidence alone changes neither the conformance of fixed E to fixed P nor grounding. Several source or receiving epistemes do not automatically form a multi-view family; identify any current collection under C.13 and any selected organization under A.22.

#### C.2.1:7.3 - Epistemic retargeting

`A.6.4` governs a local class of effect-free arrows `r : X -> Y` whose exact endpoint epistemes concern different exact entities. It does not admit a durable `U.EpistemicRetargeting` kind. The A.6.0 FormalSubstrate signature that declares the class, one arrow r, a bounded-use assertion q, a current-case judgement, and any actual operation application remain different objects.

For one receiving use, q states one proposition with affirmative or negative polarity: whether r preserves the named invariant and makes the stated loss acceptable under named conditions. A separate current-case judgement compares exact current facts with that proposition and reports `satisfies`, `fails`, or `cannot decide`. The same r can have different q assertions and case results for different uses without changing arrow identity. A missing deciding fact yields `cannot decide`, names that fact, and states what would reopen the question; it does not create unresolved assertion polarity or require an assurance record.

Use A.20 when the proposition is an internal constraint, A.10 when the evidence source-to-use account must remain replayable, and B.3 when a named assurance claim is at issue. The named predicate and applicable direct facts supply the case judgement. If the case also asserts a semantic relation between exact F.17 local senses, F.9 defines that separate Bridge and how to assess a proposed use.

A system may perform retargeting work. Identify its enacted method, any exact A.6.1 operation application and binding, affected or newly constituted episteme, and actual change facts separately. The arrow itself performs no work, and the mathematical statement `r : X -> Y` infers no bare result or universal production relation.

Recover what each account concerns. For a change of representation of the same subject use A.6.3.RT or the applicable transition rule. For different subjects trace the proposed transfer to the relation that warrants it. An independently established test can settle q’s named conditions even if a separate claim about how the subjects are related remains open. Without a governing rule for that separate predicate, keep its A.6.RCD `missing-governor` result. Use C.29 for an unresolved mathematical choice, transfer or reliance question.

### C.2.1:8 - Multi-view description and publication  *(normative)*

C.2.1 identifies each candidate episteme E and each viewpoint episteme P separately. `E.17.0` then asks whether E conforms to P; its formal name for that relation is `EpistemeViewpointConformanceRelation(E,P)`. Only when the relation obtains is the same E a `U.View` under P. For one named describing use, say that the use selects P. Keep E, its EntityOfConcern, the use, and P distinct. Selection changes neither episteme identity nor conformance and does not make E a view. If another receiving use selects an already identified view, name that use and the pattern that defines or constrains it separately.

Several conforming views remain a plurality. Recover an exact C.13 collection only when a receiving use depends on that plurality as a collection. Recover an exact A.22 `U.Structure` only when the use additionally depends on organization among those views, and state the exact direct organizing relations. A shared EntityOfConcern, package, table, heading set, diagram, or carrier creates neither a view family, a collection, nor that structure.

Use `A.6.3` when the account needs the same-EntityOfConcern relation licensing receiving claims from named sources. Establish actual source-use history separately when that history matters. A system performs any viewing, authoring, query, comparison, or repair work; direct authoring or query generation can identify an episteme without a viewing claim. Neither that work route nor an A.6.1 result position grants `U.View` membership or identifies a multi-view family.

`E.17` governs multi-view publication forms and uses, while `E.24.PUB` governs publication occurrences, forms, and carriers. The same recognized view can participate as the selected episteme in several publication occurrences without changing identity or conformance. Publication establishes no view membership and no cross-view subject relation.

When cross-view correspondence, consistency, realization, trace, or change impact matters, name the exact participants and apply the pattern governing that subject relation. A C.2.1 assertion or description episteme may carry that claim; it does not make the relation obtain. If that governing pattern cannot be recovered, return a missing-relation blocker naming the participants, required predicate and use, and missing governor; do not invent a relation. `E.17`, a matching heading, graph edge, diagram position, or shared carrier invents no correspondence relation.

### C.2.1:9 - Archetypal Grounding — Worked Cases

Across these cases, ask what someone wants to learn about an account. To tell whether the account has changed, compare what it claims, what the claims concern and how they are interpreted. To judge which of those claims can be checked against observation, trace each claimed connection to the observation that bears on it. The examples below use `EpistemeEmpiricalGroundingRelation` where they establish such coverage for a specified set of empirical claims.

#### C.2.1:9.1 - Physical engineering

A pump-maintenance specification has a claim graph about exact pump `P` under a reference scheme that resolves part names, states, units, and measurement procedures. Those three participants identify the episteme. For test bench `B`, exact covered claim subgraph `C_B` contains the discharge-pressure-tolerance and leakage claims. Its claim-to-world mapping names the direct pressure-measurement and leakage-inspection relations involving `B`; a maintenance-interval claim outside `C_B` is not grounded by those measurements.

The grounding relation over `(E,B)`, with `covered=C_B`, continues for the maximal interval during which every required mapping obtains. If that coverage continues while an evidence archive or inspection-work log becomes unavailable, only a separately governed support, warrant, confidence, or evidence-use assertion may change.

A publication occurrence makes the episteme available through a rendered checklist form borne by an exact carrier. When checklist marks assert particular maintenance or inspection Work, use :4.0's Work branch; assignment attribution is added only when the checklist account requires it.

When a receiving use needs a separate assertion that `P` satisfies the constructive `U.System` criterion, identify it as another episteme about `P`; renaming or republishing the governing FPF pattern does not change `P` or create its systemhood.

For the same pump `P`, the classification episteme changes identity only with its claim graph or reference scheme. Pump continuity is judged instead under the `A.1` reidentification rule; a changed or unchanged assertion does not establish that continuity.

#### C.2.1:9.2 - Medicine

A diagnostic model concerns one patient-state entity or one admitted patient cohort under a scheme that defines observations, measurements, and diagnostic interpretations. Each `EpistemeEmpiricalGroundingRelation` identifies the exact covered diagnostic-claim subgraph, grounding holon, mapping to the required current observation, measurement, or test relations, and maximal continuous interval of complete coverage; it grounds no unlisted claim. A report gives the proportion of a cohort whose observations met a stated criterion. Does it tell you whether one particular member met it? Try exchanging that member’s result with a different result in the same cohort, respecting the recorded facts. If both assignments fit, seek the observation linked to that member or keep the individual conclusion open. If a threshold revision changes claim content or the effective reference scheme, that changed discriminator identifies another episteme; moving the unchanged model to another screen changes only the exact publication or representation object that actually changed.

#### C.2.1:9.3 - Competence claims, teaching Work, and learner-facing views

A curriculum model concerns an exact competence structure under a scheme that relates assessment or performance evidence to competence claims. If *taught* or *learned* wording leaves the changed subject or result unclear, use `E.10.LRN` to recover the claim first: receiving an intervention and acquiring a capability call for different evidence.

A learner-facing episteme is a `U.View` when it conforms to an exact learner-facing viewpoint under `E.17.0`. If the account needs to establish how the source curriculum model licenses its claims, `A.6.3` tests that viewing relation; an assertion that authoring actually used the source requires its own historical grounds. Changing the selected competence claims changes the receiving episteme; changing only its display preserves it.

For a claim about one learner, a team, or a learner using particular assistance, identify that holder and the conditions the claim covers. For empirical grounding under :4.3, connect the covered claims to the observations or tests involving the relevant holon. The performance of a group can establish what its members accomplished together. An inference about one member needs grounds for that member’s contribution. To claim development, check what the learner could already do. For transfer, compare a demonstrated contribution with performance on a relevant unfamiliar variation. For retention, compare earlier and delayed performance. In each case establish what support the learner had and what it supplied. For human learners see HCD.11–13. Use `A.10` when the source-to-use account must remain replayable and :4.0 when particular teaching, assessment or construction Work must be established. For model identity alone, the claims, exact subject and effective scheme suffice.

#### C.2.1:9.4 - Episteme about an episteme

Simulation model `M` is one episteme. Review `R` concerns `M`, so the EntityOfConcern in `R` is the episteme `M`, not the physical system modeled by `M`. Claims in either episteme may cite separately governed evidence-use relations concerning the simulated or physical system. Publishing `R` does not revise `M`.

A theory episteme is recognized through its claim-bearing constitution and inferential characteristics of the whole. A textbook publication can make one edition of that theory available, but the publication occurrence, form, and carrier are not constituents of the theory and do not establish its holonhood.

**What can the summary tell us about the original timetable, and what would establish actual occupancy?** If a summary of a timetable gives only class times, try assigning two simultaneous classes to the same room, then to different rooms. If both original timetables fit the summary and the scheduling rules, the times alone cannot tell you whether the timetable double-books a room. Check the original assignments or seek a rule or other evidence that settles it.

If the timetable uses room numbers, check which room the number designates, including the building if numbers repeat. Read the timetable’s booking for that room under its scheduling conventions. To predict when the room will actually be free, check what connects bookings to occupancy. For example, compare past bookings with arrivals, overruns and unbooked use in comparable periods. Check which conditions still hold. Even without a history, look for who can occupy the room without a booking. For certainty, establish what keeps the room free for the required period or limit the forecast.

#### C.2.1:9.5 - Edition succession

Episteme `E1` is the exact source used to produce candidate edition `E2`. The applicable continuity policy says that the EntityOfConcern remains the same, specified core claims must remain traceable, listed claims may be corrected, and a translation into another reference scheme counts as a derivative rather than an edition. E2 follows E1 in the family order, preserves the core claims, corrects only listed claims and keeps the same EntityOfConcern and scheme. Those facts satisfy the policy, so the positive `EpistemeEditionRelation(E1,E2)` assertion is available.

If the same Work instead retargets the claims to another EntityOfConcern, translates them under a rule that the policy classifies as a derivative, or reconstructs similar content without using E1 as source, the edition predicate fails even when the Method is named “revision.” Work, Method, provenance, change facts, evaluation, and evidence remain outside the two-participant relation. Later repackaging or publication establishes neither another episteme nor edition continuity.

#### C.2.1:9.6 - Grounded identity across two observations
A morning-observation episteme concerns an object designated `M`; an evening-observation episteme concerns an object designated `E` under another reference scheme. A.1.RI supplies the Method for deciding whether these observations concern the same continuing object: recover its continuation criterion, construct connections under the subject and observation rules, and compare the alternatives. Carry the identification with its supporting premises; retain ambiguity when the observations leave materially different connections possible.

The two observation epistemes can retain different identities after the object is identified: they can make different time-indexed claims or use different reference schemes. C.2.1:4.2.3 permits the identifying claim in ordinary language. If a later use needs a separately designated relation occurrence, apply A.6.REL with the direct relation pattern's obtaining predicate and occurrence-identity rule. A missing relation definition then blocks that occurrence-dependent use. It does not erase a conditional identification already established under stated premises; an unspecified object-continuation criterion, by contrast, leaves the identification itself unresolved.

**Construct a bounded identifying result.** A.1.RI:5.1 develops the complete two-object case: independent persistent point objects at 0 and 10 cm are observed one second later at 1 and 9 cm, with exact positions in one frame and crossing permitted. With one observation of each object at each end of the interval and a 2 cm/s speed bound, only the association requiring 1 cm per object is admissible. Raising the bound to 10 cm/s also permits the crossed association requiring 9 cm per object. The observation claims retain their different occasions after an identification; the changed premise instead leaves the object correspondence unresolved. The receiving use determines whether a discriminator is worth obtaining.

In [Rodin's astronomical reconstruction](https://philsci-archive.pitt.edu/12116/1/vh.pdf), the connecting trajectory is supplied through theory and observations. In the HoTT reconstruction, MS and ES are represented as terms of a point-object type Pt; `p : MS =_Pt ES` expresses the identifying construction as a term of their identity type.


#### C.2.1:9.7 - Readable wiring diagram as a proxy

Wiring-model episteme `E1` concerns exact harness `H` under reference scheme `S1`, which resolves connector designators, pin identities, and connection predicates. If only layout changes in a wiring-diagram representation, identify the exact representation transition and preserved connector, pin, and connection correspondence; `E1` remains the same. If instead only an exact publication form, carrier, or rendering changes, identify that E.17/E.24.PUB object and relation; `E1` again remains the same. If a connection claim is removed from `E1`'s ClaimGraph or the legend changes the effective reference scheme, the changed claim content or scheme identifies episteme `E2`.

The wiring-diagram representation under its stated diagram scheme represents the connectivity of `H`; its mapping resolves connector marks and pin marks to the independently identified connectors and pins. A layout-only transition preserves connector identity, pin identity, and connection predicates. If the diagram omits a connection that remains in `E1`'s ClaimGraph, that representation loses one connection predicate. If a revised legend no longer resolves an earlier mark to its connector, that mark-to-connector reference is lost. For diagnosis, trace the suspected fault to the pins and connections the maintainer needs to check. If only the symptom is known, use the operating description to find the response that was expected. Trace the signals it requires back to their sources. Can the maintainer identify the pins and connections to check from the diagram and legend? If not, stop using the diagram for that purpose or return to the corresponding claims in `E1`. To tell how `H` is actually wired, check the fitted harness against the applicable build record or obtain the relevant inspection or continuity test results. A break in the wire could be the fault.

For a concrete typed receiving use, let local kind `K_H` admit already identified epistemes about H whose complete content consists of affirmative or negative physical-connectivity claims between identified pins under S1. The criterion excludes other subjects, proximity readings, and additional claim families; it classifies whole epistemes, not claim-content or scheme individuals. C.3.2 judges candidates against that criterion. Let E1 assert that pin P1 is connected to pin P2.

| Proposed replacement | Constitution and receiving-use result |
| --- | --- |
| a layout change preserving every connector, pin, connection claim, and S1 rule | the same E1; the receiver still checks that its representation exposes the connections needed for diagnosis |
| the same claim field now denies that P1 is connected to P2 | a different episteme that still meets K_H; admissible input does not mean equal content or a conservative replacement of E1 |
| the same marks now mean spatial proximity under S2 | a different episteme because interpretation changes; it fails K_H's fixed physical-connectivity criterion |
| a proposed input whose governing legend is unavailable | leave membership or identity open to the extent that it depends on rules you cannot recover; a PDF carrier alone is not an episteme candidate |

A readability score can improve while the diagram makes the connections needed for diagnosis harder to recover. When that score is used as the practical value, apply `E.13`: name the intended diagnostic value, the readability proxy, and what became worse. Use the representation branch in :4.0 for the transition and its preserved or lost structure.

#### C.2.1:9.8 - Trained or probe-derived representation and tool-using inference

A distributed activation pattern observed during inference is a system-side phenomenon. To interpret a trained probe or decoded rendering, trace the reported result back to the activations, the run and the step recorded. For a rendering of recorded values, check the mapping from the recorded values to what is shown. To test whether a predictive probe works on new cases, use independent answers and cases held out from fitting and selecting it. To investigate whether the model used the distinction, predict how replacing the activation pattern for one alternative with that for another would change a later answer. Where a controlled test is possible, compare the response with that prediction and check for effects on other information the answer needs (§14.1). Successful prediction alone leaves use by the model open. Use `A.6.3.RT` for a same-subject transition and `C.29` for mathematical lens choice, transfer or reliance. To identify the probe report as an episteme, recover what it claims about that phenomenon and the effective interpretation. A readable label alone leaves this open (`E.10.LRN`).

For an inference or tool call as Work, see §4.0. If the trace occupies an `A.6.1` result position, identify that binding. If it makes claims about the call, identify the episteme through those claims, that Work and the effective reference scheme. Use §4.9 only for a question about first existence.

**Who chose the check?** In §9.10, a trace can show that a solver returned a 7 m route given the entered widths. If an inspection of B–D was requested, what was the agent given? Which inspections did it have the means and authority to request? Whose choice determined the request (A.15 §4)? Trace who measured the clearance and which finding the dispatcher used. A test report can establish how a proposed solution scored. To rely on the solution, check the grounds for its claims. Grounding the clearance claim requires the observation mappings in §4.3.

If changing tools changes inference, locate the change in Method, Work or representation and its evidence. Update the grounding occurrence if its coverage predicate changes. Reidentify the episteme only if claim content, EntityOfConcern or effective reference scheme changes.

#### C.2.1:9.9 - Develop a naming claim in writing

A naming note starts with a concern that the proposed name hides a distinction. Following C.2.4:4.6, the author puts the name back into the instructions. Under the conventions available to the practitioner, apply the name to the intended subject and to a nearby alternative. Write out what each reading would designate and follow it through the instruction. Which actions would it license? Cite the rule or wording that excludes a mistaken choice, or show where both readings still fit. For a claim about actual uptake, look for earlier uses under those conventions. Observe an unprompted attempt only if the remaining uncertainty matters for the work. The note helps obtain the claim; a completed NameCard is useful only when the naming work needs its arrangement and comparison. Identify the resulting claim-bearing whole under :4.1.1 once its content, subject, and interpretation are recoverable.

Suppose the designation claim in that card stays the same, but `SelectionRationale` now asserts a different reason for the choice. The complete asserted content changed, so the card's episteme changed. Merely reordering fields or making the same reason easier to read can preserve it. A newly asserted reason needs its own support; preserving the designation does not transfer the earlier justification. If only an external evidence-use relation changes while every assertion in the card stays fixed, reconsider that relation and reliance without automatically changing the card's episteme.

#### C.2.1:9.10 - Connected case and changes in its conditions

A warehouse team maintains an account of passages used by a robot. For one passable route the dispatcher needs connected passages wide enough in the same arrangement. To promise the shortest, the dispatcher must also rule out shorter routes, for example by bounds on length. Check how the surveyor chose the junctions and what qualified for an edge. Can the robot get through the successive passages and make the turns? Match the exit position and heading from each move to the next move. Check clearances or use established bounds. Suppose these are all the passages and other operating conditions are settled. Admit a passage exactly when its clear width is at least 1.0 m.

| Passage | Length | Clear width |
|---|---:|---:|
| A–B | 3 m | 1.2 m |
| B–D | 4 m | 1.1 m |
| A–C | 5 m | 1.3 m |
| C–D | 5 m | 1.3 m |

The subject is this warehouse arrangement. The route viewpoint calls for the length and clear width of each passage and the condition for admitting it. The table expresses the claims. The interpretation fixes endpoints, quantities and units. In the corresponding graph, remove inadmissible edges and add lengths along each route. With these widths, A–B–D is 7 m long and A–C–D is 10 m. A robot-readable record and a meeting diagram can express the same result for different uses. A publication supplies a particular expression on an identified carrier under stated access conditions.

**Who used the survey?** The dispatch justification admits B–D because 1.1 m exceeds the 1.0 m limit. The maintenance register records receipt and links the same file. Correcting the width reopens the route decision. The receipt date can stand. If all you find is “route approved”, recover how the dispatcher decided before crediting that comparison.

**What changed?** A check reveals that the survey recorded 0.8 m for B–D. The table copied it as 1.1 m. Verify the passage, measurement meaning and conditions. The warehouse system inspected is the grounding holon. The survey report supplies evidence. Correct the claim and table. B–D is excluded, leaving A–C–D. The viewpoint, layout and a separate calculation using lengths alone can stand. If B–D narrowed *after* the survey, preserve the earlier observation. Narrowing from 0.8 m still rules out B–D. Narrowing from a correctly reported 1.1 m may leave today's verdict open. Use a sufficient current bound or inspect again if needed.

**Return to the original table.** Suppose instead the survey team withdraws the only evidence for B–D and the clearance could lie on either side of the limit. We can still offer A–C–D. To promise the shortest route we must resolve whether B–D is at least 1.0 m wide. An independent measurement of that clearance in this arrangement can settle it if its uncertainty leaves only one verdict. Now suppose the same “1.1 m” denotes the nominal opening on the plan. Under that interpretation we have a different claim. To infer clearance from that figure, bound construction tolerances and obstructions.

**Which check would settle the choice?** Suppose the recipient must offer the shortest route and can inspect one passage before dispatch. For a feasible route alone, A–C–D already suffices. If the evidence for both widths on A–B–D is withdrawn and all combinations are possible, either inspection might rule out that route. A pass still leaves the other passage in doubt. A common survey explains how both widths could lose their support at once. It gives us no reason to infer one clearance from the other. With separate evidence that at least one fails, we can already choose the 10 m route without locating the obstruction.

A current inspection may settle today's dispatch while leaving yesterday's clearance open.

Other changes call for different checks.

- **Dynamic source.** A dashboard can replace a width while the screen and service persist. Recover the state and claim the calculation used. A redraw preserves that input if the interpreted claim stays the same.
- **Several materials in a release.** Identify the claims and expressions of both accounts. Delivering the maintenance report and route account together says nothing about how their conclusions relate.
- **New audience and shortening.** “A–B–D is available” can lose the condition on clear width. Restore it or justify a new qualification and revise the advice.
- **Machine use.** When reformatting, preserve how the parser relates fields, units and passages. Check the operation it serves.
- **Normative account.** Compare a drawing requiring at least 1.0 m with an inspection finding 0.8 m. Establish where that minimum applies, what the inspector measured and whether the report accurately states what the drawing prescribes.
- **Small correction.** For a spelling fix in “clear width”, check the heading still means the same and any parser accepts it. Revisit publication only if that use changes.

### C.2.1:10 - Bias-Annotation  *(informative)*


C.2.1 deliberately favors explicit aboutness and interpretation because claims without an exact EntityOfConcern and effective reference scheme are difficult to compare or test. The mitigation is the `A.6.REL` minimum-current-object rule: ordinary use adds another object only when the reader's next sentence or action requires it, and states that object's direct relation to an already recoverable object.

The pattern also resists representation bias. Formal calculi, diagrams, learned representations, and interactive tools can materially change available reasoning operations, but their convenience or geometry cannot establish subject identity. State those differences under the selected representation correspondence or transition predicate. Use the corresponding pattern for any explanation needed to apply it, and add C.29 only when a mathematical-lens choice, transfer or reliance question remains.

Finally, the pattern has a claim-bearing-holon bias. Decodability alone does not make the decoded entity an episteme. The decoded entity is admitted as an episteme only when claim content, an exact EntityOfConcern, and an effective reference scheme are recoverable and together satisfy the constitution relation.

### C.2.1:11 - Conformance Checklist  *(normative)*

1. **Episteme identity.** Complete claim content, exact EntityOfConcern, and effective `ReferenceScheme` are recoverable under :4.1.1. Distinguish obtaining that content in writing, candidate admissibility, full identity, and suitability for the receiving action. A dependent episteme kind such as `U.MethodDescription` or `U.View` adds a governed membership judgment for the same individual, not another identity discriminator.
2. **Direct constitution and case judgment.** `EpistemeConstitutionRelation` has its three identified participants, obtaining predicate, and participant-determined occurrence-identity rule. C.2.1 defines that rule; current case facts satisfy or fail the predicate; an assertion states affirmative or negative polarity; and evaluation or evidence use states reliance only when needed. Designate an occurrence only after positive case facts and the identity rule individuate it.
3. **Declaration identity and Slot discipline.** A complete reusable declaration is first a C.2.1 episteme; A.6.0 independently judges its `U.Signature` membership. Grounding and edition declarations use the ranges in :4.3 and :4.5. The constitution declaration supplies the EntityOfConcern SlotSpec; any additional typed participant use needs its independently governed range and complete SlotSpec; a direct exact-value constitution judgment alone supplies no general ClaimGraph or ReferenceScheme ValueKind. Preserve predicate, occurrence identity, applicability, and actual dependencies. Signature-local SlotKinds never become participants, and a one-off assertion needs no signature or manifest.
4. **Classification discipline.** `A.1` governs recognition under an admitted holon kind, `C.3.2` governs local-kind membership, and `E.24.UK` governs public U-kind admission. A classification assertion needed as a separate claim-bearing object is a C.2.1 episteme about the exact candidate; it states affirmative or negative polarity for the exact classification predicate and keeps the assessment of that assertion and the limits of reliance separately governed. It neither creates the candidate nor changes the kind's admission.
5. **Empirical-grounding discipline.** `GroundingHolonSlot` occurs only inside `EpistemeEmpiricalGroundingRelationSignature`. Each occurrence names one exact covered claim subgraph containing at least one empirical claim and maps every empirical claim in it to the required current direct observation, intervention, measurement, or test relations involving the grounding holon. Unlisted claims receive no grounding from that occurrence. One occurrence is reidentified from the episteme, covered claim subgraph, grounding holon, and maximal continuous interval during which the complete coverage predicate is true; demonstrated coverage failure followed by restoration yields another occurrence. Evaluation counts in the empirical base only when its exact direct relation and use in the test are stated; otherwise evaluation and evidence support or challenge an assertion. Availability or loss of a report, store, or Work log alone neither makes nor unmakes grounding.
6. **Edition discipline.** `EpistemeEditionRelation` has exactly the earlier and later epistemes as participants and is acyclic in that direction. Positive continuity requires the proper order of distinct identities, exact source use, an applicable edition policy or rule, and preserved and deliberately changed claim, EntityOfConcern, and scheme features satisfying that rule. Test the failure conditions of that rule, including any distinction it makes between an edition and a fork, translation, retargeting or independent reconstruction. Work, Method, provenance, and change facts supply case facts but no label makes continuity true.
7. **View and neighboring-relation discipline.** C.2.1 identifies epistemes; E.17.0 alone tests the conformance of fixed E to fixed P and the resulting same-individual `U.View` membership. One named describing use may select one exact viewpoint P, but that selection creates no context value, selects no view, and remains separate from A.6.3 source-to-receiving construction. Several views remain a plurality. Recover a C.13 collection only when the use depends on that plurality as a collection, and an A.22 structure only when it depends on their organization. Cross-view claims use the pattern for their direct subject relation or return a blocker naming the participants, required predicate, use, and missing defining or constraining pattern. Use E.17 for view or publication form and E.24.PUB for publication occurrence, form, and carrier, not for view membership or correspondence.
8. **Description boundary.** Identify the EntityOfConcern under its own rule and the description episteme under C.2.1. Different constitution triples identify different epistemes. In permitted self-description, the EntityOfConcern designation resolves to that same episteme; self-reference supplies no assurance by itself.
9. **Specification use.** Apply :6 and E.10.D2 to the checkable claims, the named means and its ability to check the claims for that use, and any viewpoint on which the use depends. If a party is expected to accept or reject work by those criteria, identify what made them binding for that party and occasion.
10. **Agency, work-result, and identity-inception boundary.** Only systems perform Work. `A.6.1` declares typed argument and result positions; neither a position nor its binding says when the bound entity first existed. When a current claim asks that question, the subject's direct inception pattern must define the predicate and identity rule, and current case facts must satisfy them. When inception is attributed to Work, apply A.15.PROD:4.5 and retain the exact specification and applicability basis, actual effects, earliest satisfying boundary and the Work contributions that first met the rule. Attribution to a single `identityClosingWork` requires grounds for that occurrence, including its work-part relations if composite. Missing grounds limit the claim that needs them. If no subject inception governor exists, return one `missing-governor` blocker naming the entity or candidate basis, facts, required predicate, and receiving use. When no first-existence claim is current, do not open the inception boundary. No morphism, heading, representation, form, bare A.6.1 `result`, generic work result, or universal production relation supplies that fact.
11. **Publication boundary.** Distinguish the episteme from its publication occurrence, particular expression, reusable form and carrier. A `U.View` is that same episteme classified under E.17.0's conformance condition. Plain `published episteme` states publication participation; a receiving classification need follows C.3.2 and public-kind admission follows E.24.UK.
12. **Representation boundary.** Tuple components, graph elements, schema fields, and notation tokens remain representation elements. An explicit correspondence may relate one to an independently recovered object without identifying the two or changing the represented direct relation's participants.
13. **Transformation and Bridge-use boundary.** A morphing, viewing, or retargeting declaration states which C.2.1 identity discriminators are preserved or changed and names the exact correspondence or retargeting relation used. For cross-context sense use, F.9 separately establishes the exact Bridge; a C.2.1 assertion of suitability or unsuitability carries `<u,d,r,t>` and polarity; A.10 handles ordinary evidence reliance; B.3 adds a result only when a named assurance claim is at issue; and the direct receiver defines or tests any actual Work, assertion, publication, relation, or operation application. The mathematical morphism performs no work, and none of these objects authorizes another.
14. **Recursive assurance.** Self-reference and meta-description do not form a minimal justification cycle; assurance terminates in independently governed evidence, observation, or formal derivation.
15. **Minimum current object.** Readable prose adds no object beyond the current use's dependency and states the direct relation to an already recoverable object.

### C.2.1:12 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Filled-card ontology | A completed record is treated as what makes an episteme or relation exist. | Recover the C.2.1 identity first. Identify the episteme expressed by a filled card only when its claim content, EntityOfConcern, and effective reference scheme are recoverable. If the question also concerns a layout, carrier or publication, use its direct pattern to establish the relevant object and relation. |
| Manifest-created declaration | A manifest row, list, citation, identifier, or edition marker is treated as creating declaration identity, `U.Signature` membership, or a dependency. | Identify the declaration episteme through the C.2.1 triple, judge same-individual `U.Signature` membership under A.6.0, and expose a manifest only for actual dependencies or provided names. A readable one-off assertion stops without either. |
| Classification as admission relation | A candidate is said to acquire or lose holonhood when a governing FPF pattern or assertion changes. | Apply the `A.1` constructive criterion for an admitted holon kind; let `E.24.UK` govern only admission of that public kind; identify a separate C.2.1 assertion episteme when project review needs the classification claim. |
| Dependent kind as second identity | `U.MethodDescription`, `U.View`, or another dependent episteme kind is given an extra identity discriminator merely because the pattern for that kind supplies a membership condition. | Keep the C.2.1 identity of the same episteme individual. Apply the pattern for that kind only to judge dependent-kind membership; if work changes a C.2.1 discriminator, identify the resulting episteme through that changed discriminator. |
| Context identifier in episteme identity by habit | A surrounding project or model-use context identifier is treated as identifying every episteme used there. | Keep the shared C.2.1 identity context-independent; add claim scope, viewpoint, or bounded model-use structure only through the direct relation on which the current use depends. |
| Grounding by evidence presence | Stored evidence or one unrelated measurement is treated as grounding the whole episteme. | Select the exact covered claim subgraph containing at least one empirical claim, map every empirical claim in it to its required observation, intervention, measurement, or test relations involving the grounding holon, and test continuity of that complete coverage predicate. Check whether the evidence or evaluation supports or challenges the grounding assertion. Include an evaluation in the empirical test only where the mapping specifies its use. Availability alone does not settle grounding. |
| Edition work as relation participant | Revision Work is inserted into `EpistemeEditionRelation`, so two Work occurrences appear to create two continuities between the same editions. | Keep earlier and later epistemes as the two participants. Use Work, Method, source use, provenance, and change facts only as case facts for the independently stated continuity rule. |
| Edition by filename or Method label | `v2`, a later timestamp, or a Method named `revision` is taken as continuity. | Recover both episteme identities, exact source use, the applicable continuity rule, its preserved and deliberately changed features, and its applicable failure conditions. |
| Published-episteme kind | Publication participation alone is treated as sufficient admission of a durable episteme kind. | Keep C.2.1 identity and state the publication occurrence. If the receiving use needs classification by participation, apply C.3.2; E.24.UK separately decides whether a durable public kind is needed. |
| View as formatting, generation, or publication | A filtered table, diagram, query result, or published face is called a view because of appearance, construction history, or carrier, and a heading or edge is treated as cross-view correspondence. | Identify the receiving episteme under C.2.1 and apply `E.17.0` conformance for `U.View` membership. Add A.6.3 when the source-to-receiving licensing relation is needed, and establish actual source-use history separately if the account claims it. Apply the pattern governing the correspondence relation; if it cannot be recovered, return a blocker naming the participants, required predicate and use, and missing governor. |
| Bridge as use verdict | An obtaining Bridge, its predicate profile, or a card is treated as proving that one comparison, translation, publication, or other use is suitable, authorized, or already performed. | Keep the Bridge under F.9. Check the proposed use under F.9 §4.2. Leave an unsettled question open. For a verdict, say whether the Bridge is suitable for this use, in this direction, under this rule and tolerance (§4.2.3). Use A.10 for ordinary evidence reliance, B.3 only for a named assurance claim, and the direct pattern for any receiving object that actually exists. |
| Mathematical identity leak | A tuple key or graph node identity becomes episteme identity. | Keep representation identity separate and use the C.2.1 identity triple. |

### C.2.1:13 - Consequences  *(informative)*

**Benefits.** Episteme identity becomes stable across carrier and publication changes. Aboutness, empirical grounding, viewing, edition continuity and representation questions can be repaired locally through their respective relations. Self-description and multi-view use need no second ontology. The same pattern works for physical engineering, medicine, learning, formal work, and computational modeling.

**Costs.** A load-bearing episteme use has a recoverable exact EntityOfConcern and effective reference scheme rather than relying on a title or file. Empirical-grounding and edition claims depend on their own obtaining and identity evidence. Existing record-shaped schemas sometimes need to distinguish their fields from actual relation participants.

**Limits.** C.2.1 does not decide whether an epistemic claim is true, sufficient, current, or authoritative. It does not prescribe a file format, graph database, proof calculus, or publication layout. Those questions remain with evidence, evaluation, temporal, representation, and publication patterns.

### C.2.1:14 - Rationale

The three constitution discriminators identify the knowledge holon; empirical grounding, viewpoint, scope, edition, and publication remain separately governed. A change in one of those neighboring relations can therefore be examined without reidentifying an unchanged episteme.

The constitution relation explains how the identity-bearing participants are organized. The episteme is the resulting holon with a capacity to carry interpretable claims. A relation declaration is first its own C.2.1 episteme; `A.6.0` judges whether its complete content satisfies `U.Signature` membership, including the declared range, and `RelationSignature` names its relation-facing use. A complete declaration carries the direct relation for its stated typed reuse; an assertion affirms or denies that the relation obtains, and a publication occurrence makes a selected episteme edition available. None replaces another.

### C.2.1:14.1 - SoTA-Echoing

**When does grounding cease?** For the pump case in :9.1, a compact record with one evidence-status flag is useful for finding the latest available report. If that flag also defines grounding, an unavailable archive would end the grounding occurrence even while the required measurements continue; an available pressure report could also be mistaken for coverage of the unrelated maintenance-interval claim. The questions about current empirical coverage and its continuity require more information.

Sections :4.3 and :4.8 therefore select explicit covered claims, their mappings and the maximal continuous interval of complete coverage. This costs claim-to-world mapping and continuity evidence when that relation is asserted. It allows the practitioner to keep grounding continuous through an archive outage, withhold reliance when coverage is unknown, and recognize another occurrence after a demonstrated break and restoration. The cheaper evidence-status record remains sufficient for the question of report availability. Reopen the grounding account when a required mapping fails, its covered claims change, or the purported evidence no longer establishes continuity.

**When is a revision an edition of this knowledge object?** [PROV-O, 2013 Recommendation, `wasRevisionOf`](https://www.w3.org/TR/2013/REC-prov-o-20130430/#wasRevisionOf), provides a usable provenance assertion: derivation as a revised version retaining substantial original content. It is economical for exchanging a producer's revision assertion. C.2.1's :9.5 asks the additional domain question of which changes count as continuation of this episteme family. A translation can retain substantial content while that family's policy classifies it as a derivative.

Section :4.5 therefore uses provenance as a case fact and tests an explicit continuity policy over the two episteme identities, source use, preserved features, permitted changes and failure conditions. The cost is recovering the policy and the changed features; the gain is a decision that distinguishes the accepted correction from translation, retargeting or independent reconstruction under the same policy. A trusted revision assertion can be consumed for a use that accepts its producer's criterion. A use requiring the local edition judgment must test the local criterion. Reopen that judgment when the source-use facts, policy or required preserved features change.

**When may observations be identified as concerning the same object?** [Rodin's reconstruction, §§2–7](https://philsci-archive.pitt.edu/12116/1/vh.pdf), makes a theoretically supported connection between observations part of the identifying construction. Establish what counts as continuation of this object. Construct the connections allowed by the subject and observation rules and test them together (A.1.RI §§4.1–4.4). If none fits, recheck the observations, rules and assumptions. If one or more survive and they all agree on the identification in question, use it under those premises. If they disagree, keep that question open. Identifying one object can leave two distinct accounts of it (§9.6). A.1.RI:5.1 shows how relaxing one bound can restore an alternative.

An identifying claim can state that conditional result directly (§§4.2.3, 9.6). When a later assertion must designate an exact relation occurrence, also establish its predicate and identity under the direct relation pattern and `A.6.REL`. A missing occurrence rule blocks only that use. A change to a premise used to rule out a connection can reopen the identification itself.

These comparisons select different information for different questions. The three identity answers suffice for identifying the episteme; empirical coverage, edition continuity and occurrence designation are added for the respective uses above.

**Material interaction and grounding.** [Malafouris, *People Are STRANGE* (2026)](https://mitpress.mit.edu/9780262553902/people-are-strange/), develops the material-engagement account of how experienced self-boundaries change with tools, surroundings and ways of engaging with them. This motivates a question for :4.3 and :9.3: has a change of material interaction changed what can be observed or inferred about the subject? Reconsider the covered claims and grounding holon where that change affects their empirical support.

**Internal representation and reasoning.** [Anthropic's *A global workspace in language models* (2026)](https://www.anthropic.com/research/global-workspace) reports interventions in which changing an internally represented intermediate concept changes a later answer in the studied reasoning tasks. This supports a causal contribution of those representations in those tasks. Use :9.8 to distinguish the changed activation, the probe's rendering and the answer when interpreting the result.

**Tool availability and inference quality.** [Cheng et al. (2026)](https://arxiv.org/abs/2605.06326) report degraded reasoning under tool-enabled evaluation even when the studied models made almost no tool calls, and develop training methods that preserve reasoning while adding tool use. For an inference-quality claim, use evidence from the applicable tool regime and distinguish availability, actual calls and evaluated performance through :9.8.


### C.2.1:15 - Relations  *(overview)*

- **A.1.RI** constructs observation-based reidentification of the subject while C.2.1 retains the identities and claims of the observation epistemes.

- **Builds on:** `A.1` for holon recognition, `A.6.REL` for direct relation occurrences, `A.6.0` for independent same-individual `U.Signature` membership and relation-facing `RelationSignature` use, `A.6.5` for declaration-local SlotSpecs and participant designations, `A.7` for entity-description distinction, and `C.29` for remaining mathematical-lens choice, transfer or reliance questions.
- **Coordinates with:**

  - `A.3.2` for `U.MethodDescription` membership without a second episteme identity.
  - `C.3.2` for local-kind membership judgments.
  - `E.24.UK` for ontology-level U-kind admission.
  - `E.10.D2` for contextual description and specification-use naming, including selection that creates neither conformance nor membership.
  - `A.6.1` for typed operation positions and exact current application bindings.
  - `A.6.2`, `A.6.3`, and `A.6.4` for morphing, source-to-receiving viewing construction, and retargeting.
  - `A.6.3.RT` for representation transitions.
  - `E.17.0` for conformance of fixed E to fixed P and `U.View` membership.
  - `C.13` and `A.22` for separately current multi-view collections and structures.
  - The pattern for the exact direct subject relation, or a missing-relation blocker naming the participants, required predicate, use, and missing defining or constraining pattern.
  - `F.9` for exact Bridge semantics when a claim concerns a bounded cross-context use.
  - `E.13` when a visible representation-quality proxy is used as practical epistemic value.
  - `A.2.6` for claim scope.
  - `A.1.1` for bounded model-use structure.
  - `A.10` and `B.3` for evidence and assurance.
  - `A.14` only when a phase or separately selected edition collection is current.
  - `C.2.P`, `A.3.1`, and `A.3.4` when source use, revision method, or actual change is current in edition-continuity evaluation.
  - C.2.1:4.9 only when a local claim separately asks when a new entity began.
  - `E.17` for multi-view publication forms and uses.
  - `E.24.PUB` for publication occurrences, forms, and carriers.
  - `G.11` for currentness.
- **Used by:** every pattern that identifies, describes, classifies through an explicit assertion, compares, grounds, transforms, views, publishes, or refers to a `U.Episteme`.

### C.2.1:End
