## A.1 - Recognize a Whole with Parts (U.Holon and Admitted Holon Kinds)

> **Type:** Part A architectural ontology pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is explicitly informative

### A.1:0 - Use This When

Use this pattern when a decision depends on whether an entity is a whole with parts, an acting System, or a claim-bearing holon.

Typical moments:

- physical or operational abilities are being attributed to a theory or document merely because it is called a system;
- an episteme is treated as an acting agent that decides, performs work, authorizes, promises, or revises itself;
- a proposed whole needs an account of its constituents and construction;
- a collection is expected to act, but no acting system has been constructively recognized;
- architecture or selected-structure claims need the holon whose structure is being selected.

**Primary EntityOfConcern.** A `U.Entity` candidate whose actual construction may or may not satisfy the constructive recognition criterion for an already admitted holon kind.

**Primary working reader.** A practitioner or modeler who must decide whether part-whole, acting-system, or claim-bearing-holon reasoning is admissible for that entity before relying on neighboring work, architecture, evidence, or publication claims.

**First useful move.** Identify the entity and ask which conclusion the receiving work needs. To recognize an existing whole, test its construction under an already admitted public holon kind using §4.2. A necessary condition that fails, or required conditions that cannot hold together, can settle that test. If the decision requires positive recognition and the available grounds leave it open, identify what prevents reliance. `E.24.UK` governs the separate decision to admit a public U-kind.

When the next decision depends on which System acts, is intended to change, carries a capability, persists, or is being considered or designated as the project system-of-interest, use `A.1.SCR` to find that proposed subject. `A.1.SCR` first checks whether a non-system subject already answers the decision; apply the complete A.1 criterion only while the decision still depends on systemhood.

Once the proposed or observed focus is current, use `A.1.CSD` when the next question is which other Systems may undergo relevant changes and omitting one could change a named decision or investigation. That branch discovers candidate bearers and qualified consequence claims; it does not repeat recognition of the focus or settle causality, evaluation, or choice.

Use `A.1.STM` when the project needs a connected account. Start with the use to create, sustain or end and what the recipients must still be able to do. This can identify a system sought for future use before any candidate exists. For an existing product it can identify the functioning, changes and contributions needed to keep it usable or to withdraw it. Trace what recipients rely on to decide what should continue after withdrawal. Check separately what the parties have agreed to maintain or withdraw. Apply actual-system recognition where a claim relies on an existing holder.


**What goes wrong if missed.** A claim attributes revision Work to a document, gives a theory physical ports, or treats a list as an organization. A lathe that changes a workpiece is treated as its containing whole without an obtaining part-whole relation. An architecture claim lacks the holon whose structure is selected.

**What this buys.** You can start with the same part-whole test across fields, even when the whole you are studying is a theory or a Method. Identify the entity (`U.Entity`) and establish what makes it a whole with parts (`U.Holon`). Attribute action to a `U.System` and claim content to a `U.Episteme`. For a whole Method and its submethods, use `U.Method` under A.3.1. Other admitted holon kinds have their own subject patterns.

**Not this pattern when.**

- If the current question is a selected bounded model-use relation organization, use `A.1.1`.
- If the current question is episteme identity, constitution, or neighboring-relation discipline, use `C.2.1`.
- If the current question is relation vocabulary or component, portion, aspect, and phase discipline, use `A.14`.
- If the current question is constructive part-whole grounding, use `C.13`; use `B.3.5` for Working-Model assurance grounding.
- If the current question is selected structure over a holon, use `A.22`.
- If the current question is architecture of a holon, use `C.30`.
- If the current question is transformation, method, system-role kind or assignment, work, capability, or functioning, use the subject pattern before relying on A.1.

### A.1:1 - Problem Frame

Identifying something lets us refer to it. To reason about its parts, its actions or the claims it carries, we must establish the relevant further conditions. A pump moving water and a team coordinating work illustrate claims about action. A theory can carry claims we wish to examine. All three can be identified.

A.1 separates four questions that are often collapsed:

- **reference:** what can be individuated as `U.Entity`;
- **part-whole treatment:** which candidates satisfy the constructive recognition criterion for `U.Holon` or another already admitted public holon kind;
- **acting eligibility:** which recognized holons also satisfy the kind-specific criterion for the already admitted `U.System` kind;
- **claim-bearing knowledge:** which recognized holons also satisfy the kind-specific criterion for the already admitted `U.Episteme` kind.

Entity identity and world-side holon recognition have a context-independent base. Claim scope, effective reference scheme, and selected model-use structure can qualify an assertion or use, but none identifies the candidate, makes the constructive criterion true, or admits a public U-kind.

Other admitted holon kinds are not created by title, by filling one locally named slot, or by ordinary-language label. They remain governed by their direct patterns. Current accepted examples include `U.Method` under `A.3.1`, `U.Work` under `A.15.1`, and `U.Discipline` under `C.20`. `BoundedModelUseStructure` under `A.1.1` is `U.Structure`, not a holon kind.

### A.1:2 - Problem

Without A.1:

1. **System-bias spreads.** Physical and operational assumptions are projected onto epistemes, descriptions, theories, documents, dashboards, and source records.
2. **Epistemes become agents.** A document, model, theory, pattern, or report is said to know, decide, promise, authorize, perform work, or revise itself.
3. **Collections become collectives by wording.** A collection is treated as an acting whole without establishing its constituent relations, assembly and acting eligibility.
4. **Transformation becomes containment.** A system that changes another holon is treated as the larger whole containing it, or as standing in a part-whole relation to it, merely from that interaction.
5. **Architecture loses its grounding holon.** A structure, view, graph, diagram, or architecture claim floats free of the holon whose selected structure is under concern.
6. **Slot filling creates false kinds.** A system, episteme, holon, relation occurrence, or other value is given a new intrinsic kind merely because it fills one slot of a system-role assignment, evidence, publication, description, or another direct relation.

### A.1:3 - Forces

| Force | Tension |
| --- | --- |
| Universal root vs domain comfort | Terms such as system, model, product, team, document, program and discipline are familiar within a field. A starting point for use across fields must leave open which of their assumptions apply. |
| Identity vs composition | You can identify an entity before you know whether it has parts or belongs to a larger whole. |
| Acting vs claim-bearing | Systems can be classified by local system-role kinds, perform Work, and participate in separately governed system-role-assignment, Method-enactment, plan-use, publication, citation, comparison, or reliance relations. Changed claim content identifies another episteme under C.2.1. |
| Open-world modeling vs premature completion | A holon slot can be relevant even when not yet filled; omission means "not current or not recovered", not absence in the world. |
| Collection usefulness vs collective agency | Collections can have characteristics of the whole without being acting systems. |
| Architecture usefulness vs math-lens drift | Graphs, algebras, matrices, and embeddings can describe structures; they do not become the structure or holon by spelling. |

### A.1:4 - Solution

Use A.1 to distinguish a referenceable entity from a candidate that satisfies the constructive holon criterion under an already admitted public holon kind.

```text
U.Entity
  U.Holon
    U.System
    U.Episteme
    U.Method           only under A.3.1 and direct method-composition patterns
    U.Work             only under A.15.1
    U.Discipline       only under C.20
named C.3 U.Kind   only when the admission predicate defined in the subject pattern is satisfied
```

This is not a classical taxonomic ladder. `E.24.UK` is the pattern for public U-kind admission; A.1 is the pattern for recognition of candidates under the admitted holon kinds and the kind-specific patterns shown above. A selected `U.Structure`, including `BoundedModelUseStructure`, remains dependent relation organization rather than a holon kind.

#### A.1:4.1 - U.Entity

`U.Entity` is anything that can be individuated and referenced. It carries no part-whole, acting, claim-bearing, model-use, or architecture assumption by itself.

When observations may concern the same continuing entity and the next use depends on that identification, use A.1.RI. It constructs and compares connections under the entity's continuation criterion and the applicable subject and observation rules. An adequate available identification can be used directly.

Use `U.Entity` when the current move only needs to point to something. What, if anything, must you establish about its constitution for the next move ([§5.5](02-a-1---recognize-a-whole-with-parts.md#a155---stop-before-a-whole-is-constructed))?

Do not apply holon aggregation, part-whole grounding, acting-system roles, or architecture claims to a bare `U.Entity` unless its actual construction satisfies the A.1 criterion for `U.Holon` or a kind-specific criterion for another already admitted public holon kind.

#### A.1:4.2 - U.Holon And Context-Independent Recognition

`U.Holon` is the broad part-whole EntityOfConcern: a `U.Entity` whose actual construction supports treatment as a whole with parts and as a possible part of a larger whole.

Keep ontology admission and candidate recognition separate. Use `E.24.UK` for the one-time FPF decision that admits `U.Holon` and every other public holon kind. A.1 is the pattern for the constructive criterion by which a candidate is recognized under an already admitted kind. `C.3.2` supplies three-valued discipline only for project-local kind membership; it does not own recognition under an admitted public holon kind. Candidate classification is a judgment about that entity; it is not a direct relation to a pattern edition, criterion episteme, evaluator, evidence set, or status value.

To establish positive recognition, recover the following six constructive components for the same candidate.

1. **Candidate.** Identify one `U.Entity` under its direct identity rule.
2. **Constituents.** Identify the entities claimed to constitute this candidate. Nearby entities, members of a set, sampled points, and arbitrary slices are not constituents by inclusion or wording.
3. **Constructive part relations and assembly.** Recover the obtaining part-relation occurrences under their direct patterns and the assembly by which those constituents compose this candidate. A list, diagram, or shared boundary does not establish those relations.
4. **Reidentification rule.** State the rule that distinguishes this whole and says which constituent, relation, boundary, or phase changes preserve or end its identity. Try two constructions that give the same result. Which differences in origin, connections or subsequent history would count under that rule? Follow the candidate through the changes. If the rule gives only a sufficient test for continuity, failure of that test leaves identity open ([A.1.RI §4](03-a-1-ri---reidentifying-an-object-across-observations.md#a1ri4---solution)).
5. **Composition-grounded characteristic of the whole.** Trace how the parts fit together under the construction rule for this kind of whole (§§4.2.1–4.3). What can the system do, the combined claims explain or the method achieve by bringing these contributions together? Where possible, keep the parts and vary how they fit. Alternatively, work out what each part could supply alone. Recover at least one characteristic whose value or state is produced or sustained by the composition and is not attributable to one constituent alone.
6. **Possible participation in a larger constructive assembly.** Establish what belongs to the candidate, which characteristics and connections the proposed larger assembly requires, and what preserves the candidate’s identity. Check any interface the construction rule requires. Those facts must satisfy the applicability and compatibility conditions of at least one governed larger-assembly construction method or rule under which an admissible construction would include this candidate as a constituent while preserving its identity. An episteme may describe that method or state that rule and its conditions.

Name the already admitted holon kind and its direct kind-specific pattern separately from those six components. The candidate satisfies the A.1 criterion when all six world-side components hold and any kind-specific condition is satisfied; it fails when a required component or condition does not hold. Satisfaction or failure does not vary with current evidence availability or evaluator access. Replacing a constituent or part-relation occurrence preserves the same holon only when the reidentification rule admits that change. An unassembled collection fails even when a project card calls it a holon.

Dated classification work belongs to `A.15.1`. When a reusable typed recognition-evaluation operation is current, `A.6.1` governs its declared arguments and result plus the actual application bindings. The evaluation returns `true` when its governed inputs determine satisfaction, `false` when they determine failure, and `unknown` when missing evidence or an unavailable dependency prevents either determination. `unknown` is an evaluation result, not a third candidate state: the same candidate can satisfy or fail the criterion while the current evaluation remains unable to determine which.

Check first that the observations and background constraints admit at least one account of the candidate. If they conflict, resolve or report the conflict before drawing a conclusion from them. On each remaining account test **all** the conditions together. Can you establish the classification on every account, rule it out on every account or still get both answers? You can sometimes rule it out without identifying a single condition that fails throughout.

When another use must inspect or cite the judgment, identify a C.2.1 classification assertion or evaluation result about the candidate. State the kind, criterion, evaluation frame, judgment and grounds. For `unknown`, give the unresolved difference and its effect on the decision.

The agent responsible for the next decision can rely on the judgment, decline to rely on it, defer the decision or reopen the question. Evidence and assurance relations support or warrant assertion claim content. Use G.11 to test whether the selected assertion edition is current. `B.2` addresses the different question whether the existing whole is no longer the right EntityOfConcern for a receiving use. A.1 recognition alone does not establish a B.2 whole-reidentification claim or select B.2.

Return the judgment to the original decision. If the project relies on this entity being a system, the recipient can withhold reliance while membership remains open. [A.1.STM §4.1](07-a-1-stm---connect-project-reasoning.md#a1stm41---establish-the-project-system-of-interest-its-use-and-the-participants-agreement) takes up the project question.

**Historical read path.** Older FPF writing may use `super-holon`. Under `F.13`, recover what the writer meant by it, retaining the alternatives the passage leaves open. If they meant a larger system containing `S`, test that part-whole claim separately. Interaction, change, control, teaching, measurement or repair alone does not establish it. Current FPF does not use that historical expression as a head. `Environment` means the external referents and crossing relations made relevant by a stated system delimitation and use; a medium is named as such only when that medium is the subject. Neither denotes a generic `Context` or identifies a containing whole. A containing-system claim names the larger system and the obtaining part-whole relation.

##### A.1:4.2.1 - How do I find the whole?

*Where does the result come from? → What has to work together? → Which contributors belong to this whole? → What could change while it remains the same whole? → Where could the whole itself serve as a part?*

**From a result to its possible sources.** Where would a change affect what the recipient can do or explain? Work back from there to the interaction, operation or inference that supplies the result. What could prevent it? Look for what overcomes that difficulty and for other ways to do so. Keep together the contributions each way needs ([B.1 §4.4](../08-part-b---trans-disciplinary-reasoning-cluster/01-b-1---holon-aggregation-and-part-whole-construction.md#b144---use-mathematical-and-other-representations)).

**Does the source belong?** Try supplying the same contribution from outside the proposed whole. What connection or event would distinguish that exchange from incorporating the source itself? Apply the construction rule for this kind of whole. Look for a connection or event the rule requires for inclusion and find out whether it occurred or holds. Compare the arrangements that fit the result and the other facts. If none fits, revisit the premises. Once you have established that at least one fits, check what they have in common. If the rule puts the source inside in every one, it belongs. If it puts the source outside in every one, it does not. To show that the facts leave the question open, find two arrangements that fit them, one with the source as a part and one without. For a Method, its construction can admit an alternative submethod no one has used yet. To count work as part of a particular performance, establish how the actions combined to make up that performance ([§4.3](02-a-1---recognize-a-whole-with-parts.md#a143---admitted-holon-kinds), [B.1.5 §4.1](../08-part-b---trans-disciplinary-reasoning-cluster/06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition), [B.1.5.EW §4.2](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew42---recover-an-encompassing-performance)). Even an indispensable input can come from separate work.

**From this whole to a larger one.** Look at the candidate’s construction or at how it is used. What could it supply to other parts or require of them? For an existing connection, follow it to the other contributors. What could they form together? To propose a larger whole, look for a design or rule of composition that calls for a part with those properties. [Searching for a use](../09-part-c---kernel-extension-specifications/128-c-40-nu---search-neighboring-uses-and-means.md#c40nu42---search-from-more-than-one-direction-when-it-can-change-the-answer) can suggest where to look. A source can also supply its contribution from outside. Under what rule would the larger whole incorporate the candidate itself? Work back from that rule to what the candidate and the other parts must allow. Follow the proposed assembly forward. Do those conditions hold together, and does this very candidate survive as a part? If the construction calls for a substitute, ask which condition forced the substitution and look for another way to meet it.

One admissible construction establishes possibility for condition 6. When an attempt fails, rule out just the constructions that fail for that reason. To exclude participation, account for every admissible way of assembling the larger whole, including other possible wholes. One missing condition can settle this if every construction requires it. If several cases still fit the facts, each may admit its own construction. That can settle condition 6 even when the choice of construction is open. To commit in advance, find one that works across those cases or a way to learn enough and adapt in time. To claim actual inclusion, establish which part relation holds ([§5.1](02-a-1---recognize-a-whole-with-parts.md#a151---pump-as-acting-system)).

#### A.1:4.3 - Admitted Holon Kinds

**Which relation must you establish?** Start with the whole whose composition matters. To go up one scale, take that whole as the proposed part and apply the construction rule of the *receiving* whole. Which conditions would incorporate this very part? Check its continued identity under its own rule ([§4.2.1](02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole)). When you repeat the step, trace the part in the larger assembly back to the whole you just identified. Could a different item of the same kind have taken its place? Match the features, connections or history that identify it under its own rule. If a part of the first whole must itself count as a part of the larger one, check whether the rules let you combine the two relations to reach that conclusion. The admitted kinds give different places to look.

- `U.System` is a physically embodied acting holon. Establish which connections integrate the candidate component into the system’s organization. For a system entering a larger one, can it make the required connections and continue as the same operating unit under the changes its rule allows ([§5.1](02-a-1---recognize-a-whole-with-parts.md#a151---pump-as-acting-system), [C.13 §4.1](../09-part-c---kernel-extension-specifications/26-c-13-constructional-mereology.md#c1341---solution-sketch))?
- `U.Episteme` is a non-agentive claim-bearing holon. Recover the semantic parts and how their combination sustains what the whole asserts or explains. For inclusion in a wider argument, establish how the argument incorporates that content. Does it preserve the claims, EntityOfConcern and effective ReferenceScheme that identify this episteme under C.2.1? Establish constitution, empirical grounding and edition separately ([§5.2](02-a-1---recognize-a-whole-with-parts.md#a152---scientific-theory-as-episteme-holon)).
- `U.Work` is a dated 4D occurrence holon under A.15.1. For an operational part, identify both performances. What governed the choice, execution and correction of the proposed contribution? Did the participants carry out a step of this very job or supply it with a result of separate work? Timing and use of the result alone leave both open ([§5.1](02-a-1---recognize-a-whole-with-parts.md#a151---pump-as-acting-system), [A.15.1 §4.1a](../07-cluster-a-v---constitutional-principles-of-the-kernel/16-a-15-1---u-work-dated-performed-work-occurrence.md#a15141a---direct-work-relations-used-by-this-pattern)).
- `U.Discipline` is a field-level practice-and-knowledge holon. Follow knowledge into the practices it guides and findings from practice back into the evaluation of that knowledge. If a wider field draws on the result, does its own assembly incorporate the continuing discipline with that coupling? Test the contribution and the interval over which the connection holds ([C.20 §4.2](../09-part-c---kernel-extension-specifications/39-c-20---composition-of-u-discipline.md#c2042---direct-disciplinepartofrelation), [§5.1 there](../09-part-c---kernel-extension-specifications/39-c-20---composition-of-u-discipline.md#c2051---safety-engineering-as-a-positive-construction)).
- `U.Method` is defined in A.3.1. Which operation does the encompassing Method require or admit as an alternative for a required contribution? Establish how its result or effect enters the reusable action under that rule ([B.1.5 §4.1](../08-part-b---trans-disciplinary-reasoning-cluster/06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition)). The rule can establish inclusion before any performance ([§5.1](02-a-1---recognize-a-whole-with-parts.md#a151---pump-as-acting-system)).

A project-local holon classification names its concrete C.3 `U.Kind`, the A.1 criterion, any kind-specific criterion, and the direct patterns for the construction facts it uses. A proposed public `U.*` holon kind first passes `E.24.UK` and gains one subject pattern. Before relying on a claim that depends on the candidate being a holon, recover its candidate-side criterion.

To recognize a candidate as a holon, establish the six components in A.1:4.2 and any conditions for the kind you claim. A name, evidence of action or a B.2 finding alone cannot establish holonhood. Identify the participating entities and their boundaries. Establish which are constituents, how they form this whole and what preserves its identity. Test the resulting characteristic of the whole and compatibility with a larger assembly. What you can establish depends on the evidence available to you. What constitutes the whole can remain the same as that evidence changes. Relations may arrange, constrain, assign, qualify, or describe constituents; those relations do not become constituents by that fact.

`U.Method` and a local system-role kind are not decided by whether they act. `U.Episteme` already shows that a non-agentive object can be a holon. `U.Method` is a non-agentive holon kind: submethods can compose into whole methods with their own preconditions, effects, invariants, interfaces, constraints, and assurance hooks, and a whole method can participate in a larger method. A step label or step description is not a method part by label: first recover a `U.Method` submethod rather than a method-description node, order relation, work-plan item, or work occurrence.

A local system-role kind is instead a local `U.Kind` whose candidates are `U.System` values; it is neither a public root U-kind nor a holon kind by kind identity. C.3 recovers it through the candidate domain, operative condition for a stable, assignable, work-facing contribution, intended member/non-member boundary, and continuity rule. A practice or source reference only locates or prompts comparison of the definition; the current `KindSignature` states the candidate-side condition against direct features of the system. Assignment may be one criterion only when that signature says so; assignment alone does not confer family-wide membership.

The assignment occurrence, assignment state, capability, responsibility, permission, commitment, obligation, method participation, and `SystemRoleKindRelationStructure` remain neighboring objects or relations rather than parts of the kind.

#### A.1:4.4 - U.System

`U.System` is a physically embodied acting holon kind. It can participate in system-role assignments, capability relations, method enactment, mechanism realization, work occurrences, transformations, functioning relations, and responsibility-bearing claims when their direct patterns make those claims current.

Its kind-specific condition is acting eligibility: the recognized whole is physically embodied and has an organization of constituents and interactions through which it can causally participate in work or transformation while preserving its identity. Physical embodiment can be distributed across agents, devices and connections; a running software System has an execution substrate. The whole's reidentification rule determines which changes of its constituents preserve it. Capability evidence or actual participation can support a classification assertion; a `U.SystemRoleAssignment`, work occurrence, or capability relation does not create the system by participation alone.

Keep those relations separate:

- Use `A.2.1` to state the `U.SystemRoleAssignment` occurrence whose `HolderSystemSlot` is filled by the system.
- `A.2.2` governs capability claims about that system.
- `A.3.1`, `A.3.2`, and the mechanism family govern method, method description, and mechanism realization.
- `A.15.1` governs independently admitted performed Work; recover its actual performer's agency basis through A.13, and use F.6 only when precise assignment-bound attribution is needed.
- `A.3.4` governs the bounded transformation; the direct subject-relation pattern defines or constrains the system's participation in it.
- Functioning, evidence, assurance, temporal, and dynamics claims remain with their direct patterns.

A.1 introduces no omnibus participation relation over references to all those occurrences. Listing them together in a worked case creates no additional world-side relation. If the selected organization among several direct relations changes an engineering decision, select that organization as `U.Structure` under A.22 and keep every constituent occurrence under its direct identity. Claim scope, effective reference scheme, and optional model-use structure qualify each dependent assertion only where its direct pattern makes them current.

#### A.1:4.5 - U.Episteme

`U.Episteme` is a claim-bearing, non-agentive holon kind. Acting systems can use, cite, publish, represent, structure, compare, interpret, or rely on it through separately governed relations. Work may yield another edition, but changed claim content identifies another episteme under C.2.1 rather than an in-place transformation of the same one.

Use `C.2.1` for episteme identity, `EpistemeConstitutionRelation`, and the direct empirical-grounding and edition relations declared there. Use the neighboring direct patterns for viewpoint, view, claim scope, bounded model use, evidence, publication, source use, carrier, and representation. A.1 only says that an episteme can be treated as a holon when part-whole treatment of the claim-bearing object is current.

A system may decide, approve, perform work, promise, revise, authorize, or bear responsibility through separately governed relations and Work. Classification by a local system-role kind or an assignment to it supplies none of those acts, permissions, commitments, or responsibilities by itself.

#### A.1:4.6 - Recover Holon Delimitation And Boundary Crossing

Start with the whole and the contribution in question. Under the construction rule for that kind of whole, what would make the contributor a part of it (§§4.2.1–4.3)? Look for the connection that rule requires. If you start from a line on a drawing, check the key or drawing convention. Does it mark which items belong together, a passage between them or simply the extent of the view? For a proposal, trace the connections the design provides for. For an existing whole, check how the contributions actually fit together. For installed equipment, the assembly itself or its installation history can help distinguish a constituent from an outside supply or an item shown alongside. Leave unresolved any distinction the evidence cannot settle. When a claim concerns where a holon is delimited, recover the delimitation relation, criterion, or selected structure supplied by the direct holon, mereology, architecture, or domain pattern. Do not force an identity rule, collection-belonging relation, environment relation, selected structure, and boundary condition into one universal relation signature. Those objects have different kinds and predicates.

When one direct relation crosses that delimitation, keep the direct relation occurrence under its own pattern. State the delimited holon, the direct crossing relation, direction, fit, loss, scope, and qualification window that are current for that use. When the claim also needs a semantic correspondence or difference between two F.17 local senses from different semantic contexts, use F.9 for that Bridge question. A crossing classification does not replace the signal, control, measurement, transformation, source-use, publication-use, evidence-use, coupling, or other direct relation occurrence.

Do not call every boundary an interface. Use interface language only when a governing signature, module, architecture, port, or interface pattern makes interface meaning current.

External holon vocabularies do not admit FPF kinds or establish candidate holonhood by label. Recover the current FPF claim first. Acting-agent and organization claims test the `U.System` criterion; data, document, and projected-content claims usually use `U.Episteme`, publication, source-use, evidence, or description rules; process-holon wording uses work, method, work-plan, or transformation rules; portal or traversal wording uses an access, crossing, policy, or evidence relation. A candidate-side holon or system claim passes only when the A.1 criterion is satisfied.

A Markov blanket is not a holon boundary by name. First recover whether the source names accepted local Markov dynamics, a mathematical or probabilistic lens, a holon-delimitation claim, a physical interface module or component, a functional element, a boundary description, or an agency-threshold claim. For a statistical separation, identify the variables and the joint distribution under consideration. Check conditional independence under that model (A.6 §4.2, C.29 §4.2b). For an application, establish what each variable represents and how its values were or could be obtained. To test a proposed physical boundary, check the actual connections separately (§4.2.1). Apply the rule that defines or tests the recovered claim. The candidate is a holon under A.1 only when its constructive criterion is satisfied; the neighboring delimitation claim does not establish holonhood.

#### A.1:4.7 - Collections, Collection-As-Whole, And Acting Collectives

A collection becomes a recognized `U.System` only when it satisfies the constructive and acting-eligibility conditions below.

Start with the claim needed by the task. Use the collection's own rule and A.14 for membership; the complete six-part A.1 test for a possible holon; and the additional acting-eligibility condition for a collective System. Use C.13 for a construction account of already established belonging, C.16 for a characteristic of the whole, and B.3.5 only for a named assurance use. B.2 addresses the separate whole-reidentification question.

An acting collective must satisfy all six A.1 components, be physically embodied, and have an organization of constituents and interactions through which it can causally participate in work or transformation while preserving its identity. Assignment, capability, method and performed-Work claims require their own bases under the direct patterns in section 4.4. If only collection membership is established, state that collection claim; if missing evidence prevents a requested System classification, the evaluation result is `unknown` under section 4.2.

#### A.1:4.8 - Constructional Grounding

A.1 governs constructive holon recognition. Part-relation patterns govern part relations; C.13 governs constructional grounding; E.24.UK governs public-kind admission.

Use A.14 and the direct relation patterns to identify collection belonging and any independently obtaining component, portion, aspect, phase, constituent, or other constructive part relation. Use C.13 to report how already grounded facts form a collection, assemble the candidate, or distinguish an aspect. If a C.13 trace is materialized, it is a C.2.1 episteme about that construction. Use B.3.5 only when a named assurance use elects its profile.

Systems, epistemes, methods, dated work occurrences, and disciplines are admitted holon kinds under their direct patterns. C.13 may describe their construction only after those patterns identify the parts and whole-forming relations for the candidate. A selected `U.Structure`, including `BoundedModelUseStructure`, organizes already identified relations for a use; selecting or drawing that structure does not establish constructive part-whole relations or that its constituents form a holon; it supplies neither acting eligibility nor a B.2 whole-reidentification result.

The criterion excludes unrestricted composition. A set of nearby objects, graph, diagram, system-role-kind or assignment bundle, method algebra, work breakdown, or source table does not become a holon merely because it can be listed or represented as a whole. Several independently identified transformations likewise do not become parts of one composite transformation from shared timing, a changed referent, a method or work decomposition, or a C.13 trace. When the work requires positive transformation composition or transformation holonhood and no direct composition pattern supplies the candidate whole, constituents, contribution, compatibility, and reidentification rule, retain the blocker and stop before A.1 classification.

#### A.1:4.9 - Slot Filling Does Not Create A Kind

A system that fills `HolderSystemSlot` of a `U.SystemRoleAssignment` occurrence remains a system. An episteme that participates as the EntityOfConcern in an `EpistemeConstitutionRelation` remains an episteme. A system can participate in a transformation through a governed direct relation without thereby becoming a part of the changed holon or the larger whole containing it. A holon that participates as the EntityOfConcern of a structure-description episteme remains that holon rather than becoming the description.

The SlotSpec belongs to the direct relation declaration. Its SlotKind names the local participant slot; its ValueKind constrains admissible fillers. Filling that slot establishes neither a new intrinsic kind for the filler nor a new relation occurrence unless the direct obtaining predicate and identity rule are also satisfied. Use the subject pattern before introducing any durable kind name.

### A.1:5 - Archetypal Grounding (Worked Cases)

#### A.1:5.1 - Pump As Acting System

Does the installed pump qualify as a `U.System`? Start with what the candidate can do as one continuing assembly. To explain that response, look for the parts and connections that produce it. To check that the pump can itself serve as a constituent, look for a larger assembly with an installation rule it can actually meet. In this illustrative case the construction and operating facts are:

- Pump #37 is the assembly initially built from casing C37, impeller I37, seal S37, motor M37, inlet flange FI37, and outlet flange FO37. Each is a physical component of that pump under A.14 `ComponentOf`.
- C37 encloses I37; M37 is bolted to C37 and its shaft is coupled to I37; S37 seals the shaft entry; FI37 and FO37 are fastened to C37 and open into its water passage. These obtaining fastening, enclosure, coupling, sealing, and connection relations assemble the named components as one pump.
- The case's installed-assembly reidentification rule preserves Pump #37 through shutdown, temporary disassembly, and replacement of S37 by S38 with the same mating geometry and operating limits, provided C37 is retained and the assembly and its inlet/outlet boundaries are restored before return to service. Replacing C37 or permanently dismantling the assembly ends Pump #37 under this rule.
- With water at 20 °C and a 400 V, 50 Hz supply, this assembly sustains a flow of 10 m³/h against a pressure rise of 200 kPa. The coupled motor, impeller, casing, and sealed passage produce that whole-pump response; no one component supplies it alone.
- `U.System` is already an admitted public U-kind in FPF; `E.24.UK` governs admission of public U-kinds. The pump's physical organization can cause the stated water-moving change while retaining its identity, supplying the kind-specific acting-eligibility condition.

For the larger-assembly test, `CW-Install-1` is the case's governed plant-installation rule. It integrates the intact pump as the replaceable circulation unit of CoolingLoop-2: bolt its feet to the loop support, connect FI37 to the loop's return port and FO37 to its supply port, and connect M37 to the electrical supply. Compare its applicability conditions with the remaining case facts:

| CW-Install-1 condition | Pump #37 fact |
| --- | --- |
| Each water port must mate with a 50 mm bore flange having four 12 mm bolt holes on a 90 mm bolt circle. | FI37 and FO37 each have that bore and hole geometry. |
| The support accepts four mounting holes on a 120 × 180 mm rectangle and a pump mass of at most 40 kg. | The pump's feet have that hole pattern; the intact pump has a mass of 35 kg. |
| With the available 400 V, 50 Hz supply and water at 20 °C, the pump must sustain at least 8 m³/h against a pressure rise of 200 kPa. | The stated whole-pump response is 10 m³/h at that pressure rise under those conditions. |
| Installation must retain the casing, internal assembly, and pump-side inlet/outlet boundaries. | The rule uses the existing mounting holes and flanges; it changes only the external attachments, preserving Pump #37 under the stated reidentification rule. |

These facts supply one larger-assembly witness: CW-Install-1's conditions are satisfied and its construction preserves the pump as a constituent. Together with the identified candidate, components, assembly, reidentification rule, response of the whole, and acting eligibility, they establish the A.1 criterion for this illustrative `U.System` case. A classification evaluation given these inputs returns `true`; a separate C.2.1 assertion may state that result.

Withhold the mass. If no other input settles compatibility and the facts still admit both answers about compatibility with any larger assembly, evaluation returns `unknown`. The pump has not changed. Now suppose only two configurations remain possible, one weighing 35 kg and the other 45 kg. Both available supports fit the known mounting pattern. One works only for loads of 30–40 kg and the other only for 40–50 kg. Both matched installations meet all remaining conditions. We can establish condition 6 before weighing the pump. To guarantee a fit when ordering just one of these two supports, we must tell which configuration we have before committing to the order ([§4.2.1](02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole)).

Compare two repairs that restore exactly the same flow. Replacing S37 by the specified S38 preserves Pump #37 through the admitted maintenance phase. Replacing C37 ends its identity under this rule. The flow reading cannot settle which pump returned to service ([§4.2](02-a-1---recognize-a-whole-with-parts.md#a142---uholon-and-context-independent-recognition)).

If the intact candidate instead has a mass of 45 kg, CW-Install-1 cannot supply the sixth component because its support limit is 40 kg. A coupling, load-envelope, or boundary-interface violation likewise defeats that installation rule even when the drawing and rule-description episteme are current. Failure of this one rule does not settle the existential larger-assembly condition: the candidate fails that component only if none of the governed larger-assembly constructions has conditions satisfied by its actual facts. Evaluation returns `false` when its inputs determine that failure, and `unknown` when the searched methods or available facts do not settle it. Renaming or republishing the cited criterion pattern does not change Pump #37 or those facts; any change to the episteme's designation, edition, or currentness remains separately governed.

Separate direct relations then state that Pump #37 fills the holder-system slot of its cooling-water circulation `U.SystemRoleAssignment`, has a flow-rate capability envelope, and participates in the water-moving transformation.

A separate inspection account may identify `WO-1842 : U.Work`, but the cooling-water assignment does not make Pump #37 its performer: the inspector System must have its own A.13 core, the Work must be independently admitted under A.15.1, and F.6 is added only if that account needs precise assignment-bound attribution through the inspector's same obtaining assignment. Pump #37 remains the inspected or participating subject unless another direct performer basis establishes otherwise.

**Does the overhaul include inspecting the seal?** Suppose the overhaul Method requires the seal-inspection Method and uses its finding to decide whether to replace S37. This makes inspection a submethod under [§4.3](02-a-1---recognize-a-whole-with-parts.md#a143---admitted-holon-kinds). The crew opened the pump and called the inspector for that step. Under the overhaul procedure the inspector examined S37, repeated a doubtful reading at the crew’s request and gave the finding the crew used. The inspection made up the seal check in this overhaul. The same finding could have come from a separate job running at the same time. Now change the procedure. It calls only for consulting an existing inspection report. The crew reads yesterday’s finding and makes the same replacement. Consulting the report now belongs to the procedure. If yesterday’s inspection was a separate job, it remains separate even when the crew could not have decided without its result ([B.1.5.EW §4.2](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew42---recover-an-encompassing-performance)).

No omnibus participation or candidate-classification relation is added. The pump can have selected structures; its maintenance model may participate in a separately selected `BoundedModelUseStructure`, but that structure neither identifies the pump nor makes it a holon.

#### A.1:5.2 - Scientific Theory As Episteme Holon

This schematic illustration concerns Newtonian gravitation in one selected edition, first identified as a C.2.1 `U.Episteme` candidate. Its actual claim-bearing constitution can satisfy the A.1 criterion for the already admitted `U.Episteme` kind when the following facts obtain:

- law, definition, derivation, diagram, exercise, and evidence-relation epistemes are the candidate constituents. For instance, the law for two point masses, together with the meanings of mass and separation, lets the reader derive that doubling their centre-to-centre distance at fixed masses reduces the force to one quarter;
- claim-composition and episteme part relations organize those constituents as one governed claim-bearing whole;
- C.2.1 identifies this theory episteme by its claim content, EntityOfConcern, and effective ReferenceScheme; a change to any of these identifies another episteme. Historical continuation between the earlier and later epistemes requires a separate `EpistemeEditionRelation` under an applicable edition-continuity rule;
- inferential and explanatory characteristics arise from the organized claim-bearing whole rather than from one constituent;
- its claims, their inferential connections, its effective reference scheme, applicability conditions and identity-preservation conditions satisfy the applicability and compatibility conditions of at least one governed method for composing it as a constituent of a larger explanatory or educational episteme;
- `U.Episteme` is already an admitted public U-kind in FPF; `E.24.UK` governs admission of public U-kinds, while C.2.1 supplies the kind-specific constitution condition.

For a theory, supply the constituent identities and an independently obtaining direct episteme-part or claim-composition predicate before drawing the recognition conclusion (C.13:5.3). A textbook publication can make this edition available, but the publication form and the episteme that describes the composition method do not create the theory's compatibility or holonhood. Classification work may evaluate the criterion and a separate C.2.1 assertion may state the result; evidence, warrant, edition currentness, receiving reliance, and any B.2 whole-reidentification question remain separately governed.

A system under a `U.SystemRoleAssignment` may explain, publish, compare or use this episteme. Use the applicable Work and relation patterns to establish each act separately from the assignment. If a revision changes the claim content, identify the resulting episteme under C.2.1 and test any edition relation separately. Reprinting the same claims with the same meaning on different pages can leave the theory intact.

**What entered the larger account?** A table can give just the ratio ¼. A worked explanation can include the entire argument for that ratio. Suppose the selected edition also specifies how to combine the pulls of several bodies. The argument about two masses can leave that claim out. Can we recover that rule and its conditions from the part included in the larger account? Compare [the entire set of claims and their connections](../09-part-c---kernel-extension-specifications/02-c-2-1---u-episteme-constitution-empirical-grounding-and-edit.md#c21411---obtain-the-content-recover-its-interpretation-and-compare-a-change). Suppose a wider explanation of mechanics uses this complete treatment as its account of gravitation. Within that account the claims, their subject and the way the terms refer to that subject all remain the same. If the rule for composing the wider explanation makes that account a constituent, the selected theory enters intact. Apply [§4.2.1](02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole) separately to the argument and to the theory.

#### A.1:5.3 - Fleet As Collection Or Acting Collective

A fleet register supports the claim that a vehicle belongs to the fleet only under its registration rule. In the register-only case the fleet is not thereby established as a holon: no vehicle-to-whole assembly or composition-grounded characteristic is claimed. Fleet availability is a separate collection characteristic. A fleet-coordination organization that coordinates vehicles, drivers, rules, and Work can be an acting collective `U.System` only after all six A.1 components, including its constructive relations and assembly, have been recovered.

If a source says "the fleet responded", determine whether it reports actions of individual vehicles, Work by the fleet-coordination System, or a collection-level characteristic; identify the actual performers when Work is claimed.

#### A.1:5.4 - Lathe Changing A Workpiece

A machinist uses a lathe to turn a bushing from 32 to 30 mm outside diameter. Both measurements refer to the same workpiece. The cut changes its outer surface. When the machinist removes the bushing, the lathe stays in the workshop. Using the lathe to cut the bushing establishes no part-whole relation between them.

Use `A.3.4` to identify the bounded transformation from the changed referent, extent, boundary conditions, actual change facts and continuity rule. To connect this cut to the change in diameter, establish when the tool engaged this workpiece and what material it removed (A.12 §5.3). A feed command alone cannot establish contact.

Who chose the feed? A machinist could have set it or used a program in which someone else had selected it. Trace the setting used for this cut back to whoever had and exercised that choice (A.15 §4). The finished diameter alone cannot tell you who chose the feed. If you also attribute Work to the lathe, establish its assignment and performance separately (A.13, A.15.1). Use A.14 and C.13 for any independent claim about how parts form a whole.

#### A.1:5.5 - Stop Before A Whole Is Constructed

For [§4.1](02-a-1---recognize-a-whole-with-parts.md#a141---uentity) the workshop can already point to the pallet, a component number, a batch, a reading, a clause in the purchase order, the order itself or a claim about delivery. A reference settles which item the workshop means. What would it take to claim an assembly?

A pallet holding an unconnected pump, motor, baseframe, and manifold is a collection of entities. The list and physical proximity do not supply the fastening, coupling, enclosure, connection, assembly, or reidentification facts needed to recognize a skid holon. A construction drawing is an episteme about a possible assembly.

For an engineering decision, a selected `BoundedModelUseStructure` can bring together a model’s applicability, its actual use and the coherence of an expression with that model ([A.1.1 §4.2](04-a-1-1---bounded-model-use-structure-applicability-use-and-ex.md#a1142---recover-the-direct-relations)). Account separately for maintaining the model and for crossings between such structures. It remains a dependent `U.Structure`. Selecting, naming or drawing it establishes no part relations, characteristic of the whole, eligibility to act or B.2 whole reidentification.

Mounting, wiring, and fluid-connection changes may each be `U.Transformation` occurrences. Their participation in one work episode or one flow description does not identify a composite transformation. Without a direct transformation-composition governor, retain the separate changes and stop before transformation parthood, composite identity, or A.1 holon recognition. This stop does not say that the changes are atomic or have no finer parts.

### A.1:6 - Bias-Annotation

Relevant lenses: **Onto**, **Arch**, **Epist**, **Prag**, **Gov**, **Did**.

This pattern intentionally resists:

- **system-bias:** treating all objects as acting physical systems;
- **episteme-agent bias:** crediting an episteme with knowing, deciding, authorizing or performing work.
- **collection-bias:** treating any collection as an acting collective;
- **boundary-bias:** treating boundary words, diagrams, folders, or sections as holon delimitation by appearance;
- **interaction-bias:** using one word for transformation, signal, source use, publication use, evidence relation, probe relation, and control relation;
- **math-lens drift:** treating graph, algebra, matrix, tuple, or embedding expressions as the ontology-side structure by spelling;
- **publication-form bias:** treating a document, dashboard, model, register, or digital twin as the holon it describes.

### A.1:7 - Conformance Checklist

| Check | Conformance condition |
| --- | --- |
| `CC-A1-1` | The candidate is first individuated as `U.Entity`; the public holon kind is already admitted in FPF before the candidate is tested against A.1. `E.24.UK` governs admission of public U-kinds; A.1 does not repeat that decision or require its result as a candidate-test input. |
| `CC-A1-2` | Positive recognition establishes the six components in §4.2 and the kind-specific condition for the same candidate. A negative judgment establishes that the requirements cannot jointly hold for that candidate. An undetermined judgment identifies the unresolved ground and what follows for the receiving decision. |
| `CC-A1-3` | A proposed new public holon kind first passes `E.24.UK`; its direct pattern then states the kind-specific membership condition without changing the common A.1 criterion for candidates. |
| `CC-A1-4` | Candidate classification is not reified as a status relation. World-side satisfaction or failure, classification work, `true` \| `false` \| `unknown` evaluation, optional C.2.1 assertion identity, evidence or warrant, G.11 edition currentness, receiving-work disposition, and B.2 whole reidentification remain separately governed; no A.1 result warrants a B.2 claim or selects B.2. |
| `CC-A1-5` | System-role-kind classification, `U.SystemRoleAssignment`, capability, method, work, transformation, functioning, evidence, and temporal claims remain separate; their reference bundle is not asserted as another occurrence. |
| `CC-A1-6` | `U.Episteme` is non-agentive. Systems may publish, cite, use, or perform revision Work concerning epistemes, but changed claim content identifies another episteme and any edition relation is separately governed. |
| `CC-A1-7` | Collection belonging under the collection's own rule, a possible holon, an acting collective System, a characteristic of the whole, and B.2 whole reidentification are kept distinct. |
| `CC-A1-8` | Boundary wording recovers a delimitation relation, criterion, or selected structure from its direct pattern; crossing wording preserves the crossing relation occurrence without minting universal delimitation or crossing relation kinds. F.9 applies when the claim needs a semantic correspondence or difference between two F.17 local senses from different semantic contexts. |
| `CC-A1-9` | Changing, controlling, teaching, measuring, or repairing another holon does not make that holon a part of the acting system; any actual containing-whole claim names a separately grounded part-whole relation. |
| `CC-A1-10` | A.14 and the direct part-relation patterns identify obtaining parthood; C.13 may ground an assembly only from those facts and does not create them; use B.3.5 only for a named assurance use. |
| `CC-A1-11` | Publication forms, construction traces, and descriptions of holons remain distinct from the holons and world-side construction facts they describe. |
| `CC-A1-12` | Before using C.13 to describe how a candidate `U.System`, `U.Episteme`, `U.Method`, `U.Work` or `U.Discipline` is put together, establish the parts and whole-forming relations under their direct patterns. Selecting or naming a dependent `U.Structure` does not make it a holon. |
| `CC-A1-13` | Several actual changes are not classified as one composite transformation or holon without a direct transformation-composition governor; a missing governor neither proves composition nor proves atomism. |


### A.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| System as universal root | A theory, document, model, source, or dashboard receives physical system properties. | Re-type as `U.Episteme`, publication, source-use object, or another direct object before using system claims. |
| Document edited itself | A model, theory, or document is said to perform a revision. | Name the revising `U.System`. If the account claims revision Work, first recover that System's A.13 core—local agential system-role kind and criterion, classification, and obtaining assignment with the required scope, situation, and window—then use A.15.1 to admit the Work. A short account may omit restating these facts only when they remain recoverable; add F.6 only for precise assignment-bound attribution. Changed claim content identifies another `U.Episteme`; test any edition relation separately, and distinguish publication or carrier changes under their own patterns. |
| Collection as actor | A list, batch, pool, fleet, or community is said to decide or perform Work. | Identify the Systems claimed to decide or perform Work. If the collection is claimed to act as one System, establish its constructive recognition and acting eligibility; retain a mere membership or collection-characteristic claim at that scope. |
| Interaction as one umbrella | Signal, source use, publication use, transformation, measurement, and control are all called interaction. | Recover the direct relation; use F.9 for a needed semantic correspondence or difference between two local senses from different semantic contexts, and `A.3.4` when bounded change is current. |
| Omnibus participation relation | References to system-role-kind classification or assignment, capability, method, work, transformation, evidence, and time are packed into one additional relation-shaped record. | Keep the direct relation occurrences separate; select their organization as `U.Structure` only when that organization changes the receiving use. |
| Boundary by drawing | A box, folder, section, dashboard view, or diagram is treated as the holon boundary. | Use the key, grouping rule or view settings to find out why the items appear together. Test membership against the candidate’s construction (§4.6). Recover the delimitation relation, criterion, or selected structure from its direct pattern; keep the drawing as a description or view. |
| Architecture without holon | A selected structure is discussed without the holon whose structure is selected. | Identify the whole in question. For a claim about its actual architecture, establish how its parts form that whole (§§4.2–4.3). Use `A.22` to select the structure and `C.30` to distinguish a proposed arrangement from one that holds. |

### A.1:9 - Consequences

Positive consequences:

- You can describe physical systems, organizations, documents, theories, models, work occurrences, disciplines, research programs, and selected structures without making them all systems or holons.
- Acting work stays attached to systems in roles.
- Epistemes can be described, compared, published, and relied on; revision Work yields another episteme when claim content changes.
- Architecture and selected-structure claims gain a grounding holon.
- Collection-as-whole and acting collective claims become inspectable instead of lexical.

Costs:

- Practitioners pay the cost of replacing umbrella uses of "system", "boundary", "interaction", "level", "emergence", and "collection" with governed claims.
- To support a positive classification, establish the six components in §4.2, the admitted kind and its additional conditions under the relevant subject pattern. For a negative or unresolved judgment, show what excludes joint satisfaction or what remains unknown.
- Some familiar sentences need repair: "the document decided" becomes a claim about the deciding `U.System`, the direct decision relation or admitted Work, and an episteme or publication. A Work claim requires the A.13 performer core even when a short account leaves it recoverable rather than restating it; an ordinary direct decision or change account stays with its subject pattern.

### A.1:10 - Rationale

A.1 prevents category errors by separating individuation, constructive part-whole recognition, acting eligibility, and claim-bearing. `U.Entity` gives the minimal referenceable object. `U.Holon` adds six separately recoverable constructive components: candidate, constituents, part-relation occurrences and assembly, reidentification, a composition-grounded characteristic of the whole, and compatible possible participation in a governed larger assembly. `U.System` adds acting eligibility. `U.Episteme` adds claim-bearing structure without agentivity. `U.Work` and `U.Discipline` are holon-kind examples only through their subject patterns; `BoundedModelUseStructure` is selected `U.Structure`, not another holon kind.

The recognition base cannot depend on a prior context object without recursion. It begins with the candidate and world-side construction facts. Public-kind admission is the separate one-time `E.24.UK` decision. Classification work evaluates what its available inputs establish about those facts and may return `true`, `false`, or `unknown`; the evaluation and its record remain distinct from the construction and identity being judged.

This also prevents ontology duplication. A theory under concern, a theory description, a publication of that description, and the system that edits the publication can all be named without turning the filling of one participant slot into a new kind. Architecture likewise starts from the holon recognized under an admitted kind whose selected structures matter; diagrams and structure descriptions remain epistemes.

Before relying on a part-whole claim in another inference or in work, establish the part relations under A.14 and the construction under C.13. Add B.3.5 only when the assurance task calls for its profile. This limits which collections, expressions, graphs and selected structures you can treat as wholes with parts.

### A.1:11 - SoTA-Echoing

**What makes this the same whole, and could it enter a larger one?** A list of parts may settle the identity of a set. Even an unchanged result can conceal replacement of the unit that produced it. Use the extra construction and history checks in §§4.2–4.3 when that difference matters. Stop at §4.1 for reference alone.

| Current source and practice answer | Use in A.1 | Adoption status and blocked overread |
| --- | --- | --- |
| Florio and Linnebo, [*Introduction to Constructional Ontology*](https://ceur-ws.org/Vol-3882/foust-5.pdf), 2024, §§1–3, distinguish inputs, constructors and conditions for identifying outputs. A sufficient identity test may fall short of a full criterion. | **Adapt.** Test alternative constructions and changes against the candidate’s own reidentification rule (§4.2, §5.1). | A description can specify a construction without establishing that the components were assembled. Public kind admission belongs to E.24.UK. |
| Borgo and Righetti, [*Towards Applied Constructional Ontology*](https://doi.org/10.3233/FAIA250480), 2025, explore reconstructing foundational ontologies by making the entities and constructors explicit. | **Adapt** that question to the proposed whole. Trace what the result depends on, then ask what incorporates the supplier itself. Establish participation and parthood separately (§§4.2.1, 4.3, 4.8 and 5.1, A.14 and C.13). | An indispensable outside contribution can give the same result (§5.1). Use B.3.5 separately when assurance is at issue. |
| Deutsch, [*Constructor Theory*](https://arxiv.org/abs/1210.7439v1), §1.1, and Deutsch and Marletto, [*Constructor theory of time*](https://arxiv.org/abs/2505.08692), pp. 4–5, ask which transformations are possible given the attributes of the substrates and the conditions on the constructor. | **Adapt** the possibility question. In §4.2.1 test the candidate’s actual boundary, required connections, relevant characteristics and continued identity against at least one admissible larger construction. | Local compatibility gives a more limited conclusion than physical possibility in constructor theory. It leaves actual installation and the choice available to the installer open. |
| Partridge, [*BORO Ontology*](https://research.borosolutions.net/boro-ontology/), C-FORS 2025, slides 19, 22–24 and 28, uses four-dimensional extent and unrestricted composition. | **Adapt** the extent question to track the individual through change. **Reject** the existence of a fusion as sufficient for holon recognition. | For a skid, even a complete inventory on a pallet leaves the requisite connections unestablished (§5.5). For assemblies, compare the stricter and overlapping breakdowns in [C.13 §9.1](../09-part-c---kernel-extension-specifications/26-c-13-constructional-mereology.md#c1391---sota-echoing). |

Reopen the judgment when the history, allowed replacements or available assemblies change. In §§5.1–5.2, ask what survives incorporation. Neither use of a finding nor reuse of a number suffices to incorporate the work or the argument that produced it.



### A.1:12 - Relations

- **A.1.RI** develops reidentification across observations and supplies a supported identifying result or the alternatives still relevant to use.

- **Builds on:** `E.24.UK` for one-time public U-kind admission, `A.14` and `C.13` for part relations and constructive assembly, and `B.3.5` when Working-Model assurance grounding is current.
- **Coordinates with:** `A.1.STM` when an intended or recognized System’s intended use, required functioning and construction, and work of its creators still need to be connected; `A.15.1` for dated classification work; `A.6.1` for a current typed evaluation operation and actual bindings; `C.2.1` for classification-assertion or evaluation-result episteme identity; `A.10` and `B.3` for evidence and warrant; `G.11` for assertion-edition currentness; `B.2` for the separate whole-reidentification question; `A.1.1` for bounded model-use structure; `A.22` for selected structure; `C.30` for architecture; `A.3.4` for transformation; `C.20` for discipline; and `E.10.ARCH` for wording-use restoration.
- **Applied by:** Use `A.1.SCR` when a practitioner must find the acting or changed System for a decision that depends on systemhood. After a proposed or observed focus is current, use `A.1.CSD` when the next question is which other Systems may undergo relevant changes. Use `A.1.STM` when the practitioner still needs to connect an intended or recognized System’s intended use, required functioning and construction, and the work of its creators. For a direct Work, Method, capability, structure, episteme, or relation question, apply the pattern that defines or tests that claim instead of invoking this complete criterion.
- **Used by:** patterns that need a recognized holon, an already admitted holon kind, an acting system, a non-agentive episteme, a grounded part-whole claim, a collection-versus-collective distinction, a delimitation relation, or a boundary-crossing relation.


### A.1:End
