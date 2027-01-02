## F.3 - Source-Local Sense Clustering

**“Under one explicit interpretation basis, merge aliases that make the same local claim and split uses that do not.”**
**Type:** Architectural pattern.

> **Status:** Stable
**Depends on.** F.1 for question-relative source selection; F.2 **Source-Local Term Harvesting & Normalisation**; F.17 for the optional three-part local-sense cell; E.10.D1 **Recovering What “Context” Means in Use**; A.7 **Strict Distinction**; A.11 **Ontological Parsimony**.
**Coordinates with.** F.4 **SystemRoleKindDescription**; F.7 **Concept-Set Table**; F.8 **Mint or Reuse Decision**; F.9 only when two exact local meanings need a tested relation.
**Aliases (informative).** *source-local clustering*; *sense consolidation*.

### F.3:1 - Intent & applicability

**Intent.** Consolidate the expressions recovered by F.2 into a small set of source-local meaning claims under an explicit source and edition and an effective reference scheme. Merge aliases that the source uses interchangeably; split uses when the source gives them different meanings that matter to the question. Check which differences follow from the words and which from the facts of the case. The result stays local to its stated interpretation basis.

**Use this when.** Several expressions or uses from a selected source may carry one meaning, or one expression may carry several meanings that matter to the receiving question. Repeat when a changed passage, edition, or interpretation basis changes that partition.

**Do not use this when.** The local meaning is already clear enough. For a proposed correspondence between two distinct `⟨ReferenceScheme, LocalSenseClaim⟩` pairs use F.9, even within one source. F.3 creates no kind, assignment or permission.

### F.3:2 - Problem Frame

Source-local lexical notes often over- or under-differentiate meaning:

1. **Over-split:** an abbreviation and its full form are treated as different meanings despite interchangeable source use.
2. **Under-split:** one gloss covers incompatible argument patterns or conclusions.
3. **Source drift:** different chapters, editions, or translations are blended without checking whether the interpretation basis changed.
4. **Didactic drift:** the Tech and Plain labels begin to teach different things.

Test how each expression is used under the exact source basis. Counting strings cannot distinguish these cases.

### F.3:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| **Parsimony vs fidelity** | Few claims are easier to teach; too few erase distinctions the source relies on. |
| **Usage vs definition** | Recover how the source uses an expression, not an imported dictionary meaning. |
| **Labels vs idiom** | Tech stays source-faithful while Plain helps a newcomer without widening the claim. |
| **Stability vs revision** | Local meanings should remain citable yet change when the source evidence changes. |

### F.3:4 - Core idea (didactic)

**Cluster by source use, not by spelling.** Under one explicit interpretation basis:

* **Same local meaning:** expressions are interchangeable in the relevant source passages and no source-grounded test makes them support different conclusions.
* **Different local meanings:** the wording changes the required roles or kinds of participants, what is asserted about time, or what the source permits you to conclude in the same circumstances.

The cluster’s outcome is a **LocalSenseClaim**, with supporting expressions, any labels needed by the receiving use, and an optional counterexample. If durable reuse needs an address, use F.17’s `SchemeSenseCell = <ReferenceScheme, LocalExpression, LocalSenseClaim>`. The address preserves the claim's local interpretation basis.

### F.3:5 - Minimal vocabulary (this pattern only)

* **Interpretation basis for clustering** — the exact source, edition and effective scheme used to read the passages. For F.9 compare the effective scheme and local claim (§1).
* **Unit** — a source-local lexical note from F.2.
* **LocalSenseClaim** — the claim that a cluster of source uses supports under that basis, explained at the detail needed by the receiving question.
* **Supporting expressions** — the F.2 expressions consolidated by the claim.
* **Counterexample** — a short source-grounded use that must not be covered by this claim.
* **SchemeSenseCell** — F.17’s optional stable address; it carries the scheme, an expression, and the local-sense claim.
* **Usage cue** — collocation, paraphrase, argument pattern, or entailment that suggests a merge or split; a cue is evidence to inspect, not a decision by itself.

### F.3:6 - Solution — how to think about clustering

#### F.3:6.1 - Consolidate aliases supported by source usage

If spelling variants, abbreviations, or explicit synonyms are interchangeable in the relevant passages and do not change a conclusion, let one LocalSenseClaim cover them.

*Example:* ITIL’s *service-level objective* and *SLO* may support one local claim when the cited edition uses them interchangeably.

#### F.3:6.2 - Split incompatible argument patterns

Find what the source asserts about the item and what it relates to. This can include what someone can do with it or what it can do. Identify the part each participant plays and try a participant from one passage in that place in the other. Check what kind of participant the source requires there (§9). Split when the required roles, kinds or uses in the source’s propositions differ materially. Changing only the participant need not change the meaning.

For the difference between what a symbol depicts and what a practitioner can do to the symbol, see §12.1. For two names of one class, see §12.2.

#### F.3:6.3 - Split divergent entailments

Hold the facts and other premises fixed. Split if the expression itself requires an occurrence in one passage and a design or capability in another. If the difference follows from the surrounding predicates, check whether the same meaning works in both (§6.4).

*Example:* a PROV *activity* is a time-bounded occurrence; that claim does not describe a static algorithmic capability.

#### F.3:6.4 - Prefer the coarsest adequate partition

Merge candidates when the recovered source uses establish that they are interchangeable for the receiving question and preserve every relevant conclusion. A failed attempt to find a distinction is insufficient when the source basis is too weak to decide. State which comparison remains unresolved. Test the proposed grouping across all the uses it would cover. If it admits a counterexample, narrow the claim or split the uses where the source supports distinct meanings.

Two distinct meanings can support the same action today. Ask whether, under the source’s own rules, one expression could correctly occupy the other’s place in the claim. Keep the participants, occasion and other arguments the same on both readings. Vary the facts as the source allows. Can the answers come apart? Try changing one quantity while keeping the other fixed (§12.3). If they have to change together, use the rule that connects them. It may preserve equality only at particular values. A difference due solely to applying the same expression to different arguments leaves its meaning intact.

#### F.3:6.5 - Keep labels honest

When the receiving use needs an additional label, keep the Tech designation in the source’s idiom. Add a Plain designation for a stated didactic use, explaining the same claim. Neither label is the value being described, and neither may widen the claim.

#### F.3:6.6 - Address only when needed

Ordinary prose may cite the source, expression, and claim directly. Create an F.17 cell when reuse, comparison or traceability needs a stable address for the local meaning.

### F.3:7 - Outputs

For each interpretation basis used by the receiving question, F.3 yields a small set of local-sense claims. Each has:

* any additional labels needed by a naming or didactic use;
* the LocalSenseClaim and sufficient explanation of its meaning;
* the supporting expressions and passages;
* an optional counterexample that sharpens the boundary;
* an optional F.17 SchemeSenseCell when durable addressability is worth its cost.

Use these claims as reference points for reasoning. They can be stated in ordinary prose; make a record when the receiving use requires one. Displaying the claims together establishes no relation.

### F.3:8 - Invariants

1. **Basis explicit.** Every LocalSenseClaim names the source and edition and the effective reference scheme needed to interpret it.
2. **Parsimony.** Prefer the coarsest partition that preserves source-grounded differences relevant to use.
3. **Idiomatic Tech.** A Tech designation, when used, remains source-faithful.
4. **Didactic Plain.** A Plain designation, when used, expresses the same claim, scope and conditions in terms available to the intended reader.
5. **Usage first.** Claims follow source passages, not imported taxonomies.
6. **Counterexample rule.** A source-grounded counterexample that matters to the receiving question forces a split or tighter claim.
7. **Category boundary.** A local-sense claim does not establish behaviour, obligation, measurement, kindhood, assignment, or Work.
8. **No relation by clustering.** F.3 establishes no cross-source identity, hierarchy, Bridge, substitution, or permission.

### F.3:9 - Self-checks

* **Same-conclusion test.** Do the source uses establish the same relevant meaning and preserve the conclusions needed here? If so, merge. If the available passages cannot settle the comparison, retain the unresolved difference and identify the missing basis.
* **Argument probe.** Match roles and try a participant of the required kind from one use in the other. Split when this exposes incompatible source-required participant kinds or semantic roles. A false instance alone does not establish another sense: “Alice is licensed” and “Bob is licensed” can differ in truth while using `licensed` with the same meaning.
* **Entailment probe.** Keep the facts fixed. Split when the expression itself requires an occurrence in one use and a description, kind or status in the other (§13).
* **Label inversion.** When a Plain label is used, take only the definitions and conventions available where it occurs. Substitute it for the Tech expression and back again in the source rule and its exceptions. Show which conditions and uses survive each direction.
* **Test a counterexample.** Use a source-grounded excluded use when it matters to the receiving question. If that use falls inside the claim, refine the boundary.
* **Memory rule.** Poor recall is a cue to inspect the partition for needless splits. Retain every source-grounded distinction that changes the receiving use.

### F.3:10 - Anti-patterns & remedies

| # | Anti-pattern | Symptom | Why harmful | Remedy |
| --- | --- | --- | --- | --- |
| **A1** | String = sense | Surface identity decides the cluster. | Different propositions collapse. | Compare argument patterns and entailments. |
| **A2** | Cross-source creep | A BPMN use is folded with a PROV use inside F.3. | The interpretation basis changes unnoticed. | Finish each local claim first; test any relation in F.9. |
| **A3** | Over-granulation | *SLO* and its full form become separate claims without a difference in use. | Friction rises without gain. | Consolidate aliases whose source uses support the same claim. |
| **A4** | Under-granulation | Diagram node and real occurrence share one claim. | Later inferences contradict each other. | Split on argument or entailment conflict and add a counterexample. |
| **A5** | Imported definition | A dictionary replaces the selected source passages. | The result is no longer source-local. | Ground the claim in the passages from the selected source. |
| **A6** | Label drift | Plain adds scope not present in Tech or the claim. | The gloss licenses an application the source excludes. | Keep both labels within the same claim. |
| **A7** | Meaning used as factual warrant | A sense claim is used to establish that a policy, equation or kind criterion holds for an instance. | Interpreting a substantive condition and establishing its application are different questions. | Keep defining content needed to explain the source meaning; test the separate substantive claim under its direct pattern. |
| **A8** | Edition blend | Two editions with changed usage share one unqualified claim. | Replay and comparison become unreliable. | Keep the editions identifiable. Reuse a reading only where the scheme and claim still hold. |
| **A9** | Cue worship | Similar collocations are treated as proof. | Correlation replaces source meaning. | Use cues to locate passages, then test propositions. |
| **A10** | Time blur | A design-time use and a run-time occurrence are clustered together. | MethodDescription and Work collapse. | Split and use F.11, A.3, and A.15 for the substantive distinction. |

### F.3:11 - Local-Sense Cards

An optional one-glance card may show:

* **source and edition**;
* **effective reference scheme**;
* **Tech and Plain labels**;
* **LocalSenseClaim**;
* **supporting expressions and passages**;
* **counterexample**;
* **F.17 cell**, only when its stable address is used for this claim.

The card is a display. Its fields do not create a new object or relation.

### F.3:12 - Worked example and recognition cues

Section 12.2 supplies one source-grounded clustering case. The other entries are recognition cues for possible clusters and boundaries; recover their exact editions, passages and interpretation bases before treating them as completed LocalSenseClaims.

#### F.3:12.1 - BPMN 2.0

**Process.** In [BPMN 2.0 ch. 10, p. 145](https://www.omg.org/spec/BPMN/2.0/PDF#page=175), a Process consists of flow elements. Together they describe how activities proceed in an organization. A graph depicts those elements. Moving a symbol on the page can leave the sequence of activities unchanged. Changing a sequence flow can alter which activity may follow another. To say what actually took five minutes, identify an occasion when the work was done. Group *process*, *process model* and *business process* only where the passages use them interchangeably.

**Event (node).** If the passage uses *event* for a typed node marking a start, end or intermediate occurrence in a diagram, keep that meaning separate from a statement about what happened. “The outage event happened at 13:05” tells the reader when an occurrence took place. The two uses call for different answers even if the diagram depicts that outage.

#### F.3:12.2 - PROV-O

**Receiving question.** Which of `prov:Activity`, `http://www.w3.org/ns/prov#Activity` and `prov:Agent` can share one local meaning?

**Source basis.** [W3C PROV-O Recommendation, 30 April 2013](https://www.w3.org/TR/2013/REC-prov-o-20130430/), §1.3 fixes the `prov` namespace; §3.1 states the class meanings; §4.1 gives the class IRIs. The effective scheme is that edition's PROV-O vocabulary.

**Activity.** Consolidate the prefixed name and its full IRI: both address the class whose Tech label is **activity (PROV-O)** and Plain label is **occurrence over time that acts on or with entities**. LocalSenseClaim: an occurrence over an interval that acts on or with entities. A sorting algorithm as a reusable way of doing is not thereby such an occurrence.

**Agent.** Keep a separate local meaning. Tech **agent (PROV-O)**; LocalSenseClaim in plain language: who or what bears responsibility for an activity, an entity’s existence or another agent’s activity. An RBAC permission role is not thereby a PROV agent.

The namespace expansion supports the alias consolidation; the temporal-occurrence and responsibility meanings remain separate. These two local claims answer the receiving question; add an F.17 address only when a later use needs that stable address.

#### F.3:12.3 - ITIL 4

**Service-level objective and SLO.** One claim may consolidate the full form and abbreviation when the cited edition uses them interchangeably: a target value or range for a service characteristic. An observed availability value may meet the target today. It could fall tomorrow while the same target remains in force. The observation supplies evidence for the comparison.

**Incident.** Claim: an unplanned interruption or reduction in service quality. Counterexample: a plant sensor fault that causes no service interruption or reduction in service quality.

#### F.3:12.4 - SOSA/SSN

**Observation.** Claim: an act applying a procedure to a feature of interest to obtain a result. Counterexample: “20 °C” is a result value, not the observation act.

#### F.3:12.5 - OWL 2

**SubClassOf.** Claim: every instance of the first class expression is an instance of the second under the same interpretation. Counterexample: `rdf:type` relates an individual to a class.

**EquivalentClasses.** Claim: two class expressions have the same instances under the OWL semantics. Counterexample: `owl:sameAs` is individual identity.

#### F.3:12.6 - IEC 61131-3

**Task.** Check the applicable IEC 61131-3 edition and clause for the relation between the configured task and the programs it invokes. A cyclic task’s configured period can answer a scheduling question; an event-driven task has a trigger to identify. To report a particular execution, identify the activation and the program run it invoked. The same task can invoke a program many times.

### F.3:13 - Reasoning about a local-sense cluster

1. **Alias consolidation.** Merge expressions only when the source uses them interchangeably for the current question.
2. **Argument split.** Split for material differences in required roles or participant kinds.
3. **Entailment split.** Split when the meaning of an expression changes what the source claim entails. Two instances can yield different factual answers under the same meaning.
4. **Parsimony merge.** Merge source-supported interchangeable uses when no relevant conclusion is lost; leave the comparison unresolved when the source basis cannot establish that result.
5. **Counterexample trigger.** Tighten or split a claim that admits a concrete excluded use.
6. **Label check, when labels are used.** Tech stays idiomatic; Plain preserves the relevant scope and conditions.
7. **Address check.** Create an F.17 cell only when the receiving use needs a stable address.
8. **Edition check.** Re-evaluate the interpretation basis before carrying a claim across an edition change.
9. **Check coverage.** If a source expression that matters to the receiving question has no local-sense claim, check whether a useful cluster is missing. A rare exception can change the answer.
10. **Stop rule.** Do not infer a relation to another local meaning from clustering alone.

### F.3:14 - Relations

**Builds on:**

- Use **F.1** for the finite source cut and receiving question.
- Use **F.2** for exact expressions and source-local lexical notes.
- Use **F.17** for `<ReferenceScheme, LocalExpression, LocalSenseClaim>` only when a stable address is needed.
- Use **E.10.D1** to keep source, scheme, claim scope, model use, and working situation distinct when *context* wording is encountered.

**Constrains:**

- **F.4** may cite an exact cell but never infers a local system-role kind from it.
- **F.7** displays exact local claims or cells and already obtaining relations for one stated comparison or use; F.3 clustering creates neither a row relation nor permission.
- **F.8** compares proposed wording with exact existing designations and claims without treating either as the value being named.
- **F.9** tests a relation only between two cells with different `⟨ReferenceScheme, LocalSenseClaim⟩` pairs. F.3 establishes no Bridge, cross-source sameness, substitution, or use licence.

**Used by.** Part C patterns may cite a local-sense claim under its exact source and scheme; the direct pattern defines or constrains the substantive value or relation in the example.

### F.3:15 - Migration notes

1. **Usage clarifies.** Merge only when the recovered source uses support interchangeability for the receiving question; lack of a decisive comparison leaves it unresolved.
2. **Usage diverges.** Show which difference in the source’s meaning requires a split. Check it with a counterexample, keeping the relevant facts fixed.
3. **Edition changes.** Recover the changed basis and claim.
4. **Labels drift.** Repair Tech or Plain without silently changing the claim.
5. **Dormant claim.** Omit it from the active comparison when it no longer changes the receiving answer; do not fold it into another claim without evidence.
6. **Bridge temptation.** Record the question for F.9; do not answer it in F.3.

### F.3:16 - Acceptance tests

#### F.3:16.1 - Static conformance

* **SCR-F3-S01 (basis).** Every LocalSenseClaim names its source and edition and the effective reference scheme.
* **SCR-F3-S02 (labels when used).** Tech and any Plain designation denote the same bounded claim.
* **SCR-F3-S03 (fidelity and time stance).** Each claim is grounded in cited source use, preserves any source-grounded design-time, run-time, or other temporal distinction, and contains no imported substantive calculus.
* **SCR-F3-S04 (parsimony).** The claim set is small enough for the receiving question.
* **SCR-F3-S05 (counterexample).** Ambiguous heads have a concrete boundary test.
* **SCR-F3-S06 (no inferred relation).** Clustering asserts no cross-source identity, hierarchy, transfer, or permission.

#### F.3:16.2 - Regression

* **RSCR-F3-E01 (merge soundness).** Every merge has source-grounded support for the same relevant meaning and preserves the receiving conclusions.
* **RSCR-F3-E02 (split necessity).** Every split shows how a difference in meaning affects the required arguments, what follows or the interpretation of time.
* **RSCR-F3-E03 (edition honesty).** Changed editions are not silently absorbed into an old claim.
* **RSCR-F3-E04 (label stability).** Label changes do not change the claim unnoticed.
* **RSCR-F3-E05 (downstream continuity).** After a split or merge, direct citations and any F.17 cells remain unambiguous; no silent aliasing occurs.

### F.3:17 - Didactic close

> “Start with one explicit source and interpretation basis. Merge aliases only when the source uses them interchangeably and no relevant conclusion changes. Keep the other premises fixed. Split when the meaning itself changes the required roles or kinds, entailments or time stance. Add labels when a naming or didactic use needs them, preserving the same claim, and a short counterexample when a boundary test is needed. Use an F.17 cell only when the receiving work needs the address. To test a proposed relation between meanings with different schemes or claims, use F.9.”

### F.3:End
