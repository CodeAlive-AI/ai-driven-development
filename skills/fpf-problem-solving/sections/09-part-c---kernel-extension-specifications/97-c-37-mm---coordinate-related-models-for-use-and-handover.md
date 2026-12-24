## C.37.MM - Coordinate Related Models for Use and Handover

> **Type:** Method pattern
> **Status:** Stable

### C.37.MM:1 - Problem frame

**Use this when** a decision depends on what several models establish together, or a successor must be able to interpret, reproduce or revise their results. The models may concern a system, a method, a relation, or several connected entities. A colleague can understand every diagram and still be unable to answer the question for which they received the set.

Start with the work the recipient must do and the conclusion on which it depends. If a single understood model settles the question, use it directly. C.37:4.6 covers the simpler case in which a recipient needs several representations for one action and each keeps its own supported conclusion.

### C.37.MM:2 - Problem

One model can omit a condition another silently assumes. A recipient can also receive all the needed models and still lack the conventions for reading a blank entry, a shared designation or an estimate. Which models, relations and methods must remain available for the recipient's work?

### C.37.MM:3 - Forces

Adding material from more specialists can improve coverage while making a contradiction harder to locate. The author may know an interpretation that a successor has never encountered. Recording every possible connection imposes work and can hide the few connections that determine the answer.

### C.37.MM:4 - Solution

#### C.37.MM:4.1 - Establish what the models must support together

Name the intended inference, action or reproduction task and its possible outcomes. Identify which model supplies which premise. For each premise recover the modeled entity, conditions, interpretation and relevant edition. A local name for several models supplies a convenient reference. If the proposed **multimodel** is to be relied on as a coordinated set, establish the consequential connections that let the models support this use.

To combine bounds for successive intervals, establish that the end of each interval is the start of the next, and that the bounds apply to the same chain under compatible conditions. An engineer can use this test to answer a station’s acceptance question. “The station's acceptance requirement is an upper bound on the delay from a sensor event to the start of valve opening. The controller model bounds the delay from the event to the command at the actuator input. The actuator model bounds the delay from **that very command at its input** to the start of valve opening. If the respective bounds are 100 ms and 40 ms under the same operating conditions, their sum, 140 ms, bounds our end-to-end delay. That meets the 150 ms requirement on those assumptions.” The command event is the end of the first interval and the start of the second. That shared event warrants addition. If the first bound ended at transmission and the second began at receipt, the intervening communication delay would also need to be bounded. A wiring diagram specifying where the command should go and a trace showing which valve actually received it can play different roles in applying the argument to an installation.

When several models concern the same entity, establish its identity across them. When they concern different entities, state the actual relation. A system, the work that produces it and a cost estimate for that work can all affect one design decision. The estimate's use depends on what work it covers. For an admitted holon, B.1 and the kind-specific method govern the inference from the constituents and their organization to a result for the whole. A modeled relation with independently identified participants needs no presumption of physical parts.

##### C.37.MM:4.1.1 - Choose and connect the required ranges

Start with the composition scales and model distinctions the decision needs. C.39.SA §4 guides the choice of range. Its §4.1 traces a dependence across scales and tests it after a model change. Give the chooser access to both method and evidence.

1. Follow the composition of each kind of holon as far as needed. A system integrates components. A composite Method combines submethods under a construction rule. Which performances constituted this particular Work? An overlapping or earlier performance may help from outside. Which claims and grounds belong to an episteme and which sources does it draw on? Which knowledge and practice does a discipline integrate? Distinguish parts, alternatives and suppliers.
2. Which alternatives must the models distinguish? Use B.5.MR for abstraction and refinement. You can vary the scope of composition at fixed abstraction or compare models of the same whole.
3. Connect the participants. Work enacts a Method, a system participates in the Work and a report relies on an observation made during it. A rule applying at each scale, an influence across scales and a joint effect need grounds for different relations. Recover the organisation of control too if it matters.
4. Could all local claims hold under a different connection that changes the answer? Recover the connection or state what depends on it. A partial answer can settle a decision. For a range show why the grounds cover it. A general rule or bound can suffice.

For example, two desks of one publishing service must issue consistent instructions to a shift today. Comparing stop clauses belongs to the release Method. Which reviews formed part of today’s Work? An independent earlier review can still count as evidence if accepted. Check the translation and source edition each report actually covers. Both reviews can be correct while one source calls for stopping before an operation and the other afterwards.

If differences lie elsewhere and the accepted test of equivalence establishes the same stop condition in both translations, the texts agree on that question. Can the desks issue them together? Suppose only approved texts, authority, staff and channels for both in the same window remain necessary. With all in place they can. A missing channel defeats that plan. Actual receipt needs delivery evidence.

Return from this occasion to the general argument (C.39.QR:4.1). Across disciplines, establish agreement on the claim the joint action needs. Editorial practice identifies applicable clauses. Local rules can restrict editions. One issue supplies evidence about particular texts and reviews. A larger service can still be examined on one occasion. Its size leaves the level of model abstraction open. Preserve the types and ranges when transferring the argument.

#### C.37.MM:4.2 - Test the joint conclusion

Align units, conditions, time, configuration and the standing of each value as stipulated, observed or predicted where it matters. Do all commitments hold in at least one common case? Pairwise agreement can hide a conflict. Trace it back to the models or their interpretation. Identify any missing premise or correspondence.

For **possibility**, exhibit a joint case with the outcome or prove one exists. For a usable setting, obtain and check one. For a **guarantee**, establish that there are joint cases and all give the outcome. One admissible exception defeats it.

Can we decide despite the uncertainty? A bound covering every permitted reading can settle a threshold even if we know only some readings in detail. Otherwise restrict the conclusion to those covered. If no fixed choice works throughout, can we wait for a distinguishing observation? Allow time to obtain it and act. For a guarantee, consider every possible report, including no timely report if that can happen. Show that waiting preserves a response for each report that works throughout the cases still compatible with it. Return any remaining limit or open choice.

For claims about actual performance, relate what was observed to the target claim and conditions. Better interpretation can leave the set of eligible candidates unchanged. Use B.5.MR for a claim of strict refinement.

#### C.37.MM:4.3 - Make the receiving use reproducible

To **read** the result a successor needs the types, meanings, constraints, editions and consequential links. A **metamodel** can give conventions for admissible models. A **megamodel** can identify the relevant models and links to their governing models. Refer to an accessible edition when sufficient. Keep grounds for higher-order choices if the conventions may change.

To **repeat, adapt or examine the derivation**, recover the method, inputs and assumptions. A glossary can explain an estimate without enabling recomputation. For a familiar method the edition and local values may suffice. To **check the conclusion independently**, establish the common target, conditions and meaning. Even with a premise missing from the original derivation, another method can establish the result or one admissible counterexample refute a universal claim.

To **act**, check means, capability and authority. A role assignment needs a system as holder (A.2.1). Transfer of the account leaves actual performance open.

#### C.37.MM:4.4 - Reopen only the dependent conclusions

Trace a changed observation, edition or interpretation to the conclusions and actions that use it. Reestablish the affected answers under the relevant conditions, obtaining a new check when needed or commissioned. Identify earlier evidence by edition. Return the consequences to the recipient and inform others as required.

**What can we change separately?** Work back from each requested result. What must hold elsewhere? Which consequences can we recompute? [Find one change](106-c-39-ro---turn-a-construction-into-a-reusable-operation.md#c39ro43---construct-the-reusable-operation) that meets the requirements together or locate the conflict or open dependence. Reread the models. Can the successor make the changes? Keep independent observations.

**Can we try different settings in any order?** A setting is a choice in one view. Decide what belongs to the source model we promise to restore. Keep the [history of trials](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394343---how-can-i-try-a-change-and-still-try-another) separately.

Suppose an editor must give one definite model for any setting from any admitted model. Reading back must give the chosen setting. Selecting the current setting must do nothing. Two selections must leave exactly what choosing just the last would have left.

**Choose a reference setting.** Switch a model to it and keep the resulting partner. Switching back must restore the original since choosing its old setting directly changes nothing. The same holds starting at the reference. So the models at each setting pair one to one with the reference models. Fewer models at one setting in a finite design? Retain a dormant choice, restrict changes or [branch](112-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces).

To build the editor, devise such pairings. Pair each reference model with itself. Switch by keeping the same partner. This gives all three properties. The partner represents the [constant complement](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/ssbx-intro.pdf#page=8).

**Several independently editable choices.** Suppose we want these properties for each of finitely many choices. An edit must leave the other settings alone. Can we make the edits in either order and get the same **source**, including what the views hide?

1. Can we [combine the settings freely](73-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent)? If so, take one complete list as reference. Seek pairings between the models at each list and the models at the reference list, as above.
2. For lists differing at one choice, can we move **both ways** between models with the same partner by a permitted edit of just that choice? Find pairings that work together on all these links. In a finite design start a group at each reference model. Extend each group to take one model per list. Reject a placement that breaks a link or reuses a model. Reconsider earlier placements if stuck. Account for every model. If an editor for one choice is fixed, keep each model together with all the models that editor takes it to. Any two orders forced to end at different models for the same list defeat independence.
3. Use the matching edit. Reselecting a setting must allow leaving the model unchanged. Every edit keeps the partner, so order cannot matter. The reference is a way to find the matches. No intermediate visit to it is required.

**Why must this work if any such editor exists?** Exchange adjacent edits to different choices until edits to each choice come together. Keep only its last edit. Supply the current setting for untouched choices. Thus any sequence ending at the same list from the same model has the same effect. The single-setting argument applies to the entire list and gives exactly the required pairings. For an existing editor, checking the individual laws and each pair in both orders from every admitted model therefore covers arbitrary finite sequences.

**Do I need the original model back?** I might accept another model if I can still do exactly the same work. Name that work. Can I still [choose an edit on a parent](112-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another), challenge a translation or reopen a decision? Include the original evidence if I must still produce it. When the same work can leave different records, [keeping all the exact answers I could guarantee](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning) may still cost me a choice.

**Design for another revision.** Take a finite set of models, views and possible settings. Start anywhere. The editor knows the current model. At any point I can ask to change one of the choices above to any of its settings. The editor must choose a permitted change with a definite result, preserving the other settings. Respect prescribed edits. Nothing else changes between edits. From the same start, any two finite sequences of edits ending at the same settings must leave exactly the same opportunities for work. Include the empty sequence. If reselecting a setting must leave the model itself unchanged, require that move.

1. At each model draw up a table of what work to preserve at each complete list of settings. For its own list enter what the model supports now. For another list try the opportunities of any model with those settings. No model for a list I can request? The promise already fails. Include rights, means and deadlines in the model when they matter.
2. **Using only the current model and request**, find one table per model, reconsidering earlier choices until every request permits a move to the requested settings with the **same table**. If all assignments fail, consider a record. Following these moves preserves the promise. Conversely a successful editor defines a table at any start. Request all settings in turn to fill any entry. Prepending one edit leaves the final settings unchanged, hence also the opportunities. So a move made by that editor preserves the whole table.
3. **With a record**, try keeping just the table chosen at the start. For each possible table, list the models where it gives the right opportunities now. Repeatedly remove models where some request has no allowed reply within the remaining list at the required settings. Can each starting model keep at least one table? If so, choose one and stay on its list. Even a full history cannot do better. All models an editor can reach from one start must fit its table and allow the next edit within that reach. None can be removed. If even one start loses every table, change the available edits or revise the promise.

Here the record guides the edits alone. If it helps with the subsequent work too, include it in the model. Compare storing it with [keeping different starting materials available](112-c-40---develop-branching-search-from-reusable-material.md#c40412---develop-and-use-materially-different-continuations). Where earlier trials should teach us to change the next model, [reconsider the promise of independence](100-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms46---reopen-the-method-when-the-task-or-the-practice-changes). Check meanings, access and the cost of finding and carrying out the edits.

**Which differences are already settled?** On a common additive scale, link quantities by their known exact differences. Link a known value to zero. Add differences along a path, subtracting in reverse. The intermediate values cancel. If paths disagree, revisit the measurements and the identification of the quantities. With consistent differences and unrestricted shifts, a path settles the difference between its ends. Without a path, shift a whole connected group free of zero to change it while keeping the recorded differences. One known value per group suffices to recover all values.

**Which differences can a successor change?** Draw only the links for differences or values to keep. Their connected groups must each shift as one. For a requested change `d` in `y − x`, require `shift(y) = shift(x) + d`, even within one group. Start with zero shift at the reference. Follow requests, subtracting when going back. In each part disconnected from zero choose one initial shift freely. Two shifts required for one group prove a conflict. Otherwise these shifts work, given unrestricted integer steps, integer requests and joint editing. With incident links at hand visit each group once and each link at most twice.

For a freely adjustable `y − x`, take y’s group free of both x and the fixed zero. Shift that group alone to make the difference zero. This gives the reference model. Shift from there by the desired difference. Any intermediate settings drop out. This requires admissible, jointly feasible shifts throughout.

### C.37.MM:5 - Archetypal Grounding

Two accounts bear on the same stipulated preference relation over three alternatives. The first reports that A is preferred to B, the second that B and C are tied. With a shared population, comparison conditions and the premise that these judgments are readings of one complete and transitive weak order, the two claims imply that A is preferred to C. If a blank in the second table means “uncompared”, the tie is missing and the conclusion is open. The two files can remain as they are. A recipient needs the applicable interpretation of that entry and the grounds for the common relation. Observed human choices require evidence for any claim that this weak-order interpretation fits them.

An engineering team receives a design and an annual maintenance estimate of €12,000 for one service visit. The contract file identifies two possible charging arrangements. One charges €12,000 per visit. The other charges €12,000 per year for up to two visits. The signed schedule that selects the arrangement is missing. Both account for the old figure. For two visits next year the estimates are €24,000 and €12,000. The team can confirm that the service charge fits a €25,000 annual allowance under either arrangement, provided those are the only possible terms and the allowance covers that charge alone. With an €18,000 allowance, one arrangement fits and the other exceeds the budget. The team needs to establish which arrangement applies. Reconstructing the original estimate or pricing a third visit would also require further information. A wider commission to account for the system throughout its life may require additional engineering coverage under SYSE.7.

### C.37.MM:6 - Bias-Annotation

Readers commonly give precedence to the most precise-looking model. A model precise about functional behavior can omit a cost, construction or usage premise on which the recipient's decision turns. Recover the missing premise before preferring a format.

### C.37.MM:7 - Conformance Checklist

- The intended result, the modeled entities, each model's contribution and the indispensable relations are recoverable.
- The account tests whether the models admit a joint case. To establish possibility, exhibit a jointly admissible case with the outcome or prove that one exists. A guarantee covers every jointly admissible case and at least one such case exists. When one solution suffices, an unresolved value can leave one permitted choice that works throughout. To recover all options, check which of them are available under each reading. An inconsistent set is reported as a conflict.
- Successors can recover what their use requires, including the method and inputs for repeating, adapting or examining a derivation or grounds for an independent check. A revision satisfies changed and retained commitments together, or identifies the conflict or open question.

### C.37.MM:8 - Common Anti-Patterns and How to Avoid Them

A common title, shared file or new graph can hide a missing relation. Read its consequential links in ordinary terms and test the conclusion they are claimed to support. A publisher can also provide every governing convention while omitting an entire aspect the decision needs. Check coverage against the original assignment.

### C.37.MM:9 - Consequences

A recipient can identify why a joint conclusion holds, which question remains open and which work must be repeated when a premise changes. One usable edition reference can support several models.

### C.37.MM:10 - Architectural Rationale

The needed method concerns the relations required by the receiving use. C.13 governs a separate claim of collection or composition, and A.22 governs identity for a selected structure. The same work can be carried through in ordinary prose, a project account or a maintained registry.

### C.37.MM:11 - SoTA-Echoing

Megamodeling traces typed links to governing models. Architecture description selects views by concern. We still need grounds for joint inference (§4.2) and reproduction (§4.3). In bidirectional transformation, reading back checks an update. Partial requests leave values free. [Lens independence, §3.9](https://isa-afp.org/browser_info/current/AFP/Optics/document.pdf#page=12) relates independence to exchanging updates. Section 4.4 uses this to choose compatible edits when only certain source changes are allowed. Revisit the links when purposes or conventions change. To preserve opportunities alone, §4.4 derives what must stay constant from the work still promised after any further edits. Removing models with no permitted continuation uses the same reasoning as [keeping a practice going](139-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp46---keep-the-means-of-renewal-available).

[Singer](https://web.math.princeton.edu/~amits/publications/angular_synchronization.pdf#page=1) gives a path argument for exact angular differences. There the values wrap around. In §4.4 differences add on a line.

[Bézivin, Jouault and Valduriez, *On the Need for Megamodels*](https://s23m.com/oopsla2004/bezivin-megamodel.pdf) · [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) · [Stevens, *Maintaining consistency in networks of models*](https://link.springer.com/article/10.1007/s10270-019-00736-x) · [Bergmann, *Controllable and decomposable multidirectional synchronizations*](https://link.springer.com/article/10.1007/s10270-021-00879-w) · [Matsuda, Nguyen and Wang, *Lenses for Partially-Specified States*](https://link.springer.com/chapter/10.1007/978-3-032-22723-2_2)

### C.37.MM:12 - Relations

C.37 governs co-use for one action. C.37.MP relates different uses of representations of the same Method description or candidate account. C.2.1 supplies the identity of each model episteme, E.17.0 governs viewpoint and view when asserted, B.5.MR compares model commitments, and SYSE.7 applies this method in engineering.

### C.37.MM:End
