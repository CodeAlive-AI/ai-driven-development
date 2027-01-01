## F.2 — Source-Local Term Harvesting & Normalisation

**“Harvest the source’s own words, recover what they mean there, and stop before comparison.”**
**Type:** Architectural pattern.

> **Status:** Stable
**Depends on.** F.1 for question-relative source selection; F.0.1 **Source-Local Meaning Recovery**; E.10.D1 **Recovering What “Context” Means in Use**; A.7 **Strict Distinction**; A.11 **Ontological Parsimony**.
**Coordinates with.** F.3 **Source-Local Sense Clustering**; F.17 for an optional durable cell and basis relation; F.4 **SystemRoleKindDescription** when the recovered subject is a local system-role kind; F.9 only for an actual relation between distinct local meanings.
**Aliases (informative).** *source-local harvesting*; *local normalisation*.

### F.2:1 - Intent & applicability

**Intent.** Turn usage in an exact source and edition into a small, auditable set of source-local expressions and meaning claims. Keep the source's idiom and the explanation the intended reader needs, while leaving cross-source conclusions to their own comparison.

**Use this when.** You need a glossary or a short account of a source’s own expressions, their meanings and where each is used. For one disputed reading, F.0.1 may already give you enough. Use F.1 if choosing which sources to retain is still part of the work. Re-enter when the selected edition, passage, language, or interpretation basis changes enough to change meaning.

**Do not use this when.** The words are already recovered precisely enough for the receiving question, or the current task is to relate two local meanings; use F.9 for that relation. F.2 creates no global term, kind, assignment, behaviour, obligation, or storage scheme.

### F.2:2 - Problem Frame

Three mistakes recur even after the right sources are selected:

1. **Word-centrism.** A string such as *process*, *role*, or *service* is treated as though it carried one meaning everywhere.
2. **Over-normalisation.** Spelling or morphology is forced into a house style and source-specific cues disappear.
3. **Premature structure.** A short lexical note acquires behavioural, deontic, measurement, or kind claims that the source passage does not establish.

F.2 prevents these mistakes by tying each expression and local-sense claim to the exact source basis that supports it.

### F.2:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| **Uniformity vs locality** | Readers benefit from stable labels, but the source’s own idiom must remain visible. |
| **Parsimony vs recall** | Keep the harvest small while retaining rare terms that materially affect later reasoning. |
| **Didactics vs fidelity** | A Plain label should help a newcomer without widening the source-local claim. |
| **Speed vs safety** | Move quickly enough to support F.3 and F.4 without smuggling in a cross-source relation. |

### F.2:4 - Core idea (didactic)

For each needed use, name the **exact source and edition**, the relevant passage, and the **effective reference scheme** under which the passage is being read. Harvest an attested **LocalExpression**, choose a minimally edited **Local Normal Form (LNF)**, and explain its **LocalSenseClaim** at the detail needed by the receiving question. Add a separate label when a naming or didactic use needs it.

The ordinary result is a source-local lexical note. When later work needs a durable address for the meaning, F.17 can supply a `SchemeSenseCell = <ReferenceScheme, LocalExpression, LocalSenseClaim>`. State a basis relation when its support is established and that relation matters to the use. Keep the source, edition, passage, claim and any needed labels recoverable with the note. A relation to a meaning in another source is a separate F.9 question.

### F.2:5 - Minimal vocabulary (this pattern only)

* **Exact source basis** — the selected source, edition or version, relevant passage, and effective reference scheme needed to recover this use.
* **Attested phrase** — a short verbatim cue showing how the expression is used in that source.
* **LocalExpression** — the exact expression whose source-local meaning is being recovered.
* **Local Normal Form (LNF)** — the minimally edited surface used to cite that expression while preserving the source’s spelling, hyphenation, and casing.
* **Additional labels, when needed** — a source-faithful Tech designation and, for a stated didactic use, a Plain designation for the same local meaning.
* **LocalSenseClaim** — the claim saying what the expression means in this source use, at the least generality and sufficient detail needed by the receiving question.
* **Source-local lexical note** — the exact source basis, expression and LNF, meaning claim, supporting passages, and any labels needed by the receiving use. This is F.2's ordinary outcome.
* **Homonymy signal** — notice that the same string supports different local claims; this notice is not a relation between those claims.
* **SchemeSenseCell** — F.17’s optional three-part address, used only when durable reuse needs it.

### F.2:6 - Solution — three mental moves

#### F.2:6.1 - Move A — Recover the basis

Take a passage that contributes to the answer. Find the words for what happens, to whom or what, and on what terms. Try dropping a qualifier or replacing a phrase with the familiar term. Keep the wording that makes a difference to the answer or its grounds. For a glossary, recover how the source uses the words in its declared scope. For a question about the practice described, look for the wording of the relevant action or relation, including an expression that connects several passages.

Name the source and edition, locate the passages that support the meaning, and recover the effective reference scheme with F.0.1. Quote representative wording when it helps the reader recover that meaning. Keep each supported reading. If the basis leaves a choice open, say which distinction it fails to resolve.

#### F.2:6.2 - Move B — Name the local meaning faithfully

Ask: **“How does this source express the meaning?”**

Choose the LNF with minimal editing and explain the LocalSenseClaim. When the receiving use needs an additional label, keep the Tech designation in the source's idiom; where the Tech wording presupposes unfamiliar knowledge, use familiar terms for the same action, relation or object in the Plain designation. Preserve meaningful head nouns and modifiers. To test a shorter explanation, put it back into the source rules and exceptions that use it. If it replaces an operation, follow what a reader with the intended preparation can actually work out from its inputs. Which choices, grounds and intermediate results must still be available at the next step? Check both directions. Under the same assumptions, does each version still warrant the other's conclusions throughout the required range? A case admitted by just one defeats that comparison. Restore any lost condition and try again. Include a source-grounded equation, obligation or kind criterion when it is part of that meaning. Establishing a factual instance, performance, obligation or classification remains a separate claim under its direct pattern.

#### F.2:6.3 - Move C — Fence the result

Ask: **“What has this source use not established?”**

A local reading establishes what the expression denotes in its source. For a proposed correspondence compare the pairs `⟨ReferenceScheme, LocalSenseClaim⟩`. Use F.9 for different pairs, including within one source. Wording alone can change while the pair stays the same. When the question is whether particular work followed a process, recover the method and the performed actions through F.11. Matching words across two records cannot establish performance.

### F.2:7 - Normative guard-rails

1. **Basis visible.** Every harvested expression **MUST** name the exact source and edition and the effective reference scheme needed to recover its meaning.
2. **Idiomatic normalisation.** LNF **MUST** preserve meaningful source spelling, hyphenation, casing, and modifiers with minimal edits.
3. **Registers when used.** A Tech designation remains source-faithful. A Plain designation is added for a stated didactic use and must explain the same meaning with the same scope and conditions, including time where relevant.
4. **Minimal generality.** The LocalSenseClaim **MUST** say no more than the source use and receiving question require.
5. **Category hygiene.** A lexical note **MUST NOT** stand in for behaviour, obligation, measurement, kind, assignment, Work, or evidence.
6. **No cross-source claim.** F.2 **MUST NOT** assert equivalence, subsumption, similarity, permission, or transfer between local meanings.
7. **Edition and language honesty.** When edition or language changes meaning, recover a distinct source-local claim and interpretation basis.
8. **Parsimony.** Keep expressions that the receiving use depends on, including a qualifying phrase that changes the meaning of a familiar head word.

### F.2:8 - Micro-examples

> One worked note below supplies the exact source basis. The other items are recognition cues for candidate expressions; complete their source, edition, passage, effective scheme and attested use before relying on them as lexical notes. Their proximity asserts no relation.

* **BPMN 2.0 (2011), effective BPMN scheme** — expression and LNF `process`; Tech **process**; Plain **description of how activities proceed**. In [Chapter 10, p. 145](https://www.omg.org/spec/BPMN/2.0/PDF#page=175), find which flow elements constitute the Process, what work it describes and how the graph depicts it.
* **Worked note — [W3C PROV-O Recommendation, 30 April 2013, §3.1, Starting Point Terms](https://www.w3.org/TR/2013/REC-prov-o-20130430/#description-starting-point-terms).** Receiving question: what does `prov:Activity` mean in this source? Effective scheme: the PROV-O vocabulary of that edition, with `prov` denoting `http://www.w3.org/ns/prov#`. Expression and LNF `prov:Activity`; Tech **activity (PROV-O)**; Plain **occurrence over time that acts on or with entities**; LocalSenseClaim: “Something that happens over a time interval and involves acting on or with entities.” Attested cue: “occurs over a period of time”. The note answers this local question; no durable cell or cross-source relation is needed.
* **ITIL 4 (2020), selected service-management use** — expression and LNF `service-level objective`; Tech **SLO**; Plain **service target**; claim: “A target value or range for a service characteristic.”
* **NIST RBAC.** For the permission-grouping sense use [NISTIR 7316, glossary](https://nvlpubs.nist.gov/nistpubs/legacy/ir/nistir7316.pdf#page=54). Check the 2004 standard separately if that edition governs. **RBAC in NISTIR 7316** uses the expression `role` (LNF `role`). Here the technical label **access role** refers to a **group of permissions**. Check the permissions grouped under that name before relying on a claim about access.
* **SOSA/SSN (2017), SOSA scheme** — expression and LNF `observation`; Tech **observation**; Plain **act of observing**; claim: “An act applying a procedure to a feature of interest to obtain a result.”
* **IEC 61131-3, candidate expression `task`.** A possible plain reading is “unit that invokes programs on a cycle or in response to an event”. Find the applicable edition and runtime clause and check which invocations it covers before using that reading in a lexical note.

### F.2:9 - Didactic heuristics (informative)

* Keep the source attached to the expression when you use it, as in “process in BPMN 2.0” and “activity in PROV-O”.
* Prefer the source’s head noun and meaningful modifier: do not shorten *service-level objective* to *objective*.
* Preserve spelling or case when it carries source signal.
* Compress from attested use, not from a neighbouring theory.
* When *role*, *function*, *process*, or another trigger word appears, identify what the source passage is about before choosing a label.

### F.2:10 - Anti-patterns & remedies

| # | Anti-pattern | Symptom | Why harmful | Remedy |
| --- | --- | --- | --- | --- |
| **A1** | Global normal form | One canonical label displaces the expressions used in the sources. | Readers lose distinctions or the means to find the passage. | Keep an LNF for each source use, even when the forms coincide. Use F.9 for a relation between distinct meanings. |
| **A2** | String = meaning | Identical spelling is treated as one concept. | Homonyms such as *role* and *process* collapse. | State source, scheme, and LocalSenseClaim before comparison. |
| **A3** | Over-normalisation | Case, hyphens, or modifiers are removed for consistency. | Source cues and citations become unreliable. | Make only minimal edits. |
| **A4** | Headless multiword | *Service-level objective* becomes *objective*. | Scope disappears. | Preserve the meaningful compound. |
| **A5** | Meaning used as factual warrant | A gloss is used to establish that a substantive condition holds in an instance. | Explaining an equation, duty or kind criterion does not establish its application to an instance. | Preserve defining content in the explanation; test the substantive claim under its direct pattern. |
| **A6** | Cross-source folding | “BPMN process ≈ PROV activity” appears in F.2. | A relation and its losses are hidden. | Leave the comparison to F.9. |
| **A7** | Edition blur | A source name has no edition although usage changed. | The claim cannot be replayed. | Name the exact edition and recover the changed meaning afresh. |
| **A8** | Dialect elevation | A tool keyword list is treated as the whole domain. | One source use displaces other evidence. | Keep it as one exact source basis. |
| **A9** | Tail chasing | Hundreds of unused terms are harvested. | Signal and working memory are diluted. | For a glossary, keep to its agreed scope. For a practical question, start with the words for the action or relation. Keep the expressions needed to understand it (§6.1). Test uncertain readings in the source with F.0.1. |
| **A10** | Fake Plain label | Tech and Plain repeat the same jargon. | Both versions still require the same unexplained term. | Explain what the term denotes in words the intended reader can already use. Check the scope in both directions under §6.2. |
| **A11** | Design-time and run-time blur | A design expression is glossed as an occurrence, or conversely. | MethodDescription and Work collapse. | State the claim supported by the source passage and route the distinction through F.11, A.3, and A.15. |
| **A12** | Cross-language collapse | Bilingual expressions are merged because a dictionary aligns them. | Normative and idiomatic differences vanish. | Recover each source use. If distinct meanings need to be related, use F.9. |
| **A13** | Alias inflation | A new technical term is invented “for clarity”. | It competes with the source and hides provenance. | Keep inventions, if needed, only as bounded Plain labels. |
| **A14** | Role–status conflation | RBAC *role* is glossed as an acting system role. | Permission and agency claims mix. | Say **access role (RBAC)** and use E.10.ROLE and F.4 for any system-role claim. |

### F.2:11 - Further recognition cues

These cues suggest readings to investigate. First recover the source passage and its interpretation. Use a completed note where available.

#### F.2:11.1 - Enactment and sensing

Use the completed PROV-O note as one source-backed input. The BPMN, SOSA/SSN and ITIL cues still need their exact source bases before they can be used as lexical notes. After that recovery, a writer can ask how an SOSA observation result relates to an ITIL service target; listing the expressions together does not establish sameness between BPMN *process* and PROV *activity*.

#### F.2:11.2 - Control and services

* **State-space control.** Does `actuation` mean a signal applied to influence plant state or output? Locate the source’s distinction between command and response.
* **IEC 61131-3.** For `task` check which invocations the applicable runtime clause covers (§8).
* **ITIL Foundation: ITIL 4 Edition (AXELOS, 2019), §5.2.5, Incident management** — `incident`. The source defines it as “An unplanned interruption to a service or reduction in the quality of a service.” A qualifying interruption may be unreported. If a contract starts its response clock at notification, establish that event separately.

For the reported fault, establish whether the service suffered the interruption or reduction in quality described by the source. A record of an outage alone can fit both a planned stop and an unplanned interruption. If that difference decides the classification, compare the authorised maintenance window and equipment with the operator’s actions and the events that interrupted the service. An unrelated failure can coincide with a scheduled stop. For a contractual question about the response clock, apply its agreed start condition.

#### F.2:11.3 - Kind, method, and knowledge sources

* **OWL 2 profile source** — `subClassOf`; Plain **class inclusion**; claim: “Every instance of the first class is an instance of the second.”
* **Formal concept analysis.** Under the incidence relation, a `formal concept` pairs a set of objects with all their shared attributes and includes all objects with those attributes.
* **SPEM 2.0 and ISO 24744.** Recover what each source means by `method` separately. Try ‘way of doing’ in the rules or examples that rely on each meaning. Check which operations, conditions and distinctions a user could still recover. If the source distinguishes a reusable description from the way it describes, does the gloss still tell the reader which one is at issue?
* [SOSA/SSN (2017), §4.8.2.1](https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/#SOSAProcedure). The label “observation recipe” narrows `sosa:Procedure`. The reusable instructions can also specify how to take a sample or operate an actuator.

Classifying an FCA concept as a root kind or identifying a Method from a procedure description requires a separate claim under the relevant pattern. Once recovered, the source meanings can inform those judgements.

### F.2:12 - Reasoning from a source-local meaning

1. **Localise.** Interpret the expression in the exact source use under examination.
2. **Recover.** Identify the edition, passage, effective scheme, and source-local claim.
3. **Normalise minimally.** Choose an LNF that preserves the source’s idiom.
4. **Label when needed.** Keep the source-faithful designation; add a Plain label when the intended reader needs help recovering that meaning from the Tech designation. Explain the same meaning in available terms (§6.2).
5. **Check scope.** Recover missing conditions or covered uses and remove any extensions the passage does not support.
6. **Signal homonymy.** Flag the same spelling with distinct local meanings. Leave any proposed relation for F.9.
7. **Stop.** When the local note is clear enough for the receiving question, stop without adding a cell or comparison for the sake of completeness.
8. **Address only when needed.** Use F.17’s three-part cell when later reuse requires stable addressability.

### F.2:13 - Relations

**Builds on:**

- Use the selected sources and editions, the receiving question and each source’s contribution to answering it. If the source cut still needs justification, use **F.1** for that comparison.
- Use **F.0.1 Source-Local Meaning Recovery** to recover the exact source-local claim.
- Use **E.10.D1** when vague *context* wording hides source, scheme, scope, situation, or use.
- Use **F.17** for a durable `SchemeSenseCell` and basis relation only when later reuse needs that address.

**Constrains:**

- **F.3** clusters exact expressions and local claims under one effective scheme; it does not infer sameness across sources.
- **F.4** may cite an exact F.17 cell when a local system-role-kind description needs it; a harvested expression establishes no kind.
- **F.9** receives exact local meanings only when a proposed use needs an actual relation between them. F.2 supplies no Bridge, equivalence, direction, or use licence.

**Used by.** Part C patterns may cite the exact source expression and local-sense claim. The direct subject pattern still defines or constrains the value in the current claim.

### F.2:14 - Migration notes

1. **New edition.** Recover the changed passage and scheme; keep the earlier note if its source use remains relevant.
2. **Idiomatic correction.** Repair the LNF without silently changing the LocalSenseClaim.
3. **Ambiguity in one source.** If the arguments or conclusions differ, use F.3 to test whether the meaning changed or just the facts of the case.
4. **Language change.** Determine whether the language edition changes source wording, reference scheme, or both; do not merge by translation alone.
5. **Tail pruning.** Remove working notes that do not affect an active question; preserve cited source evidence elsewhere as required.
6. **Tool dialect.** Keep it as one exact source basis and do not let it define other sources’ idiom.

### F.2:15 - Acceptance tests

#### F.2:15.1 - Static conformance

* **SCR-F2-S01 (basis).** Every note names the exact source and edition and the effective scheme required to recover the claim.
* **SCR-F2-S02 (idiomatic LNF).** Each LNF preserves meaningful spelling, hyphenation, casing, and modifiers.
* **SCR-F2-S03 (registers when used).** Tech reflects the source. A Plain explanation preserves the same conditions and scope.
* **SCR-F2-S04 (lexical boundary).** No note substitutes for behaviour, obligation, measurement, kind, assignment, Work, or evidence.
* **SCR-F2-S05 (no cross-source claim).** F.2 asserts no equivalence, hierarchy, transfer, or permission between local meanings.
* **SCR-F2-S06 (minimal generality).** Each LocalSenseClaim is no broader than its source use and receiving question.

#### F.2:15.2 - Regression

* **RSCR-F2-E01 (edition change).** A changed edition produces a newly recovered claim only where meaning changed; earlier source identity remains visible.
* **RSCR-F2-E02 (normaliser stability).** LNF edits do not silently widen or narrow the claim.
* **RSCR-F2-E03 (language honesty).** Translation does not create unproved sameness.
* **RSCR-F2-E04 (no stealth relation).** New notes still contain no cross-source identity or use claim.
* **RSCR-F2-E05 (head-term focus).** The working set remains small and tied to the downstream questions it must answer.

### F.2:16 - Didactic distillation

> “Name the exact source and edition, find the relevant passages, and say under which reference scheme you are reading them. Keep the source's own expression and explain its local meaning. Add a separate label when the receiving use needs it, preserving the same meaning. Stop when that answers the question. Use F.17 when a stable address is needed, and F.9 when a relation between two local meanings must be tested.”

### F.2:End
