# Notational Engineering DPF

**DocID:** `NOT` within **FPF Library**.

> A pattern language for designing expressions that their users can interpret, manipulate, translate and use together.

- **Author:** Anatoly Levenchuk, with AI-assisted development and review
- **Version:** 15 December 2026
- **Status:** Eternal alpha: a repertoire open to correction and extension.
- **License:** © 2026 Anatoly Levenchuk. Original framework text: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Cited sources retain their own terms.
- **Publication:** [FPF Library repository](https://github.com/ailev/FPF)

What must the reader distinguish, trace, change, translate or perform? Find that task in the Table of Contents. Check the Problem frame for fit and use the Solution for that task. Consult a worked case for a difficult step or the checklist to check your result. The Readme connects methods in use. The Architectural Reference explains their organization.

The reference code **NOT** names this DPF. Its numbers are stable pattern addresses; § shows position within a Part. Expressions can use written symbols, spatial arrangement, sound, gesture or a combination. Each method states what its reader must already know or be able to obtain.

This publication belongs to the [Foundational Thinking DPF Suite](../_index.md). Its [Reference (Foundational)](../suite-reference/_index.md) explains the mathematical, physical, computational and methodological connections. References such as A.6.3.RT.OE and C.2.8 name patterns in [FPF Core](../../../sections/03-first-principles-framework-readme/_index.md). Consult the cited pattern when you need its method, and revisit a dependent conclusion when that contribution changes.

To cite this edition: Anatoly Levenchuk, *Notational Engineering DPF*, [FPF Library repository](https://github.com/ailev/FPF). Include the version date shown above.

# Table of Contents

## Public units

| Unit | Title | Use |
| --- | --- | --- |
| Readme | [Notational Engineering - Readme](_index.md#notational-engineering---readme) | Follow connected notational work. |
| Architectural Reference | [Notational Engineering DPF Architectural Reference](_index.md#notational-engineering-dpf-architectural-reference) | Understand the connected methods, their rationale, sources and limits. |
| NOT.Reference:1 | [Problem frame and the work of designing a notation](01-not-reference-1---problem-frame-and-the-work-of-designing-a.md) |  |
| NOT.Reference:2 | [Forces that shape the choice](02-not-reference-2---forces-that-shape-the-choice.md) |  |
| NOT.Reference:3 | [The methods and their connections](03-not-reference-3---the-methods-and-their-connections.md) |  |
| NOT.Reference:3.1 | [Design what can be expressed and done](03-not-reference-3---the-methods-and-their-connections.md#notreference31---design-what-can-be-expressed-and-done) |  |
| NOT.Reference:3.2 | [Translate, combine and improve notations](03-not-reference-3---the-methods-and-their-connections.md#notreference32---translate-combine-and-improve-notations) |  |
| NOT.Reference:3.3 | [Constituent actions in ongoing work](03-not-reference-3---the-methods-and-their-connections.md#notreference33---constituent-actions-in-ongoing-work) |  |
| NOT.Reference:4 | [Worked connection - A formula, graph and table must change together](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md) |  |
| NOT.Reference:4.1 | [Construct the expressions and their interpretation](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md#notreference41---construct-the-expressions-and-their-interpretation) |  |
| NOT.Reference:4.2 | [Translate only as far as the receiving question allows](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md#notreference42---translate-only-as-far-as-the-receiving-question-allows) |  |
| NOT.Reference:4.3 | [Interpret an edit before propagating it](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md#notreference43---interpret-an-edit-before-propagating-it) |  |
| NOT.Reference:4.4 | [Change the operation and revisit the affected construction](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md#notreference44---change-the-operation-and-revisit-the-affected-construction) |  |
| NOT.Reference:5 | [Conditions of use, checks and recurring failures](05-not-reference-5---conditions-of-use-checks-and-recurring-fai.md) |  |
| NOT.Reference:6 | [Consequences and Architectural Rationale](06-not-reference-6---consequences-and-architectural-rationale.md) |  |
| NOT.Reference:7 | [Shared sources, alternatives and refresh](07-not-reference-7---shared-sources-alternatives-and-refresh.md) |  |
| NOT.Reference:8 | [Relations to other frameworks](08-not-reference-8---relations-to-other-frameworks.md) |  |

## Part A - Design what can be expressed and done

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [NOT.1 - Choose the Distinctions and Operations a Notation Must Support](10-not-1---choose-the-distinctions-and-operations-a-notation-mu.md) | Stable | notation design; reader operation; consequential distinction; expression gallery; intended use. What must a reader distinguish, infer or change using this notation? | C.2.8 for recovered structure; A.6.3.RT.OE for an expression under available rules; NOT.2/.3/.7 for construction and repair. |
| 2 | [NOT.2 - Define Expression Rules for Recoverable Binding and Composition](11-not-2---define-expression-rules-for-recoverable-binding-and.md) | Stable | syntax; grammar; grouping; binding; scope; reference; composition. Which rules let users form expressions and recover their grouping, name bindings and connections? | NOT.1 for the operation; A.6.3.RT for relation and expression distinctions; NOT.3/.4 and CMP.12 for interpretation and transformation. |
| 3 | [NOT.3 - Give Expressions an Operative Interpretation](12-not-3---give-expressions-an-operative-interpretation.md) | Stable | semantics; interpretation; tacit operation; diagram reading; consequence; evaluator. Which operations let a prepared reader obtain a result from these signs? | NOT.2 for formed expressions; MATH.18 for mathematical interpretation; CMP.12 when an effective interpreter is needed. |
| 4 | [NOT.4 - Construct Transformations of Expressions That Preserve Their Use](13-not-4---construct-transformations-of-expressions-that-preser.md) | Stable | rewrite; substitution; graph transformation; side condition; preserved observation; equality saturation. Can I replace this part in context or postpone a repeated correction? | NOT.2/.3 for binding and meaning; MATH.17/.18 for composition and interpretation; CMP.12 for executable transformation. |

## Part B - Translate, combine and improve notations

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [NOT.5 - Translate between Notations while Tracking Lost Distinctions](14-not-5---translate-between-notations-while-tracking-lost-dist.md) | Stable | translation; abstraction; many-to-one mapping; information loss; complement; round trip. Which answers, arguments and operations survive translation? What must I keep for a later request? | NOT.3 for the interpretation; MATH.2/.7/.18 for identification and preserved relations; NOT.6 for continued joint use. |
| 2 | [NOT.6 - Coordinate Complementary Representations through Shared References](15-not-6---coordinate-complementary-representations-through-sha.md) | Stable | multiple representations; shared reference; linked view; synchronization; update intent; constraint conflict. Do we still need both views? How do I combine views, recover the intended edit and preserve independent observations? | NOT.5 for translation limits; MATH.18 and C.29 for correspondence; C.37.MP when representations describe a working method. |
| 3 | [NOT.7 - Redesign a Notation around the Reader's Difficult Operations](16-not-7---redesign-a-notation-around-the-reader-s-difficult-op.md) | Stable | notation redesign; cognitive dimensions; dependency; editing burden; preparation; comparison. Which change makes the difficult operation easier, and where does it move effort? | NOT.1–.6 for the reader’s tasks and the rules for interpreting and changing expressions; C.2.8, EXD and HCD for recovery, explanation and capability questions. |
| 4 | [NOT.8 - Construct Temporal or Embodied Notation with a Reading Procedure](17-not-8---construct-temporal-or-embodied-notation-with-a-readi.md) | Stable | temporal notation; embodied notation; rhythm; gesture; frame; segmentation; replay; enactment. How can I record and read movement or rhythm in time to act? When may I give a cue? | NOT.1–.7 for design and interpretation; CMP.12 for an effective interpreter; B.5.MPC for physical realization. |

# Notational Engineering - Readme

A notation should let its users do something with an expression: derive a consequence, follow a dependency, change an assumption or instruct another performer. The methods in this language connect that work to the expression's structure and interpretation, then help carry the result between forms and through changes. They apply to symbolic, graphical, verbal, gestural and executable expressions. The subject practice supplies what the expressed distinctions mean and which consequences matter.

Bring the work the reader must do and what they will have in hand. An existing expression can locate a reading or editing difficulty. When you are designing a notation from scratch, start from the items the reader will work on and the result they must obtain. Vary how the items are assembled or used, and see which differences a sign or a combination of signs must let the reader recover. Obtain needed subject knowledge from a collaborator where appropriate. Keep conventions that already work. If several forms work, [is each worth keeping?](15-not-6---coordinate-complementary-representations-through-sha.md) A.6.3.RT.OE supports constructing an expression under adequate existing rules.

You can ask an assisting agent, “Explain this and give me your comments in the language of my work, without framework jargon.” For an existing expression, ask for the reading or change and the convention that supports it. If the task is to develop a notation, a capable designer or service can choose the signs, their referents and the operations readers need. Identify what it developed and what the recipient still has to interpret or decide. To practise choosing the conventions yourself, bring the recipient's task and try a representation before requesting a design. Trace the needed reading or edit using the signs, conventions and tools available then. Look for two originals that would look the same to the recipient but call for different answers (NOT.5 §4.4). An agent can help search for such a pair.

## Practical entries

These selected connections show how results pass between methods. Enter where the difficulty occurs and stop when the needed result is available. The Table of Contents and each pattern's `Use this when` provide direct access for other questions. The [Architectural Reference](_index.md#notational-engineering-dpf-architectural-reference) explains the repertoire and develops the first connection in greater detail.

When shortening a calculation or a score, find the first point at which someone might need the missing detail. For a familiar step on the shortened record, try [NOT.4 §4.3](13-not-4---construct-transformations-of-expressions-that-preser.md#not443---establish-where-replacement-preserves-the-needed-consequence). For a new way to do the work from what remains, try [NOT.5 §4.4](14-not-5---translate-between-notations-while-tracking-lost-dist.md#not544---expose-distinctions-the-target-collapses). If several participants can change the record, find what each requested or which instructions each service followed. Where the request remains unclear, keep its possible meanings in view when looking for compatible changes ([NOT.6 §4.5](15-not-6---coordinate-complementary-representations-through-sha.md#not645---propagate-the-intended-change-and-expose-conflicts)).

### NT-CHANGE-TOGETHER - Carry a changed request through several representations

- **Situation:** A group uses a formula, operation graph and table for different operations, and a local request changes what their users should read or do.
- **Question:** What does the request change, and how can the useful forms remain connected?
- **First useful result or blocker:** The request expressed as a constraint on the shared construction, followed by its affected expressions or a conflict between requirements.
- **Start with:** [NOT.6 - Coordinate Complementary Representations through Shared References](15-not-6---coordinate-complementary-representations-through-sha.md) when the forms are already interpreted; [NOT.1 - Choose the Distinctions and Operations a Notation Must Support](10-not-1---choose-the-distinctions-and-operations-a-notation-mu.md) when the required operation is still unclear.
- **Stop or return:** Keep unaffected interpretations. Return to the changed assumption, discarded distinction or incompatible requirement; an adequate existing representation needs no redesign.

#### Worked connection for NT-CHANGE-TOGETHER

1. **Give the forms something definite to express.** A stipulated rule is `r(q,b) = q + q + b` over real numbers. Both q occurrences use one supplied input; b is one shared parameter. The work is to obtain outputs and revise b. If grouping or references are unclear, [NOT.2 - Define Expression Rules for Recoverable Binding and Composition](11-not-2---define-expression-rules-for-recoverable-binding-and.md) supplies those rules. Its result lets [NOT.3 - Give Expressions an Operative Interpretation](12-not-3---give-expressions-an-operative-interpretation.md) specify the reading: add q to itself, then add b. In the operation graph, q feeds both inputs of the first addition; that result and b feed the second. At b=1 and q=0, 1, 2, the outputs are 1, 3, 5.

2. **Use the interpretation to justify a useful change of expression.** [NOT.4 - Construct Transformations of Expressions That Preserve Their Use](13-not-4---construct-transformations-of-expressions-that-preser.md) can replace the formula by `2*q + b`. Real arithmetic establishes the same output for every admitted q and b. The graph exposes the dependence; the compact formula makes the shared parameter easy to locate.

3. **Give a translation only the work it can support.** [NOT.5 - Translate between Notations while Tracking Lost Distinctions](14-not-5---translate-between-notations-while-tracking-lost-dist.md) produces the table `(0,1), (1,3), (2,5)` at b=1. This supports lookup at the listed inputs. The table alone does not determine the output at q=3: `2*q + 1` and `2*q + 1 + q*(q-1)*(q-2)` agree on all three rows but give 7 and 13 there. At b=1, an independently established constant slope in q supplies the missing premise for other q values (NOT.Reference:4.2). For another b, a known direction of change may settle a limit. The edit in step 4 uses the dependence on b in the supplied rule. If only the three listed answers are required, stop with the table.

4. **Interpret the request before propagating it.** The group asks for r(1,b)=4 while retaining the coefficient 2. NOT.6 uses the correspondence between that table row and the formula to obtain `2*1 + b = 4`, hence b=2. Set the graph parameter to 2 and recalculate the table as `(0,2), (1,4), (2,6)`. The unedited old cells were derived values, not instructions to hold them fixed. If the request also keeps r(0,b)=1, it requires b=1 and conflicts with b=2. Return the two requirements to the group for a decision. If a separate record says that an output of 3 was observed at q=1, keep that observation beside the new prediction of 4. A parameter change does not revise the past event.

5. **Reopen the relevant rule when an occurrence changes meaning.** Suppose each q occurrence now means a fresh sensor read. With successive readings 4 and 5 and b=1, `read() + read() + b` gives 10; `2*read() + b`, using the first reading, gives 9. Return to NOT.3 for the meaning of an occurrence and NOT.4 for the transformation's conditions. If one sample is intended, bind that sample once and reuse it. If two observations are intended, retain both. Even equal returns can conceal a second read advancing the instrument to its next sample. Trace what the next operation will receive. The measurement method supplies the meaning of a read; [Construct an Interpreter or a Meaning-Preserving Translation (CMP.12)](../cmp/20-cmp-12---construct-an-interpreter-or-a-meaning-preserving-tr.md) supplies an effective interpreter when software must execute the expression.

6. **Repair the remaining burden only if it matters.** If common parameter changes are still laborious, [NOT.7 - Redesign a Notation around the Reader's Difficult Operations](16-not-7---redesign-a-notation-around-the-reader-s-difficult-op.md) compares one accessible definition of b with repeated independent entries. The shared definition makes a common edit local but adds reference-following for individual readings. Keep the table for frequent lookup if that benefit warrants its maintenance. A later local exception returns to the sharing assumption: it cannot be expressed by a global parameter change alone.

The result can be the new expressions, a sufficient table, an exposed conflict or a missing interpretation. Applying the rule to a physical quantity requires the corresponding subject account; the arithmetic construction supplies no observation of that subject.

### NT-CARRY-A-SEQUENCE - Keep a sequence usable when its reader or reference frame changes

- **Situation:** A spoken or gestured instruction must also support later inspection, comparison or execution by another reader.
- **Question:** Which references and intermediate results must survive the change of carrier or reader?
- **First useful result or blocker:** A recoverable ordered account with its reference frame and interpretation, or the missing information or performer capability.
- **Start with:** [NOT.8 - Construct Temporal or Embodied Notation with a Reading Procedure](17-not-8---construct-temporal-or-embodied-notation-with-a-readi.md) for the reference and reading route; use NOT.5 when an interpreted sequence is available but the proposed translation loses what its receiver needs.
- **Stop or return:** Stop at the required reading. A changed frame returns to the interpretation; a request for enactment requires the performer's method and the observation needed to establish its result.

#### Worked connection for NT-CARRY-A-SEQUENCE

1. **Retain the references needed after a sign has passed.** A plan describes successive completed displacements on a grid. East is positive x, north positive y; the starting position is (0,0) and the performer faces north. `R` means one unit to the performer's right without turning; `F(2)` means two units forward without turning. The spoken score is `R; F(2)`, where the semicolon means complete the first displacement before starting the second. To inspect it later, use NOT.8 to construct a persistent companion with the same ordered signs, starting pose and frame convention. NOT.6 connects each spoken occurrence to its position in that score.

2. **Carry the interpreted state to the next operation.** Use NOT.3's reading procedure: recover the facing direction, convert each displacement to grid coordinates, update the position, then read the next sign. Here R gives (1,0); F(2) then gives (1,2). No turn occurs. The intermediate position lets a receiving reader ask where the first displacement ends. The score leaves duration and the continuous path within each displacement open. Speaking it more slowly changes the delivery time, but supplies no new movement duration or distance.

3. **Test the translation against its receiving question.** An endpoint-only description gives (1,2). It is sufficient for the final-position question under this starting pose. It loses the order needed to recover the intermediate position: `F(2); R` has the same endpoint but passes through (0,2) rather than (1,0). NOT.5 therefore retains the ordered displacements when the receiver needs that distinction. A richer display of the endpoint alone cannot restore it. If a proposed abbreviation changes order while preserving only the number of signs, NOT.4 must return to the observation that the transformation was meant to preserve.

4. **Propagate a frame change, or change the score for a different intention.** Now the performer starts facing east, with the same body-relative signs and no turns. R moves south to (0,-1); F(2) moves east to (2,-1). NOT.6 updates the derived grid account from this changed premise. If the request is to retain the old grid displacements instead, define grid-relative signs `E(1)` and `N(2)` as one unit east and two units north, each without turning, and write `E(1); N(2)`. This restores the specified waypoints (1,0) and (1,2). Construct these new sign rules through NOT.2 and use NOT.3 to recover their different reading. The continuous path cannot be recovered from the old score alone, because it was never specified.

5. **Pass the right result to a performer.** A program receiving the ordered account still needs CMP.12's input representation and effective interpretation. Physical enactment additionally needs an applicable motion method, physical meaning for a grid unit, timing choices and control. A prepared person may already possess the required movement method. FPF B.5.MPC connects the mathematical, physical and computational contributions when the work needs all three; interpreted observation is needed to establish what movement occurred. The decoded endpoint is already a useful answer to the reading question.

This connection applies whenever changing medium or reader can remove references needed for later operations. A rhythm, laboratory signal or interaction trace needs its own relevant time references and subject rules.

## Continue with the contribution the work needs

A notation can support thinking by keeping an assumption, dependency or alternative available for another operation. It can support methodology by making the descriptions of a working method usable together. When those descriptions serve different users, [FPF C.37.MP - Maintain a Method Representation Profile](../../../sections/09-part-c---kernel-extension-specifications/100-c-37-mp---maintain-a-method-representation-profile.md) selects and relates the claims those uses need; NOT.6 constructs their notational correspondence.

A missing inference belongs to the mathematical, physical, computational or other subject method that supplies it. A reader who lacks an available operation may need explanation or capability development. Change the notation when its form, references or interpretation cause the difficulty; obtain the other contribution when that is what prevents the next result.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Notational Engineering DPF Architectural Reference

- [NOT.Reference:1 - Problem frame and the work of designing a notation](01-not-reference-1---problem-frame-and-the-work-of-designing-a.md) (10 lines)
- [NOT.Reference:2 - Forces that shape the choice](02-not-reference-2---forces-that-shape-the-choice.md) (13 lines)
- [NOT.Reference:3 - The methods and their connections](03-not-reference-3---the-methods-and-their-connections.md) (32 lines)
- [NOT.Reference:4 - Worked connection - A formula, graph and table must change together](04-not-reference-4---worked-connection---a-formula-graph-and-ta.md) (40 lines)
- [NOT.Reference:5 - Conditions of use, checks and recurring failures](05-not-reference-5---conditions-of-use-checks-and-recurring-fai.md) (12 lines)
- [NOT.Reference:6 - Consequences and Architectural Rationale](06-not-reference-6---consequences-and-architectural-rationale.md) (12 lines)
- [NOT.Reference:7 - Shared sources, alternatives and refresh](07-not-reference-7---shared-sources-alternatives-and-refresh.md) (15 lines)
- [NOT.Reference:8 - Relations to other frameworks](08-not-reference-8---relations-to-other-frameworks.md) (10 lines)
- [NOT.Reference:End](09-not-reference-end.md) (2 lines)

### Part A - Design what can be expressed and done

- [NOT.1 - Choose the Distinctions and Operations a Notation Must Support](10-not-1---choose-the-distinctions-and-operations-a-notation-mu.md) (210 lines)
- [NOT.2 - Define Expression Rules for Recoverable Binding and Composition](11-not-2---define-expression-rules-for-recoverable-binding-and.md) (222 lines)
- [NOT.3 - Give Expressions an Operative Interpretation](12-not-3---give-expressions-an-operative-interpretation.md) (195 lines)
- [NOT.4 - Construct Transformations of Expressions That Preserve Their Use](13-not-4---construct-transformations-of-expressions-that-preser.md) (236 lines)

### Part B - Translate, combine and improve notations

- [NOT.5 - Translate between Notations while Tracking Lost Distinctions](14-not-5---translate-between-notations-while-tracking-lost-dist.md) (265 lines)
- [NOT.6 - Coordinate Complementary Representations through Shared References](15-not-6---coordinate-complementary-representations-through-sha.md) (227 lines)
- [NOT.7 - Redesign a Notation around the Reader's Difficult Operations](16-not-7---redesign-a-notation-around-the-reader-s-difficult-op.md) (223 lines)
- [NOT.8 - Construct Temporal or Embodied Notation with a Reading Procedure](17-not-8---construct-temporal-or-embodied-notation-with-a-readi.md) (236 lines)
