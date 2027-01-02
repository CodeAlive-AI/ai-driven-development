## F.0.1 - Source-Local Meaning Recovery

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### F.0.1:1 - Problem frame

> **One-sentence summary.** Recover what one expression means in one exact source passage before comparing, translating, or reusing it elsewhere.

Use `F.0.1` when a word in an already selected source may be read in more than one way and the reading can change the present answer or action. Name the exact source and edition, state the source-local meaning in ordinary language, and point to what in the passage supports it over the alternative. If several readings survive, check which answers or actions still depend on the difference.

One sentence can answer a question about meaning. “In OMG BPMN 2.0.2, §10.1, *Process* names the flow elements describing how work is to proceed.”

**What changes in practice.** The meaning and its source are inspectable from one statement. Add a formal result only when a named receiving use needs it.

**Not this pattern when.** Use an already clear source claim directly when no lexical distinction changes the work. Use `F.1` when the open question is which sources can change the answer, `F.0.2` when several source ontologies must be compared for one receiving claim, and `F.18` when the problem is selecting an FPF term after the subject is settled. When the problem is not lexical, use the rule that defines or tests the exact entity, relation, claim, measurement, permission, or Work question. Use `F.9` to test a correspondence between recovered local meanings when the question depends on that relation.

### F.0.1:2 - Problem

A string does not identify one meaning across sources. The same spelling can denote different kinds of subject; for example, *process* can name a designed structure or a performed occurrence. If the source, edition, and passage disappear, a later claim can silently change its entity, relation, time stance, or intended use.

Requiring a full source survey, durable cell, provenance record, reliance disposition, or assurance claim for every word makes ordinary reading needlessly expensive. Recover one local meaning first and show when further work is needed.

### F.0.1:3 - Forces

| Force | Tension |
| --- | --- |
| Local fidelity vs later reuse | The answer must stay true to its source while remaining available to later work. |
| Inspectability vs readable prose | Keep the source and edition recoverable. Repeat them where the reference would otherwise be ambiguous. |
| Cheap answer vs durable address | One sentence may close the question; repeated or cross-source use may need an exact reusable cell. |
| Useful relation vs false sameness | Two meanings may stand in a useful relation, but shared wording, similarity, or a family label does not establish it. |
| Continuity vs revision | Historical meanings remain citable. If a premise changes, reopen only the uses that relied on it. |

### F.0.1:4 - Solution — recover locally, strengthen only for use

#### F.0.1:4.1 - Recover one source-local meaning

1. **Name the question.** What does the reader need to understand or do, and what would reading this expression differently change? The question may concern the wording itself or something the passage describes.
2. **Identify the source.** Give the exact source and edition. A discipline or shelf label is not enough.
3. **Locate the passage.** Point to the claim, definition, example, rule, or other passage used.
4. **Find and test the readings.** If the meaning is uncertain, [find the action or relation in the source](07-f-2-source-local-term-harvesting-normalisation.md#f261---move-a--recover-the-basis). Read the sentence with a blank in place of the expression. Use the surrounding words, conditions and examples to propose what could fill it. If the missing expression is itself an action or relation, take its participants and ask what the source says happened, was required or became possible between them. Recover [who or what can play that part](08-f-3---source-local-sense-clustering.md#f362---split-incompatible-argument-patterns), when and under what conditions. Does the passage describe what happens, what can happen or what someone must do? When the expression recurs, ask which occurrences the source gives one meaning and which can shift. A definition can carry through a procedure even where the practitioner has a choice of different objects answering to it. Substitute the readings together in the passages that rely on them, including any exceptions. Where the same object must be used again, carry the first choice forward. For each supported combination, what would the passage permit, exclude or require? Check its definitions and statements in context. Preserve the source's distinction between a description and an occurrence. A supplied interpretation supported by the passage can settle the use. For a reading without that interpretation, remove it from the premises. Show how the passage and the conventions available to the reader still support the reading or which alternatives remain. To establish what someone actually inferred independently, use evidence of their reasoning and of the help available to them then.
5. **Return the meaning to the question.** If the reader asked what the expression means here, give the supported reading. Where several survive, give any conclusion they all support. State what still depends on the reading and what would distinguish the alternatives. If the passage supplies a premise about the subject, use it in the inference the reader needs. To decide whether work followed a described process, for instance, identify the applicable conditions. Who may or must do what, in what order and with what freedom to choose? Compare the permitted ways of proceeding with evidence of who actually did what and when (F.11).

The source, edition, expression, passage, and plain meaning are the ordinary minimum. A brief scoped heading may keep an already established source in view; repeated source tags are unnecessary when the reading remains unambiguous.

#### F.0.1:4.2 - Add a durable address only when it earns its cost

Create one F.17 `SchemeSenseCell <ReferenceScheme, LocalExpression, LocalSenseClaim>` only when stable reuse, a later claim, a named receiver, or an actual relation to another local sense needs an exact address. The effective ReferenceScheme keeps the source and edition recoverable; the LocalSenseClaim states the meaning rather than hiding it in a label.

State an obtaining `LocalSenseBasisRelation` only when the support relation from an exact basis episteme to that cell is current and supported. Identifying a source, stating that support relation, relying on it in a later use, and assuring that reliance are four different claims. Use A.10 and B.3 only for the latter questions.

When a source fixes a designed-versus-performed distinction or another time stance, put it in the local sense claim or its exact basis. Do not make an edition label or separate container stand in for the distinction.

#### F.0.1:4.3 - Relate different local meanings only when the relation is current

A shared label, close paraphrase, common superclass, table row, embedding score, or family membership does not establish identity or another relation. First recover each source-local meaning separately. A change of wording alone can concern designation. Compare the interpreted claims even within one source. If the question requires an exact correspondence and the cells differ in their ReferenceScheme or LocalSenseClaim, test it with F.9. Two designations under the same scheme and sense claim need no such relation.

F.9 can leave the relation open or rule it out. For an established relation, identify the two cells, the kind of relation, the orientation of its endpoints and the profile under which it holds. For a proposed use, identify the action, its direction, the correspondence rule and the loss the recipient can tolerate. Test suitability under F.9 §4.2. State a supported affirmative or negative judgement as a separate C.2.1 claim about this Bridge and this use. If neither follows, say what remains to be established. Changing this use claim does not change the Bridge. Neither the relation nor the claim by itself permits translation, substitution, or row membership, establishes reliance or authorization, or shows that the action occurred. A chain alone does not establish a direct relation between its endpoints.

#### F.0.1:4.4 - Recover old Context-shaped artifacts only for a current reliance

An old Context Card or two-part SenseCell remains a historical episteme or representation under its original edition. Do not relabel it as a current F.17 cell.

When a current claim or action relies on it, recover only the values that use needs: for example, the exact source and edition, expression, source-local claim, passage, effective scheme, claim scope, or obtaining relation. If a needed value cannot be recovered, return the exact unresolved value and reopen only the dependent claim or action. Keeping an artifact in an archive does not require migration.

#### F.0.1:4.5 - Minimal conceptual objects

| Object | What it is | What it is not |
| --- | --- | --- |
| Source-backed meaning statement | A plain answer tied to one exact source passage. | A new kind, container, relation, or assurance result. |
| `SchemeSenseCell` | F.17's durable address for one expression and local sense claim under one effective ReferenceScheme. | The ordinary first result or a container of source doctrine. |
| `LocalSenseBasisRelation` | A current direct support relation from an exact basis episteme to the cell. | Automatic provenance, reliance, or assurance. |
| F.9 Bridge | An actual semantic relation between distinct recovered cells under its applicable relation profile. | A proposed use, a bounded-use claim, permission, reliance, authorization, or evidence that an action occurred. |
| Short source note | An optional readable representation of already recovered source information. | A form whose presence establishes meaning or admission. |

#### F.0.1:4.6 - Invariants

1. Every load-bearing local meaning has a recoverable source, edition, and passage.
2. A plain source-backed statement may be the complete result.
3. A `SchemeSenseCell` is created only for a named durable use and keeps scheme, expression, and claim distinct.
4. A basis relation is stated only when it obtains; reliance and assurance remain separate.
5. Keep the local meanings separately identifiable. An established relation supports only the correspondence its profile specifies.
6. Designed and performed readings do not become identical through shared wording.
7. A changed edition, passage, or relation reopens only claims and uses that relied on the changed premise.
8. Historical artifacts remain historical; current recovery does not require corpus-wide relabelling.

#### F.0.1:4.7 - Readable reasoning moves

- **Local reading.** “This source passage uses *t* to mean *m*.”
- **Durable address.** “This receiver needs to cite that exact reading independently of the text around it. Give it an F.17 cell under the effective source scheme.”
- **Basis.** “This exact source episteme supports the cell through a current `LocalSenseBasisRelation`.”
- **Cross-source relation.** “The two recovered cells stand in this stated F.9 relation under this relation profile.” For a proposed use, report what the check establishes. If settled, “A separate C.2.1 claim says whether that Bridge is suitable for this action, direction, correspondence rule, and tolerated loss.” If open, identify the missing grounds.
- **No transitive shortcut.** Two established relations through an intermediate meaning do not establish a direct third relation.
- **Affected-only reopening.** A changed source premise reopens the claims that used it, not every claim that cites the edition.

These examples illustrate the reasoning; they prescribe no storage format or workflow record.

### F.0.1:5 - Archetypal Grounding

#### F.0.1:5.1 - Entry, stop, and continuation

What in the passage favours one reading? Give the answer with its source, retaining live alternatives that could change the use.

Continue only for the next result you need:

- `F.1` for a question-relative source cut;
- `F.17` for a durable local-sense address and, when current, its basis relation;
- `F.9` for an actual relation between distinct recovered cells;
- `F.0.2` for a bounded comparison or synthesis among source ontologies;
- `F.18` for naming after the subject distinction is settled; or
- the rule that defines or tests the exact entity, relation, claim, measurement, permission, or Work question, with the pattern ID as locator.

#### F.0.1:5.2 - Compact worked results and recognition cues

A **worked result** below names the exact source, edition, passage, and meaning used. A **recognition cue** only marks a likely false friend; it establishes no local meaning until those four values and their connection are established. An archivist's reading of the cited clause may supply them. Reporting that reading and independently interpreting the clause are different contributions. This distinction lets readers use examples from several fields while seeing which readings still need source work.

##### F.0.1:5.2.1 - *process* and *activity*

- **Worked result — [OMG BPMN 2.0.2, §10.1, p. 143](https://www.omg.org/spec/BPMN/2.0.2/PDF#page=173).** The note below Figure 10.1 identifies *Process* by its flow elements. Their arrangement describes the designed flow of activities. The same design can govern executions with different throughputs.
- **Worked result — W3C PROV-O Recommendation (30 April 2013), §3.1, Starting Point Terms.** *Activity* denotes something that occurs over a period of time and acts upon or with entities, including using or generating them.

A request about the two expressions may end with their local meanings. If the reader needs a reusable cross-source correspondence, recover the two F.17 cells and test the proposed F.9 relation, including what it preserves about concurrency or traces. To decide whether Tuesday’s work followed the process, use F.11 and A.15.1. Find the applicable process specification and evidence of the actions and ordering in that execution. The source terms can retain their meanings whether the work followed the plan or departed from it.

##### F.0.1:5.2.2 - *actuation* and *control output*

- **Recognition cue — control theory.** If *actuation* may mean a signal applied to plant actuators, select one exact control-theory publication, edition, and passage before using that reading.
- **Recognition cue — IEC 61131-3.** If *control output* may mean a program-produced value sent to field I/O, identify the exact edition and clause before using that reading.

For a comparison of the two expressions, recover both readings before testing a semantic correspondence under F.9. To establish that a particular program output commanded an actuator, trace the output through the I/O configuration and operating regime. To establish the actuator’s response, examine the corresponding observation. Hardware and scan-cycle limits can affect those conclusions.

##### F.0.1:5.2.3 - *observation* and *service metric*

- **Worked result — W3C SOSA/SSN Recommendation (19 October 2017), §4.3.2.2, `sosa:Observation`.** *Observation* denotes the act of carrying out a procedure to estimate or calculate a value of a property of a feature of interest.
- **Recognition cue — ITIL 4.** If *service-level metric* is used for a quantity that evaluates a service-level objective, identify the exact ITIL 4 publication, edition, and passage before using that reading.

The verified SOSA reading alone establishes no service-metric relation. Once the second reading is source-backed, a named use may ask whether the observation supplies evidence for that metric; that is a subject relation, not lexical identity or same-row membership.

##### F.0.1:5.2.4 - *subclass-of* and *is-a*

- **Worked result — W3C OWL 2 Structural Specification and Functional-Style Syntax, Second Edition (11 December 2012), §9.1.1, Subclass Axioms.** `SubClassOf(CE1 CE2)` states that the first class expression is a subclass of the second.
- **Recognition cue — engineering glossary.** If *is-a* is being used as a less formal kind-of relation, identify the exact glossary, edition, and entry before relying on that reading.

Keep the formal reading and the open question separate.

##### F.0.1:5.2.5 - *permission* and RBAC *role*

- **Worked result — W3C ODRL Information Model 2.2 Recommendation (15 February 2018), §2.6.1, Permission Class.** A Permission allows an action on an Asset when its refinements and constraints are satisfied and its duties are fulfilled.
- **Recognition cue — NIST RBAC.** If *role* is being used for an access-control grouping through which permissions are assigned, identify the exact NIST publication, edition, and passage before using that reading.



#### F.0.1:5.3 - Quick checks for later use

- **String check.** If the only evidence is the same spelling, no cross-source relation has been established.
- **Stance check.** If one source describes a design and another a performed occurrence, state that difference before any relation or row use.
- **Direction check.** Preserve the direction and limits of the actual relation; a reverse or broader reading needs its own support.
- **Chain check.** Keep intermediate meanings and accumulated loss visible; test a direct endpoint relation separately when needed.
- **Contradiction check.** Keep incompatible claims about the same cells explicit. Check the direction and conditions of each. If the dispute matters to the work, try the proposed use on each reading and identify the step that still needs grounds (§4.1).
- **Row check.** A teaching contrast in F.7 can keep the entries distinct without asserting a relation. For a claim that relies on an F.9 relation, establish it and assess the intended use separately. Neither a shared label nor a confidence score can do that work.

#### F.0.1:5.4 - Quick reference

- **Ordinary result:** a plain account of the supported reading or the alternatives still open.
- **Durable local meaning:** an optional F.17 `SchemeSenseCell`.
- **Current support:** an optional obtaining `LocalSenseBasisRelation`.
- **Different local meanings:** keep the readings distinct. Use separate cells when exact addresses are needed and F.9 to test a required correspondence.
- **Source selection:** F.1; **synthesis:** F.0.2; **naming:** F.18; **subject reasoning:** the defining or testing rule for the recovered claim.

> What does the reader need from this passage? Identify its source and edition, locate the expression, use its context to suggest possible readings and try them in the source’s own instructions, examples or claims (§4.1). Give the reading or readings the passage supports. If that settles the question, finish there. If the question concerns the subject described, use the recovered meaning to establish the relevant claim. Give the meaning a durable address when a later use needs one.

### F.0.1:6 - Bias-Annotation

- **Gov.** For a question about the definition a body adopted, establish the body’s authority, the operative edition and the meaning it sets there. For a question about a reported event, establish the event on its own grounds. Authorship or popularity alone establishes neither.
- **Arch:** The pattern favors recoverable local meanings and explicit relations over one global vocabulary or universal container.
- **Onto/Epist:** A word, a local-sense claim, its subject, its source, a basis relation, and a receiving claim remain different.
- **Prag:** Ordinary use is one sentence and one citation; stronger objects and assurance are conditional.
- **Did:** Plain worked cases come before formal designators. A scoped source heading may reduce repetition without hiding the source.
- **Scope:** The pattern recovers meaning. It does not establish source truth, source adequacy, relation obtaining, permission to substitute, or assurance.

### F.0.1:7 - Conformance Checklist

#### F.0.1:7.1 - Static checks

- **SCR-F01 (Recoverable source).** Every load-bearing local meaning identifies the exact source, edition, and passage directly or through an unambiguous scoped reference.
- **SCR-F02 (Plain first result).** The passage supports the stated reading, with unresolved alternatives where relevant. Where the passage supplies a premise for a further conclusion, its contribution to that conclusion is identifiable.
- **SCR-F03 (Conditional cell).** A `SchemeSenseCell` appears only for a named reuse, claim, receiver, or relation need and keeps ReferenceScheme, LocalExpression, and LocalSenseClaim distinct.
- **SCR-F04 (Separate support).** A `LocalSenseBasisRelation` is asserted only when current; source identification, reliance, and assurance are not inferred from it.
- **SCR-F05 (No string identity).** Shared wording, family, score, or row does not establish a relation between local senses.
- **SCR-F06 (Explicit relation and use).** Every claimed cross-local relation uses exact F.17 endpoints and the applicable F.9 relation profile. For a proposed use, check what the evidence supports (F.9 §4.2). If the grounds settle the question, a separate C.2.1 claim affirms or denies that the Bridge suits the proposed action in this direction under the stated rule and tolerated loss. Leave suitability open when neither judgement is warranted.
- **SCR-F07 (Temporal honesty).** Designed descriptions and performed occurrences remain distinct wherever the source fixes that difference.
- **SCR-F08 (No subject capture).** The local gloss does not redefine the subject's behaviour, deontics, measurement, kind, proof, or work rules.

#### F.0.1:7.2 - Regression and evolution checks

- **RSCR-F01 (Affected edition change).** A changed edition or passage reopens only local claims and later uses that relied on the changed content.
- **RSCR-F02 (Endpoint change).** A changed cell claim or stance triggers recheck of relations and uses that cite that endpoint.
- **RSCR-F03 (Composition guard).** A relation chain alone establishes neither a direct endpoint relation nor unrestricted substitution.
- **RSCR-F04 (Source-cut relevance).** Reopen F.1 only when the receiving question or use, a relied source role, known rival, counterexample, or transfer limit changes.
- **RSCR-F05 (Historical recovery).** An old Context-shaped artifact is recovered only for a current reliance; missing values return as exact unresolved inputs.

### F.0.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Global term | A load-bearing word has no recoverable source reading. | Name the exact source and passage and state the local meaning. |
| String-match identity | The same label in two sources is treated as one meaning. | Recover both meanings. Test a correspondence under F.9 if the answer relies on one. |
| Edition blur | A source is cited without the edition that fixes the reading. | Identify the edition and reopen only affected uses when it changes. |
| Domain equals source | “Control” or another shelf label is treated as one vocabulary. | Identify the source or practice behind the label and state its claim. |
| Time-stance confusion | A design description and a performed occurrence are treated as the same thing. | State the source-local distinction and any supported relation. |
| Mixed local-sense claim | A lexical gloss absorbs behaviour, permissions, measurement, or proof rules. | Keep the meaning statement local, then use the defining or testing rule for each non-lexical claim. |
| Relation by similarity | A score, paraphrase, or common row is treated as an obtaining relation. | Use it only to guide inspection; state the exact relation if supported. |
| Heavy first answer | A cell, record, reliance account, and assurance package are required before one word can be understood. | Return the plain source-backed statement first and add stronger objects only for named uses. |
| Historical relabelling | An old Context Card is renamed into a current cell without recovering its values. | Keep it historical and recover only the values needed by the current reliance. |

### F.0.1:9 - Consequences

Local meanings become inspectable and revisable without forcing a global vocabulary. A reader sees when source selection, synthesis, naming, subject reasoning, or a cross-local relation is the next question. When one sentence and a citation answer the question, the reader can stop before preparing a reusable cell.

Making the source, edition, passage, and meaning explicit takes judgment. Creating a reusable cell or establishing a relation takes additional work. Undertake it only when a present or later use needs it.

### F.0.1:10 - Rationale

Recover the meaning from the passage where the source uses the expression. When the passage settles the question, this avoids the cost of a wider comparison. Starting with the source passage prevents a later comparison from rewriting the source before the commonality or difference is known. Keeping durable cell identity in F.17 and cross-local relations in F.9 prevents local recovery from becoming a second ontology or relation catalogue.

Choose any further work by what remains to establish. F.1 helps select a source basis, F.0.2 develops an account from consequentially different source claims, and F.9 tests a proposed relation between local meanings. Several sources may give the same sufficient answer.

### F.0.1:11 - SoTA-Echoing

| Current practice line and exact sources | Decision and effect in `F.0.1` | Limit kept visible |
| --- | --- | --- |
| ISO 1087:2019 and ISO 704:2022 distinguish objects, concepts, definitions, and designations. | **Adopt, with a boundary.** Recover the source-local designation and concept contribution before comparison. | Standard status establishes neither one universal vocabulary nor the receiving claim. |
| Kapferer and Zimmermann, *Domain-driven Architecture Modeling and Rapid Prototyping with Context Mapper* (2021), keep a software-domain model and language within a named DDD boundary and make inter-boundary relations explicit. | **Adapt as a software-domain example.** Use that boundary only when a DDD bounded context is the subject being described. | It does not warrant a transdisciplinary `U.BoundedContext` or make that object the source of all meaning. |
| Abd Nikooie Pour et al., *Results of the Ontology Alignment Evaluation Initiative 2025* (2025); Giglou et al., *LLMs4OM* (2024); Hu and Ichise, *From Matching to Retrieval: A New Role for LLMs in Ontology Alignment* (2025); and Qiang et al., *OAEI-LLM* (2024). | **Adapt.** Use lexical, structural, retrieved, or model-produced correspondences to find candidates worth inspecting; establish an F.9 relation only from the exact recovered senses and its relation profile. | A benchmark result, similarity score, or model answer establishes neither semantic identity nor the separate C.2.1 claim that a Bridge suits a receiving use. |
| W3C SHACL (2017) and DCAT 3 (2024) separate constraints, validation, catalog metadata, versions, and provenance from described subject claims. | **Adapt.** Keep source and edition metadata recoverable and use a compact source note when useful. | Metadata form, validation, or provenance establishes neither meaning, truth, reliance, nor assurance. |

Together, these choices support a plain local answer, with a durable address or explicit relation added only when the receiving use needs it. A Bridge's suitability for that use remains a separate judgment.

### F.0.1:12 - Relations

- `F.17` defines `SchemeSenseCell` and `LocalSenseBasisRelation`.
- use `F.1` to select exact sources and editions for one receiving question and use.
- `F.0.2` compares or synthesizes several source ontologies after their meanings are recovered.
- `F.2` and `F.3` support term evidence and local-sense clustering when those heavier moves are needed.
- Use `F.7` for Concept-Set rows and `F.9` for actual cross-local relations and their bounded uses.
- Use `E.15` for edition continuity, supersession, and affected-premise reopening.
- Use `A.10` for evidence use and reliance and `B.3` for assurance.
- Use `F.18` for term choice after the subject distinction is settled.

### F.0.1:End
