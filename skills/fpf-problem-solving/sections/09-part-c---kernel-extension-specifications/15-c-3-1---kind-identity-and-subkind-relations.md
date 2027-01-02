## C.3.1 - Kind Identity and Subkind Relations (U.Kind and U.SubkindOf)

> **Type:** Kind identity, subkind relation, and continuity pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is explicitly informative

### C.3.1:0 - Use This When

Use this pattern when work must recover one reusable kind, decide whether one kind is a subkind of another, or decide whether the same kind continues across a changed `KindSignature` edition.

**What goes wrong if missed.** A source or practice label becomes an identity key, `U.SubkindOf` carries dependency or construction, a finite sample is mistaken for a universal order, mutually classifying kinds are silently merged, or a changed declaration is treated as automatically new or automatically harmless.

**What this buys.** The user gets an operational kind-continuity test, a replayable subkind test, and a preorder of subkind facts distinct from declaration identity, current extension, evidence, bridging, and public naming.

**Primary EntityOfConcern.** One `U.Kind` individual recovered through its candidate domain, operative membership condition, intended member/non-member distinction, and continuity rule; or one proposed `U.SubkindOf` relation between kind participants within declared applicability.

**First useful move.** What can qualify, what makes it qualify, and which changes preserve that distinction? For inclusion, write both criteria. Check the terms shared by the two criteria under the same interpretation. Does satisfying the first already entail the second, or can you establish inclusion only on a closed inventory (§§4.1, 7)? Introduce an occurrence identifier or a formal equivalence grouping only when the receiving use needs it.

**Not this pattern when.** Use C.3.2 for a declaration, admissibility result, candidate classification, or extension; C.3.3 only for a claimed correspondence between independently identified distinct kinds; and `E.24.UK` when admitting another durable public kind rather than using an already admitted `U.Kind` individual.

### C.3.1:1 - Problem Frame

A practice/source boundary is provenance and a comparison cue. It affects the continuity decision only when comparison exposes a difference in the candidate domain or membership distinction.

`U.SubkindOf` is a same-individual dependent kind under `U.Relation`. Its participants are a narrower kind and broader kind. An effective reference scheme and aligned `KindSignature` editions make the criteria interpretable and qualify applicability; they are not relation participants or occurrence-identity discriminators. Candidate state, context slice, declaration edition, kind identity, and one obtaining subkind relation can therefore change for different reasons.

### C.3.1:2 - Problem

Are we classifying one item or claiming inclusion? Calling a particular cooling pump a pump can settle a question about that item given the grounds for its classification (C.3.2). Inclusion concerns every member under the stated conditions. Does it follow from the definition? Can we establish it just for the plant inventory? A change of units can preserve the kind. Changing the criterion can break an inclusion even if today's two lists still agree.

### C.3.1:3 - Forces

| Force | Tension |
| --- | --- |
| Small typed reasoning vs ontology growth | Projects need reusable kinds without a new public `U.*` name for each distinction. |
| Preorder vs kind identity | Mutual subkind facts may hold for different intensional kinds; classification equivalence must not collapse their identities. |
| Criterion entailment vs observed support | Exact rule entailment or exhaustive evaluation of a closed domain can establish inclusion. One confirmed exception in scope suffices to refute inclusion. With a sample alone, agreement leaves the other candidates open. |
| Stable kind vs changing declaration | A kind may continue across a compatible change, while a changed membership distinction must not inherit identity silently. |
| Applicability vs uncertainty | A non-applicable classification request is not an `unknown` judgment and cannot establish or refute a subkind fact. |
| Locality vs correspondence | A changed practice or source prompts comparison but does not establish another kind or a bridge. |

### C.3.1:4 - Core Objects

| Object | Meaning | Boundary |
| --- | --- | --- |
| `U.Kind` | The admitted meta-kind whose individuals are reusable intensional classification distinctions. One individual is recovered through its candidate domain, operative membership condition, intended member/non-member distinction, and continuity rule. | A `KindSignature`, label, source boundary, reference scheme, current extension, or receiving use is not the kind. |
| `U.SubkindOf` | The admitted direct relation kind whose occurrences relate narrower and broader `U.Kind` participants within declared applicability. Its obtaining facts form a preorder. | It is not a predicate expression, assertion episteme, dependency, part-whole relation, construction, system-role assignment, or admission relation. |
| `SubkindOfObtains(k1, k2)` | The relation-obtaining condition. It holds either because the exact membership criterion for `k1` entails the criterion for `k2` under an aligned interpretation and applicability, or because an exhaustive evaluation over a declared common finite domain establishes that every member of `k1` there is also a member of `k2` (§4.1). | The first branch is criterion-based. The second is explicitly domain-bounded. Observations on part of the domain may support or defeat a separate assertion. A verified exception rules out the relation within the applicability claimed. Agreement on just that part leaves any remaining possible exceptions to be excluded (§5). |
| `R_sub : U.SubkindOf` | One obtaining relation occurrence between narrower kind `k1` and broader kind `k2`. | Use a designator only when a receiver needs it. The ordered kind participants determine occurrence identity; schemes, signatures, evidence, assertions, and publications do not. |
| subkind assertion episteme | A C.2.1 episteme that affirms, denies or reports uncertainty about the obtaining condition and cites its interpretation, applicability, branch, and support. | The assertion does not make the relation obtain; denial or reported uncertainty establishes no occurrence. |
| classification equivalence for an alignment | Mutual obtaining `U.SubkindOf` facts between two kinds within the same declared applicability. | It says that the two membership distinctions classify alike there. It does not identify the kinds. A consumer that needs a partial order may order these equivalence groups. |
| `KindSignature` edition | The C.3.2 declaration episteme used to interpret and evaluate one kind. | It is neither the kind nor the subkind relation. |

#### C.3.1:4.1 - Direct U.SubkindOf Relation Boundary

Once inclusion has been established, state the narrower kind, the broader kind and the scope in which the relation holds. For example, `CoolingPumpKind is a subkind of PumpKind for this declared plant use`. It needs no occurrence identifier when no receiver distinguishes or refers to the occurrence.

The criterion-entailment branch compares the two membership conditions under an aligned interpretation and applicability. For the finite-domain branch, identify the complete domain to which both declarations apply and account for each candidate using the pinned editions. Every narrower member must also satisfy the broader criterion. An unresolved classification that could conceal a counterexample leaves inclusion unestablished. If the declarations apply together only on part of the proposed domain, state that smaller domain on the conclusion.

A candidate that satisfies the narrower criterion and fails the broader one refutes inclusion on the stated domain. Missing observations can leave the finite-domain test open even when the membership rules themselves suffice to prove entailment.

When a receiver needs one occurrence, `R_sub` is participant-determined by the ordered pair of kind identities. The effective scheme, aligned signatures, and applicability qualify how obtaining is tested and asserted.

A scheme-edition change therefore prompts an alignment and renewed test; it does not create another relation occurrence. If the same participants still satisfy the condition, the same relation continues to obtain. If they no longer do, the prior obtaining claim is no longer current; another assertion may record that change without inventing a scheme-keyed occurrence.

### C.3.1:5 - Solution

1. **Recover each kind before comparing it.** For each kind, state the candidate domain, membership condition, intended member/non-member contrast, and continuity rule. Use practice/source provenance to locate the declaration, not to decide identity.
2. **Check admissibility first.** Compare only candidates admissible under both aligned declarations and the stated applicability. `not-applicable` forms no C.3.2 judgment.
3. **Select a branch (§4.1).** For rule entailment try to satisfy the first criterion while violating the second. For membership criteria built from properties with implications and forbidden combinations see [C.29.PO §4.2.4](65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po424---which-properties-of-this-proposal-still-need-checking). Check that a proposed exception can occur. Failure to find one proves nothing by itself. Use exhaustive evaluation only for a deliberately closed finite domain. State the branch and where it applies.
4. **Keep observations in their proper role.** Compare the classifications for the same candidate under the aligned declarations. For inclusion alone you can set a candidate aside once you know it fails the narrower criterion or meets the broader one. A confirmed narrower member that fails the broader criterion refutes inclusion. If none was found, which candidates could still be exceptions? Rule those out from the criteria or cover the remaining candidates on the declared closed inventory. Otherwise report the cases examined and leave wider inclusion open.
5. **Use transitivity within one alignment.** If A implies B at one plant and B implies C at another, where do both implications hold together? Within common applicability inclusion is reflexive and transitive. Mutual inclusion gives classification equivalence. Order the groups if useful, retaining kind identities.
6. **Separate relation, predicate, and assertion.** Use the readable relation sentence first. Add `R_sub`, a C.2.1 assertion, evidence, or publication only when a named receiver consumes that object.
7. **Diagnose counterexamples at the rule.** Repair a false relation proposal, incompatible declaration alignment, or missing distinct-kind bridge. Do not edit an extension row to make the order appear true.
8. **Decide kind continuity independently.** Apply the before/after test in section 6 whenever criterion, candidate domain, assumptions, dependencies, effective scheme, or locality changes. Another `KindSignature` edition neither proves nor denies kind continuity.
9. **Keep scope and Work outside the kind.** A kind carries no claim scope. A `W : U.Work` remains a dated work occurrence under its direct pattern; keep it distinct from a plan, log, label, classification record, or episteme about W.

**What must we recheck?** Suppose every A was a B. Now both criteria change. Work where the old inclusion held, matching the same candidates. A new exception belongs to the new A and falls outside the new B. Where could one arise?

* Did it join A? Check entrants against the new B.
* Was it already in A? Then it had to be in B. Check departures from B for membership in the new A.

These two searches suffice. If A can only shrink and B can only grow, both are empty. Cover newly applicable cases separately. Include changes of state as well as changes of rules. Use change lists that cover every possible exception, counting what it takes to obtain them. An item missing from both lists of confirmed members might have qualified for the first time without anyone checking (C.3.2 §7).

If establishing the change lists would cost more than checking every member of the new A against the new B, use that exhaustive check. See the two changes in §7.

### C.3.1:6 - Continuity Decision

Compare the old and proposed declarations in this order:

| Question | Continuity consequence |
| --- | --- |
| What candidate domain and operative membership condition did the old kind use? | Use an intended member and a relevant boundary or non-member where available to expose the distinction. |
| What criterion, domain, assumption, dependency, or interpretation changed? | Separate a wording, unit, source, or scheme change from a changed membership law. |
| Under an explicit alignment, do the full domain and operative distinction continue under the identity rule? | If both continue, retain the kind. A changed membership distinction requires another kind. Matching probes alone cannot establish continuity. If the alignment is missing, leave the comparison open. Cite the actual declaration in each judgement. |
| Did only the practice, source, team, or publication locality change? | Run the same comparison. Locality alone supplies no result and no `KindBridge`. |
| Are two distinct kinds now being related? | State an obtaining `U.SubkindOf` fact when its criterion or closed-domain branch passes. Use C.3.3 only for a separately justified directional correspondence. |

Identify the declaration separately under C.2.1. A change in rendering alone can leave that episteme unchanged. For the difference between changing the condition and classifying a different subject, see §7.

### C.3.1:7 - Archetypal Grounding

**Which candidates need another check (§5)?** One key opened every cabinet due for inspection. The supervisor brings some inspections forward and replaces the key. Try the new key on cabinets now due that were due later under the old schedule. For locks that the old key opened and the new one cannot, check which cabinets are due now. Without a reliable way to locate those locks it may cost less to try every cabinet now due.

**Preserving change.** `CoolingPumpSignature-3` replaces litres-per-second with an exactly aligned SI expression, preserves the pump candidate domain, cooling-performance discriminator, intended member and non-member probes, and maintenance use. The same `CoolingPumpKind` continues; cite the declaration used. A new rendering alone would leave the declaration episteme unchanged (C.2.1).

**Changing the criterion or the candidate?** Suppose a pump now qualifies when the register lists it as `CoolingPump`. With complete registration data, a working cooling pump known to be unlisted fails this new criterion. Now suppose we classify the rows themselves by label. Asking whether the physical pump is such a row returns `not-applicable`. Neither change preserves the original kind.

**Locality change.** Journal and grant teams may reuse one `ReviewerSystemRole` when candidate Systems, required contribution, and acceptance condition remain aligned. If grant review requires a different contribution or admits a materially different candidate boundary, identify another kind. The two labels decide neither case.

| Situation | C.3.1 move | Boundary |
| --- | --- | --- |
| `CoolingPumpKind` is below `PumpKind`. | Use criterion entailment: the cooling-pump condition already requires the governed pump condition. State the readable relation and its applicability. | Do not infer a public `U.CoolingPump`, and do not use current extension rows as the truth-maker. |
| A closed cabinet inventory contains five cabinets. Four satisfy both criteria. For the fifth, the narrower judgement is `unknown` and the broader is `false`. | Inclusion on this inventory is still open. If the fifth satisfies the narrower criterion it is a counterexample. Establish its narrower classification or use a valid criterion-entailment argument. | An unresolved narrower judgement in a cabinet already known to meet the broader criterion could not conceal that counterexample. Even a settled result for the five cabinets covers only this lot. |
| The shift qualification register and the union register identify the same people on a complete current roster. | Once the identities, register meanings and coverage of this roster without omissions or false inclusions are established, the equality gives inclusion in both directions there. | Qualification depends on the shift credential and union membership on enrollment. A later enrollment can change the agreement while both kinds retain their criteria. |
| A signature adds an aligned unit conversion. | Apply §6 to the kind. Identify the declaration under C.2.1 and test any edition link under its §4.5. Retain judgements under the declarations used. | Do not rewrite earlier judgments as if the new edition had been used. |
| A signature replaces cooling performance with a label. | Does it classify pumps by their registration or rows by their text (§6)? | A change of criterion can break continuity even on the same domain. |
| Pump #14 changes state in a later plant slice. | Re-evaluate the admissible candidate and allow the extension to change. | Candidate-state change alone does not create a kind, signature, or relation occurrence. |
| `InspectionWorkKind` is used locally. | Classify only an independently identified `W : U.Work`. | `U.Work`, a plan, or a log row cannot occupy W's candidate position. |
| Someone says “WorkPlan depends on Work.” | For fulfilment of an item use A.15.2 §4.5. For kind admission E.24.UK places `U.WorkPlan` under `U.Episteme`. | A plan can exist before any planned work occurs. Dependency alone establishes no `U.SubkindOf` fact. |
| `SafetyCriticalFunctionKind` is proposed as a subkind of `FunctionKind`. | First recover both function senses under A.6.F, then use exact criterion entailment or the deliberately closed-domain branch. | The word *function*, a risk label, or current examples establish neither the kinds nor the subkind fact; another public `U.*` name requires E.24.UK. |
| A project proposes public `U.CoolingPump`. | Take the recovered kind to `E.24.UK`, then apply naming patterns if admitted. | Local typed use and `U.SubkindOf` do not admit or publish another durable kind. |

### C.3.1:8 - Bias-Annotation

Try one exception to the proposed inclusion. Would the reaction be to revise the grounds for it or merely to change a row? A familiar hierarchy, matching samples or a new source can all mislead (§5).

### C.3.1:9 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-C31-1` | Recover each candidate domain, membership criterion, intended boundary and continuity rule. |
| `CC-C31-2` | Identify ordered participants, applicability, obtaining branch and participant-determined occurrence identity. |
| `CC-C31-2a` | Distinguish predicate, assertion, evidence, edge, editions and any designator from the relation. |
| `CC-C31-2b` | Use the preorder under one alignment. For a partial order group mutually included kinds without merging identities. |
| `CC-C31-3` | Establish inclusion by entailment or exhaustive evaluation on a closed finite domain. A confirmed exception in scope refutes inclusion. Which possible exceptions would a sample miss (§5)? |
| `CC-C31-4` | Compare only jointly admissible cases. An unresolved possible counterexample leaves inclusion open (§4.1). |
| `CC-C31-5` | Changes to the scheme or signature require renewed assessment. Neither identifies the relation occurrence. |
| `CC-C31-6` | Test continuity on the domain, criterion, any contrasting candidates and receiving use. Preserve old judgments under their own editions. |
| `CC-C31-7` | On a locality change test identity before any proposed C.3.3 correspondence. |
| `CC-C31-8` | Scope is absent from the kind, and `U.Work`, one `W : U.Work`, and any episteme about W remain distinct. |

### C.3.1:10 - Common Anti-Patterns and How to Avoid Them

* Encoding dependency, part-whole, slot filling, construction, system-role assignment, or admission as `U.SubkindOf`, or treating a predicate expression, assertion, diagram edge, or table row as the obtaining relation occurrence.
* Treating a source hierarchy or public-looking spelling as durable FPF ontology.
* Treating `KindSignature` as the kind or its formality as a property of the kind.
* Assuming every signature edit makes a new kind, or that no signature edit can make one.
* Comparing extensions across incompatible editions and repairing a counterexample by changing rows.
* Storing claim scope on a kind.
* Treating a work label or record as an individual work occurrence.

### C.3.1:11 - Consequences

**Benefits.** Local typed compatibility remains small while its consequences for candidate judgments are testable.

**Costs.** A declaration change that matters to later classification needs an explicit edition and a separate continuity decision.

### C.3.1:12 - Rationale

An assertion can outlive its grounds. A change in wording can preserve a kind. A change in a candidate can alter the extension while both rules stand. Keeping the participants distinct from the declaration and its use tells us which comparison to reopen.

### C.3.1:13 - SoTA-Echoing

For a closed inventory the exhaustive branch can use records that cover every possible exception (§4.1). [Incremental checking of SQL assertions](https://doi.org/10.1016/j.is.2025.102550) treats changes to stored data. In §5 the rule itself may change. Derive the affected cases from what the change means. One change to a shared condition can affect every candidate (§7). An open-domain claim still needs criterion entailment.

### C.3.1:14 - Relations

- **Specializes:** `A.6.REL` for `U.SubkindOf`: ordered kind participants, criterion-entailment or exhaustive closed-domain obtaining, applicability, lightweight occurrence use, and participant-determined identity; schemes and declaration editions qualify interpretation and assertion rather than occurrence identity.
- **Builds on:** `C.3`, A.6.0 declaration identity, C.2.1 episteme and assertion identity, A.2.6/USM context-slice and scope discipline, F-G-R, and C.2.3 formality.
- **Coordinates with:** `C.3.2` judgments and extensions, `C.3.3` correspondence between independently identified distinct kinds, `A.2` when one local kind is a system-role kind, `A.6.5` declaration-slot uses that consume an already obtaining subkind relation, `C.29` representations, `E.24.UK` durable U-kind admission, and `A.8`, `A.11`, `F.8`, and `F.5` when public kind governance is current.
- **Other governing patterns:** Use C.2.1 for subkind-assertion epistemes, including those reporting denial or uncertainty; candidate features, classification assertions, kind declarations, context bridges, and public naming decisions retain their own governing patterns.

### C.3.1:End
