## E.15 - Pattern Change, Edition Continuity, and Impact Analysis

**Pattern type.** Method pattern.

**Status.** Stable.

**Normativity.** Normative unless a passage is marked informative.

> Compare the predecessor and proposed edition to establish what changed and which uses depend on it. Repair those uses when implementation is commissioned. Widen the search when a design choice remains open.

### E.15:1 - Problem Frame

Use this pattern when an existing FPF pattern is being corrected, clarified, reorganized, refreshed from current sources, split, merged, renamed, or changed semantically, and someone needs to know what may continue and what must be reconsidered.

The primary `EntityOfConcern`—the thing being changed—is one existing FPF pattern edition. The candidate is its proposed successor. For a proposed replacement, give the candidate with a bounded account of what changed, which uses it affects, which predecessor contributions remain and what has been checked. When asked to assess the effects of someone else’s candidate, return that account on the proposed editions. Put that account in the decision, review, campaign, or landing result that needs it; this pattern does not require a separate trace object.

**First useful move.** For a replacement still to be developed, identify what the recipient needs to retain or gain from the change. Try the old explanation under the new conditions, starting with what the reader has. Find the first claim or operation that now lacks support, if any (§4.5). Try supplying that premise, changing the operation or making an existing explanation reachable there (E.8 §4.2). If the content already suffices, try the direct repair under §4.4. Where there are consequentially different possible repairs, compare them for that use. When assessing an actual candidate, put it beside its predecessor and state what changes for the reader.

> A reader or user who relied on `<predecessor passage>` may now read, do, check, or conclude `<difference>`.

If the answer is “nothing”, test it against the affected passages. An impact assessment can end with that finding. When an editorial repair is commissioned, make and check the smallest adequate change. If the answer is uncertain because several materially different repairs remain plausible, open the alternative-comparison branch.

For a first pattern seed with no predecessor, use E.8 and the patterns that govern the subject. Do not use E.15 merely to run a wording check, make a design decision, perform a quality review, publish a pattern, or land a candidate: F.19 with E.10 cues, E.9, E.19 or E.21, E.24.PUB, and the landing process own those distinct questions. Return here when one of those activities changes an existing pattern edition and edition continuity or affected use is in question.

### E.15:2 - Problem

Two failure modes pull pattern change in opposite directions.

* A quick patch can preserve the visible sentence while losing a predecessor idea, changing a direct consumer, or leaving an old instruction elsewhere.
* A safety-minded author can turn a small repair into a full search, scoring, evidence, and publication programme whose records cost more than the decision and still do not prove that the chosen text is better.

Labels do not solve the problem. Calling an edit “lexical”, “minor”, “refresh”, or “refactor” does not say whether practitioner entry, inputs, action, conditions, result, ontology, or assurance changed. A version number communicates an already made compatibility judgment; it does not make that judgment true.

### E.15:3 - Forces

| Force | Tension |
| --- | --- |
| Fast repair vs continuity | A local correction should stay cheap, while material predecessor functions and dependent uses must not disappear. |
| Exact comparison vs semantic change | A textual diff locates changed words; it does not decide whether an idea, action, or result changed. |
| Reuse vs reverification | Unaffected results should be reused, but only after the dependency that made them unaffected is understood. |
| One good repair vs useful alternatives | Compare plausible alternatives when a trade-off could change the choice. A single non-dominated repair can still face a serious rival. |
| Precision vs working language | Ontological repair may need sharper distinctions, but the resulting whole pattern must remain readable and usable in a project. |
| Stable history vs current use | Old editions remain exact historical sources, while current reliance must name the edition it uses. |

### E.15:4 - Solution

#### E.15:4.1 - Recover the actual change

1. **Name the change question and receiving use.** For design, identify the predecessor and the change the new edition must achieve. Work through material alternatives when their consequences differ. To determine an actual change or establish continuity, identify both exact editions or recoverable source values. Add a ClaimScope, ReferenceScheme, model-use structure, or other qualifier when the receiving use depends on it.
2. **When a candidate exists, read the changed passage in both wholes.** Inspect enough of each pattern to understand what the passage does in each edition.
3. **Describe what changes for the practitioner.** Ask separately whether the change alters recognition or entry, required inputs, the first or later action, applicability or stop conditions, returned result, grounds for the judgement, normative claims, ontology, dependent uses, or assurance needed for reliance.
4. **Classify only after that comparison.** Choose the smallest Delta-Class in §4.3 that matches the observed effect. The planned label, commit subject, or amount of changed text is evidence to inspect, not the answer.

Keep wording, examples, informative rationale, normative conditions, and public naming distinct; changing one does not silently change the others. Keep `ClaimScope` and `WorkScope` distinct when both are current.

If an exact predecessor value needed for this comparison is unavailable, return that bounded continuity gap. Do not reconstruct it from a later edition, a title, or a remembered summary.

#### E.15:4.2 - Find the affected reach

Start with the changed claim or instruction and ask who uses it to read, act, check, decide, derive another statement, or preserve a public name. Search results and Relations entries help discover candidates, but neither proves dependence.

For every plausible consumer, decide one of three things:

* **depends:** the repair affects what a reader can recognise, explain, choose, do or verify, the grounds or limits of that use, or the public reference needed to recover it,
* **mentions only:** the citation or description leaves all those uses intact,
* **unresolved:** the dependency cannot yet be decided from recoverable content.

A practitioner can still choose the same action after losing the reason for it or the ability to tell when to choose another. If the repair starts in an example, trace the disputed step to the rule it illustrates and to other uses of the same premise. For an impact assessment, identify which uses need what change. A known repair may await its authorized maintainer even though its need is settled. When the commission includes implementation, make or arrange the authorized repairs and verify their effects. Reuse an earlier result without rechecking it only when its conclusion and conditions remain unchanged and the changed premise lies outside its actual dependency. Reopen the smallest affected premise, consumer, example, check, or result; do not rerun an unrelated whole programme merely because an edition number changed.

An undeclared consumer can depend on the changed premise, and a declared dependency can be unused in the current question. Check actual and declared reach when the distinction matters. [Find the direct uses of the changed grounds](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10144---confirm-direct-reliance-before-following-reach) within the [scope of the inquiry](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10143---bound-the-search-frame-and-make-coverage-reproducible). Change a shared premise everywhere it enters the same inference. If one reason survives removal of another, check what happens when the proposed changes take effect together.

#### E.15:4.3 - Classify the actual delta

| Class | Actual effect | Ordinary response |
| --- | --- | --- |
| **Δ-0 — editorial repair** | Spelling, punctuation, formatting, or wording changes while recognition, meaning, actions, conditions, results, checks, and dependent uses remain the same. | For a candidate, verify the affected wording or structure and that the reader can still make the same inference or move. If correction is commissioned, make and check the direct repair. |
| **Δ-1 — didactic re-expression** | Order, examples, or explanation changes while the same practitioner situation, action, grounds, normative conditions, result, and ontology remain recoverable. | Verify idea preservation and read the whole changed pattern for recognition, plain language, and action continuity. |
| **Δ-2 — normative clarification or refinement** | A previously intended rule becomes more explicit, bounded, or checkable, and semantic continuity is claimed, but affected instructions, checks, or consumers may need repair. | State the continuity claim, inspect the affected reach, and supply the equivalence or preservation evidence that the claim needs. Use a DRR when the refinement selects a material content decision. |
| **Δ-3 — semantic change** | Admissible inputs, actions, conditions, results, normative meaning, ontology, public identity, or dependency claims change. | Identify the semantic decision, affected dependencies and conclusions that rely on the changed premise. An impact assessment can return these consequences and the work they require. When implementing the change, repair that reach and recheck the dependent conclusions. |

These are impact classes, not mandatory version-number syntax. If a publication uses SemVer or another version policy, map the already justified compatibility decision into that policy. Do not infer the class from `major`, `minor`, or `patch`.

Refine, rephrase, split, merge, generalize, constrain, rename, add, and retire remain useful edit descriptions. None has a fixed Delta-Class without its actual effect. A split that preserves every use may be Δ-1; a one-word change that reverses an obligation is Δ-3.

#### E.15:4.4 - Choose the least costly adequate route

**Direct bounded repair.** Use the understood correction when no live trade-off could change the choice. Within the commission check its dependent uses. For a claim about actual users, establish what happened to them. An explicit commission to compare alternatives or supply a repeatable search still stands.

**Alternative comparison.** Compare the serious alternatives when the choice is open, including a current SoTA contribution that could change it. State what the alternatives differ on and which intended use decides among non-dominated candidates. If the available designs leave a use unsupported, try changing the feature that prevents it and test the result (C.40 §4.1). Use C.17 to judge novelty or diversity against the relevant basis. Use C.18 if you need to establish which alternatives were produced or retained. Use C.19 if you still have to decide which lines of work to pursue. E.22 and E.21 frame and evaluate pattern qualities.

Keep hard constraints separate from quality comparisons. A failed identity rule, broken reference, missing required result, or unreadable first action is a defect to repair, not a low score to trade away. Compare readability, precision, assurance cost, breadth, or other qualities on their applicable scales. If the commission delegates selection, choose on the stated intended use and protected trade-offs. A commission to compare can end by reporting the alternatives those grounds leave open and what turns on the choice. Keep heterogeneous values on their declared scales.

**Return a decision gap.** If the repair depends on an unresolved ontology, authority, source choice, or architecture decision, return that exact gap to its pattern or decision record. More variants do not compensate for a missing governing distinction.

#### E.15:4.5 - Preserve the predecessor by independent probes

For a material rewrite, derive a predecessor-use inventory from the predecessor before relying on the author's preservation map. Include each distinct working situation, first move, input, condition, warrant, result, prohibition, example function, consequence, source-derived contribution, and consumer-facing promise that the predecessor carried. For a method, try it from the material the reader would have before seeing the answer. Which inputs and operations did the reader have to find or devise? Follow how the text helped them obtain each one, including any move supplied only in a diagram or example. When the aim is to recover a way of working, also start from the question that led to the pattern. What could participants in the original practice ask, invent and justify? On what information and authority? Compare that with the argument available in each edition, especially across a change of mathematical model, language or way of reasoning (C.47 §4). Both editions can leave the same need unanswered.

Then test each probe against the candidate:

* **preserved:** the same practical or semantic function remains;
* **changed intentionally:** the successor decision names the new function and why;
* **moved:** an exact current locus still supplies it without making discovery worse;
* **retired:** an explicit decision removes it and states the affected use;
* **lost or unresolved:** repair it or return it before claiming continuity.

For text copied unchanged, identity can establish preservation of wording. To establish preservation of a working function, compare the reader's question, referents, conditions and available support before and after the move. A passage that still names the same operation can lead its new recipient to do a different job. For a deletion, compression, move or rewrite, follow each affected predecessor function to its destination. For any preparation covered by the continuity claim, show how someone who could obtain the result before can still obtain it on the required grounds. If a route disappears, check for another that works with that preparation. When the reader is promised a later choice, check that the alternatives remain open together until that choice. Try the entire continuation using only what readers will still have or can still recover in time after any permitted loss of information. To establish loss, find a supported starting point where all adequate routes fail. Check separately for newly allowed errors and for a usable way to begin under the conditions the new edition promises.

The independent inventory need not become a permanent row-by-row file when the receiving workflow needs only the verified candidate and aggregate result, but the inspection must be complete.

#### E.15:4.6 - Check the candidate proportionately

When advice or its premises change, recover the grounds at the practitioner’s point of choice. If they fall short, vary a condition the advice leaves open. Follow the effect on the recommendation and its uses. Select checks for the actual change and intended conclusion. A small Δ-0 repair may need one focused check. A Δ-2 or Δ-3 change may require semantic, ontological, consumer, source, preservation, or independent quality checks. Reuse a current check result when candidate, question, conclusion, and conditions are unchanged.

After a material ontological or formal repair, read the **whole changed pattern** for what an intended practitioner can recover from the publication and its stated prerequisites. In this expert reading, derive the affected steps as in §4.5. Mark anything supplied from the author’s private knowledge. Where actual reader performance matters, use F.19 to assess existing evidence and obtain a further reading if a consequential question about performance still calls for it or a separate commission requires it.

Check whether readers can recover the situation, choice, grounds, limits and result from the publication and its stated prerequisites. Keep a term, formula or qualification when it helps them follow the reasoning or distinguish where it applies, even if they would take the same first step. Remove wording that adds nothing to that understanding or use.

Author-side use of E.10, E.19, or E.21 questions is development evidence. It does not become the independent review, complete quality result, admission, or landing conclusion that a later use may require.

#### E.15:4.7 - Keep one useful change account

Use the receiving workflow's existing record. A compact change account normally needs only:

| Question | Minimum useful answer |
| --- | --- |
| What changed? | Exact predecessor and candidate, changed loci, and the effect described in ordinary language. |
| How material is it? | Delta-Class with the reason from §4.3, not the desired label. |
| What may be affected? | Dependent loci and unresolved reach; mention-only citations need no repair recital. |
| What was preserved? | Material predecessor functions and any intentional change, move, or retirement. |
| Why this repair? | Direct repair reason, or alternatives and intended-use trade-off when there was a choice. |
| What was checked? | The focused or whole-pattern results required for the claimed conclusion. |
| What reopens? | Only a source, premise, consumer, or condition whose change could invalidate the result. |

These answers may live in a DRR, review package, campaign result, source-use account, or landing preservation result as that workflow requires. Cite an existing E.21 or E.22 evaluation, F.15 result, source-use record, or decision instead of copying it. Do not mint a dedicated authoring trace, publish a work log with the pattern, or treat a file or publication occurrence as proof that the change was performed well.

#### E.15:4.8 - Edition continuity and stop rule

Keep accepted historical editions immutable and recoverable. A successor does not rewrite what an earlier edition meant. A source-edition change reopens only claims and actions that relied on the changed source value; reassess those uses even if the conclusion can stand. Reuse unaffected premises.

An impact assessment can finish with its conclusions about affected uses, required repairs, unresolved dependencies and material predecessor functions. When implementation is commissioned, finish when the candidate answers the change question, the repairs within scope have been made or their unresolved conditions reported, and the checks support the claimed Delta-Class and continuity. Identify any established change still awaiting the responsible maintainer. Publication, acceptance, registration and landing require their own grounds.

For continued use, ask what could go wrong if a premise changed while the text stayed the same. Look for grounds to expect a change, such as a planned revision or a history of changes at the source. Trace the first affected use back to where someone could notice the change in time (B.3.4 §4.1). Would the revised arrangement hide that signal (B.4 §4.4)? Schedule a living refresh only for a high-value claim likely to change and only when someone will use the signal. Name the trigger and affected claim. Retain any review interval required by an applicable publication or maintenance obligation.

### E.15:5 - Archetypal Grounding

Change the smallest semantic unit that solves the problem, but judge continuity at the scale where a reader or consumer could be harmed.

#### E.15:5.1 - Typo with no semantic reach

An identifier is spelled correctly everywhere except one explanatory sentence. The exact identifier, instruction, and checks remain unchanged. The author repairs the sentence, verifies the identifier and nearby reference, classifies the change as Δ-0, and stops. Three alternative phrasings and a DRR would add no value.

#### E.15:5.2 - Plain-language repair after an ontology correction

A relation passage is ontologically exact but has grown into two pages of qualifications that hide the first action. The candidate restores one readable explanation and keeps the exact relation test in the assurance section.

Because a substantial rewrite can lose ideas, the author independently inventories the predecessor's entry, action, grounds, conditions, examples, and prohibitions, then reads the whole candidate for what an intended user can recover from its public explanation. For every case that needs the full test, identify what in the short account would direct the practitioner to it before committing. Follow that route using the stated prerequisites. Check also that the short account lets the practitioner stop when it suffices. If every semantic function remains, the result may be Δ-1 or Δ-2 depending on whether a normative clarification also occurred; the word count does not decide.

#### E.15:5.3 - One-word semantic change with dependent consumers

A conformance rule changes `may` to `must`. The diff is one word, but admissible use and failure conditions change. The class is Δ-3. The author repairs examples, checklist items, and direct consumers that relied on the optional branch and rechecks their conclusions. Unrelated source and publication checks are reused.

#### E.15:5.4 - A source edition changes one relied-on premise

A revised source for one SoTA choice narrows the range over which a measurement method is accurate. Checking the instrument in the worked case against the new range shows that it still qualifies. Users deciding which instrument to choose elsewhere need the revised range. Follow that premise into the selection rule, its short entry and any design that relied on the wider range. Retain the earlier result where its grounds still hold.

#### E.15:5.5 - A choice among three architectures

For example, an author compares three ways to describe review assignments. A yes or no value on each task can tell the reader whether it has a reviewer. To identify the reviewer, the author tries a direct relation between task and reviewer. To find tasks that share a reviewer, the reader groups tasks by reviewer and looks for groups with several tasks. The third design presents this selected structure explicitly. A reader with the complete list of assignments can already recover the groups. To find out whether showing them saves work, the author compares the effort of finding the same groups from the two presentations. The author records the alternatives in the DRR and compares them against the intended uses, subject criteria and E.21/E.22 qualities. For a commission to compare, the author can return competing non-dominated designs, their consequences and the conditions favouring each. If the commission also includes selection, the empowered participant chooses on those grounds. Authors need this search only under the conditions in §4.4.

### E.15:6 - Bias-Annotation

The method biases toward continuity and inspectability (**Arch**, **Onto/Epist**). The direct-repair route, record-reuse rule, whole-pattern practitioner-use reading, and first-adequate-result stop protect practical speed and readability (**Prag**, **Did**). Decision and review authority remain with their own patterns (**Gov**).

### E.15:7 - Conformance Checklist

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-E15-1 (Exact change basis).** | A conforming use **MUST** identify the change question, receiving use and predecessor. A claim about the actual difference or continuity **MUST** identify the exact predecessor and candidate editions. A design in development identifies the change sought and which choices remain open. | Makes continuity replayable without a universal context record. |
| **CC-E15-2 (Actual delta first).** | Delta-Class **MUST** follow comparison of actual effects on recognition, inputs, actions, conditions, results, norms, ontology, consumers, and assurance; a label, version number, edit operator, or line count **MUST NOT** decide it. | Prevents small semantic changes and large harmless rewrites from being misclassified. |
| **CC-E15-3 (Proportional route).** | Use the direct repair when the choice is settled. Compare materially plausible alternatives when they could change the decision. Perform a commissioned comparison or repeatable search even if the repair is clear. | Keeps the cost proportionate to the work requested. |
| **CC-E15-4 (Actual affected reach).** | Identify each in-scope use whose interpretation, grounds, limits, action, result, check or public reference depends on the changed premise. For an impact assessment, distinguish a required change awaiting its maintainer from a dependency still unknown. For an implementation claim, establish which affected uses were repaired and verified and what remains unresolved. Mentions and declared links alone do not establish a dependency. | Keeps the claimed repair and the assessment of its reach verifiable. |
| **CC-E15-5 (Independent predecessor preservation).** | A material rewrite **MUST** be checked against an independently derived inventory of predecessor functions and uses. Every intentional change, move, or retirement **MUST** be named by its successor decision; the author’s preservation map alone **MUST NOT** be accepted as proof that the inventory is complete. | Prevents compression or restructuring from silently deleting ideas. |
| **CC-E15-6 (Valid selection).** | Hard constraints **MUST** remain separate from multi-scale qualities. When a candidate is selected, it **MUST** be non-dominated for the stated use and protected trade-offs. A comparison can return several supported alternatives. An undeclared aggregate score **MUST NOT** choose among them. | Makes “better” a replayable use-relative claim. |
| **CC-E15-7 (Record economy and object separation).** | The change account **MUST** reuse the receiving workflow's governed records by reference. A new episteme or publication **MUST NOT** be inferred solely from a form, file, self-log, or the fact that authoring occurred. | Avoids duplicate records and false work evidence. |
| **CC-E15-8 (Proportionate verification).** | Checks **MUST** be selected from the actual change and claimed conclusion. After material formal or ontological repair, the whole changed pattern **MUST** receive a precise-plain-language and practitioner-use read in addition to focused semantic checks. | Prevents locally exact repairs from making the pattern unusable. |
| **CC-E15-9 (Edition continuity).** | Historical editions **MUST** remain recoverable, and only affected premises or consumers **MUST** reopen. Publication, acceptance, registration, and landing **MUST NOT** be inferred from E.15 completion. | Separates semantic continuity from later lifecycle decisions. |
| **CC-E15-10 (Problem-specific SoTA).** | When external or internal SoTA changes the repair, the account **MUST** compare serious current alternatives at comparable application effort and state the adopted, adapted, or rejected contribution at the receiving locus. Source popularity, age, official status, or tool availability **MUST NOT** substitute for that decision. | Keeps research load-bearing and bounded. |

### E.15:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| **Every edit becomes a programme** | A typo triggers candidates, scoring, evidence packaging, and refresh work. | Use the direct bounded repair and stop after its focused check. |
| **Delta by label** | “Lexical” or “minor” hides an action-changing edit. | First describe what changes for readers and consumers. |
| **The author's map proves preservation** | A rewrite is checked only against what its author remembers preserving. | Derive predecessor-use probes independently and inspect every material function. |
| **Search output equals impact** | Every textual mention is edited, while an undeclared dependency is missed. | Test whether each candidate locus depends on the changed premise. |
| **One score chooses the winner** | Readability, breadth, formal checks, and assurance are added without lawful scales or protected trade-offs. | Keep constraints separate and choose among non-dominated candidates for the intended use. |
| **Version number supplies semantics** | `major`, `minor`, or `patch` is treated as proof of compatibility. | Decide continuity first; use a version label only to communicate that decision. |
| **A new trace for every change** | DRR, review, source, check, and landing facts are copied into another authoring-trace record. | Keep the minimum change account in the receiving workflow and cite existing results. |
| **Precise fragment, unreadable pattern** | A formal repair passes a token check while the whole pattern loses recognition and practical entry. | Read the whole changed pattern for practitioner recoverability and simplify non-load-bearing formal language. |
| **Self-log as practitioner guidance** | The pattern publishes its own authoring history where a practitioner needs grounds to act. | Explain the method at the reach promised to its users. Identify the relation on which the reasoning depends. When that relation changes, follow it into the choices it supports. Update any illustration that would suggest the old choice. Keep actual work and evaluation evidence in their direct records. |

### E.15:9 - Consequences

**Benefits.** Small repairs stay small. Material changes show which uses depend on the changed content. Historical editions remain usable. Independent predecessor probes make large rewrites safer. Alternative search remains available where it can improve a decision, and whole-pattern plain-language checking keeps ontological precision usable.

**Costs and limits.** Determining which uses depend on a change and which functions the predecessor served requires semantic judgment. A repository search cannot fully answer either question. A Δ-2 or Δ-3 repair can be expensive when many consumers depend on the changed premise. This pattern reduces redundant checking but cannot make a broad semantic change local by declaration.

Reopen the method when the four Delta-Classes no longer distinguish action-relevant change, when dependency-focused verification demonstrably misses affected uses, or when a lower-effort method provides equal or better preservation and decision quality.

### E.15:10 - Rationale

A settled correction can go directly to its uses. Several repairs can work while giving readers different benefits or imposing different burdens. Compare them when those differences still matter to the choice.

Exact predecessor comparison and affected-reach analysis work together. The predecessor prevents history from being rewritten; actual dependency prevents an edition label from reopening everything. Independent preservation probes answer a different question from an author's change explanation: they test what the explanation may have omitted.

Delta-Class stays useful as a compact impact signal, but only after the change is established. E.21/E.22 own pattern quality, E.9 owns content decisions, E.19 owns review, and lifecycle patterns own publication and landing. E.15 connects these results without duplicating them.

### E.15:11 - SoTA-Echoing

The selected method combines exact edition comparison with dependency-aware incremental reverification and optional design-space search. No one source supplies the complete FPF procedure.

| Practice or research line | Status and contribution | Limit or rejected overread | Change to E.15 |
| --- | --- | --- | --- |
| [Git diff documentation](https://git-scm.com/docs/git-diff), current official documentation | **Adopt:** compare exact endpoints and keep historical values recoverable. | A textual or blob diff locates change but does not prove semantic preservation or actual consumer impact. | Exact predecessor/candidate recovery is mandatory; semantic probes remain separate. |
| [Semantic Versioning 2.0.0](https://semver.org/) | **Adapt as established release practice:** immutable released contents and explicit compatibility communication are useful. | SemVer depends on a declared public API and its labels do not decide FPF semantic continuity. It is not the current method for impact analysis. | Version syntax is optional and follows, rather than supplies, the Delta-Class decision. |
| [Current Bazel action-graph and incremental-build practice](https://bazel.build/about/intro) and its [actual-versus-declared dependency distinction](https://bazel.build/concepts/dependencies) | **Adapt:** trace changed inputs through actual dependencies and reuse unaffected work. For local changes compare the work of finding and checking dependencies with a full review. | A build graph is not an ontology of pattern meaning, and declared references can miss or overstate semantic dependence. | Inspect actual and declared consumers; reopen only affected conclusions. |
| Li, Chen, Huang, and Ding, [“Change-aware model checking for evolving concurrent programs based on Program Dependence Net”](https://doi.org/10.1002/smr.2626), 2024 | **Adopt the current research move by analogy:** use prior verified results and property-relevant dependency slices rather than rechecking an entire changed system. | Software paths and LTL properties do not transfer as FPF kinds or sufficient evidence for prose semantics. | Reuse a result only when its conclusion is unchanged and its dependencies show why the changed premise cannot affect it. |
| MAP-Elites and quality-diversity search, with current FPF C.18/C.19 machinery | **Retain as optional lineage and method family:** useful when several materially different candidates and diversity itself matter. | Candidate multiplicity and archive coverage do not improve an understood local repair and do not select a winner across heterogeneous qualities. | Alternative generation is conditional; E.21/E.22 and intended use decide among non-dominated candidates. |
| Full rerun of every authoring, source, assurance, and review activity | **Reject as the default rival:** broad reruns can be appropriate after a broad Δ-3 change. | At comparable correctness, they spend more effort on unaffected premises and encourage ceremonial records. | Scope verification from actual change and dependencies, while preserving the explicit broad-change branch. |

### E.15:12 - Relations

**Builds on:**

* **E.8** for first-edition authoring shape and practitioner-facing pattern structure.
* **E.10**, **F.18**, and **F.19** for wording-use diagnosis, naming, and precise plain language.
* **E.9** for a material content decision and **E.9.DA** when that decision needs adequacy review.
* **F.0.1** and **F.1** for exact source-local meaning and question-relative source selection.
* **A.10** and **B.3** when a changed claim depends on evidence use or assurance.

**Coordinates with:**

* **A.10.1** for the general move from a changed source claim to bounded actual uses when cross-use discovery is needed. E.15 is the FPF-pattern-edition specialization of that move: its primary object remains one exact existing FPF pattern edition and its successor, and its Delta-Class, predecessor-function continuity, proportionate pattern checks, and candidate-plus-change-account result remain intact.
* **E.19** for pattern review, **E.21/E.22** for quality evaluation, and **E.23** for repeated improvement.
* **C.40**, **C.18** and **C.19** for developing variants, accounting for them and deciding how to allocate effort when the alternative-search branch is open.
* **F.15** for applicable regression checks and **F.9** only when the changed use relates distinct local senses.
* **B.4** for later evolution-loop scheduling when a named refresh trigger is worth maintaining.
* **E.24.PUB** and the landing process for later publication and integration; neither follows from an E.15 result.

### E.15:End
