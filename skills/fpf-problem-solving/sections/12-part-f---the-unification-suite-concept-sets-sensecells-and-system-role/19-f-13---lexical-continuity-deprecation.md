## F.13 - Lexical Continuity & Deprecation

**“Change names without changing history.”**
**Type:** Architectural pattern.

> **Status:** Stable

**Builds on:** F.1 **Question-Relative Source Selection**; F.2 **source-local term harvesting**; F.3 **source-local sense clustering**; F.5 **naming discipline**; F.7 **Concept-Set comparison displays**; F.8 **mint-or-reuse for a name**; F.9 **sense relations and bounded uses**; F.17 **exact cell and row identity**; F.18 **naming settlement and lineage**.
**Coordinates with.** Part C CALs when canon editions change (Sys/KD/Type/Method/LCA).
**Boundary.** Shared names establish no Cross-context equivalence. Preserve the wording of earlier texts.

### F.13:1 - Intent & applicability

**Intent.** Preserve historical reading when source-local expressions, Concept-Set row labels, or names of governed values and their descriptions change:

* new names **clarify** without erasing what earlier texts meant;
* aliases remain **local to Contexts**;
* a changed meaning is recovered under its defining rule and requires a stated decision to revise, replace, split, merge or retire it. A rename cannot supply that decision.

**Applicability.** Use this when changing a source-local expression, an external label or address of a SchemeSenseCell, a Concept-Set row label, or the name of a governed value or description. Start with the passage readers will have to interpret and the question they will use it for. Recover which expression, meaning or independently identified value changes. Their identity rules differ.

### F.13:2 - Problem frame

Readers lose the connection between earlier and later claims when names or senses change without an explicit account.

* **Silent relabeling.** A new label is introduced as if nothing changed; readers cannot connect past to present.
* **Alias bloat.** Synonyms accumulate without discipline; reading becomes guesswork.
* **Cross‑context aliasing.** A single alias is made to stand for different Contexts (“global slang”), defeating locality.
* **Retroactive edits.** Old texts are silently rewritten to today’s names, corrupting provenance.

### F.13:3 - Forces

| Force                          | Tension to resolve                                                                           |
| ------------------------------ | -------------------------------------------------------------------------------------------- |
| **Continuity vs truthfulness** | Preserve readers’ continuity while making sense changes visible.                 |
| **Locality vs convenience**    | Keep aliases **inside Contexts** even when a catchy global name tempts reuse.                   |
| **Simplicity vs coverage** | Keep the preferred current designation clear while retaining the historical names readers need. |
| **Didactics vs formality**     | Make the mapping teachable without inventing new low‑level artefacts or processes.           |

### F.13:4 - Core idea (didactic)

**Keep the named value, its meaning and its expression distinct.**
Recover the old and proposed expression, effective ReferenceScheme, local-sense claim, intended use and any independently governed value being named. Unchanged meaning can support a proposed rename or alias. To report which designation now governs, establish the decision or standing rule that makes it effective for this vocabulary and date. An author with that authority may change their own terminology. A historical inquiry can end with the reading supported by the old edition.

An F.17 SchemeSenseCell is the exact coordinate `<ReferenceScheme by value, LocalExpression, LocalSenseClaim>`. Changing `LocalExpression` creates another cell even when the `<ReferenceScheme, LocalSenseClaim>` projection stays the same. Retain both coordinates in the naming lineage as distinct cells.

An external display label or address can change while its unchanged target cell remains the same.

A Concept-Set row under F.7 displays established comparison content; the row does not constitute a Cross-context relation.

A SystemRoleKindDescription under F.4 describes a particular system-role kind identified independently. Recover any continuity of the named value, description episteme, or F.17 UnifiedTermRow under its own rule. Changed identity-bearing claims require the corresponding later object or episteme.

If meaning changes, first apply that subject rule and use F.8 to decide what naming work is needed. Use F.18 for a durable designation. Split or merge only for one-to-many or many-to-one changes in senses or rows. A one-to-one revision needs its own revision or replacement decision under the subject rule. Preserve the earlier meaning and read-path; when that decision is missing, stop the dependent continuity claim.

> **Keep aliases local.** Compare the exact `<ReferenceScheme, LocalSenseClaim>` projections. A different projection opens F.9 only when a current semantic correspondence is needed. Establish the relation and any bounded-use claim separately. Decide what the receiving use may rely on. A shared name establishes none of them.

### F.13:5 - Minimal vocabulary (this pattern only)

* **Legacy label** — an earlier expression retained with its exact local meaning and use, or an earlier external label of an identified value, cell, description or row.
* **Preferred label** — the current label selected for that naming use under F.5 and, when a durable settlement is needed, F.18.
* **Alias** *(local to a naming use)* — a read-path from a legacy expression to the preferred one with the same effective scheme, local-sense claim and use, and the same governed value when one is being named. Writing uses the preferred label.
* **Continuity relation** — one of the descriptive relations below over exact label uses. It records a justified wording or historical-reading decision; it does not establish governed-object, cell, episteme or Bridge identity.
* **Epoch note** — an informative time marker attached to a legacy label when needed to interpret older text.

### F.13:6 - Solution — Continuity

For a question about earlier usage, read the passage with its original definitions, instructions and exceptions (F.0.1). If several readings fit, check which can go together across the passages the reader needs. Where an earlier definition settled a use throughout a chapter, carry that same reading into the later steps. Allow a change of sense where the source supports it. Try what the reader could infer or do then under each surviving interpretation. Keep those supported by the original account and leave any remaining ambiguity open (§12.3) before applying a current label. An author's use of a word can be clear even if the claim made with it is doubtful. For continuity with a later name, recover the subject's identity or change under its own rule and choose the weakest relation that answers the question. Establish which choice took effect, where and when (§4).

#### F.13:6.1 - Continuity relations (normative meanings)

1. **`renames(label_old → label_new)`** — wording changes while meaning and use remain unchanged.
   *Use when:* The effective scheme, local-sense claim and intended use remain the same, and the independently governed value remains the same when one is being named. For an external row or description label, recover its target under F.7, F.4 or F.17 as applicable.
   *Effect:* The legacy label becomes a local read-path to the preferred one. If `LocalExpression` changes, retain both exact F.17 cells; if a NameCard or row ClaimGraph changes, retain the earlier episteme and the corresponding later one. The rename itself proves none of those identities.

2. **`aliases(label_legacy ↔ label_pref)`** — a legacy synonym is kept for reading.
   *Use when:* The two exact label uses have the same scheme, local-sense claim, intended use and, where applicable, governed value.
   *Effect:* Keep the needed two-way read-paths; writing uses `label_pref`. Preserve historical aliases that readers still need, distinguished from the preferred current designation. When the two labels occupy the `LocalExpression` slot, they identify distinct F.17 cells.

3. **`splits(label_old ⇒ {label_A, label_B})`** — one earlier label gives way to distinct labels for previously combined senses or rows.
   *Use when:* The designation decision distinguishes uses F.3 has recovered or comparisons F.7 requires separately. Preserve a comparison that still needs both meanings.
   *Effect:* Deprecate the old label for new writing and show which clues in the earlier passage and its circumstances identify the intended sense. Retain any unresolved alternatives (§12.3). Neither new label is asserted to continue the whole earlier meaning.

4. **`merges({label_A, label_B} ⇒ label_new)`** — several labels are consolidated for one recovered naming use.
   *Use when:* The local label uses have the same scheme, local-sense claim and use, with the same governed value where applicable; or two F.7 rows are duplicate displays of the same named comparison or use, exact entries, independently established relations, losses, basis and receiving-use conclusion.
   *Effect:* Keep the old labels' epoch-qualified read-paths needed by historical or current readers. This label or display consolidation does not merge source-local cells, named values or Bridge occurrences.

5. **`retires(label_old)`** — a name is withdrawn without one successor.
   *Use when:* The label misleads and no single successor preserves its earlier use.
   *Effect:* Keep a warning for historical reading and point to the relevant meanings or rows. A known single successor for an unchanged meaning belongs to rename, not retirement.

**Meaning-change boundary.** These five label relations do not exhaust changes to the things being named. For a one-to-one changed criterion, recover the revision or replacement under the subject's rule, preserve the exact earlier claim, and use F.18 for any durable successor name. If the governing continuity decision is unavailable, state that missing decision instead of inventing a split or merge.

A needed relation between different semantic projections is a separate F.9 question.

### F.13:7 - Invariants (normative)

1. **Locality of alias.** `aliases(-)` and `renames(-)` preserve the exact naming use's effective scheme, local-sense claim and any governed value. Different values in the `LocalExpression` slot identify distinct F.17 cells; an external row or description label keeps its independently recovered target.
2. **Truth over comfort.** If meaning changes, recover the corresponding revision, replacement, split, merge or retirement under the subject rule before settling the later name. A rename cannot hide that change.
3. **Non‑retroactivity.** Leave past texts as written and **add read‑paths**.
4. **Alias parsimony.** For the governed value and naming use, keep one preferred current designation in each register used and the historical aliases needed to recover actual uses. Omit unused synonyms from the main presentation without erasing the naming history.
5. **Prefer present for writing.** In normative writing, use the **current preferred label** (F.5). Aliases are for **reading comprehension**.
6. **Bridge discipline.** A different `<ReferenceScheme, LocalSenseClaim>` projection is not an alias or pure rename. Use F.9 only for a needed semantic correspondence; recover any obtaining Bridge, bounded-use claim and reliance separately.
7. **Epoch qualification.** When declaring continuity, attach a **succinct epoch note** (“pre‑2023 usage”) if it aids readers.

### F.13:8 - Self‑checks (mental, not procedural)

* **Same-sense test.** Do the effective scheme, local-sense claim, intended use and any governed value stay the same? Then a rename or alias may be justified, with distinct cells when `LocalExpression` values differ. A display label alone can change without changing the cell. If meaning or the target changes, first recover that change under its subject rule.
* **Context test.** Are the semantic projections different, and is a current correspondence needed? If both hold, open F.9. Different context names alone establish no relation.
* **Reader test.** Start from the editions, instructions and references still needed for the work. Follow each legacy expression to its meaning there and preserve the path to any current designation for that use.
* **History test.** Does your “continuity” require editing old claims? If yes, you’re attempting a **retroactive rewrite**—stop.
* **Didactic test.** Interpret the old passage by its own rules, then follow the explanation from the old label to the later wording. If the two routes disagree about the earlier meaning, restore the missing distinction or show what remains unresolved (§6).

### F.13:9 - Micro‑examples (illustrative)

#### F.13:9.1 - Pure rename inside a local service vocabulary

*Constructed case:* Under the fixed `ServiceVocabulary-1` reference scheme, the local-sense claim is “a service indicator threshold together with its assessment window”. The old expression is **“SLO”**, the proposed expression is **“service-level objective”**, and both serve the same use of reading a service objective. No change to the objective or assessment rule is proposed.
**Proposed relation.** The editor recommends `renames("SLO" → "service-level objective")` for this vocabulary.
**Why.** The scheme, sense and use are unchanged. Spelling out the name lets readers see what the abbreviation stands for. A claim about improved recognition by this audience needs evidence of their reading.
**Effect.** If the vocabulary's authorized maintainer adopts the expansion from 1 July, use it as the preferred designation from that date. Keep both exact cells `<ServiceVocabulary-1, "SLO", claim>` and `<ServiceVocabulary-1, "service-level objective", claim>` for historical reading. A recommendation alone leaves the current preference open. No Bridge is needed for the identical semantic projections.

#### F.13:9.2 - Alias for a common legacy synonym (Sys‑CAL)

*Illustrative premise:* A local state-space control vocabulary has independently established the same scheme, sense and use for **“control output”** and **“actuation”**. This premise requires source-local recovery in a real application; the words alone are insufficient.
**Relation:** `aliases("control output" ↔ "actuation")`.
**Effect:** Keep the distinct expression-bearing cells and the link readers need from either expression to the other. New text uses the locally selected preferred expression **“actuation”**.

#### F.13:9.3 - Split of a muddled local sense (Enactment)

*Context:* **BPMN 2.0**.
Legacy label **“process”** was used to mean both **“collaboration”** and **“executable process”** in a team’s prose.
**Relation:** `splits("process" ⇒ {"collaboration","executable‑process"})`.
**Effect:** For an older note, ask what the writer attributed to the *process*. An instruction to start its executable instance can identify the team’s executable-process sense. A bare list of process names may leave both readings possible. Preserve that uncertainty in the reading note. Split a row when its use now requires separate comparisons.

#### F.13:9.4 - Merge duplicate comparison rows

Suppose the two Concept-Set rows labelled **“DBaaS”** and **“Database-Service”** display the same named comparison or use, exact entries, independently established relations, losses, basis and receiving-use conclusion. They are duplicate displays; combining them asserts no new sameness among their entries.
**Relation:** `merges({"DBaaS","Database-Service"} ⇒ "Database-Service")`.
**Effect.** A reader following an earlier reference to the comparison row under “DBaaS” can find it under “Database-Service” using the retained alias and its effective date. Any proposal to use the two names interchangeably for services themselves requires the meanings and grounds for that separate use.

#### F.13:9.5 - Not a rename: Cross‑context temptation (forbidden)

*Contexts:* **BPMN (design graph)** vs **PROV‑O (run activity)**.
Temptation: “Let’s rename *process* to *activity*.”
**Diagnosis:** A design graph and a run occurrence have different local meanings. A rename requires the same meaning and use.
**Action:** Keep the labels and their exact meanings. If a semantic correspondence matters, test the relation under F.9. If a proposed use relies on it, assess that use and its current grounds separately. A design-to-run or production relation belongs under the rule for that relation.

### F.13:10 - Anti‑patterns & remedies

| #       | Anti‑pattern               | Symptom in texts                                                      | Why it harms thinking                                          | Remedy (conceptual move)                                                                                                         |
| ------- | -------------------------- | --------------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| **A1**  | **Cross‑context rename**      | “Let’s rename *process (BPMN)* to *activity (PROV)*.”                 | Erases Context boundaries; hides loss; violates locality.         | **Do not rename across semantic contexts.** Keep both labels; test any needed F.9 relation and its bounded-use claim with current reliance. CL remains optional.              |
| **A2**  | **Retroactive rewrite**    | Old passages silently updated to new names.                           | Breaks provenance; misleads readers about what was meant then. | **Non‑retroactivity.** Past texts stand; add **read‑paths** under the applicable continuity decision (§6.1); attach **epoch notes** when helpful.          |
| **A3** | **Alias flood** | Long lists of unused synonyms. | Obscures the preferred current designation. | Keep the main presentation economical and preserve the historical aliases needed to recover actual uses. |
| **A4**  | **Paint‑over rename**      | Rename used where the sense changed.                             | Confuses continuity with revision; hides splits.               | Recover the changed meaning under its subject rule, preserve the earlier claim, then settle the later name. Split or merge only when those relations hold.                |
| **A5**  | **Global alias**           | One catchy word reused as alias in several Contexts.                     | Creates a pseudo‑global dictionary; invites category errors.   | **Local aliases only.** Recover each local meaning and keep aliases within one exact naming use. Use F.9 only for a needed semantic correspondence.                  |
| **A6**  | **Euphemism treadmill**    | Frequent cosmetic renames (“modernising” labels) with no gain.        | Cognitive noise; readers lose confidence in names.             | Apply the **Same‑sense test**. Follow an effective naming rule. For an optional rename, weigh the gain against learning, migration and upkeep (F.8 §4). |
| **A7**  | **Grandfather everything** | Never deprecate confusing legacy labels.                              | Drags ambiguity forward; blocks sharper distinctions.          | Record a justified split when distinct successors have been chosen for the old uses. For withdrawal without a successor, record `retires` and point to the relevant meanings or rows.              |
| **A8**  | **Row drift via rename**   | Concept‑Set row is relabeled while its membership silently changes.   | Hides that the set changed; breaks Cross‑context alignment.       | Recover the changed F.7 comparison content and its earlier/later displays. Rename only when the displayed comparison and receiving use are unchanged; split or merge only when warranted.                             |
| **A9**  | **Bridge‑by‑alias**        | Using an alias to hint two Contexts are “the same.”                      | Asserts correspondence without testing the meanings or proposed use.                          | **No Cross‑context aliasing.** If similarity matters, test the proposed **Bridge** under F.9 and state the result. Keep the labels separate.                         |
| **A10** | **Acronym absolutism**     | Treating acronyms as preferred labels everywhere (“SLO” in any Context). | Obscures Context‑specific senses; hurts didactics.                | Choose the preferred designation for this naming use under F.5. Expand the acronym where the full words identify the intended sense under local usage. If they still admit competing senses, give the distinguishing criterion. Keep the acronym as a local alias for references that use it.            |
| **A11** | **Temporal fudge**         | Rename used to imply design↔run shift (“execution ≈ process”).        | Conflates time stances; erases important dualities.            | State the design/run meaning in labels or glosses. Use F.9 only for a needed semantic correspondence; direct design-to-run relations keep their subject patterns.                                       |
| **A12** | **Over‑canonicalisation**  | Forcing a single “perfect” label across all rows/Contexts.               | Centralises language; breaks heterogeneity guard.              | Let each Context/row keep its **own preferred label**; put unification pressure only into **rows** and **Bridges**.                 |

### F.13:11 - Extended examples

#### F.13:11.1 - KD‑CAL × Services — *metric target* labels over time

* **Contexts.** The local service vocabulary in §9.1 and the SOSA/SSN observation vocabulary.
* **Move.** Suppose the authorized maintainer adopts the rename proposed in §9.1. From its effective date prefer **“service-level objective”** to **“SLO”**. If older manuals use **“service target”** in exactly that sense, propose retaining it as a local alias where readers need it.
* **Why.** Keep each expression’s exact cell and the later naming settlement. The change leaves the observation vocabulary alone.
* **Pay-off.** Compare the result of an Observation with the service objective after matching the measure, population and period (F.12).

#### F.13:11.2 - Sys‑CAL × LCA‑CAL — separating *execution* vs *actuation*

* **Contexts:** *IEC 61131‑3 (run)*; *state‑space control texts (design)*.
* **Temptation:** Rename **“task execution”** to **“actuation”** “to sound control‑ish”.
* **Diagnosis.** In the two passages being compared, one expression identifies a program run and the other the control output it produces. One run of the program may return the output and another may fail before doing so. A rename would erase a difference on which the reader’s report depends.
* **Move:** **No rename.** Keep the labels. Establish any actual Work-to-signal production or output relation under the pattern for that relation, following F.11. Add F.9 only when a separate semantic correspondence between the particular local senses is needed. Then keep the bounded-use claim and reliance separate.
* **Pay-off.** The reader can distinguish a running program from its control output. To claim that plant writers have changed their usage, compare what their earlier and later texts actually say.

#### F.13:11.3 - Kind-CAL × method/work stack — false merge avoided

* **Contexts:** *OWL 2 (types, design)*; *SPEM 2.0 (methods, design)*.
* **Issue:** A row labeled **“Class”** tried to absorb **“WorkProductKind”** by a `renames`.
* **Diagnosis.** Here *Class* can apply to classes of people as well as classes of things made. *WorkProductKind* groups work products. Expressing such a category as a class can be useful, but replacing either term with the other would change what the reader could include.
* **Move:** Reject the rename. If the team adopts distinct labels for the two meanings formerly sharing one, record `splits("Class" ⇒ {"type‑class","work‑product‑category"})`. Preserve the earlier reading path and any comparison that needs both.
* **Pay-off:** Later descriptions can cite the exact local meaning they use. Any SystemRoleKindDescription still describes its independently recovered system-role kind under F.4; a source-cell pointer does not establish that kind.

#### F.13:11.4 - Enactment × KD‑CAL — replacing a misleading metaphor

* **Context:** *BPMN 2.0 (design)*.
* **Legacy:** Team jargon **“heartbeat”** used for a **timer event**. A new reader could take this as an instruction to wait for a sensor report.
* **Move:** If the team adopts ‘timer event’ for the unchanged BPMN meaning, record `renames("heartbeat" → "timer event")`. Check what an old instruction tells the reader to wait for. A timer can expire even when the sensor sends no report. Keep the historical link to the timer meaning where that reading holds. A sensor-liveness report has its own meaning.
* **Pay-off.** In the revised vocabulary the reader can tell a timer event from a sensor-liveness report. Whether teams have adopted the designation is a question about their actual usage.

#### F.13:11.5 - Concept‑Set row refactor after duplicate comparison is established

For the row merge in F.13:9.4, try following a reference written before the merge. In that edition `DBaaS` named the comparison now listed as `Database-Service`. The retained alias and its epoch let the reader reach the same comparison from the old reference.

### F.13:12 - Reasoning primitives (judgement schemas, notation‑free)

Use these schemas to decide which continuity claim the recovered facts support.

Let `meaningOf(ℓ)` recover the exact `<ReferenceScheme, LocalSenseClaim>` projection for one local label use; let `useOf(ℓ)` recover its intended naming use.

Where a value is being named, recover it independently under its subject rule. `pref(t)` denotes the preferred expression for that exact naming use, not a global preferred word.

#### F.13:12.1 - Same‑sense & same‑place

Two expressions with the same `meaningOf`, intended use and independently governed value where applicable may receive a rename. A changed `LocalExpression` still changes the exact F.17 cell. An external label change preserves a cell only when the target coordinate itself is unchanged.



#### F.13:12.2 - Local alias


Under the same conditions, a legacy expression may remain a read-path to `pref(t)`. Retain its coordinate and any source basis. Aliasing does not establish cell identity.

#### F.13:12.3 - Split detection

When the naming decision now separates senses or rows previously covered by one label, record the split and prefer the precise later labels. Use the old passage and its circumstances to distinguish them where possible. Report any readings still possible and what follows under all of them. If an action is proposed, check its grounds under each remaining reading. If the grounds differ, show what warrants the action in each case or what would settle which reading applies in time. Check any further explanation the reader must give, even when the action is the same.

#### F.13:12.4 - Merge admission

Consolidate local labels only after recovering their common semantic projection and use, with the same governed value where applicable. Consolidate comparison-row labels only after establishing duplicate F.7 comparison content. Neither move merges distinct cell coordinates or subject entities.

#### F.13:12.5 - Retirement

Retire a misleading label when no single successor preserves its earlier use. Point historical readers to the relevant meanings or rows.

#### F.13:12.6 - Cross‑context guard

Different `meaningOf` projections do not support a pure rename or alias. A needed semantic correspondence goes to F.9; relation obtaining, a bounded-use claim and reliance are separate questions.

#### F.13:12.7 - Writing discipline

Use the current preferred expression for the exact naming use. Keep aliases for historical reading.

#### F.13:12.8 - Reading resolution

Resolve a legacy label to its earlier meaning and use first, then to any justified present-name read-path. Include an epoch when it changes interpretation. A successor's changed meaning must not replace the old one retroactively.

#### F.13:12.9 - Alias budget

Keep the historical aliases needed by the naming use, with their meanings and editions recoverable and the preferred current designation clear.

#### F.13:12.10 - Row‑level continuity

A Concept-Set display label may change while the exact comparison content and receiving use remain unchanged. Recover changed row content under F.7 first.

When an F.17 UnifiedTermRow's identity-bearing claims change, retain the earlier and corresponding later epistemes under C.2.1/F.17; a stable row designator is not identity proof.

### F.13:13 - Relations

**Builds on:**
F.1 selects the question-relative sources; F.2 and F.3 recover source-local expressions and meanings. F.5, F.8 and F.18 govern naming choices. F.7 governs comparison displays; F.9 governs exact sense relations and bounded uses. F.17 fixes SchemeSenseCell and UnifiedTermRow identity. F.4 and the direct subject patterns govern any described or named values; F.15 checks the resulting continuity claims.

**Constrains:**

* **F.5 (Naming):** when replacing an earlier label, recover its historical continuity before selecting the new preferred label.
* **F.7 (Rows):** relabel the display when its comparison content is unchanged; recover changed entries, relations or receiving use before deciding revision, split or merge.
* **F.9 (Bridges):** Cross‑context changes must **not** be expressed as renames/aliases.

**Used by.**
All Part C patterns when editions shift; all examples and tutorials when teaching with legacy terminology.

### F.13:14 - Migration notes (conceptual playbook)

1. **First check whether meaning and use stayed the same.** Distinguish the expression from its exact cell and governed value. Use `renames` only for unchanged meaning and use; recover any subject change before settling the later name.
2. **Keep aliases local.** Different semantic projections open F.9 only for a needed correspondence; the difference itself establishes no Bridge.
3. **Choose for the audience.** When proposing a new name under F.5, show what the change would gain in use (§10, A6). For clarity, show how the new name helps the intended reader recover the meaning. Where readings compete, show how it distinguishes them. An observed improvement in recognition requires a comparison with the previous form under relevant reading conditions.
4. **Keep useful read-paths.** Preserve the legacy expressions readers need to interpret historical or continuing uses; keep unused synonyms out of the main presentation.
5. **Keep historical reading clear.** For a rename, point from the legacy label to its preferred successor. For retirement without a single successor, point to the relevant meanings or rows.
6. **Rows before names.** If a rename request coincides with a shift in what the row covers, **refactor rows** (F.7) first, then choose labels.
7. **Edition changes.** Compare the affected definitions. When meaning changes, recover the revision, replacement, split, merge or retirement and preserve the earlier claim. If the source adopted a new designation with scheme, local sense, named subject and use unchanged, record that change and retain the historical alias where readers need it. The new edition establishes its designation even when the audience preferred the old one.
8. **Teach the delta.** Where readers will encounter both uses, show how to read the older wording. A table can help with several changes. Preserve any split or uncertainty.

### F.13:15 - Acceptance tests (SCR/RSCR — concept‑level)

#### F.13:15.1 - Static conformance (SCR)

* **SCR-F13-S01 (local continuity).** Every `renames/aliases` preserves the exact semantic projection, intended use and any independently governed value. For a claim about the current preference, the effective naming decision or rule covers that use. An external row or description label resolves its target under the applicable rule.
* **SCR-F13-S02 (Truthfulness).** Each rename retains its exact old and new expressions. A changed LocalExpression has a distinct F.17 cell even when meaning is unchanged. Any claim of governed-value or episteme continuity satisfies that subject's rule.
* **SCR‑F13‑S03 (Alias purpose).** Every retained legacy alias serves an actual reading or retrieval need and resolves to its historical meaning; it is distinguished from the preferred current designation.
* **SCR‑F13‑S04 (Non‑retroactivity).** No requirement or suggestion to rewrite past texts is present; continuity is expressed as **read‑paths**.
* **SCR-F13-S05 (Row integrity).** A display-label rename preserves the exact comparison content and receiving use. Changed row content receives its warranted revision, split or merge under F.7; changed F.17 identity-bearing claims receive the corresponding later row episteme.
* **SCR‑F13‑S06 (Bridge discipline).** No alias/rename is used to imply Cross‑context sameness; any such relation belongs under **F.9**.

#### F.13:15.2 - Regression (RSCR)

* **RSCR-F13-E01 (Edition drift audit).** Compare affected earlier/later definitions and naming uses. Stable meaning can support a rename with distinct expression-bearing cells; changed meaning requires the subject-governed revision, replacement, split, merge or retirement before fresh naming settlement.
* **RSCR‑F13‑E02 (Alias change).** After changing aliases, verify that needed historical read-paths remain usable and the preferred current designation remains clear.
* **RSCR-F13-E03 (Bridge leak check).** A claimed correspondence between different semantic projections is tested under F.9 only when a current use needs it. Retain exact meanings and an unresolved result when obtaining is unestablished; do not create a Bridge by rewriting a note.
* **RSCR‑F13‑E04 (Didactic continuity).** For the passages in scope, compare the readings supported by the original edition with those recoverable through the explanation, both in each passage and when used together (§§6, 8). Keep all and only the supported readings, including unresolved alternatives, and justify any link to later usage. For a claim about actual recognition use evidence from the readers and conditions it covers.

### F.13:16 - Didactic distillation (60‑second script)

> **Preserve what the old words meant.** For an unchanged scheme, local sense, subject and use, follow the edition’s naming decision to record a local rename or alias. A changed `LocalExpression` has a distinct F.17 cell. Keep its naming lineage. A new display label alone leaves the cell intact.
>
> If meaning or the named value changes, recover that change under its subject rule before settling the later name. Split or merge only when those relations hold. Keep the historical aliases readers need and preserve the earlier text. Give the meaning its use supports, or the remaining readings and any conclusion they share. Trace each connection to a current name as far as the evidence allows.

### F.13:End
