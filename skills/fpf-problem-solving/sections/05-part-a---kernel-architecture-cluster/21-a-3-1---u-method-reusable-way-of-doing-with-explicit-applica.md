## A.3.1 - U.Method: Reusable Way of Doing with Explicit Applicability

> **Type:** Definitional pattern
> **Status:** Stable
> **Normativity:** Normative

### A.3.1:1 - Problem frame

Use this pattern when a project needs to say **how something is done in principle**.

When observed performances or evidence about performances may show a reusable way that needs recovery, use `A.3.1.MR` first. It returns one source-traceable provisional account per candidate, a record-only result, or a named blocker. Include a distinguishing question only when it changes recovery or the receiving use.

For reusable-way claims proposed or described in documentary guidance, use `A.3.1.DR` when their source meaning or status needs recovery. Choose by the source's role in the question: a document can contain both guidance and performance evidence.

When you need a new way of working, start from the job. Find out where the performer starts, what they must deliver and what others may need while the work is under way. If the job itself is in question, imagine omitting or changing a step and trace the consequences. Check those consequences against the work and any agreements. Involve those whose knowledge or choice the work calls for (§4.1). Construct the way in §4.1, then identify it under this pattern. If a candidate is already supplied, go directly to the identification or comparison the project needs.

Typical moments:

* a team infers method identity solely from code, a BPMN diagram, or a solver model, or treats a workflow description as evidence of performed Work;
* a practice, procedure, protocol, proof script, optimization model, control strategy, or recipe is intended for reuse across many runs;
* two descriptions look different but may describe the same way of doing;
* a graph, query, table, dashboard or checklist predicate is read as a sequence of instructions;
* a developer needs to revise a method and has only the instructions for using it (§4.5.1).

**Primary EntityOfConcern.** The `EntityOfConcern` is the `U.Method`: one reusable way of doing the work. Its meaning includes the kinds of participants and how they take part, when the method applies, what it requires at the start, the intended results, what the performer must keep working or within limits and when, and any other bounds. Cite an exact effective reference scheme and local senses only when their variation changes that method meaning.

`U.Method` is a non-agentive holon kind: methods can have submethods, compose into whole methods, and participate as submethods of larger methods. A step label or step description is not a method part unless the recovered object is itself a `U.Method`.

**First useful move.** Start with the work at hand or a request the method is meant to cover. Trace what the performer can do with the information and means available to them. Identify which choices are theirs. If the way is missing, identify what the job must achieve or maintain and what others need along the way. Work back from each result to operations that could supply it. If no operation comes to mind, look for work that already supplies part of the result (§4.1). For a known method, say how the performer obtains the result. Which participants does the method require? Where does it apply? What can vary while the way of doing the work stays the same? Cite the effective reference scheme and local senses when their meanings affect that answer.

**What goes wrong if missed.** Readers may mistake a diagram for work authorization, a query plan for performed work, a program for proof of operational success, or a graph path for a route actually followed.

**What this buys.** The project can reuse, compare, describe, plan, enact and audit a way of working while recognising it across different descriptions and runs.

**Not this pattern when.** If the sentence is about a document or representation that describes a method, schedules work, reports dated Work, declares a mechanism, presents a mathematical lens, cites evidence, decides a gate, asserts authority, or publishes a view, use the pattern that defines or tests that claim. When method-description membership is in question, apply A.3.2's same-individual test to the already identified claim-bearing episteme; a carrier or representation is not thereby linked directly to the Method. State any planning, enactment, realization, evidence, gate, authority, publication, or representation relation only under its subject pattern when it obtains.

### A.3.1:2 - Problem

When the reusable way of doing remains unclear, method-like wording can hide different claims:

1. **Description as method.** An SOP, code repository, proof script, BPMN diagram, SQL query, solver model, or protocol is treated as the method itself.
2. **Plan or run as method.** A calendar plan, access plan, run log, telemetry trace, or work-result record is called the method.
3. **Mechanism or formal substrate as method.** A mathematical object, formal substrate, mechanism declaration, causal model, or control structure is used as if it already selected the way of doing work.
4. **System-role or capability leakage.** The identities of particular performers, their permissions, their system-role assignments, or their capability assessments are baked into the Method instead of remaining with their direct classification, assignment, authority, capability, or gate patterns.
5. **Programming-paradigm overread.** Imperative, functional, logical, constraint, object-centric event, or effect-handler wording is taken as a direct ontology of work rather than one possible description or representation of a way of doing.

The practical harm is fragile reliance. Changing a publication looks like changing the method; a run error looks like method invalidation; a mechanism declaration starts authorizing work; and a dashboard cue starts acting like evidence or permission.

### A.3.1:3 - Forces

* A method has enough identity stability to support comparison, reuse, teaching, improvement, and audit across many runs.
* Work happens in dated situations with exact performer assignments, actual participants, resource uses, conditions, and separately governed effects; a method statement establishes none of those occurrence-side facts.
* Method descriptions can be executable, formal, graphical, procedural, declarative, or hybrid; publication form alone does not decide the method ontology.
* Mechanisms and mathematical substrates often make a method explainable or constrained enough to rely on, but the mechanism claim and the method claim answer different project questions.
* A useful method statement remains applicable to welding, clinical triage, proof construction, optimization, agent orchestration, lab protocols, software execution, and organizational work without making software notation the default model of method.

### A.3.1:4 - Solution

A `U.Method` is a repeatable way of doing work under stated conditions. In ordinary instructions, name the action and the conditions under which the method applies. A description can explain how to do the work before anyone performs it.

It is a non-agentive holon kind. Part methods can be selected, bounded, ordered, joined, adapted, and hidden or exposed through method interfaces to form a whole method with its own preconditions, effects, constraints and means of checking them. For an invariant, specify the property and the occasions on which it must hold (§4.1). The whole method may then be used as a part method in a larger method.

A `U.Method` is:

* **semantically local**: its identity depends on the reusable action and the declared participant meanings, applicability, starting conditions, intended results, rules for acting, limits during the work and other bounds. Add an effective reference scheme and local senses only when a meaning difference would change the method identification or a stated comparison;
* **concern-explicit**: it states what the performer is to do or decide and to what end. Keeping a service available throughout a change can itself be the purpose, even if the service looks the same afterwards.
* **description-independent**: one method may be described by several `U.MethodDescription` epistemes;
* **run-independent**: one method may be enacted by many Work occurrences admitted under `U.Work`;
* **assignment-independent**: Method admission conditions may name local system-role kinds or capability-fit conditions, but named holders and obtaining assignments belong elsewhere;
* **participant-semantic**: it may state generic participant meanings and method-side applicability without declaring `RelationSignature` SlotSpecs, `OperationAlgebra` argument or result positions, planned fillers, or actual participants.

Do not begin by replacing *method* or *practice* with a preferred technical word. First finish the ordinary sentence, "Here the text is trying to name or assert `___`." Then use this table:

| If the text is about... | Govern it as... |
| --- | --- |
| semantic way of doing | `A.3.1 U.Method` |
| relation or composition among methods, method families, method-description epistemes, or local method expressions | `C.2.1` or the exact comparison/direct-relation pattern for an actual relation among description epistemes; `A.22` only for a selected structure whose constituent relations already obtain; `C.11` for local choice, `A.19.SelectorMechanism` for selection from comparisons, `G.5` for the declared set result; `A.15.1` for `enactsMethod`; `B.1.5` for order-sensitive method composition; `A.6.3.RT` for representation correspondence, with `C.29` for mathematical-lens use |
| description of that way of doing: SOP, program, proof script, solver model, protocol, diagram, process model, recipe text | `A.3.2 U.MethodDescription` |
| source phrase such as *practice*, *technique*, *school*, *tradition*, or a local method label whose claim is unclear | leave it unresolved until the sentence identifies a reusable way, description, discipline or tradition, or model-use boundary; use `A.1.1` for the bounded-context or model-use claim and `C.36.P` for the cultural-evolution, tradition, style, canon, recognition, selection, or mediation claim |
| selected formal declaration or mathematical lens | `A.6.0` for the declaration; `C.29` when a stated use applies the mathematical lens |
| mechanism declaration or realization relation | `A.6.1` and `E.20` |
| system-role assignment, relation among exact system-role kinds, direct responsibility relation, or holder eligibility hidden under a practice or Method phrase | `A.2`, `A.2.1`, `A.2.7`, `A.6.RCD`, and `A.15` as applicable |
| planned dated work or authorization to prepare work | `A.15.2 U.WorkPlan` plus the relevant gate, authority, or commitment pattern |
| dated work occurrence or run; trace, log, or result record | Use `A.15.1` for the dated Work. Route a separate record or result by what it asserts—measurement, evaluation, production, delivery, acceptance, or evidence—and link it to Work only through a relation whose predicate and participants are defined by its direct pattern or declaration. |
| field, bounded-context or model-use, discipline or tradition, recognition or selection, mediation, variant, or cultural-evolution claim | Use `A.1.1` for a bounded-context or model-use claim; `C.20`, `C.36`, or `C.36.P` for a discipline, tradition, canon, or cultural-evolution claim; and `F.17`, `F.18`, `F.9`, `C.18`, `C.19`, `G.5`, or `G.11` only after the sentence names its sense, recognition, mediation, variant, selection, or currentness claim. |
| evidence or provenance relation for a claim | `A.10` |
| graph path, query, table, dashboard, publication face, or pattern relation made to prescribe action by its layout | apply `C.2.P.DR`, then state the method, Work, gate, or authority claim—or stop when none is present |

#### A.3.1:4.0a - Strategy wording by claim position

Treat `strategy` as ordinary source wording until the sentence's claim position is clear. Do not mint `U.Strategy`.

When the wording names a reusable way of deciding or acting under stated applicability, it identifies a `U.Method`. A clinical treatment strategy, manufacturing setup strategy, search strategy, or negotiation strategy qualifies only when it states the reusable action, participant meanings, preconditions, intended result, and bounds.

When a protocol, playbook, program, diagram, or prose passage describes that way, that episteme may be a `U.MethodDescription`. Reusable strategizing can itself be a `U.Method`; a dated strategy workshop, search episode, or planning session is a Work individual only when its A.15.1 occurrence basis is grounded.

Use C.11 for a local choice. Where the repertoire calls for a governed selector, use `A.19.SelectorMechanism` and G.5 for its criteria, policy and outcome. A label such as *strategy* leaves the method open.

Leave quoted or explanatory *strategy* wording alone when it carries no FPF claim. Use the distinctions above to derive the claim from the sentence in context and locate its definition. If different claims still fit, say which fact would settle the reading (§4).

#### A.3.1:4.1 - Devise a method or identify one for first use

**What is the work for?** Start with the request, an observed difficulty or a proposed change. Follow what a person or system does with the result, including any use while the work is in progress. For a request to establish a fact, start from the fact at issue and what would count as evidence. The answer itself may complete the job.

If all you have is a difficulty, work through the task, or follow an earlier attempt, to the first thing someone cannot do or establish. Work out what supplying the missing help or information would let them do. If the purpose is still unclear, take a proposed or familiar step. In thought compare doing that step with omitting it, delaying it or changing how it is done. Follow who could then do what, on which occasion, and what else would change. A difference suggests a possible aim or limit. Check the agreement, the work that depends on it or the grounds for the claim. Where a preference has yet to be formed, let whoever is entitled to choose compare the consequences (C.39.PAR §4.2). The original performer may never have intended a benefit you now see. With only a new means to start from, trace a possible effect on an input it accepts. Look for work that could use the effect and check whether you can produce it there (C.39.INV §4.2).

**When does it matter?** Identify what the performer is to change, keep running, establish or do. Where someone relies on it, find out what they expect to do. Vary one property in thought, such as the availability of a service, the range of a claim or the timing of an action. Trace the consequences. Use those consequences to propose limits on the variation and the periods they should cover. Check any agreed limits separately. Imagine delivering the intended result on time despite an interruption. Trace what would happen if the interruption fell just when someone needed the service. Restoring service by closing time may allow a break. To check whether every caller got through, include calls made during the break. To promise uninterrupted service, show how callers could get through at any time, even in a period when nobody actually called. Check which commitment was made. For a service, identify who can call on it, what counts as a response, the allowed delay and the times covered. For a claim, trace the conclusion back to its premises. If someone relies on it, check when a change could invalidate their inference. Check any direct prohibition too. A ban on writing to a record can apply even to writing back the same value.

**Devise the way.** Identify what the performer will have at the start and which decisions are theirs. Start with a requested result or one you expect would help. Take one thing the performer already has or can obtain and imagine supplying it as all or part of the result. Check it against any terms already set. For a further use, follow the recipient’s operations from what they would receive. At each choice, derive what they could do with their stated preparation and the means available by then. Where it falls short, compare what the recipient has with what would let them proceed. Trace that difference back to something the performer could change and work out what else the change would affect. Try the resulting proposal on the other jobs the method must cover. If the result still leaves the recipient stuck, reconsider what to supply. If the operation fails to deliver it or breaks a rule, use that failure to devise a different operation (C.39.PAR §4.2).

For a possible interruption, trace the next request to the means of answering it. Arrange an alternative before withdrawing the old means, or move the interruption to a period the agreement allows. Check the handover itself, including requests already in progress and common resources.

If no operation comes to mind, take one effect you need. Look for another job where someone already produces it. Trace that work to the operation responsible and try it with the inputs your performer will have. In an unsuccessful attempt, look just before the first loss for something the performer could still use (C.39.INV §4.2). For an inference, look for a rule with the needed conclusion and check how to establish its premises. If you have access to a practitioner, ask how to obtain the missing result with the means available.

Where the proposed way requires an intermediate result, work back to what can supply it. Decide whether obtaining that result belongs to the Method or whether its user can rely on it as an available input. For several operations, trace how each supplies what another uses. Check shared resources at the times they are needed. Which choices may the performers make independently? Try combining them. For a guarantee, choose one action for all cases the performer cannot yet distinguish. It must allow completion after every possible outcome. At each later choice group the cases afresh by what that performer will know then, even if the earlier performer could tell more. Test the resulting choices together (A.3.2.DE §4.1.1). Try the proposed way forward on its permitted circumstances. Retain distinctions that can change the warranted action, result or explanation. This gives a candidate to identify, or a specific missing contribution. A single sufficient operation can be the whole way. C.39.RQ derives criteria for its use and B.1.5.CM explains construction when several Methods must contribute together.

**What has to be shown?** If a property is to hold at completion, check it at every relevant exit. To justify a claim at repeated checks, establish it at the first check. Suppose it holds at a check. Show why it will hold again at the next check on every permitted way of returning. This gives an *invariant* at those checks. To find one, work back from what you need on stopping or before taking the next step ([C.39.PAR §4.2](../09-part-c---kernel-extension-specifications/107-c-39-par---change-how-you-devise-methods.md#c39par42---work-back-from-an-aim-or-try-a-change-to-discover-what-matters)). Even a property that holds at every check can fail between checks. To rely on a limit throughout an interval, account for the intervening behaviour too. Try to fit a violation between checks. Use evidence covering the interval or justify how far the quantity can move between observations (A.4 §4.2). A claim about every return can also hold in work that never finishes. When completion is promised, show why the work must finish (A.3.3.TR §4.5). For an inquiry about an actual run, establish what happened in that run. An argument about the design needs grounds for applying it there.

For a supplied candidate or the one just constructed, keep the account brief where it still distinguishes the method from the other ways possible for this use (§4.7).

1. **Ordinary use.** State the reusable way of doing, the kinds of participants it is for, when it applies, its intended result, what the performer must do or avoid and what must hold during or after the work, and any applicable use limits or stop conditions. If that sentence is enough for the decision at hand, stop.
2. **Later comparison or reliance.** Use the needed entries in the Plain aid below when the ordinary statement is insufficient to distinguish same-named methods, compare descriptions or variants, cite one edition in a plan, or audit why this method was selected.
3. **Organization of several methods or uses.** Open `A.22`, `B.1.5`, or another direct composition pattern only when the question is about the organization itself—for example, which methods were composed, selected, used as fallbacks, or enacted in the reviewed work.

The following Plain identification aid is optional and is not a data schema. Omit every entry that the stated decision does not use.

```text
Method identification aid:
  MethodRef:
  ReusableAction:
  SemanticBasisIfMeaningVaries:
  Applicability:
  GenericParticipantMeanings:
  MethodConcern:
  Preconditions:
  IntendedResultOrPreservedCondition:
  MethodDescriptionIfReliedOn:
  WorkRelationIfReliedOn:
  SelectedStructureOrModelUseIfReliedOn:
  RelationsThatMustObtain:
  RelianceWindow:
  ReviewIf:
```

In `IntendedResultOrPreservedCondition` say what to achieve and what to keep possible or within limits as the work proceeds. Name the subject, the property or operation at issue, the allowed variation and the times or steps covered. “The night team can still take calls while the exchange is being replaced” tells us what to check. If callers must get through within a minute, include that limit too. Section 4.4 distinguishes what must hold at the end from what must hold throughout the work.

Add `SemanticBasisIfMeaningVaries` only when the same words have different meanings under another effective reference scheme or set of local senses. Add a claim scope, context slice, selected structure, or model-use relation only when its identity and conditions are established under the applicable pattern and changing it would change the method identification or the later decision. Assert a relation only when its predicate obtains.

For every relied-on relation, name its participants, the relation that must obtain, and the pattern that defines or constrains it. A generic `source`, `support`, `evidence`, or `current use` entry does not identify that relation. For the named receiving use, state the relevant temporal conditions in `RelianceWindow` and the concrete change that requires reconsidering that use in `ReviewIf`. For a comparison, identify the Method variants being compared and the description editions relied on separately.

#### A.3.1:4.1a - Closure and bounded non-use

For identification, show how the account and the stated conventions determine the reusable action, generic participant meanings, applicability, preconditions, intended results, any rules for acting and limits that apply as the work proceeds, and any use limit or stop condition that changes the identification or decision. Resolve an effective reference scheme and local senses only when a meaning difference changes that answer. Cite a method description, selected structure, model-use relation, or Work relation only when the next decision depends on it. For a design commission, also show how a performer starting from the stated inputs could obtain the intended result, where their choices enter and how they would meet any commitments that apply. For an identity comparison, decide whether the two descriptions designate the same way or identify the missing fact that prevents a decision.

If the project also claims an actual change, use A.3.4 separately for the actual changed referent, temporal boundary, subject facts, and transformation identity.

Close by non-use when the question concerns only what a document says, which Work occurred, what a publication presents or another claim governed by its own pattern. If the question asks which reusable way of acting is meant, read the content of the available description, plan or record. A description that specifies the distinguishing actions, participants, conditions and intended result may identify the Method by itself. If more than one way still fits and the difference matters, name what would distinguish them. A dated enactment or authority to use the Method requires its own grounds.

#### A.3.1:4.2 - Method and mechanism settlement

Do not decide from words such as *method*, *algorithm*, *process*, or *mechanism*. First ask what the sentence lets the project assert:

| Plain question | Answer and pattern to use |
| --- | --- |
| What reusable way of observing, deciding, deriving, changing or maintaining something is meant? | State the `U.Method` under A.3.1 by its action, participants, applicability, preconditions, intended results, what the performer must do or avoid and which conditions must hold when (§4.1). |
| What reusable family of operations and laws is declared? | State the separate `U.Mechanism` declaration under A.6.1: its concern, subject and range meanings, operation algebra, laws, admissibility conditions, and Applicability. |
| What happened on this dated occasion? | Recover every exact actual performer and its obtaining system-role assignment through A.13, then identify the dated Work occurrence independently under A.15.1. Its enacted Method, extent, containing System, bindings, and resources are occurrence-side facts. Add F.6 attribution through that same assignment only when the receiving claim expressly consumes precise assignment-bound attribution; missing or failed F.6 attribution does not erase the independently admitted Work. |
| What correspondence, realization, or support claim is being made around those objects? | Name the relation, its participants, predicate, current facts, and subject-pattern locator. If no such predicate is defined, keep the objects separate and stop rather than implying the relation. |

A method statement may cite a mechanism episteme whose content declares operations used by that method. A shared concern or operation name does not make the two values identical. A selector may choose a method, and an A.6.1 application may bind a method as an actual value. State that use only when the selector outcome, application binding, or another admitted direct relation is present; otherwise keep the method and neighboring object separate.

Keep these relation families distinct. An F.9 Bridge between two exact F.17 `SchemeSenseCell` values states a cross-context sense correspondence; it does not change an effective reference scheme or establish identity. A claim that this Bridge suits one named use remains a separate C.2.1 bounded-use claim. A.10 governs bounded reliance on that claim; use B.3 only for a named assurance claim.

An A.6.1 realization relation connects a mechanism declaration to a realizer; it is not the mechanism content. C.29 governs a mathematical preservation or representation claim. E.20 governs where mechanism meaning is maintained. Evaluation, measurement, and evidence-use patterns support their own claims; they do not add content to the method or mechanism.

When neither the reusable way nor the reusable operation declaration can be stated, keep the source wording unresolved. Replacing it with a more technical noun is not a repair.

#### A.3.1:4.3 - Method, MethodDescription, WorkPlan, Work

Keep the four positions separate.

| Position | What it means | Common mistaken substitutes |
| --- | --- | --- |
| `U.Method` | how in principle, for stated participants, applicability, conditions, effects, and bounds | code, SOP, graph, solver model, proof script, workflow diagram |
| `U.MethodDescription` | an episteme that describes a method in a representation | method semantics, actual run, authority to work |
| `U.WorkPlan` | planned dated work or work preparation | timeless method, generic recipe, proof that work happened |
| `U.Work` | admitted kind for dated Work occurrences; one Work individual is one world-side occurrence | method, plan, result interpretation, evidence relation, or record about the occurrence |

The same solver model, repository, protocol, diagram, or run packet may figure in several claims, so say what each sentence is about. The solver-model episteme may describe a method; its mathematical representation may expose a formal substrate; a dated solver run may be Work; and a measurement or evaluation result may support another claim through its evidence relation.

#### A.3.1:4.4 - Method statement fields

A useful `U.Method` statement can usually answer these questions in ordinary project language:

| Field | What to name |
| --- | --- |
| Method name | how to refer to this way of doing |
| Reusable action | how the performer obtains the result, which intermediate results are supplied and what rules govern the choices left to the performer |
| Semantic basis when needed | the effective reference scheme and local senses whose variation would change the method meaning |
| Applicability | the candidate family, conditions, limits, and qualification window under which the way of doing applies |
| Method concern | what the performer will work on and what they will do or decide about it. Name the kinds involved even before any particular job has taken place. |
| Preconditions | states already in effect for the method to be applicable |
| Effects and postconditions | what the work should bring about and what must be true at each relevant exit |
| Actions and limits during the work | name the service to maintain, the action required or forbidden, or the property and its limits. Identify what it applies to and at which steps or over which intervals (§4.1) |
| Generic participant and boundary meanings | the kinds of entities, resources, conditions, interfaces, and Method-side local system-role-kind or capability-fit conditions that a future enactment may involve, without declaring `RelationSignature` SlotSpecs, `OperationAlgebra` positions, planned fillers, or actual participants |
| Capability acceptance conditions | Method-side thresholds or envelopes required for use; state the actual holder capability and its assessment separately under A.2.2. If the threshold or envelope changes, check Method identity under §4.7 where the difference matters. |
| Failure and stop conditions | when the method cannot be used or an enactment must stop; assess the accuracy of a description or entry of planned Work separately under its applicable rule |
| Method-description membership | which epistemes, if any, meet A.3.2 membership for this exact Method; any comparison or plan must separately name the edition and claims it uses |
| Work relation | When the receiving use relies on actual enactment, name the admitted Work and obtaining `enactsMethod` relation in its separate assertion or record; cite a MethodDescription only when that use relies on its claims. |

This table is a recognition checklist, not a data schema. Start with the ordinary method sentence. Use A.6.1 for a reusable operation declaration, A.6.5 for a reusable direct-relation declaration, A.15.2 for planned use, and the direct relation or A.6.1 application binding for actual participation.

#### A.3.1:4.5 - Representation and programming-paradigm discipline

A `U.Method` need not be written as an imperative sequence. A way of doing may be described or represented through code, rules, constraints, process diagrams, SQL queries, proof scripts, optimization models, or functional or effect-handler programs. Trace one choice through the inputs, expression and use of the result. If the new expression tests a proposed result, trace how the performer could obtain a candidate in the first place. Preserve any way of constructing it that the original method supplied (§4.1). A constraint can tell a planner which schedules to reject. For a task of fixed duration, for example, subtract the duration from the deadline. Try starting earlier than that time, or at that time if finishing exactly at the deadline is allowed. Check whether the resources would be available together whenever the task needs them. When translating a restriction, trace what it governs and when. Could the same result follow from an action or an intermediate state the original rule excludes? A write followed by a restoration can meet an agreement about the final value while breaking a ban on writing to the field (§11). Check which rule the source uses. To interpret a formula, trace a term to the observations, rules or decisions that set it. Check that interpretation where the formula was used (§5.4). Treat a new application as a proposal.

Choose by the claim being made:

* If the sentence states the reusable action, participants, applicability, intended result, and boundary, use A.3.1.
* If it points to code, prose, a protocol, diagram, solver model, or other episteme that describes the method, use A.3.2. Use A.6.0 or C.29 when the claim is instead about a formal declaration or mathematical representation.
* If it declares a law-governed operation family or asks where that declaration is maintained, use A.6.1 or E.20.
* If it schedules future work or reports a dated occurrence, use A.15.2 or A.15.1.
* If it claims evidence, provenance or support, use the direct pattern for that claim or relation. Add an A.10 source-to-use account when source recovery, provenance, currentness or bounded reliance must remain replayable. If a representation's form or layout is being treated as sufficient to prescribe or authorize action, apply C.2.P.DR before choosing the pattern for that claim.
* If the question is how you devise and justify methods across tasks, use C.39:4.3.4. Compare what you take as given, which alternatives you can build and how you decide among them. You can change the language of a description while making the same choices, or devise the same method by different lines of reasoning. Compare the methods themselves under §4.7.

Use §4.2 for cross-context correspondence, bounded-use, assurance, and mechanism-realization claims. C.2.1 governs changes of episteme edition or effective interpretation rules. Use A.6.3 for viewing an episteme, A.6.3.RT for a representation transition, A.6.4 for retargeting, and A.1.1 for a model-use relation. A.6.1 governs an application binding. State one of these relations only when its participants and predicate are present; otherwise retain the source objects without asserting the relation.

Thus *algorithm* and *practice* remain source cues. “The SQL query is the method” fails unless the project can state the reusable way of querying, its admissible inputs, intended result, and stop independently of that query text. “Our review practice is the method” fails when the sentence is about a team assignment, dated review, discipline, tradition, evidence record, or publication.

##### A.3.1:4.5.1 - Can you revise the method from the instructions for using it?

A description may tell you how to make every decision in the present job. When the job changes, can you derive the revised way of doing it from those instructions alone?

First identify the present method under §4.7. Separate the instructions for doing the work from any account of how the developer derived them. If a revision rule is given, identify what it requires. If you must devise one, use §4.1 to trace what has changed in the job to the operations it affects. If you do not yet know what to revise, try the old instructions on the changed job. Where do they first leave a performer unable to proceed or unable to justify the result? If they still work, which choices do the instructions leave open? Check whether the request changes who may decide, when, or what they may choose. **Hold the change under study fixed and vary the source from which the instructions could have been drawn.** Work back from a choice in the revised method. What fact about the source would settle that choice? Try to recover it from the present method. If you can derive the entire revised method this way, you have a procedure for making the change.

For a test in the other direction, look for something the present instructions leave out, such as why two choices were allowed together. Vary it within the possible sources. For revision from the method alone, look for two sources that yield the same present method. For revision from the instructions, hold fixed all the information the developer can recover from them, including any account of how they were derived. Apply the same revision rule to each. Could the results differ in any required respect, even if the same action still works? If so, to reproduce the prescribed revision the developer needs a way to tell those sources apart. If the commission allows a choice of revisions, first see whether one revised method would be acceptable under the terms of the commission for every source still possible. Pairwise agreement can mislead. With choices A or B, B or C, and A or C under three possible sources, no choice works for all three. For a fixed rule giving one revised method per source, group the sources by the revised method they yield. Keep enough to distinguish sources in different groups. If several revisions matter, split a group whenever one of those revisions gives different methods within it (§5.4.1).

**Will the next developer still have enough?** If changes can follow one another, include what each leaves for the next revision. Suppose there are finitely many possible sources and changes. Each allowed change gives a definite new source, and each source specifies a method. To keep the method and the choice of further changes recoverable, group the sources by their present method and allowed changes. If the same change leads from members of one group to different groups, divide the original group according to the group reached by that change. Repeat until no more splits are possible. Each split adds a group, so this ends. At that point the group tells the developer the method, which changes they may make and which group to use next after each change. This works for any number of revisions by repeating the same step. Every split matters because that change, followed if necessary by changes that already distinguished the resulting groups, reveals a difference. Check that the developer can obtain and update the group with the means available.

For a fixed rule that gives a single revised method for every permitted source, the present method determines the new one exactly when **all** sources specifying the same present method yield the same revised method. You can then use any source for that present method to derive the same revision (C.29.1:4.4). Finding a way to carry out the revision with the available means can still take work.

If the developer must also decide *which change to try*, recover the alternatives they could generate and their grounds for choosing (C.39:4.3.4). A supplied revision rule already makes part of that choice.

**Who noticed the need to reason differently?** When working alone, you may be following your own earlier instructions. Go back to an actual choice. Identify the result sought and any limits known at the time (§4.1). Try reconstructing the choice by working back from them. Compare that with starting from a familiar example if one was available, or from the means at hand. Vary a condition on which one approach relied. Compare what you took as given, which alternatives you generated and how you justified the choice. Hold the rules for generating and excluding alternatives fixed and change only the notation. Derive which alternatives are still available. Then change the reasoning and identify any alternatives the new rules generate or rule out before a trial. Look for a change of task for which the accounts predict different attempts. Keep the task and available information the same for both predictions. Compare them with work done before a hint or earlier note supplied the decisive question. If both accounts still fit, leave the choice between them open. C.39:4.3.4 takes up the recurring pattern across tasks.

#### A.3.1:4.6 - Constructor and process-theory settlement

When a method concerns change, its statement says what change a future enactment is meant to achieve; it does not assert that any referent changed. The same identification rule applies to other concerns, such as observation or proof.

The constructor-theory and process-theory source line supports this separation but does not supply a universal method ontology. FPF uses it as follows:

* An exact actual performer first has the A.13 core; A.15.1 then independently identifies the dated Work, at least one obtaining `enactsMethod` relation, time, and at least one obtaining locally declared containing-system relation. Another enactment relation is named only when the receiving claim relies on it.

  F.6 enters only when that claim also consumes precise assignment-bound attribution through the same obtaining A.13 assignment; missing or failed attribution alone leaves independently admitted Work intact. Recheck any admission premise invalidated by the same finding and its dependent conclusions under A.15.1. The System's classification and the obtaining assignment remain separate claims.
* The `U.Method` is the reusable way under stated participant meanings, applicability, conditions, intended results, rules for acting, limits during the work and other bounds. A `U.MethodDescription` is an episteme that describes it.
* A formal substrate or mathematical lens can make the method analyzable, and a `U.Mechanism` can declare the relevant operation family and laws.
* A cross-context Bridge, changed reference or model-use relation, mechanism realization, evaluation, or evidence-use claim remains a separately stated relation with its own participants.
* A `U.WorkPlan` prepares or schedules dated Work; a Work individual is the occurrence that happened.

For example, “the etch method changed `Wafer-22`” contains at least two claims. A.3.1 identifies the reusable etch method. Only if an actual bounded change of `Wafer-22` is independently grounded does A.3.4 identify that transformation; any claim connecting the Work and transformation additionally needs its own predicate or a missing-governor result.

Apply the same distinction across physical, informational, organizational, and mathematical work.

#### A.3.1:4.7 - Semantic identity and variants

Two `U.MethodDescription` epistemes describe the same `U.Method` when their `EntityOfConcern` references identify the same reusable way of doing. One description may still be incomplete or mistaken. For comparison or reuse, check the claims of each description against that method. Compare the following separately:

* the reusable operations, what they require as inputs and the rules for choosing or combining them;
* effective reference scheme and local senses, when a meaning difference matters;
* generic participant meanings and declared applicability;
* compatible preconditions;
* compatible intended results, rules for acting and limits on what happens during the work, including when they apply (§4.1);
* compatible safety and other non-functional bounds;
* accepted nondeterminism or search behavior; and
* the same work-facing acceptance relation, when that relation is part of the comparison.

**Try to separate two ways of getting the same result.** Start with the same task. Does one way depend on someone else supplying a result that the other way includes obtaining? Where would one way require an operation that the other would rule out? If the difference concerns how to implement an operation, check what variation the method allows there. The same whole method can admit different methods for a part. If both descriptions refer to one method but disagree about a required action, resolve the discrepancy before relying on that action. An omission alone leaves the question open.

Different control flow, proof notation, programming paradigm, diagram notation, or prose does not by itself make a different method. The converse also holds: the same name, repository, supplier label, or diagram family does not prove identity.

Keep one method across parameter ranges, equipment envelopes, or representation variants only when its declared applicability and the bases used by the comparison admit that variation. A change to an intended result, participant meaning, safety bound, semantic basis, or acceptance criterion that matters to identity requires reconsidering the Method identification under §§4.7–4.8 before asserting refinement, substitution, or a distinct Method.

A discipline may teach a family of methods or one method with variable inputs. To choose for a particular job, work back from what the recipient will do with the result, or what must be established (§4.1). Compare each candidate’s operations with the means available and any rules or commitments that apply. Where several ways would serve, compare their consequences for those affected and establish whose preferences govern the choice. State which member you selected and why, or keep the admissible candidates when that is all the receiving decision needs. Binding a value already admitted by the selected way selects a setting of that method. If a required operation changes, compare its meaning and applicability with the original and examine the proposed variant under A.3.1.MV where appropriate. Assigning a date, resources and a performer makes a plan for the job. Its performance is Work. G.5 supplies a grouping or selector when the repertoire needs one. C.11 supports the local choice.

**Example of two methods with one name.** An emergency-department `Triage` method applies to patient presentations awaiting clinical assessment. A clinician uses clinical signs to assign urgency, escalates unsafe cases, and stops when the evidence cannot support that assignment. A software-defect `Triage` method applies to defect reports awaiting product handling. A product team uses reproduction evidence, severity, and ownership to choose routing and release impact, and stops when the report cannot support that choice. The shared label identifies neither method. Their participants, applicability, local senses, intended results, and stops distinguish them without a generic context object.

**Example of one result obtained by different methods.** Given two positive integers, use `EuclideanGCD`. Replace the pair by the second integer and the remainder on division of the first by the second. Repeat while the second integer is positive. To see why the answer will still be available, take any common divisor. It divides the remainder because the remainder is the first number minus a multiple of the second. Conversely a divisor of both the second and the remainder divides the first. So the set of common divisors is the same after each replacement even as the two numbers change. The second integer decreases until it reaches zero, when the first is the greatest common divisor. A program may compute each remainder by repeated subtraction. The method admits that implementation. Listing all divisors of each original integer and taking the greatest one common to both gives the same answer without using the required reduction. It is a different method.

When the operations and the stated conditions settle the comparison, stop there. Add a claim scope, context slice or model-use structure only if the comparison depends on it.

#### A.3.1:4.8 - Method relations, composition, and Work enactment

Start with the practical question, not a graph or the umbrella word *specialization*. Ask what must be decided now.

| Current question | First useful result |
| --- | --- |
| Does this reusable way meet one or more Method-kind criteria? | Use `C.3.2` for the admissibility check and a `true`, `false`, or `unknown` judgment. An out-of-scope request is `not-applicable` and forms no judgment. |
| Does one Method kind have several broader kinds? | With one interpretation and scope, what other criteria must a Method meet whenever it meets this one (`C.3.1`)? Keep every justified link from narrower to broader. A kind can have several parents. To find a nearest common kind, first group criteria that imply one another, keeping the names and identities for other uses. Among the groups covering both, is there one as narrow as or narrower than **every** other? That is the least upper bound. Two incomparable minimal groups rule it out. Reverse the comparison to find the greatest lower bound. A lattice requires both for every pair in the domain (`E.11.PFP` §4.7). |
| Does one Method contribute to several larger Methods? | Use `B.1.5` for every part–whole pair and every whole construction. Each whole keeps its own action, boundary, interfaces, and reidentification rule. To use a chain of such links, check what the outer construction requires or permits of the inner part. A chain of links alone cannot establish an order with a least common whole. Keep the supported links when a graph suffices. |
| Is one model of a Method a refinement or an abstraction of another? | Use `B.5.MR` to compare their assertions and admitted answers for a stated inquiry and interpretation. The models may concern the same Method; §4.7 separately governs Method identification. |
| Are two Methods being compared for refinement or replacement? | First identify both Methods and the use that needs the comparison. State the direction, what remains, what changes, and the material guards or losses. A sentence or local claim is often enough for one use. |
| Is this another question—for example, parameter variation, family grouping, fallback, dispatch, a description, a selected structure, performed Work, capability, provider contribution, or cultural change? | Use the pattern that defines or tests that claim. The label alone establishes no Method kind, Method part, or relation occurrence. |

Before claiming refinement or replacement between Methods, decide whether the changed account identifies the same Method. If it does, identify what the accounts retain, what changed and which differences the method allows. A rewrite can also omit a restriction or add one in error. Flag the error and use the corrected account for comparison. Keep the original wording when assessing what someone could do with it. If two Methods are identified, a refinement comparison states its direction and use, the semantics retained from the first Method, what the second narrows or strengthens, and the action or result that changes.

Which Method could replace which for this use? Start under the old conditions with the inputs, information and help available then. Follow the substitute through the same interfaces. At each step compare what it delivers, requires or forbids and what others can still do. Include limits, losses and extra precautions. Finishing on time can still break a promise of uninterrupted service. Where the user chooses later, show how to keep all promised options open from the same preparation (§4.1). Trace how the user can obtain each outcome with the help allowed then. For a possibility, show a feasible way. For a guarantee on each run, cover every permitted execution. Assess statistical promises on the applicable distribution. To judge learning, compare what the learner could do earlier and later under comparable conditions, including the help available. For a claim of independent choice, look for the learner’s own decisions before any hint supplied that choice. Observe a fresh attempt before giving the answer only if it could settle a material question. Mutual substitution requires the comparison in both directions. Shared kind or similar descriptions alone establish neither direction.

When the replacement question concerns a constituent used by one or several encompassing Methods, **B.1.5.RS** supplies the comparison: follow the candidate through each relevant use and retain any adaptation or narrower applicability. For the distinct question of which Methods are being enacted together through a current action, use **B.1.5.EW**.

A parameter change inside the Method's declared applicability and identity rule is variation of the same Method. A change to a participant meaning, result, bound, interface, or acceptance condition that matters to identity identifies another Method or leaves the identity question unresolved.

A `G.5` family row cites already identified Methods and states why they are grouped for the current use. A fallback can belong to a `B.1.5` whole construction, a `G.5` selector rule or result, or a local relation-bearing claim. A dispatch rule says which selector branch applies; state the current branch and its basis.

When FPF has no admitted predicate for refinement, replacement, fallback, or another relation-bearing claim, use `A.6.RCD` to choose the lightest sufficient result. For one use, a local claim may be enough; repeated use of the same rule may justify a reusable predicate definition. Continue through `E.24` and `E.24.UK` only when a named later use must treat the relation occurrences themselves as stable objects. A local claim or predicate definition cannot become an `A.22` edge.

**Short positive.** `ChangeImpactReview` can meet two Method-kind criteria and also be required by the independent constructions of `ApproveControlSoftwareRelease` and `InvestigateFieldIncident`. Those judgments and two `methodPartOf` facts remain separate.

**Selector anti-case.** A `RapidRecoveryMethods` row groups `RollbackRelease`, `DisableFeatureFlag`, and `ShiftTraffic` for one selector. Its stated grouping basis and fallback policy may support a `G.5` result, but they do not establish a Method kind, one composite Method, or a refinement or replacement relation. If the fallback condition is incomplete, return the missing fact instead of drawing an edge.

`MethodRelationStructure` is a local name for an `A.22` structure selected from independently identified constituents and relations that already obtain. It is not a durable kind, Method holon, or relation type. Composition, refinement, replacement, parameter variation, family grouping, fallback, dispatch, and enactment are recognition cues; the cue does not decide the claim.

**Filled A.22 basis — enacted-method review.** For this one-off review, a practitioner selects only two A.15.1 `enactsMethod` occurrences.

* **Independently identified constituents.** `InspectPumpSeal@PumpMaintenance-2026` and `ClassifyPumpSealCondition@PumpMaintenance-2026` are two `U.Method` values. `Pump37SealInspectionWork-2026-07-25T0900-0908` and `Pump37SealClassificationWork-2026-07-25T0910-0916` are two admitted A.15.1 Work occurrences.

  `PumpDiagnosticAssignment` is a declared `U.SystemRoleAssignment` species. Under A.2.1 it defines the holder and assigned-kind participant meanings and uses `PumpDiagnosticSystemRoleKindDomain` as the local assigned-kind domain. Occurrence `Pump37DiagnosticAssignment-2026-07-25` has `PumpDiagnosticService-A : U.System` as holder, `PumpDiagnosticSystemRole` as the assigned-kind value admitted by that domain, and an extent covering both Work occurrences. That System performs each Work under the assignment and within `Pump37MaintenanceCell-A`.

* **Selected obtaining relations.** `enactsMethod(Pump37SealInspectionWork-2026-07-25T0900-0908, InspectPumpSeal@PumpMaintenance-2026)` and `enactsMethod(Pump37SealClassificationWork-2026-07-25T0910-0916, ClassifyPumpSealCondition@PumpMaintenance-2026)` obtain under A.15.1.
* **Applied constraint claims.** `DiagnosticReviewWindowConstraint` states that an eligible `enactsMethod` occurrence must have one of the two independently admitted Work individuals as its Work participant, and that Work's temporal extent must lie within 09:00-09:20 on 2026-07-25. `NoCompositionFromEnactmentOrderConstraint` states that their timestamps and order establish no serial, fallback, or whole-method relation.
* **Selection-use frame.** `DiagnosticMethodEnactmentFrame` states the question: did these two Work occurrences enact their respective inspection and classification Methods? List the two established links. Claim a complete list only if there are no other relevant enactments (A.3 §7).

Those four discriminators identify `DiagnosticMethodEnactmentStructure-2026-07-25-0900-0920`, locally designated `MethodRelationStructure` for this use. Reidentify it only from its four constituents, two obtaining relations, two applied constraint claims, and use frame. A persisted description of the selection is a separate episteme under C.2.1.

If the claim also depends on the dated selection Work, recover its performer basis under A.13 and independently admit the Work under A.15.1, with F.6 only for precise assignment-bound attribution; name the selection Method and any participation relation or A.6.1 binding used by that claim. Add a C.11 choice claim only if one is asserted. If responsibility for that choice is also claimed, cite its direct domain predicate, actual participants, applicability, and occurrence identity or return the missing governor.

**Missing-governor stop.** Suppose a note additionally calls `ClassifyPumpSealCondition@PumpMaintenance-2026` a fallback for `InspectPumpSeal@PumpMaintenance-2026`, but supplies no direct fallback predicate, compatible participant meanings, or occurrence-identity rule. Keep the two methods and the note, omit the fallback relation, and return `missing-governor: fallback relation for <ClassifyPumpSealCondition@PumpMaintenance-2026, InspectPumpSeal@PumpMaintenance-2026>`. If the question is specifically about fallback organization, do not select a positive structure until that relation and all four A.22 discriminators are available.

Method-holon composition is not A.14 component mereology. Source labels such as `SerialStepOf` or `ParallelFactorOf` remain cues until B.1.5 or another subject pattern supplies an admitted relation with participants and an obtaining rule. A method-description node is not a submethod unless the described object is independently identified as a `U.Method`.

Work composition is occurrence-side. Work may interleave, split, retry, or fail differently from the method description. A temporal Work part can enact the same whole method, and an episode can change Work continuity without changing method identity. Call a candidate a submethod only when it has its own reusable action, preconditions, intended contribution (including any continuing service), boundary, and whole-method relation.

**Quick distinction.** A step label, graph node, detector component, event-log segment, telemetry interval, work-plan item, or document section is not a submethod by position. If it states a reusable way that applies in specified circumstances and identifies how it contributes to the whole method, test it under A.3.1 and B.1.5. If it states what happened, when it happened, what a component did, or what a record shows, use the direct Work, mechanism, evidence, or description pattern instead.

Mathematical or graphical notation may represent claims about the selected structure or an identified Method. A.6.3.RT governs the representation correspondence; C.29 additionally governs any mathematical lens. Apply A.3.2 when classifying the claim-bearing episteme as a method description. A registry row lists or describes candidates; state any relation among them separately under its defining pattern.

### A.3.1:5 - Archetypal Grounding

Across the slices below, recognize a `U.Method` by a stable project answer to this question:

```text
For which kinds of participants and circumstances should this way work? How should the performer proceed, to achieve what? Which actions are required or forbidden, what must remain possible or within limits, and when should the performer stop?
```

**Example of identifying a comparison method.** `DuplicateDefectReportComparison` applies to two defect reports for the same product and release. Both must include symptom and version data. Stop if either is missing. Comparing symptoms and versions alone can leave repeated incidents indistinguishable. Which comparison can settle the question?

Suppose the service logs every incident once with a unique identifier. Each report refers to a logged incident and gives its symptoms and version accurately. For each report, find all log entries consistent with its symptoms and version. If a report has no match, check the premises. Disjoint nonempty lists establish `different incidents`. A single common ID as the only match for both establishes `same incident`. If overlap leaves both answers possible, record `insufficient information`. The rule for handling several matches helps identify this method. Another evaluator might be required to investigate further before returning that verdict.

**Actual-transformation branch.** The `Etch_Al2O3` case in 5.1 closes the reusable method without actual-change facts. If a later assertion says that `Wafer-22` changed during Work `W-143`, identify the Work under A.15.1 and the actual transformation of `Wafer-22` under A.3.4 separately; connect them only through a declared predicate or return `missing-governor[work-to-change]`.

Manufacturing, optimization, proof, graph or query overread, and clinical triage differ in material, representation, and assurance needs, but they share the same method-identification question. The archetypal failure is also shared: a nearby description, plan, run, mechanism, formalism, or evidence relation takes the method name and silently changes what the project can rely on.

#### A.3.1:5.1 - Manufacturing recipe

**Situation.** A fab process engineer must decide whether two current SOP editions describe the same alumina-etch method before either description is cited in a work plan. The engineer needs a reusable method identification.

**Reusable way and applicability.** `Etch_Al2O3` applies to alumina-coated silicon wafers whose substrate class and coating range satisfy `RecipeWindow-Al2O3-3`, using a qualified `PE-4` plasma-etcher family and the gas-mixture range declared by that window. Its generic participants are the wafer surface, qualified etcher, admitted gas mixture, and target-depth parameter. Suppose the recipe sets limits on silicon loss at the end and on pressure and temperature throughout exposure. The operator keeps pressure and temperature in the specified ranges and adjusts exposure to reach the target depth within the limit on silicon loss. A temperature reading at the stop alone could miss an earlier peak.

**Preconditions and stop.** The method is applicable only when the wafer material and coating range are known, the selected `PE-4` calibration is current for the planned use, the admitted gas mixture is available, and the safety interlocks required by `RecipeWindow-Al2O3-3` are part of the intended setup. If the recipe fails to state the material/coating range, calibration requirement, gas mixture, target-depth stop, or limits on silicon loss, pressure and temperature needed to identify the way, keep `alumina etch` as a method cue until that meaning is recovered. If a particular wafer or setup fails the stated range or calibration requirement, retain the identified Method and stop that planned use under its applicable admission or gate rule.

**Visible identification result.** Under effective `FabProcessScheme-2026`, where `Al2O3`, `target depth`, and `substrate preservation` refer here to the coating material, the specified removal depth and the specified limit on silicon loss respectively, the engineer can write:

```text
MethodRef: Etch_Al2O3
SemanticBasisIfMeaningVaries: FabProcessScheme-2026 (`Al2O3`, `target depth`, and `substrate preservation`)
Applicability: alumina-coated silicon wafer; RecipeWindow-Al2O3-3; qualified PE-4 family
GenericParticipantMeanings: wafer surface; qualified etcher; admitted gas mixture; target-depth parameter
MethodConcern: remove the admitted alumina layer to the declared target-depth stop
ReusableAction: hold pressure and temperature within the declared limits, adjust exposure and stop at the target depth
Preconditions: material and coating range known; calibration current; gas and safety setup available
IntendedResultOrPreservedCondition: reach target depth with silicon loss within the stated limit at the stop. Keep pressure and temperature in range throughout exposure.
```

To finish the comparison, inspect what each instruction tells the operator to do. Suppose the first SOP tabulates the limits of `RecipeWindow-Al2O3-3` and directs the operator to end exposure at the declared target depth. The second incorporates that same window by reference and expresses the same operation and stop in prose. Both designate `Etch_Al2O3` and specify the same substrate class, coating range, calibration, range of gas mixtures and limits on pressure, temperature and silicon loss, including when each applies. The two editions describe the same Method for this plan. If the second merely says “etch for the set time”, establish whether the time setting implements the same target-depth rule throughout the admitted window or prescribes a different stop. Until that relation is known, the plan cannot treat the two descriptions as interchangeable on that basis.

For another pair of instructions, compare their operative choices and constraints at the variation that matters for the plan. A.3.2 determines whether each episteme qualifies as a MethodDescription. Authorization, actual Work, wafer change and metrology retain their own grounds under the corresponding patterns.

#### A.3.1:5.2 - Optimization model

**Situation and reusable way.** `JS_Schedule_v4` applies when the jobs, eligible machines, durations, precedence constraints, feasibility rules, and optimization objective are all stated for the scheduling problem. The planner or solver constructs candidate assignments under the declared search and stopping rules, rejects infeasible candidates, and compares the remainder by the declared objective. It records the best schedule found and whether optimality was established, `no feasible schedule` when infeasibility is established, or `no feasible schedule found within the stated search bounds`. Recover missing data when they can change the conclusion. A required job with no eligible machine establishes infeasibility even without an objective.

To decide whether the instructions for two solver packages describe the same method, compare their rules for generating and discarding assignments. A solver that receives only a shortlist might rank it exactly as the other does. Who would generate that list after a replacement? If a package specifies only the objective and constraints, you still need to find out how the solver works.

The MILP formulation and solver configuration are `U.MethodDescription` or formal-substrate candidates according to the claim. A feasible schedule can answer a question about what the machines could produce. It qualifies as a `U.WorkPlan` under A.15.2 when it specifies enough of the intended Work to coordinate it, such as the jobs a work centre is to run in each time window. Adoption of the plan may still be open. The dated solver run is Work, and its decision record is a separate result episteme. To establish production, use evidence of what was actually produced for the relevant jobs and period.

#### A.3.1:5.3 - Proof or derivation

`Gauss_Elimination` applies to a matrix and right-hand side over a declared algebraic domain in which the required row operations and pivots are valid. A mathematician or proof system transforms the equations to solved or echelon form. After each row operation, every solution must still solve the transformed system and every solution of the transformed system must solve the previous one. For instance, add a multiple of one equation to another, including its right-hand side. Every solution meets the new equation. Subtract the same multiple to justify the converse. For a variant that normalizes each pivot by an invertible row operation, a pivot of 2 can be normalized by multiplying the row by ½ over the rationals. Over the integers, 2 has no multiplicative inverse. An implementation restricted to invertible integer row operations needs another permissible step or must stop. An unspecified domain leaves the method identification incomplete. The visible result here is a method identification that a later derivation may enact.

Recover the claim-bearing episteme expressed by a textbook explanation, proof-assistant script, or formal rule set; apply A.3.2's membership test for `Gauss_Elimination`. A concrete proof-assistant run is Work, and the algebraic structure may be a formal substrate. Using the resulting proof for a project decision additionally needs an evidence or assurance relation.

#### A.3.1:5.4 - Graph or query overread

A graph path, SQL query, checklist predicate, or dashboard table may itself be the current direct object or may represent a relation, state, evidence structure, provenance structure, or publication face. It supports a method identification only when the project can state the reusable action, admissible inputs, intended result, and any branch or stop condition that changes that identification. A query can itself express a reusable way to find the highest valid inlet reading recorded during a shift. Select those readings and return their maximum if any. A maintainer can recover those choices from the query and its field definitions. Running it on Monday’s shift supplies Monday’s result. To assess the physical peak, find out where the sensor was, when it sampled, how it was calibrated and which readings the query dropped. Could a short surge fall between samples, or could the validity filter remove the highest reading? Use justified limits on change and measurement error to bound the peak. For example, suppose every instant of the shift is within two seconds of a valid inlet sample taken during that shift. Allow up to three units of change over any such gap and one unit of measurement error. At any instant the true value is at most `3 + 1 = 4` units above the nearest such reading. So the peak is at most four units above the largest valid reading. At the instant of that largest reading the true value was at least the reading minus one. This gives a lower bound on the peak. Check the ends of the shift and any gaps left by filtering. Claim the peak itself only as precisely as that evidence warrants.

Ordinary wording such as a graph “routes” or a query “calls” is usable when the operation and its participants are recoverable. Apply C.2.P.DR when a representation's form or layout is treated as sufficient to establish method order, dated Work, gate passage, or authority.

##### A.3.1:5.4.1 - Example of a revision that depends on how the instructions were derived

Suppose a product qualifies if and only if it passes at least two distinct tests from one approved group. The developer publishes a table of all qualifying pairs. Given complete results, the operator accepts if a listed pair passed and rejects otherwise. This lookup and the fixed table define the method in use. Preparing the table is separate work.

Two manuals give the same lookup instructions and the same table. Their appendices explain how to regenerate it. Let A, B, C and D name four tests. In one manual the approved group is ABCD. In the other the groups are ABC, ABD and ACD. Both yield all six pairs. The developer now takes each manual in turn, raises the minimum to three passes within one approved group and rebuilds the table for triples. What if only B, C and D pass? The operator accepts under the first revision and rejects under the second. Each pair occurs together somewhere, yet no group in the second manual contains all three.

**Which questions must the developer ask?** Start from the revised rule. For each possible triple, look up its three pairs. A missing pair rules the triple out. For each triple left, establish whether one group contains it. If the groups are otherwise unrestricted, *any* selection of the remaining triples could be right. Make each selected triple a group and make each uncovered listed pair a group of its own. You recover the old table exactly. So even knowing the answers for all the other triples cannot settle the last one. If just those three tests can pass together while the others fail, the answer changes the verdict on that outcome.

If the approving body guarantees that any three tests whose pairs are all listed share at least one group, the developer can issue the new table directly. Include every triple that passes the three pair checks.

**What might reveal a change of reasoning in this example?** Suppose the developer has only the six pairs and this guarantee. Counting a triple as approved whenever all its pairs appear gives the right list. Now consider another job with the same table and no such guarantee. A developer who treats the pairs as sufficient would approve all four triples. One who investigates what the table leaves open can now explain why several incompatible lists fit it and ask for a ruling on a particular triple. If the assignment itself says “check joint approval”, you can observe how the developer checks it. You have already chosen to look beyond pairs.

**Which groups should you keep for repeated changes of threshold?** For this question, start from the original finite list of nonempty groups. Drop each group strictly contained in another. Every pass counted in a smaller group counts in the larger one too. This suffices for any common minimum. Conversely, suppose any set of passes is possible and every positive threshold up to the number of tests is of interest. Take any nonempty set, let exactly those tests pass and require that many passes. Acceptance tells you that the whole set lies in a group. Keep the accepted sets for which no strictly larger set containing them passes its own test. These are exactly the groups retained above. This identifies the distinctions required, regardless of how you store them.

**Back to the development task.** Derive the distinctions to retain from the revisions you want to support. For a choice the instructions leave open, ask which fact about their derivation would change the answer. If operators themselves must establish which tests belong together, compare how they do that as part of the present methods.

#### A.3.1:5.5 - Clinical triage protocol

To identify `SepsisTriage_v3` recover the adult emergency-department population, assessment window, stops and rule mapping observations to urgency and next response. A missing rule leaves the method underspecified. Even with the rule in hand, stop this assessment if the evidence is insufficient, the presentation lies outside its scope or another protocol is required.

Recover the claim-bearing episteme expressed by the protocol PDF, order-set screen, or decision-support rule and apply A.3.2's membership test for `SepsisTriage_v3`. Keep its carrier and publication form separate. A clinician's dated assessment is Work. The physiological model or score formula may be a formal substrate or mathematical lens. Admission policy, treatment release, and evidence that triage reduced harm remain neighboring claims under their own patterns.

### A.3.1:6 - Bias-Annotation

The following biases obscure method identity:

* **description-as-method bias**: a document or representation is treated as the reusable way it describes;
* **practice-as-method bias**: a source says "practice" and the repair silently chooses `U.Method` without checking whether the current claim is Work, system-role assignment, discipline, cultural-evolution, evidence, source label, or Method relation structure;
* **run-as-method bias**: a trace, log, run, or result record is treated as the reusable way of doing;
* **software-notation bias**: code, algorithm, workflow, or programming-paradigm language becomes the default ontology for every method;
* **mechanism-overread bias**: law-governed mechanism or formal-substrate material is treated as if it already selected the project method;
* **holder-as-method bias**: a team, system, supplier, or capability holder becomes the method name;
* semio-bias: the discussion shifts to wording, a document, publication, or evidence face before the reusable action and its boundary have been stated.
* The form supplies the words but leaves the work open. For a field headed “intended result”, recover what the performer will act on, the effect or answer sought and how to tell when the work has succeeded. Try an interruption or a different operation with the same final result (§4.1).

Try stating the reusable action, the kinds of participants, the conditions of use, what the performer must do or avoid, the limits during the work, the intended result and when to stop. For an existing method, show what in the source or the work supports that reading. For a new design, show how the proposed action would produce the result and what would keep the work within the stated limits and rules (§4.1). If the account suffices, identify the `U.Method`. Apply A.3.2 to a claim of method-description membership and A.15.2 to a description of planned Work. State only those enactment, evidence or other relations that obtain. If the account falls short, keep the source phrase unresolved or use the subject pattern shown in §4.

### A.3.1:7 - Conformance Checklist

**CC-A3.1-1 (Method identity).** `U.Method` is one reusable way of doing under a stated concern, participant meanings, applicability, preconditions, intended results, rules for acting and limits during the work (§4.1), and other bounds. If the sentence also makes a claim about an actual participant, A.3.4 transformation, description, plan, dated Work occurrence, evidence relation, system-role assignment, capability, mechanism declaration, formal declaration, publication face, or pattern relation, write that claim under its direct pattern and state only the relation to the Method that obtains. When the work was to construct this way, the account also explains how its operations can produce the intended result under those conditions. When two descriptions are at issue, it gives the supported identity judgment or its unresolved premise.

**CC-A3.1-2 (Semantic locality).** State the reusable action, applicability, participant meanings, conditions, intended result, and bounds that distinguish the method. Add an effective reference scheme and local senses only when different meanings would change the identification. Add a claim scope, context slice, selected structure, or model-use relation only when its identity and conditions are established under its applicable pattern, any asserted relation obtains, and changing that object would change the identification or the stated later decision.

**CC-A3.1-3 (Method-description membership and use).** When work, assurance, gate, or audit reliance depends on a method description, name the exact episteme and verify that it meets A.3.2 membership for this Method. If several epistemes are treated as descriptions of the same Method, their `EntityOfConcern` references must resolve to the same A.3.1 identity; compare their claim sets separately for the proposed use.

**CC-A3.1-4 (Assignment-free Method).** A Method may state local system-role-kind admission conditions or capability-fit conditions. These are Method-side admissibility conditions, not deontic obligations by default. Assigning a particular performer or allocating calendar time belongs to the work arrangement.

**CC-A3.1-5 (Runtime-free method).** A dated run is a Work individual under `U.Work`, not a method field. Recover each exact actual performer and its obtaining system-role assignment through A.13; A.15.1 independently grounds the Work, enacted Method, extent, containing System, and every participation or resource relation used by the claim. Add F.6 attribution through that same assignment only when the receiving use expressly represents precise assignment-bound attribution. Telemetry, logs, measurements, evaluations, production, delivery, acceptance, and result records remain separate claims.

**CC-A3.1-6 (Plan-free method).** Work preparation, schedule, go or no-go date, work authorization, and planned work relation belong to `U.WorkPlan`, gate, authority, or commitment patterns.

**CC-A3.1-7 (Mechanism and formal-substrate separation).** A formal substrate, mathematical lens, mechanism declaration, realizer, or control model can constrain or help explain a method only through a relation with stated participants. Use `E.10.ARCH:3.1` to classify that neighboring claim. It does not identify the method until the reusable action, applicability, intended result, and boundary are stated.

**CC-A3.1-8 (Programming-paradigm neutrality).** Imperative, functional, logical, constraint, object-centric event, effect-handler, and hybrid forms remain descriptions or representations until the reusable way and its boundary are stated. When relying on that identification to revise the method, establish which changes you can derive from it and which require further information from the source (§4.5.1).

**CC-A3.1-9 (Graph and representation guard).** A graph path, path slice, query, predicate, table, dashboard, publication face, or pattern relation is not a method or work sequence by layout. Use `C.2.P.DR` when representation wording is overread as imperative action.

**CC-A3.1-10 (Method parts, structures, and Work parts).** Call a candidate a submethod only when its reusable action, preconditions, intended contribution (including anything it must keep available or within limits), boundary, and relation to the whole method are stated. Otherwise keep the step, graph node, description fragment, Work part, episode, component behavior, or telemetry slice under its own pattern. A selected method-side `U.Structure` must have all four A.22 discriminators; layout and list membership establish none of them. Use A.6.3.RT for representation correspondence and C.29 additionally for a mathematical lens.

**CC-A3.1-11 (Practice wording recovery).** For a source word such as *practice*, ask what the sentence lets the reader do: reuse a way, inspect a description, schedule or report Work, allocate a holder, classify a discipline or tradition, cite evidence, or merely quote a label. Choose the corresponding subject pattern when the wording and its established use settle the claim (§4). Otherwise retain an unresolved source cue.

**CC-A3.1-12 (Parameter and variant discipline).** Parameters may be method semantics or content of a `U.MethodDescription`. A `U.WorkPlan` may name planned values only against the declaration that gives those values their meaning. An actual value or participant requires an obtaining direct subject relation or A.6.1 application binding. Required operations and choices, effects, bounds, participant meanings, applicability, and any semantic basis used by the comparison determine variant identity.

**CC-A3.1-13 (Evidence and assurance boundary).** A method or method description does not by itself prove that work happened, that a result is warranted for the claimed use, that a gate is passed, or that action is authorized. Those claims use the relevant evidence, assurance, gate, temporal, authority, work-plan, or work patterns.

### A.3.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Treating executable text as sufficient Method identity. | If the claim concerns the reusable way, state how to perform it and name its participant meanings, applicability, effects, and bounds under A.3.1. When a method-description membership claim is needed, recover the claim-bearing episteme expressed by the executable text and apply A.3.2's membership test. |
| Treating a workflow diagram as the dated Work occurrence. | For a claim about planned work, use A.15.2; for a claimed dated occurrence, use A.15.1 and its occurrence basis. Route the diagram by what it describes; apply A.3.2 when a method-description membership claim is needed. |
| Inferring prescribed action from graph layout. | Use the pattern that defines the represented structure, such as E.18 for a transformation flow, and C.29 for a mathematical representation claim. Apply C.2.P.DR when layout is being made to prescribe action. State any gate passage or authority claim separately under its own rule. |
| Leaving the optimization-model claim unresolved. | Separate any claims about a formal object, a method description, a plan, dated Work and evidence. For the Method, recover how the performer generates or obtains candidates, tests them, compares them and decides when to stop (§5.2). |
| Inferring safe execution solely from protocol approval. | Separate publication-state claim, gate or authorization claim, evidence claim or assurance claim, work plan, and dated work. |
| Using a team's identity in place of method semantics. | Keep admitted Systems, local system-role kinds, classifications, assignments, and capability claims with their direct patterns; keep participant meanings, applicability, conditions, effects, and bounds with the Method. |

### A.3.1:9 - Consequences

* Method-like language becomes reusable across physical, informational, organizational, and mathematical work without privileging software code or ordered instructions.
* Teams can compare descriptions, variants, and implementations without confusing them with dated work.
* Work planning and evidence become more reliable because a method statement separates reusable method semantics from authority, proof, schedule, and performed-work claims.
* First distinguish the claims the source makes (§4). When the way still has to be devised, work back from what the job calls for (§4.1). To revise it, establish which choices the instructions leave open and which grounds for the change they retain (§4.5.1).

#### A.3.1:9.1 - Lowering and local repair conditions

Withdraw a `U.Method` identification based on the text alone when the text cannot answer the ordinary question of which reusable action is meant, for which participant kinds and conditions, to achieve what, with which rules for acting and limits along the way, and where it stops. Also withdraw it when the asserted identity equates the reusable way with a document, repository, diagram, run record, team or authorization merely because it mentions that way; when one value is called both method and mechanism without a governing dual-typing rule; or when graph or table layout is the sole basis for the asserted Method identity.

Keep a source word such as *practice* unresolved when the sentence does not reveal whether it means a reusable way, a description, planned or performed Work, an assignment, a discipline or tradition, evidence, or a quoted label. Do not force one of those meanings merely to complete the form.

Repair locally:

* If the reusable way is recoverable, rewrite its identification with the missing action, applicability, participant meaning, condition, result, or stop.
* If a description, plan, Work occurrence, mechanism, representation, evidence claim, or result has occupied the method position, handle that claim under its subject pattern. State a relation back to the method only if that pattern defines it and the current facts satisfy it; otherwise keep the two objects separate.
* If a relied-on episteme no longer meets A.3.2 membership, or its cited edition, claim set, acceptance relation, semantic basis, or variant condition changed, review that changed basis and the comparisons that used it; do not invalidate every use of the method.

A new method-description edition requires reconsidering Method identity only when it describes a change to a method basis that the comparison relied on. A changed Work fact, measurement, evaluation, production, delivery, acceptance, or evidence result repairs that neighboring claim, not the reusable method by default. Use G.5 or the direct method-family pattern only when the available family or selector no longer separates the needed methods and variants. Poor explanation is a didactic defect to repair; it is not evidence that the method itself changed.

### A.3.1:10 - Rationale

FPF needs `U.Method` because practical work often depends on a way of doing before there is one dated work occurrence, one accepted description, one final implementation, or one verified result. Treating the method as the document, code, mechanism, plan, or run makes reuse brittle: changing the publication looks like changing the method, a run error looks like method invalidation, and a mechanism claim starts authorizing work.

A method claim states the reusable way of doing, participant meanings, applicability, conditions, effects, and bounds. The mechanism episteme declares a law-governed operation family, its subject and range fields, operation algebra, laws, admissibility predicates, and Applicability. A Bridge, realization, evaluation, or evidence-use claim may relate to that episteme without entering its semantic content. The method and mechanism may be linked, but they are not two names for one untyped value.

### A.3.1:11 - SoTA-Echoing

| Source line | Source refs | Contribution and limit | Effect in this pattern |
| --- | --- | --- | --- |
| Constructor-theory and process-theory bridge, with a time treatment | Gogioso, Wang-Mascianica, Waseem, Scandolo, and Coecke, ["Constructor Theory as Process Theory"](https://arxiv.org/abs/2401.05364), EPTCS 397, 2023; Deutsch and Marletto, ["Constructor theory of time"](https://arxiv.org/abs/2505.08692), arXiv v3, revised 2026-06-05. | Use the separation between a transformation specified as possible or impossible and a concrete process that realizes it. The FPF identification extends beyond physical tasks: an FPF method states a reusable way of addressing a declared concern, with generic participant meanings, applicability, conditions, intended effects, and bounds, without asserting an actual A.3.4 transformation. A concrete realizer is connected to a mechanism declaration by a separate realization relation; any actual changed referent and change occurrence belong to A.3.4, and dated enactment belongs to work. The 2023 paper is a formal bridge and the 2026 paper is a later extension, not evidence that constructor theory alone supplies a universal method ontology. | The pattern starts from the method concern and separates method, actual transformation, mechanism, mechanism realization, description, plan, and work. In the manufacturing case, equipment equations and one tool run do not identify the reusable Method or prove an actual change. |
| Scoped effects, handlers, and semantic non-uniqueness | Bosman, van den Berg, Tang, and Schrijvers, ["A Calculus for Scoped Effects & Handlers"](https://arxiv.org/abs/2304.09697), LMCS 20(4), 2024; Matache, Lindley, Moss, Staton, Wu, and Yang, ["Scoped Effects as Parameterized Algebraic Theories"](https://arxiv.org/abs/2402.03103), ESOP 2024 extended version; Kura, ["On Complete Categorical Semantics for Effect Handlers"](https://arxiv.org/abs/2602.03275), 2026 preprint. | Use the separation among operation syntax, handling semantics, scope, resources, equations, and type-and-effect information. Kura's result strengthens the guard: even a sound formal account need not be the only semantic model of the same handling constructs. Use only as a software-derived stress test; these calculi do not define methods in manufacturing, medicine, or organizational work. | The pattern refuses to repair `algorithm`, `program`, `function`, handler syntax, or one semantic model to `U.Method` merely by programming-paradigm label. The proof and optimization cases ask for the bounded way of doing before admitting a method identity. |
| Graph, binding, and persistent-equivalence representations | Tiurin, Barrett, Ghica, and Hu, ["Equivalence Hypergraphs: DPO Rewriting for Monoidal E-Graphs"](https://arxiv.org/abs/2406.15882), revised 2025-05-20; Tiurin, Ghica, and Hu, ["Categorical E-Graphs for Lambda Calculi"](https://arxiv.org/abs/2505.00807), revised 2026-06-25; Merckx et al., ["E-Graphs as a Persistent Compiler Abstraction"](https://arxiv.org/abs/2602.16707), 2026 preprint. | Use the demonstrated distinction between represented equivalence or rewriting structure and an ordered instruction sequence. Binding-aware hierarchical hypergraphs and equivalence state preserved across several intermediate-representation levels show why neither graph layout nor one representation level establishes the semantic method or dated work order. These sources are compiler and formal-representation results, not a general ontology of project methods. | Graph paths, queries, tables, rewrite graphs, and persistent compiler structures remain descriptions or formal lenses until a direct method, method-relation, work, evidence, or gate claim is recovered. The graph-overread case and `C.2.P.DR` exit carry this safeguard. |
| Restrictions on a method | [Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef.html), §§7.1.6 and 8.15.1–2. [ACSL 1.25](https://www.frama-c.com/download/acsl.pdf#page=26), §2.3, semantics of frame conditions. | For an existing field outside the permitted set, Dafny forbids even writing the old value. For a location allocated throughout a call and outside the stated set, the ACSL frame condition compares the final value with the initial one. A loop invariant concerns yet another choice of occasions. These are rules of particular languages. | In §§4.1 and 4.4 trace a restriction to the operation or property it governs and the times covered. A test that compares two values cannot by itself detect every prohibited write. |
| Recovering a rule from a projection | Wang and Kleinberg, [From Graphs to Hypergraphs](https://proceedings.iclr.cc/paper_files/paper/2024/file/e92b8441b702d142435f243806f9ec5a-Paper-Conference.pdf#page=3), ICLR 2024, Theorem 1. Benedikt et al., [Monotone Rewritability and the Analysis of Queries, Views, and Rules](https://proceedings.kr.org/2024/11/kr2024-0011-benedikt-et-al.pdf), KR 2024. | Even complete pair information can lose group membership. In query processing, determination of an answer and the means of expressing a computation over views are separate questions. | §4.5.1 asks which revisions follow from the method in use. §5.4.1 derives what to keep for threshold changes. A developer can support all these changes without recovering every original group. |
| Historical declarative versus imperative programming contrasts | Codd 1970; Kowalski 1979; Selinger et al. 1979; van der Aalst, Pesic, and Schonenberg 2009; Van Roy and Haridi 2004; Deutsch 2013; Deutsch and Marletto 2015. | Historical lineage and comparison cases; these anchors do not establish the current state of their fields. | Treat slogans such as *declarative versus imperative* as recognition cues. Ask what the source phrase names—a reusable way, description, formal object, or dated Work—before assigning an FPF value. |

Review a project's `U.Method` identification when a change in the operation, choice rule, participant meaning, applicability, precondition, intended result, rule for acting or limit during the work, safety bound, effective scheme, selected structure, model-use relation, or work-facing acceptance criterion could make a reader identify a different method or allow a different case. If only a description edition, Work occurrence, transformation, representation, measurement, or evidence relation changed, review that neighboring claim unless the change also alters one of those method bases.

Use G.11 when a later decision depends on the freshness or edition of a cited method description or source. A newer paper, implementation, or run is a reason to inspect the relation that cites it, not automatic evidence of a new method.

### A.3.1:12 - Relations

For constructive work beyond identity, C.39.MF selects the Method question and C.39.RQ derives the criteria for that use. A.3.1.DR recovers documentary contributions; A.3.1.QM qualifies an individual contribution; A.3.1.WT constructs a work trial; A.3.1.CC checks a relied-on claim; A.3.1.FT qualifies transfer; and A.3.1.MV constructs and maintains a semantic variant. Their different results do not replace this identity test.

* **Identity and meaning:** builds on `A.1`, `A.2`, `A.2.1`, `A.2.2`, and `C.2.1`; use `F.17` when a local sense matters and `G.11` when a comparison relies on source or edition currentness.
* **Description, composition, and variation:** coordinates with `A.3.2` for method descriptions, `A.3.3` for dynamics, `B.1.5` for order-sensitive method composition, `B.2` for whole reidentification, and `G.5` for method families and selector outcomes.
* **Work and change:** coordinates with `A.15.2` for plans, `A.15.1` for dated Work, and `A.3.4` only after an actual changed referent and Transformation are independently claimed. Local system-role kinds, assignments, and relations among exact system-role kinds remain under `A.2`, `A.2.1`, and `A.2.7`.
* **Mechanism and representation:** coordinates with `A.6.0` for formal declarations, `A.6.1` and `E.20` for mechanisms, `C.29` for mathematical-lens use, `F.9` for sense Bridges, and `A.1.1` only for an obtaining model-use relation or selected `BoundedModelUseStructure` that changes the method decision.
* **Source-wording exits:** coordinates with `C.20`, `C.36`, and `C.36.P` for discipline and cultural-evolution uses of *practice*; `A.10` for evidence and provenance; and `C.2.P.DR` for representations overread as routes or Work sequences.
* **Informs:** `E.18` and `E.18.1` when flow-structure or P2W wording must keep descriptions, mathematical paths, method claims, and Work claims separate.

### A.3.1:End
