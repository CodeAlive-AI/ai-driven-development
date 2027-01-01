## E.19 - Pattern Quality Gates: Review and Refresh Profiles

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative

### E.19:0 - Use this when

Use `E.19` when one new, substantially revised, or aging FPF pattern edition or bounded subset needs a repeatable admission, refresh, or return-for-repair review. Its profiles specify the questions to ask and what each conclusion means. A reviewer applies the selected questions and returns either repaired text with focused verification or actionable findings.

Use it especially when a draft looks structurally compliant but may fail on first-minute usability, primary `EntityOfConcern` stability, terminology, SoTA grounding, related-pattern boundaries, examples, anti-patterns, or shipping-facing authority claims.

**Not this pattern when.** Use `E.8` to write the pattern body. Use `E.9` to record the content decision that explains why FPF should change. Use `E.9.DA` when the question is whether one exact DRR is adequate for a declared downstream authoring use before drafting or host amendment. Its ordinary result may be precise findings or repaired text, while exact C.2.1 and coordinate-result apparatus is conditional on a requested reusable result or named reliance.

Use `E.21` for ordinal pattern-quality evaluation of one pattern version. Use `E.23` when the aim is repeated quality improvement against an object-under-improvement evaluation rather than one admission or refresh review profile.

Use local patterns for the domain rule or constraint being reviewed. Use project gate or release patterns when the question is whether a project publication, work-result record, or release candidate passes a delivery gate. E.19 reviews admission or refresh of FPF patterns. Its profiles and results do not certify a state of the world, project, publication, or release.

#### E.19:0.1 - What goes wrong if missed

Review collapses into heading compliance or personal taste. A draft can pass because it has the right headings while being hard for a practitioner to recognise, too thin against current practice, unclear about its primary `EntityOfConcern`, relation record, or claim record, or misleading about related patterns and the authority each pattern's content carries.

#### E.19:0.2 - What this buys

`E.19` gives authors, reviewers, and stewards a shared review profile: what must be checked, how deep the check should go, which defects block admission or refresh, and what evidence is needed before a pattern-quality claim is made. It also makes the recognition text visible before the more detailed assurance checks.

**First useful move.** Recover what the intended practitioner must be able to do from the request for the pattern or the practice it serves. Compare that work with what the named edition or subset actually teaches. Use the difference to frame the admission or refresh question and select `PCP-BASE` and the risk profiles it needs. Inspect the affected passages, then repair and verify each defect or return the actionable findings.

**Local-repair boundary.** If baseline triage shows that the review question has no ontology, usability, SoTA, boundary, naming, or authority risk beyond a small mechanical repair, close with that repair direction. Apply further profiles only for risks the question raises. Claim an `E.21` quality value only if `E.21` has evaluated the pattern version over its required coordinate set.

**Three situations for recognizing which questions to select**

| What the reviewer sees | Risk-selected move | First useful result |
| --- | --- | --- |
| A safety-critical subsystem-deployment pattern mentions a new limit on the use of the subsystem in prose but not in its Solution or Conformance Checklist, introduces scope-hiding terms, and treats matching cross-team labels as identity. | Apply `PCP-BASE`, `PCP-NORM`, and `PCP-TERM`; add `PCP-BRIDGE` only if the text claims a relation across contexts. | Establish when the limit applies. Repair and recheck the rule for applying it, the terms and the identity claim, or return one actionable findings set. Solution and checklist constrain the same system claim; project deployment permission remains under its own governing rule. |
| An episteme or publication pattern still reads smoothly, but its sources are stale, its Relations use superseded names, or a carrier is treated as the claim it carries. | Apply `PCP-BASE` and `PCP-REFRESH`; add `PCP-TERM` for the claim, publication, or carrier confusion. | Update and verify the affected Solution, source use/currentness, publication/carrier distinctions, and Relations, or return complete findings. Handle historical-only evidence as lineage under E.8. |
| A Method pattern says that the Method or checklist performed dated work, leaving the acting system, Work, and result hidden. | Apply `PCP-BASE` and `PCP-TERM`; add `PCP-MOD` only if the text mixes guidance with an actual occurrence. | Restore plain Method guidance and state the acting system, Work, and result separately only when an actual occurrence is claimed. |

**Primary EntityOfConcern in plain terms.** One FPF pattern edition or bounded subset under an admission or refresh review question. The selected checks, reviewer, any repair, findings, optional aggregate result and evidence use, and any authority-bearing decision remain distinct when the review involves them.

**Primary working reader.** The first reader is an FPF reviewer, with the pattern author close behind. The review must be answerable to the eventual practitioner or manager who will rely on the admitted pattern.

### E.19:1 - Problem frame

FPF evolves by adding and revising patterns. Over time, the framework accumulates two kinds of risk:

1. **Admission risk** — a newly authored pattern can be structurally compliant yet fail on ontology, semantics, terminology conflicts and vagueness, scope, SoTA in related disciplines, or cross-context hygiene.

2. **Staleness risk** — older patterns can remain internally consistent while drifting away from contemporary practice and newer parts of FPF, current internal vocabulary, or updated related patterns and their defining or constraining content. The pattern can still appear clear to the reader while becoming misleading, incomplete, or incompatible.

FPF already contains many checklists and constraints, but they are distributed across patterns and suites. Authors and reviewers therefore lack a common, repeatable way to decide what to check and how deeply before admitting or retaining a pattern.

### E.19:2 - Problem

Without a stated, common review method, reviewers and authors face four problems.

* Different reviewers focus on formal or template compliance and miss deeper ontological, semantic, and naming issues, producing bureaucratic output that does not improve the enforceable Conformance Checklist.
* Authors “optimize for the visible checklist” and miss hidden requirements (lexical discipline, Bridge hygiene, SoTA‑Echoing quality, scope claims, delta‑class impact).
* Older patterns accumulate conceptual staleness and diverge from current practice, current terminology, or current internal invariants.
* Compliance comes to depend on reviewer taste. That makes the specification’s normative content harder to trust and prevents a repeatable review decision.

### E.19:3 - Forces

| Force                                   | Tension                                                                             |
| --------------------------------------- | ----------------------------------------------------------------------------------- |
| **Uniformity vs Fit**                   | One universal checklist is simple ↔ different pattern kinds carry different risks.  |
| **Rigor vs Editorial cost**             | Deep audits increase quality ↔ they must remain feasible for routine updates.       |
| **Stability vs Evolution**              | Canon should stay stable ↔ it must absorb new SoTA and correct mistakes.            |
| **Conceptual purity vs Enforceability** | Core must stay implementation-agnostic ↔ gates must still be actionable and auditable.     |
| **Local meaning vs Reuse**              | Patterns must remain context-bound ↔ authors want to reuse ideas across domains. |
| **Freshness vs timelessness**           | Some claims should be evergreen ↔ others decay and must be refreshed on cadence.    |

### E.19:4 - Solution — Profile-based gates for admission and refresh

Establish **Pattern Quality Gates (PQG)**: a family of profiles that declare admission and refresh checks. Different reviews can combine different profiles instead of applying one checklist to every pattern.

A **Pattern Check Profile (PCP)** is a named bundle of check families. Profiles are **additive**: every review configuration includes the baseline profile and only the risk-driven profiles needed by the declared question. A PCP specifies questions and closure conditions; the reviewer applies them and returns findings or repaired text. An unselected profile requires no result row or durable disposition.

Choose review depth from the harm if a defect survives, the novelty and complexity of the claim, how widely the pattern will be reused, and how likely its sources or neighbors are to change. Pattern length, official status, and the number of available checks do not justify deeper review by themselves. Use cheap automated or template checks for properties they can test, then spend reviewer attention on semantic, ontological, practitioner-use, and current-source questions they cannot close.

**Editorial and runtime gates.** PQG and PCP are editorial review constructs in the authoring plane (Part E). They are distinct from enactment and runtime gating constructs such as `OperationalGate(profile)`, `GateProfile`, and `GateDecision` (A.21), which govern Work transitions and gate decision policies elsewhere in FPF.

For an ordinary bounded review, keep the reviewed edition or subset, question, selected profiles, checked loci, defects or repairs, and conclusion. When exact replay or a named later use needs a stronger account, also keep independently recoverable:

1. the exact reviewed FPF pattern edition or bounded subset and the declared admission/refresh question;
2. the review configuration: baseline and risk-selected PCP declarations, exact question scope, use, qualification window, and stop boundary;
3. the semantic review `U.Method`, when that identity matters; call an episteme its `U.MethodDescription` only after it passes A.3.2;
4. for an actual review, repair or verification asserted as dated `U.Work`, establish the A.13 basis of the performer or performers to which it is attributed at the claimed scale. Under A.15.1 establish the occurrence, its time, Method and containing System. A board can issue a joint review while the member who first recognized a defect remains unknown. For credit to a particular reviewer, an independence claim or a personally commissioned review, establish that reviewer’s judgement and the help available. Apply F.6 to the particular Work and obtaining assignment when precise assignment-bound attribution matters. If an attribution fails, recheck the occurrence claims that depended on that premise. A missing F.6 link alone leaves an independently established Work intact.
5. each PCP check application and A.6.1 binding only when the receiving use must replay those bindings;
6. any distinct authoring/repair work, changed pattern edition, and focused verification work/application in inspect-repair-verify form;
7. actionable finding or blocker claims, focused-verification claims, and one C.2.1 aggregate E.19 review-result episteme when a durable conclusion is required;
8. any separate authority-bearing admission, refresh, return-for-repair, or waiver decision and its decision work;
9. witnesses and the support the claim requires, including A.10 when an implicit or required-replayable source-to-use account is needed and any B.3 result the selected assurance claim requires; and
10. any F.10 status use, publication occurrence or form, carrier, and currentness relation used by the receiving claim.

Any local system-role kind and its independently evaluated classification are optional separate claims. Neither supplies assignment or performance. Route unresolved source *role* through `E.10.ROLE`. Name the intended-reader position or the representation position. When a later claim relies on a dated occurrence, apply item 4 and `CC-E19-0`.

In Plain, **review run** refers to the configuration, the reviewer’s actions and their results. The §4 account keeps the declarations, applied Method, actual review work, findings, result, and any authority-bearing decision distinct when those identities are needed.

#### E.19:4.1 - Define the reviewed pattern or subset

Name the reviewed pattern or bounded subset, its edition or other stable version basis, the admission or refresh question, the selected profile questions, and the review boundary. That is enough for an ordinary bounded review. Add exact scope, window, and review-configuration identities only when a receiving result or named reliance needs them. Select the applicable profiles from the purpose established with the initiating material. Use their questions and depth to examine the pattern against that purpose. An ordinary bounded review requires no progress record.

When a reusable result or named reliance depends on how the review was enacted, apply the item 4 actual-Work account and `CC-E19-0` to each asserted review, repair, or verification occurrence.

If a durable aggregate result is needed, constitute a C.2.1 result episteme whose EntityOfConcern is the reviewed pattern edition or subset and whose ClaimGraph states the review scope, applicable profile questions, actionable findings or aggregate cleared boundary, conclusion, and reopen condition. Add a non-use boundary only when it changes a named receiving use under the `F.19` plausible-intended-reader test. Witnesses, evidence use, the optional result publication, and any authority-bearing admission or refresh decision remain separate.

Choose inspect-repair-verify when the reviewer may edit and same-turn repair fits the declared use. In independent review, the author can raise a concern, supply evidence or propose a rubric. Recover what warrants the requested judgement from the commissioning party’s instructions, applicable rules and intended use (E.22:4.0). Select the profile questions and any further examination needed on that basis. The reviewer can adopt the author’s questions in full when their answers suffice. A separately commissioned test with a prescribed question can be completed on its own terms. State what its result establishes when it is offered in support of admission.

**Choose one review form.**

1. **Inspect, repair, and verify.** One bounded review may include inspection, repair, and focused verification. A reviewer performs those actions. Distinguish their performer, Method, affected object, or occurrence only when the positions differ or a named later use needs them. Apply item 4 and `CC-E19-0` if the account asserts dated Work. Apply every selected question, repair every in-scope defect, and reapply the affected checks. The changed edition and focused verification carry the substantive evidence. Constitute an aggregate E.19 result episteme only when a receiving admission or refresh decision requires it. Make a separate findings record only for an unresolved blocker, a decision outside current authority, or transfer to another author.
2. **Independent findings.** A reviewer applies the selected questions without changing the reviewed pattern or subset. One C.2.1 findings-result episteme or handoff file records every actionable defect and blocker, with repair direction precise enough for the author to act without repeating the diagnosis. It is neither the reviewing action nor an admission decision.

A selected question that reveals no defect requires no durable pass entry. Independent review records actionable findings without compiling positive recitals. In repair mode the repaired text and its verification show the completed repairs, with no parallel findings record.

If another pattern defines a reusable value or decision required by the declared use—such as an `E.21` coordinate, a `DRR` decision, or a landing result—that value belongs to the result required by that pattern rather than to an `E.19` progress account. `E.19` specifies the substantive questions and outcomes independently of how a working environment keeps place during the review.

**Complete the selected scope.** Inspect every independently answerable question in the declared baseline and risk-selected scope. The first defect, blocker, or already-negative admission conclusion may prevent a positive verdict, but it does not complete the review and does not suppress findings that remain independently obtainable. Stop before the selected scope is complete only when a missing source, missing authority, unsafe boundary, or equivalent condition makes the remaining questions impossible to judge truthfully or safely. In that case, identify the unexamined scope and the reason it could not be judged, and report the findings as partial.

A nontrivial pattern-quality review SHOULD state its quality-evaluation purpose before depth is selected. Use `E.22` or an equivalent compact question frame to say whether this review is a `floorEvaluation`, `exceptionalImprovementEvaluation`, `paretoTradeoffEvaluation`, `openQuestionDiscoveryEvaluation`, `absorptionEvaluation`, or a declared combination. If the purpose is absent, `E.19` treats the review as an admission-refresh blocker read, not as a request to raise every evaluated coordinate toward exceptional expression.

When coordinate values, `PatternQualityStatus`, or all-`4`/all-`5` claims are needed for one pattern version, the review opens or consumes an `E.21` result instead of assigning those values inside `E.19`.

When the review opens or consumes `E.21`, `E.19` treats `E.21` as a hard pattern-quality evaluation, not as a selectable profile. The review must not accept an `E.21` claim that omits required coordinates, omits `ShortRationale`, omits `PrecisionRestorationProfile`, uses inactive/triggered-coordinate language, narrows the requested use to make the result pass, or replaces coordinate values with blocker triage. In repair mode, repair or re-evaluate the affected result where that work is in scope. In independent findings, identify the defect.

Baseline triage can answer only the `E.19` review boundary when no `E.21` quality value, all-`4`/all-`5` claim, landing-quality claim, or pattern-improvement movement claim is being made.

If the aim is repeated improvement against an object-under-improvement evaluation, use `E.23` for the repeated method. An E.19 review configuration may supply PCP questions and its result episteme may supply findings inside that loop, while E.23 supplies the repeated Method. An E.19 result gives no ordinal quality value. Only a separate E.21 assessment application and result episteme can state the E.21 coordinate values for the changed pattern version.

In `E.19`, the reviewer judges the quality of an FPF pattern or bounded subset. `E.19` governs FPF admission, refresh, return-for-repair, blocker, and review-profile claims, not `E.21` coordinate assignment and not project-side publication interpretation, explanation interpretation, comparative review-unit use, or participation in a named project-side review relation. When those project-side relations are used, use the publication or project-side pattern that names the object being interpreted or reviewed.

**Project-side reuse boundary.** Use this boundary when an E.19 review-result episteme is cited for project certification, evidence, safety or compliance assurance, gate input, release justification, work authority, or publication truth. First identify the FPF pattern-quality claim it states: admission, refresh, repair return, or selected pattern-quality boundary.

Any project-side reuse then opens the concrete relation that governs that use: `A.10` for an implicit or required-replayable source-to-use account, `G.11` for source currentness, `B.3` for assurance, `F.10` for status use/interpretation, `A.20` for a current local CV status when applicable, `A.21` for gate decision, `A.15` for work, or the relevant project-side pattern.

The E.19 result may be evidence about FPF pattern quality; it is not certification of the project world. Plain wording in the reviewed text remains ordinary unless it changes admissible use, evidence, gate, assurance, work, decision, status use, or FPF pattern application. A project refusal or approval requires a project-side governing relation that states the project claim and its admissible use.



Give semantic or ontological defects and Solutions that fall short of current SoTA priority over formal or template defects, such as failure to follow E.8 structure or RFC deontic terminology. In repair mode, fix the formal or template defects within the declared boundary. In independent findings, identify them and say how to repair them.

For example, if the header block is missing or incomplete, **continue with ontology and semantic review first**. Treat missing header fields as one mechanical defect, not as a reason to stop (PCP-BASE #7).

When a proposed or accepted pattern change needs a best-known **Delta-Class (Δ-0…Δ-3)** and initial **impact radius**, place them in the governing change, decision, or landing result using E.15's actual-effect and actual-dependency tests. `E.19` repairs or reports an omission that matters to the selected review; it does not copy a successful change account into a second review record.

#### E.19:4.2 - Apply the baseline profile to every run

Every run MUST include **PCP‑BASE** as a triage baseline. Full-depth checking
is selected only where the relevant risk is present; reviewer depth SHOULD
prioritize the FPF-governed sections and enforceable requirements in E.19:4.2.1.

1. **Internal coherence (problem <-> conformance claim <-> solution)**
   For an independent admission judgement, use §4.1 to recover the practical question from the originating commission or the practice for which admission is sought, with the applicable subject evidence. Follow it through the Problem, Solution and Conformance Checklist. The title, all three sections and an author’s rubric can agree on a related but narrower question. Trace the proposed conclusion to what the practitioner was meant to understand, decide or do. A pattern commissioned for a particular use can satisfy that use on its own terms. Could the pattern satisfy every item in its checklist while its user still needs someone else to make a choice or produce a result it promises to teach? For a method of designing a whole, check where its user chooses the parts, determines how they work together and establishes what the arrangement will provide. If the commission specifies that arrangement, correct application of it may be sufficient. Compare the Solution with the checklist in both directions for omitted and orphan requirements.
2. **Lexical discipline & reserved vocabulary**
   Terms and registers follow lexical rules; ambiguous "everyday" synonyms do not silently replace kernel vocabulary.
3. **SoTA-Echoing minimum compliance (E.8)**
   SoTA-Echoing satisfies the E.8 authoring requirements applicable to the pattern kind (Architectural vs Definitional), including stated adopt/adapt/reject stances and the E.8 two-part SoTA test. Establish the claimed place on the current front for the named practice question and identify the contribution to each affected part of the pattern. If a SoTA Synthesis Pack exists for the topic, SoTA-Echoing binds to it rather than forking an untracked narrative. Any divergence of pattern norms from contemporary practice is explicitly stated as such. SoTA-Echoing **MUST** be non-decorative, **MUST** reflect best-known current practice rather than official status, source recency, institutional adoption, or merely popular defaults for the declared problem, and **MUST** govern the Solution and other FPF-governed sections, or those sections **MUST** justify divergence explicitly.
4. **Cross-pattern compatibility & impact radius**
   Check declared dependencies and affected uses. Can they work together within the stated limits? Where they cannot, find which applications the scope must exclude or the proposal must repair. Does the rule as written respect [FPF’s mission](01-e-1---vision-mission.md#e13---forces) and the [applicable Pillars](02-e-2---fpf-s-eleven-pillars-and-bitter-lesson-preference.md#e24---solution)? For an architectural pattern, check where it names and justifies the Pillars that shape its design or use (E.2 §5). If a contradiction appears, follow the actual instruction back to the decision. Correct a departure from the decision in the pattern. Reopen the decision where the conflict follows from it. Preserve sound uses within their established scope.
5. **Didactic grounding**
   Apply E.8:4.2.1.3 to the connected explanation. First set aside every illustration. State the preparation and access the explanation assumes. Work back from the promised result to what each step needs. Then derive the result or construct a way to obtain and justify it across the stated range using only what is available by each choice. Include choices a heading or instruction silently makes. Where a question directs the work, show how to obtain an answer from those materials. A reminder can call up a familiar operation. If the reader has yet to learn it, show where to get the inputs and how to reason from them. A question intended to elicit an unaided attempt can precede that explanation. For each choice to be made independently, compare what the reader has to discover with what the question itself discloses. If the question would make the choice, use it after the attempt. Keep a sufficient direct argument. Then compare the examples with it. Distinguish the reusable operation, the depicted performance and its material. If a demonstration supplies a missing inference, return that inference to the explanation and check the choice again.
6. **Reader-fit**
   The pattern body addresses the intended FPF user in the working role governed by that pattern. FPF developers, package architects, reviewers, and evaluators are appropriate readers when they occupy that role. FPF-governed sections explain in user terms admissible use, costs, boundaries, the concrete definitions, constraints, tests, or other contributions used from FPF patterns named by value, and the project-side FPF kinds, references and related relations also named by value. Architecture placement, freeze or merge state, package-boundary rationale, reference boilerplate, quality or projection evidence, corpus-entry evidence, `PatternQualityStatus`, monolith-parity evidence, landing evidence, and broader package-development rationale stay in `DRR`, architecture documents, review handoff, `E.21` result, `E.19` findings, README, ToC, `E.11`, cards, retrieval or projection carriers, release or landing evidence carriers, companions, or ordinary references unless they change the working reader's first admissible move.
7. **Template & section integrity**
   This is lowest priority for review depth and **SHOULD NOT** consume effort that would displace ontology, semantics, modularity, slot discipline, or SoTA checks.
8. **Modularity & contradiction hygiene**
   The pattern **SHOULD NOT** be overloaded or significantly expand requirements or dependencies without an explicit reason and impact record.
   Checks include: scope containment, split/refactor recommendations when warranted, and contradiction scans against neighbor patterns in Relations.
   The pattern SHOULD balance cohesion and coupling across FPF.
   Identify which kind or declaration owns each slot or parameter. For a subkind use the membership criteria of `U.SubkindOf` in C.3.1. For a specialized mechanism use its own declaration rules (A.6.1:4.8). A slot added by the specialization does not become mandatory in its parent. Use `Uses` for a dependency on another pattern. When two models of the same work or system are compared, B.5.MR establishes what their assertions preserve and whether a previously admissible answer is excluded.
9. **Substantive solution and locus adequacy**
   Start from the practitioner’s problem. Follow each affected use through the choices the pattern teaches, including uses that could become harder to find. For each use under review, establish what the reader needs to do or justify and whether the pattern enables it. For a revision, also compare what the reader can do and justify before and after the change (§4.3.3). At each affected choice check the cited pattern’s contribution, the kinds involved and anything the reader relies on in a companion or projection. Check the current grounds for the claim in the relevant SoTA rows. Try leaving out material that seems unnecessary and check what the reader would lose.
10. **Triggered method, performer, work, and result separation**
   When a Solution says how to do work, first distinguish content defining, constraining, testing, or guiding a Method from a claim that dated Work occurred or the world changed. Method guidance alone does not trigger a fictive performer or Work. If an account asserts dated `U.Work`, verify the §4 actual-Work account. If it asserts a world-side change, identify the change relation, the pattern that defines it, and the things it relates. Keep the intended-reader position, any qualifying A.3.2 method-description episteme, actual performer, Work, and problem-facing result separate. For a literal dated `U.Work` claim, return a finding when an episteme, checklist, plan, prose, or intended-reader or representation position is made to perform Work, or when Work and result are collapsed. Judge ordinary or metonymic wording through the complete-claim test in `F.19`; a familiar instrumental expression alone does not require a formal Work account.

##### E.19:4.2.1 - Where to focus baseline review

Focus review effort where it can improve semantic and ontological trust. Keep routine checks feasible by giving the following parts different depths.

* Treat **FPF-governed sections and deontic requirements** as the primary depth loci:
  * the pattern’s **Problem frame**, **Rationale**, and **worked slices** when a new family, profile, or specialization would otherwise be intelligible only from project context,
  * reader fit in **Problem**, **Solution**, **Consequences**, **Rationale**, and worked slices whenever the draft risks mixing user guidance with package-development rationale,
  * the pattern’s **Conformance Checklist** (the enforceable conformance check set): keep items universal and easy to use, limit prohibitions to what is needed, and leave checks that belong to another pattern there,
  * **deontic clauses** (`MUST/SHALL/SHOULD/MAY`) that define requirements on the authoring/validation plane (not laws of nature or mathematical facts; ensure an explicit conformance subject),
  * **admissibility constraints** (`Invariant:` / `Well-formedness constraint:`) that define valid models (cardinality, typing/kinds, totality) and are written as non-deontic predicates (no RFC keywords inside the predicate),
  * **definitions and mint/reuse decisions** (new terms, renamed terms, scope claims baked into names, avoiding overloaded names and choosing names that fit the intended use),
  * **cross-context and cross-plane claims** (Bridge hygiene and “sameness” assertions),
  * **SoTA** (when the pattern claims state-of-the-art rather than a popular-but-outdated solution or vocabulary),
  * **substantive solution and locus adequacy**: one reviewed-pattern-specific content pass checks whether the repaired text still solves the stated problem, assigns claim-bearing material to the correct governing loci named by value, preserves kind boundaries and selected companion or projection functions, keeps quality/projection evidence and executor/reviewer correspondence out of the pattern unless the pattern's own `EntityOfConcern` and user-facing action are that evaluation/projection work, and has not become either under-grounded or over-bureaucratic,
  * **modularity and Slot discipline of A.6.5** that provide evolvability of FPF,
  * **absence of contradictions in a pattern**,
  * **Relations** that define compatibility and impact radius.
* Check **mechanical corrections** briefly when their scope is limited to the named mechanical property and their semantic and practical effects are unchanged, for example a micro-typo or heading-format correction. For live recoverability or contribution questions in stylistic or narrative rewriting, including RFC-form deontic cleanup, use the whole-span `F.19` reading below. Automate a check only for a named property the tool tests. A clean result establishes that property alone. Semantics, ontology, practical usefulness and source currentness need their own grounds.
* **Do not block semantic review on template and RFC compliance defects.** Missing header block fields (E.8 H-5), missing canonical sections, or a missing footer marker are fixable integrity defects. Record them as repair items and continue with the FPF-governed section checks in the same run.
* **Whole-span precise language.** Reviewers SHOULD apply the complete connected Solution in `F.19` to the selected FPF-governed span: recover meaning, test the contribution of each optional expression, and compare useful content before and after repair. Retain its precision-before-coarsening order, recovery from the material available to the intended reader without the author’s private context, evidence-selection and coverage conditions. For a claim spanning kinds of holon, composition scales or levels of model abstraction, use F.19:4.3.1.1. Where the text teaches readers to devise a method, start from what they could recognise and do before they had a proposal (E.8 §4.2.1.1). Which operation did the author perform for them? How could they find and justify a solution when the circumstances change? Where the explanation uses a mathematical argument, follow C.47 from the original problem to what the reader can do with that argument. If the text supports only a narrower conclusion, apply C.39.GA when it promises the broader argument. If an FPF meaning remains unresolved, use E.10 or its subject pattern.
* **Precision-restoration distribution must be preserved.** Apply `CC-E19-21`; keep only review-specific questions here and use the declared language or subject owner for the repair.
* **Review-specific continuity questions.** Apply these to the changed claim and affected uses:
  1. Can the reader recover the pattern’s own `EntityOfConcern`, first useful move, practical gain and any limit that affects the conclusion or action before encountering auxiliary wording, publication, architecture-placement, package or quality guidance?
  2. After wording or reference migration, does the claim still reach the same referent through the intended slot or reference position and alignment path? Record any deliberate retargeting in the governing change decision.
  3. When phrase apparatus, semio bias, architecture placement, package rationale, or quality apparatus changed, did the repair preserve the function the claim needed and remove only the displaced apparatus? Name each outside definition, constraint, or test by its supplying pattern and use a formal identity only for a live distinction or named reliance.
  4. Do the affected current consumers still receive the intended meaning and use? Resolve semantic, mechanical, or compatibility changes in the affected sources; report unresolved conflicts rather than creating a disposition for every unaffected consumer.
* **Use preservation and guard selection are different decisions.** Always compare the admissible uses of the old and repaired claims under their governing rules, including any expansion or narrowing. The `F.19` plausible-reader test decides whether an explicit description, publication-use, or non-use guard deserves mention. A justified guard still undergoes the same before/after use comparison. Use `F.19` and the patterns that define or constrain the Method, Work, evidence, assurance, gate, status, decision, or unresolved *role* claim. Apply `CC-E19-0` to dated Work.

When E.21 is active, its `PrecisionRestorationProfile` carries the quality result; E.19 does not duplicate it.
* **Design-time and run-time both count.** The same precision discipline applies to FPF pattern prose and to any reviewed publication text, worked slice, or performed-work exemplar when that text is being assessed for admissibility, guidance, reuse, gating, release, policy, assurance, or action-selection use.
* **Report ordering (impact-first).** In run outputs and remediation direction, give priority to ontology, semantics, modularity and SoTA findings in FPF-governed sections. Group low-signal formatting/typos into one compact tail finding unless they change meaning.

#### E.19:4.3 - Add risk-driven profiles

**PCP‑PRAG (Pragmatic utility & adoption)** — Trigger: the pattern is Normative and claims practice guidance.
Check these connected uses:

* **Recognition and first action:** an early `Use this when` or equivalent, a recognizable working situation, the cost of missing it, practical gain, first admissible action and ordinary non-use boundary.
* **Performable guidance:** use the supplied account to obtain the result the practitioner needs. Identify the choices and intermediate results on which it depends, how to continue, and how to judge use of the method. A direct construction can supply these grounds. Work through a case when its conditions make a material choice, consequence or failure visible. Examine other conditions when the claimed use reaches beyond what the evidence covers.
* **Subject and reader:** a short account of the primary EntityOfConcern, relation or claim record and any minimal modeling lens needed by typed declaration content. Give early technical terms nearby plain glosses. When several reader situations are served, state the primary working reader, concern and viewpoint.
* **Recognition and assurance:** put first-use guidance before the declaration, modeling and review/check material needed for assurance. Keep its scope consistent with the recognition claim.
* **Grounding and breadth.** Connect explanatory SoTA rows to the working decisions they inform. Under [E.7 §4.1](20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule) distinguish the step an illustration helps a reader understand from the argument that warrants it. Use the argument to identify the judgement the reader needs to recognise. Use materially different recognition situations when the intended readers must recognize a use under differences the available cases leave unresolved. F.16 supplies a compact worked-example format.

Use C.39.GA when an explanation gives a sound answer for a narrower case or class and promises a more general method. Locate the first inference the recipient would have to supply, restore its grounds and check the conclusions that use it at the promised reach. E.21 supplies scope and case-coverage coordinates when the decision needs a quality value.
When admission or refresh includes precise-language repair, apply `CC-E19-7a`. It preserves practical guidance and the Plain/Tech relation under `E.2` `P-2` and `E.12`, with formal identity and dated-Work checks only under the conditions stated there. `F.19` governs the whole-span repair; `E.10` supplies compact cues and FPF routing.

For a broad cleanup across several patterns, or any cleanup that touches FPF-governed Problem frames, Problem sections, first-use recognition text, archetypal grounding, examples, or worked slices, check whether the didactic function was harmed. In inspect-repair-verify, restore the working situation, first useful move, and the definition, constraint, test, or other pattern contribution needed by the claim; in independent findings, record the exact harm and repair direction. A positive `improved` or `preserved` account is required only when another evaluation makes that value one of its substantive results, and it belongs in that evaluation.

**PCP‑MOD (Modularity and abstraction-boundary discipline)** — Trigger: the reviewed pattern or subset shows scope creep, mixes rules with different ranges of applicability, or conflates kinds or relations (for example, a pattern bundles universal core rules with frame-specific content and discipline-specific method semantics, or it mixes EntityOfConcern, Description, and Specification positions in one object).

Checks include:

* an explicit **core vs extensions** cut (universal invariants are factored into one stable “core”, and extensions reference it rather than re-stating or mutating it),
* no conflation of **specialization, model refinement and dependency**: apply the defining specialization rule when a kind or declaration specializes another; use B.5.MR for a claim of model refinement or abstraction, and `Uses` for the declared use dependency. State which relation the comparison requires,
* no conflation of package-form, concrete pattern-to-claim contribution, and package-relation functions: **Pack vs Kit vs Suite vs Family vs Bundle vs Cluster vs Profile vs Overlay vs Record vs Umbrella** are not interchanged, and the review states carrier status, the definition, constraint, test, or other pattern contribution used, and the package relation, preserving those distinctions across stylistic changes,
* description-lane descriptions and their publications do not grow mechanism semantics; for an MVPK face or projected publication form, no-new-claim checks that it introduces no claim beyond the selected episteme and no-shadow-default checks that it introduces no undeclared default. Keep the selected episteme, optional projection/construction, face, publication form, publication occurrence, rendering, and carrier distinct. The selected episteme has `U.View` membership only when exact E.17.0 conformance independently obtains; face status, projection, profile selection, and compliance with these two checks establish no membership or truth,
* slot-discipline hygiene for any ordered specialization set: SlotKind invariance is preserved and inherited operations do not gain new mandatory inputs (A.6.5 / A.6.1 specialization discipline).

**PCP‑REFRESH (Staleness & compatibility refresh)** — Trigger: there are signs of staleness, such as an outdated SoTA claim, a renamed or superseded relation, terminology drift, or an explicit refresh window in a current source-use, change, or decision record.
Checks include:

* for each claim that could need updating, identify which premise or alternative may have changed. Reconsider the comparison, its grounds and the choice under E.8 §11. Keep what remains warranted, revise the affected guidance and state any remaining limit. Identify a historical comparison as such. An edition change can leave the conclusion intact (G.11 §§4.3.2–4.3.3). Source dates, counts and official status alone cannot establish a place on the front,
* when deciding whether to monitor a claim, look for changes at its source or announced revisions (E.15 §4.8). What could someone still correct in time with an earlier warning? Select living refresh only for a high-priority claim or pattern subset likely to change with new evidence or revisions to a related pattern. Name the trigger and reopen the smallest affected unit when it occurs. Start or continue optional monitoring only while its expected gain over existing checks warrants the cost (C.11.DUA). Otherwise stop it. Retain any separately justified interval or trigger and all binding maintenance requirements,
* Relations are updated to current pattern IDs; deprecations/renames are handled via explicit continuity notes (no silent relabeling),
* when a new or substantially revised pattern subset is being prepared for send or landing, inspect the related patterns, the concrete constraints or tests they supply, companion patterns, Relations entries, and monolith-backed pattern sections that may require aligned edits. Repair an in-scope mismatch or return it as a finding. The changed sources and the governing landing or release result show successful alignment. E.19 requires no separate pass entry,
* any long-lived companion, profile, check sheet, pattern-local companion row, review harness, or analogous selected non-pattern FPF kind-reference pair kept with the reviewed pattern or subset states its use question, the concrete pattern contribution or selected non-pattern FPF kind-reference pair it serves, admissible companion-only use, one real breakage if absent, and demotion or deletion condition when no such breakage exists.
* when the refresh causes Δ‑2/Δ‑3, verify that the governing change or decision result carries its actual-effect Delta-Class, actual dependent reach, and any DRR, focused verification, source-refresh, or F.9 consequence that the changed use requires under E.15, F.15, and F.9; repair or report an omission rather than copying a successful account into E.19,

A reviewer may override a trigger in rare cases. Override a triggered profile only when the risk that triggered it is absent here and a compensating check covers the live concern. When the override changes an admission, refresh, or other governing decision, place its reason in that decision basis. Otherwise E.19 requires no separate positive override account.

**PCP‑NORM (Normative guidance integrity)** — Trigger: the pattern introduces or changes normative requirements, introduces new conformance items, or shifts downstream requirements.
Checks include:

* **Delta‑Class (Δ‑0…Δ‑3)** and **impact radius** are explicit (what breaks, who depends on this),
* requirements are testable in principle, scoped, and non-contradictory,
* downstream patterns cited in Relations are compatible with the new guidance.
* for a Δ-2/Δ-3 change, apply E.15's actual-effect and material-decision test to the DRR requirement; a new normative pattern retains its DRR. When a DRR is required, it cites the applicable actionable PQG findings or the repaired candidate and focused verification, according to the selected review form; pointers suffice.

**PCP‑SOTA (Evidence and SoTA alignment)** — Trigger: the pattern’s Solution asserts “best practice”, “state-of-the-art”, or introduces new synthesis claims.
Checks include:

* each “best practice” claim or SoTA claim in the Solution has a stated link to SoTA‑Echoing rows (or to SoTA Synthesis Pack identifiers when used), so readers can recover its grounds. For each claim to a place on the current front, could an eligible alternative be at least as good on every characteristic in the comparison and better on at least one? Examine the grounds for excluding that possibility, including alternatives outside a harvested set (E.8 §11). For a preference among qualifying practices, check what warrants that further choice,
* the selected SoTA practice or source set answers the declared working problem and the relevant domain or practice tradition. Justifying package placement, naming or clustering alone is insufficient,
* each SoTA row changes at least one FPF-governed outcome for the pattern: what the user may do, a source-supported applicability or reliance limit, which FPF pattern application must be named, or a claim's eligibility for a named release, policy, assurance, gate, action-selection, or adjudication use. An explicit rejected reading follows F.19's grounded-guard test,
* for a synthesis, start with the problems the practices addressed. From the proposed common reasoning and the premises available in each practice, recover what each could conclude or construct. Where the user needs the results together, vary their connection while keeping each result fixed. What additional ground would justify using them together? Keep separate any conclusions that require incompatible conditions. A novel synthesis retains its evidential status. Frame it as a scoped hypothesis with explicit limits, or substantiate the stronger claim through its source claims, support and conflict relations, shared dependencies and applicability under `B.1.3`. Admission as normative guidance requires those grounds and limits. Use `G.2` when the receiving use requires broad, refreshable SoTA harvesting and its handoffs. Pack registration alone does not establish the synthesis as best-known practice. A merely explanatory SoTA note that leaves the FPF-governed sections untouched is non-conforming,
* where traditions disagree substantively, the pattern makes the disagreement visible and states whether it adopts, adapts, or rejects each relevant source idea instead of silently selecting one tradition,
* retrieval or benchmark methods are used only when the relevant evidence relation is present; their dimensions do not become universal pattern-quality benchmarks,
* refresh‑sensitive claims (those likely to decay) are marked with scope limits, timespan notes, or lineage labeling when appropriate.

**PCP‑BRIDGE (Cross-context or cross-plane reuse integrity)** — Trigger: the pattern imports claims, terms or norms from another context, discipline or reference plane.
Checks include:

* explicit Bridge usage where required (no silent identity by spelling),
* Congruence and loss are made explicit where applicable,
* any cross-plane reuse is explicitly acknowledged and its penalties do not leak into unrelated assurances.

**PCP‑SUITE (Mechanism-suite integrity)** — Trigger: the reviewed pattern or subset introduces or revises a suite-level Description that enumerates multiple distinct mechanisms (e.g., `MechSuiteDescription` or a suite specialization) and/or changes the rules for using the member mechanisms together, conformance pins, or suite protocols.
Checks include:

* the suite remains a **Description-level** object: it enumerates member A.6.1 declaration epistemes through exact `MechanismDeclarationRef` values under A.6.7:4.1 and states the rules for joint use with the applicable specification and edition pins, but does **not** define mechanism blocks (`OperationAlgebra`, `Transport`, `Audit`, …) and is not used as a mechanism node,
* membership has **set semantics**: `mechanisms` contains no duplicates, and member order has no meaning. Express any intended ordering only in `suite_protocols`,
* each step of a supplied `suite_protocols` resolves to its selected member edition and declaration-local operation under **A.6.7 WF-MS-2**. Test the handover the suite promises. One jointly admissible, accepted transfer can establish possibility. For a guarantee, establish who may select the receiving operation and when. Take the outputs the producer may deliver under the agreed conditions. Group the possible deliveries by what the chooser can tell then. Allow for delays and missing messages where possible. Can the chooser select an operation for each group that can handle every output in that group? If several participants must act, check that they can carry out these choices together on what each can learn in time (E.20 §4.6). For alternatives listed separately, check their membership without requiring a joint execution,
* the suite is not a family of implementations: it MUST NOT be encoded as a `MechFamilyDescription` (families remain “many realizations of one mechanism”, not “many mechanisms”),
* the suite creates no transport exception. Apply `A.6.7:4.2` according to the claim. An F.9 semantic correspondence needs its obtaining Bridge, a C.3.3 kind correspondence needs its own basis, and a separately claimed plane relation remains governed by the rule defining that plane relation. A changed entity, edition, plane or notation alone creates none of those relations. Retain every activated channel's references and receiving-use conditions under `G.Core:4.2.3`. Loss assessment follows the receiving-use rule, numerical assurance penalties satisfy A.6.7:4.2(2), and the suite carries pins rather than CL/Φ/Ψ/Φ_plane tables,
* CG/CN authority pins remain explicit references to the single governance card and legality gate: if suite protocols include numeric comparison/aggregation/scoring, they cite `CG‑Spec` (SCP + Γ-fold + MinimalEvidence) and (where applicable) `CN‑Spec`, rather than duplicating “local CG‑Spec-like” content,
* suite protocols contain **no hidden tails**: if UNM/UINDM/ULSAM are required, the protocol expresses them as explicit `Uses` steps and suite audit requirements cite the chosen mechanism ids/refs (no “implicit normalization/aggregation inside score/compare/select”),
* gate separation is preserved: mechanisms and guards use tri-state `GuardDecision := {pass|degrade|abstain}` and MUST NOT publish `GateDecision` or `DecisionLog`; `block` remains gate-level only (`OperationalGate(profile)`),
* defaults remain single-sourced: portfolio mode, dominance regime, and unknown/failure behavior are either pinned in `TaskSignature` or one policy-assignment record, or not claimed; the suite does not define competing defaults,
* when the suite claims reusable outputs, publish/telemetry is an explicit external step of the surrounding protocol, governed by the rules for that use: G.10 for Part-G pack shipping and E.24.PUB for episteme availability, form or carrier claims. Under `A.6.7:4.4`, it is not a `ProtocolStep` in the suite-member sequence or a hidden tail inside selection.

**PCP‑P2W (Planned baseline & slot-fillings seam integrity)** — Trigger: the reviewed pattern or subset introduces or revises planned-filling content in one exact `U.WorkPlan` against an exact governed declaration member, including a publication or view of that content.

Apply the planned-filling rules in `A.15.3` to the changed plan content and its affected consumers:

* `A.15.3:4.0–4.4` govern declaration-local PlanItem content, declaration and member recovery, intended-performance and planned-value designation, target-declared cardinality, and positive intended-use meaning. Use the corresponding `CC-A15.3-01` and `CC-A15.3-03…09` questions.
* `A.15.3:4.2`, `4.5`, and `4.6` govern conditional reference/policy pins, independently established actual use, baseline-preserving comparison, and read-only publication. Use `CC-A15.3-11…14` for these uses.
* `A.15.3:12a–12b` supply the ordinary A.15.2 plan-content exit and the exact missing-source blocker when reusable typed use is needed but cannot be supported.

The declaration's own pattern defines member meaning and actual-use predicates; A.15.2/A.15.3 define the planned intention. Under those rules, review the use that changed, retaining the exact declaration and WorkPlan editions on which that use relies.

**PCP-TERM (Terminology & naming protocol)** — Trigger: the pattern introduces new terms, new U-kind pressure, new governed value names, new “unified names”, redefines existing labels, leans on FPF-governed phrases whose head kind or qualifier claim kind or admissible-use boundary is not yet restored, or uses FPF-governed trigger wording as if the word itself carried the needed kind.
Checks include:

* the “mint vs reuse” decision is explicit when a term is introduced or changed,
* naming follows the local-first naming protocol and avoids scope smuggling (role-word meanings, metrics, or stages baked into labels; overloaded words used as terms with a local sense). Remediation **SHOULD** use F.18 when its durable-name use condition applies,
* when `F.18` winner selection and `A.6.P` follow-through are both needed under their respective use conditions, treat them as one chain: inspect the candidate heads or phrases, kind conflicts, lexical conflicts, selected wording, and survival of the repaired phrase; repair a broken chain or identify the defect. A successful chain needs no pass entry,
* use the semantic-area cues in `E.10:0.2` with F.19's whole-span reading. The accepted sentence itself or its governing declaration must make the relevant object, value frame, relation, work, authority reference, pattern application, publication kind, companion function, or conformance claim recoverable; repair or report any case where it does not,
* for unresolved generic heads or claim-bearing qualifiers, and for a subsequent comparison, escalation, downgrade, or other use that depends on how the phrase is interpreted, apply `F.19:4`'s precision-before-coarsening rule,
* when repaired wording still carries an architectural claim kind or admissible-use boundary, verify that the resulting primary `EntityOfConcern`, first useful move, outside work, and any `E.10.ROLE` disposition or package-form decision remain recoverable in the repaired text or the decision that set the boundary; repair or report a mismatch, and
* source-side old wording and continuity rules are respected.

**PCP‑DEONT (Deontic clause hygiene: RFC keywords)** — Trigger: the pattern conflates admissibility/validity constraints with deontic obligations (for example, by using RFC keywords where a non-deontic `Invariant:` predicate is required).
Checks include:
* Deontic requirements are expressed with RFC-style keywords (see H-8);
* obligations are not smuggled into prose as informal imperatives. Admissibility/validity constraints are stated non‑deontically as `Definition:`, `Invariant:` or `Well‑formedness constraint:` predicates and referenced from the Conformance Checklist when enforceable.
* **Subject discipline for RFC keywords.** Authors **MUST** reserve RFC keywords for rules governing what an agent may, must or must not do. A rule can prescribe how a tool behaves or what someone must include in a publication or a model. To express a limit on what the model admits, state which objects or combinations in the situation or mathematical domain it describes are admissible or valid under its rules. Write that predicate as a `Definition:`, `Invariant:` or `Well‑formedness constraint:` as appropriate. When checking conformance, follow E.8 H-8 and `CC-SG.4` on citing the predicate in a CC item. If the rule calls for a check, state separately how to handle the result, including any applicable validator response. Identify who must check it when responsibility matters.

**PCP-ENTRY (Pattern-entry discoverability and entry-orientation changes).**
Trigger this profile when a change materially affects how a reader recognizes, selects, rejects or reclassifies a pattern body that directly governs the case, an applicable projection function, a set of patterns to compare on entry, a Problem-frame recognition signature, an expanded entry-disambiguation case or a lexical-query cue.

**Trigger classes**

`PCP-ENTRY` is a risk-selected editorial profile in the `PCP` family. Choose one lead profile for the change and add others for the specific failures they address.

Classify the change using the following cases.

* **Trigger class 0 — micro-edit**
  punctuation, formatting, typo repair, grammar, or meaning-preserving
  compression with unchanged pattern-selection effect.
  No `PCP-ENTRY`, no compact pattern-local note, no evidence mode, and no parity scan
  are required.

* **Trigger class 1 — local recognition wording repair**
  one improved `Use this when`, `Not this pattern when`, or one removed
  sequence-implying phrase with unchanged candidate-pattern set and unchanged
  governing-entry or applicable-projection-function boundary.
  Only the four-question core check is required.

* **Trigger class 2 — substantive entry, companion, or projection change**
  This class covers a new or changed README scenario, ToC query cue or `E.11` entry-distribution locus, including a worked comparison, pattern or applicable projection function newly used for entry. It also covers a changed boundary with a wrong pattern, a governing entry or an applicable projection function, a changed effect on local first-pattern selection, or a substantive change to a lexical-query cue.
  Run the core check and add the checks needed for unresolved entry risks. Reuse overlapping evidence. A compact pattern-local note is required only when the rationale is needed as described below.

* **Trigger class 3 — multi-companion-function or high-risk public entry change**
  A change affects several selected projection or companion functions together, rewrites a public entry, changes a frequently misclassified entry-recognition function, or introduces a set of patterns to compare on first entry.
  Run the core check and add the risk checks the case warrants, such as parity, wrong-pattern, public-entry or expanded-entry-disambiguation-case adequacy. Stop when the live risks are covered.

* **Trigger class 4 — retrieval-facing, observed-failure, or measured-improvement change**
  one retrieval-facing companion or projection function changes, one observed misretrieval or repeated
  search failure is being repaired, or the patch itself claims measured
  discoverability improvement.
  One selected evidence mode may be required, but benchmark-style reporting is
  not the default.

* **Trigger class 5 — normative authority, kind, or durable-name change**
  one entry-selection split, stable-name settlement, label-family change, or other
  normative architectural rewrite is in scope.
  `DRR`, `PCP-TERM`, and `PCP-MOD` are the lead decision or review profiles as applicable;
  `PCP-ENTRY` reviews only the entry-facing effects.

Ordinary changes outside this profile include the following.

* punctuation, formatting, and typo fixes;
* meaning-preserving prose tightening;
* one bare mention of a pattern without changed entry-selection effect;

* local wording repair that preserves what the reader can correctly recognize at first entry, candidate-pattern set, boundary of the governing entry or applicable projection function, and membership of the first-entry pattern-comparison set.

`PCP-ENTRY` reviews entry effects alongside any independently applicable `PCP-PRAG`, `PCP-MOD`, `PCP-TERM`, `PCP-NORM` or other profile.

It asks what changed in pattern selection, first-use recognition, the patterns compared at first entry, the boundary with a tempting wrong pattern, Problem-frame recognition, an expanded entry-disambiguation case, a lexical-query cue, or agreement in meaning among the affected companion or projection functions.

The default review consists of one core check with four questions.

1. **No workflow implication**
   Entry text does not imply mandatory sequence, control transfer, handoff, or
   publication, carrier, or record sequence unless another governing entry or applicable projection function
   explicitly governs that semantics.

2. **Governing-entry boundary preserved**
   Entry, index, and lexical-query companion functions do not redefine the direct pattern body's `Problem`
   or `Solution`.

3. **First honest entry-recognition function preserved**
   Read the entry on its own. Start with the difficulty and facts available before selection. Follow each cue to the operation it offers and compare that promise with the pattern’s scope and first move. If the same cues fit needs that call for different entries, explain how to find the distinguishing fact, offer the alternatives or say where to stop. If a cue works only for the material in an illustration, state the difficulty and what the method lets the practitioner do about it. An entry for that particular illustration can name it directly.

4. **No duplicate high-detail companion or projection function**
   Does the change create a stale echo or a second high-detail companion or projection outside the pattern body or applicable projection function already named for the claim? It must not.

Limit review effort to the concern the change affects.
Learning-order edits do not trigger `PCP-ENTRY` unless they also change
candidate-pattern set, governing-entry or applicable-projection-function boundary,
first honest entry-recognition function, or first-entry pattern-comparison-set membership.
Lexical-only edits do not trigger extra entry-review scope unless they change
pattern-selection effect or entry recognition.
Retrieval fixtures are not required unless retrieval-facing behavior is
explicitly claimed, one machine-consumed projection is in scope, or one
observed misretrieval is being repaired.

When the risk warrants more than the core check, you may add only the relevant checks.

* one parity check when more than one pattern-entry
  discoverability-bearing projection changes;
* one wrong-pattern check when misclassification is observed or independently
  plausible for the intended reader under F.19's grounded-guard test;
* one lexical check when subject-language divergence is substantive;
* one expanded-entry-disambiguation-case check when a worked E.11 entry comparison changes or one high-risk
  first-entry pattern-comparison set still lacks depth;
* one public-entry check when coarse public entry wording substantively changes
  entry-selection effect or carries high public-entry risk;
* one retrieval check when the change is retrieval-facing or repairs one
  observed retrieval failure.

For a substantial discoverability change, keep one compact pattern-local note only when the governing decision needs its rationale. Use the current `DRR`, `PCP` result, patch note or other record of that decision.
One stated rationale can suffice when inspecting the governing entry or applicable projection function, partitioning the companion or projection functions, or repairing local wording already controls the risk.
It is not a separate review record unless the change is high-risk, disputed,
public-facing with substantive entry risk, or retrieval-facing.

When needed, the compact note names only the changed companion or projection function, the affected first-entry pattern-comparison set or pattern, the changed first-use recognition function or signature, and the entry or applicable projection function governing the claim or projection. Name the selected check if there is one.

For the ordinary entry-risk judgement, apply the four questions to the entry text, the governing patterns and what users can know before choosing. A disputed, high-risk or public change can warrant a closer derivation or independent review. For a retrieval claim follow the query through the stated search rules or examine the returned material. For a repeated failure recover the original conditions. Use evidence of actual behaviour for claims about recognition in practice, observed retrieval or measured improvement. Look first for relevant work already available. Obtain new observations when an unresolved difference in behaviour could change the decision and the proposed observation could distinguish it. Keep any separately commissioned test.

Select `PCP-ENTRY-E4` only for a stated retrieval claim, a machine-consumed projection in scope, or an observed misretrieval being repaired.
For a public entry, use `PCP-ENTRY-E1` when the decision depends on what first-time readers actually select.
Lexical-hook changes usually select `PCP-ENTRY-E3`.
Changes across multiple projections or companion functions usually select `PCP-ENTRY-E5`.
Observed search or query failures usually select `PCP-ENTRY-E6`, optionally
together with `PCP-ENTRY-E3` or `PCP-ENTRY-E4` when the failure is lexical or
retrieval-facing.

Select only evidence modes needed for the changed entry risk. An unselected
mode needs no result row. Existing evidence can satisfy a selected mode when it covers the claim. Where the commission specifies a fresh observation or a new independent assessment, obtain that performance with the stipulated access and assistance.
Selected evidence modes may include:

1. **PCP-ENTRY-E1 — cold-reader recognition or pattern-selection task**
   First derive the entries, candidate sets or stops justified by the signal and available material. For a question about actual selection, which did the reader choose, and on what grounds?
   One short task can establish the entry, admissible set of candidates or justified stop this reader selected from this signal with the material provided. If the prompt supplies the intended entry, the response shows what the reader can do with that cue. For a claim of improved discovery, compare what readers could find with the old and new entries on comparable tasks under conditions suited to the claim. Identify the readers and signals covered and account for prior exposure when it can affect the choice. For independent recognition, present item 1 alone with the situation and ordinary entry material. Obtain the first response, including any grounds the reader needs to supply unaided, before showing the remaining prompts. Ask about the alternative in item 2 only when an observed choice or independent local cues make it plausible for the intended reader and the distinction changes selection or use. Otherwise omit item 2.

   ```text
   Given the working situation and these entry cues:
   1. Identify an applicable first entry, a set of plausible candidates, or the reason to stop.
   2. If relevant, distinguish a plausible alternative that would change the choice.
   3. Say what the available cues let you settle and where you would stop.
   4. If a governing entry or projection function can be determined, identify it.
   ```

2. **PCP-ENTRY-E2 — wrong-pattern and wrong-entry trap**
   For an observed or independently plausible misclassification, find where the two patterns would first direct the user differently. Trace the distinction back to what the entry and ordinary preparation supply. If that leaves both readings open, restore the missing cue or keep both candidates when both are warranted.
   To test spontaneous recognition, give the problem in the terms of the practice and observe what the reader chooses before introducing either candidate. To test discrimination between supplied candidates, present both and ask for the grounds for choosing between them. State the rejected alternative only when F.19’s grounded-guard test warrants it.

3. **PCP-ENTRY-E3 — lexical query check**
   Does subject-domain phrasing retrieve the governing entry or applicable
   projection function without uncontrolled aliases?

4. **PCP-ENTRY-E4 — retrieval or `RAG` fixture**
   Does retrieval recover the governing entry or applicable projection function under
   exact-ID or keyword phrasing, under semantic paraphrase phrasing, and under
   projection-vs-governing-entry ambiguity, while keeping retrieved companion material,
   source faithfulness, stale echoes, and post-rationalized citation-like material distinct
   from the applicable direct pattern body?
   From what the query returns, trace a route to the needed step using only cues and operations available within the retrieval budget. A route proves access under those assumptions. To rule access out, account for the other permitted routes.
   Check whether stale material displaces it or overrides its answer. Check the answer against that entry.
   When thin echoes are used, check that they carry a governing-entry reference.

5. **PCP-ENTRY-E5 — companion-or-projection function parity check**
   For each distinct claim and use, locate the governing entry and the intended function of each projection. An ambiguous query can legitimately lead to several entries. Check which question each answers. The changed companion or projection functions must agree on first-use recognition, the wrong-pattern boundary and projection-only status. None may introduce a claim beyond the use admitted in the Core pattern. Wording and examples may differ. Include any stated absence in the comparison; rows may differ too.

6. **PCP-ENTRY-E6 — observed failure or query-log capture**
   Recover the original cue or query, available material, search settings and practical limits from the reported failure. Derive what the repaired cues now warrant. For a question about retrieval, compare the outputs for the recorded query under comparable conditions. For a question about recurrence in actual use, look for comparable attempts with the repair. If a new test of unaided recognition is needed, use a reader who has not learnt the answer. Where the original conditions are unknown, limit the conclusion to the conditions examined.

##### E.19:4.3.1 - Reference cases for regression checks and worked examples

First derive what the changed entry lets a reader do with the cues available before choosing (§4.3). If a case is needed, select one that brings out an unresolved difference or supplies a comparison due in its own right. For a claim across tasks, show how the reader can reach the needed step from each promised starting point. Cases 1–4 specialize `E.11:5.10`, `E.11:5.8`, `E.11:5.12`, and `E.11:5.9` respectively. `E.11` governs the entry-distribution use, and the direct subject patterns govern the recovered claims. Cases 5–6 add search and retrieval stress under `PCP-ENTRY-E1` and `PCP-ENTRY-E4`. Another relevant E.11 case may be used. Use `PCP-ENTRY` to decide which conclusions follow from the entries and which need observations. Unselected cases need no run or absence note.

The `tempting_wrong_pattern_or_wrong_relation` column is conditional on an observed or independently plausible reader mistake that changes selection or use. Leave it unused when that condition is absent; keep the case's positive recognition and admissible stop.

| Case | case_signal | expected_first_entry_pattern_comparison_set | candidate_patterns | tempting_wrong_pattern_or_wrong_relation | admissible_entry_stop | companion_or_projection_functions_that_help | projections_that_do_not_define_semantics |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | “we need a shortlist, not one winner” | pattern-comparison set for comparison, pool treatment, and selected-set result declaration | `A.19.CN`, `A.17-A.19`, `C.18`, `C.19`, `G.0`, and `G.5` when selected-set result declaration is claimed | treating `C.11` as a one-off choice when the entry cue calls for selected-set result declaration or candidate-set stabilization | admissible candidate-pattern set stabilised or selected-set result declaration opened | README scenario or `E.11` entry-distribution cue, one pattern `Problem frame`, one expanded entry-disambiguation case if compact cues still fail | one README blurb, one thin echo, one lexical-query row alone |
| 2 | “we have a vague cue, not yet a claim” | pre-articulation cue pattern-comparison set | `C.2.LS`, `A.16`, `A.16.1`, `B.4.1`, `B.5.2.0` | forcing the cue into one endpoint-claim, quality, or assurance pattern too early | `entry-recognition-reclassified` or cue preserved for the admissible next entry-recognition function | README scenario or `E.11` entry-distribution cue, one pattern `Problem frame`, one case-linked worked entry comparison in `E.11` when needed | one coarse public entry projection alone |
| 3 | “this is the same EntityOfConcern re-expressed for another audience” | same-EntityOfConcern rewrite pattern-comparison set | `A.6.3.CR`, `A.6.3.RT`, `E.17.EFP`, `E.17.ID.CR` | changing the EntityOfConcern or creating a competing semantic rule track merely to serve another audience | `wrong-pattern-rejected` or same-EntityOfConcern rewrite opened | one expanded entry-disambiguation case, one pattern `Problem frame`, governing-entry pointer | a parallel explanation treated as a second pattern body |
| 4 | “the API says X” | boundary-claim unpacking pattern-comparison set | `A.6`, `A.6.B`, `A.6.C`, `A.6.P`, `C.16.Q`, `A.6.A`, `E.17` | treating a boundary phrase as an agent duty, promise, quality verdict, or generic agreement paragraph without atomic claim assignment or quality-term repair with recovered characteristic and scale | `boundary-claim-pattern-opened`, `quality-term-repair-exited`, or atomic claim set opened | one boundary-focused `E.11` entry-distribution cue, one pattern `Problem frame`, one expanded entry-disambiguation case where interface/access/confused-quality wording is common | a query cue or public entry projection treated as the governing entry |
| 5 | “I found a pattern by search, but I am not sure it is the right one” | one pattern-local recognition-signature case under the selected pattern-comparison set | a candidate for the pattern body that directly governs the case, plus a case-relevant neighbouring pattern when needed | a lexical near-match or same-family pattern that does not fit the governing entry | `non-use-confirmed` or `pattern-selected` | one pattern `Problem frame`, one `E.11` entry-distribution cue, one lexical-query hook | one search-query row alone |
| 6 | “the LLM retrieved a helpful-looking paragraph but not the pattern” | one retrieval-facing first-entry pattern-comparison case | one applicable direct pattern body plus one applicable projection function | a stale thin echo or projection-only companion used to answer as if it were the governing entry | `governing-entry-opened` or `expanded-entry-disambiguation-case-needed` | one governing-entry reference, one projection-only status marker, one retrieval-facing pointer to the applicable direct pattern body | one thin echo chunk without governing-entry reference or projection-only cue |

In case 3, evaluate episteme identity separately under `C.2.1`: its discriminators are claim content, EntityOfConcern, and effective reference scheme. Changed wording or audience alone leaves that identity unchanged; a changed discriminator identifies another episteme. `A.6.3.CR` permits claim-preserving or explicitly loss-declared same-EntityOfConcern re-expression under its own use conditions.

Selected cases test:

* entry-recognition consistency;
* wrong-pattern or wrong-entry rejection;
* admissible entry-stop honesty;
* lexical-query discipline;
* thin-echo retrieval hygiene;
* and governing-entry and projection separation in the changed entry text.

When one empirical or retrieval evidence run is selected, keep recoverable the
facts needed to understand its question and result. A structured result may use
the following field names, including only those needed by that run:

```text
viewpoint_class
task_prompt_or_query
expected_governing_entry_or_admissible_candidate_set
near_miss_patterns_or_projection_functions_if_any
time_budget_if_relevant
success_criterion_if_relevant
success_or_failure_note
observed_failure_mode_if_any
rationale_or_repair_action
```

For a retrieval check, distinguish what was retrieved, whether the answer is faithful to its source, and whether a stale echo was returned. Ordinary edits require no benchmark report.
Use the retrieval questions in `PCP-ENTRY-E4`, including its conditional
thin-echo reference check.
Ordinary local guidance stays in prose. It does not require a stable governing-entry reference by default.

##### E.19:4.3.2 - Additional questions for the selected review concern

Open a common hardening question when the concern has FPF-governed use, is disputed, or the reviewed pattern or subset expressly calls for it. Inspect the relevant source and the reviewed loci. In inspect-repair-verify, repair any defect and verify the affected use. In independent findings, record the defect and repair direction. When the question reveals no defect, make no durable absence or pass recital.

Use these questions only for the selected review concern:

1. **Usability and working-reader fit.** Open this when first-reading recognition text, assurance text, first-minute working-reader usability, practical payoff, worked slices, primary-reader fit, or `E.8` / `E.12` / `E.13` / `E.14` / `E.17.*` / `F.16` checks can change the admission or refresh result. If a separate evaluation assigns a value, use that evaluation's result rather than copying it into E.19 findings.
2. **Scenario, anti-case, and utility-fit source set.** Open this when a scenario pack, anti-case corpus, pilot bank, utility tree, fitness catalog, or analogous source is relevant to the case or substantively disputed. Record only a missing, misused, or failing source/case as an E.19 finding.
3. **Packaging, concrete pattern contribution, package relation, and shipping fit.** Open this for a publication, pattern-contribution, or package-relation claim. The changed sources and governing publication or release result carry successful alignment; E.19 repairs or reports a mismatch.
4. **Domain-tightened profile depth.** Open this when a domain-specific note tightens a selected profile. Apply its questions; do not add a second account of positive results.
5. **Accepted-decision or accepted-source-material carry-through.** Open this when the reviewed pattern, subset, or current change is claimed to implement an accepted `DRR`, repair findings, intake material, architecture source material, or other accepted source material named by value. Inspect each independently applicable decision against the reviewed loci and the concrete pattern, claim, companion, result, or accepted source that carries it; require exact predicate or defining `ClaimGraph` identity only when that decision or the named reliance needs it. Repair or report partial, missing, wrongly rejected, wrongly routed, or wrongly classified carry-through. The accepted source remains the decision source; E.19 does not duplicate decisions that are expressed sufficiently, inherited unchanged, correctly absent, or outside the reviewed subset. An `E.17.ID.CR` comparative review unit, `PublicationUnit`, publication form or face, source-pinned interpretation case, source material, or project-side review relation retains its own kind in that comparison.

   **Would faithful execution leave part of the commission undone?** Where the admission question depends on this result, start from the originating work as well. Trace the needed contribution through any summary and design decision to the explanation and the entry that offers it. If an earlier step omitted it, establish what that step left for others to decide. Find who could still supply it. A sound partial decision can be fully implemented. Give the finding about its implementation separately from what the practitioner can obtain from the combined account. If a decision changed the question, inspect the grounds and disposition of the original use (E.9 §4).

6. **Decision-useful advice and evidence demands.** Use this check when the work a pattern calls for, its feasibility or its cost could change the review. Apply `C.11.DUA` to identify what someone would have to do and what that work could achieve at what cost. For a disputed criterion, examine which decisions it changes and what rule, if any, makes it binding. Follow the Method through its result, prescribed fields and stopping point. Retain worthwhile evidence work and any explanation needed for the decision or subsequent use. When the inquiry is optional and the decision is already settled, remove any demand to account for omitting it unless an applicable rule or agreement calls for that account. Apply `F.19` to wording that needs repair. This check adds no universal profile or second language pass.

For `PCP-ENTRY`, the ordinary compact pattern-local change note remains enough when the governed discoverability decision requires one; no separate E.19 account is required for checking the profile.

##### E.19:4.3.3 - Pattern-Edition Use-Value Replay

Use this replay when an exact candidate pattern edition changes materially under `E.8:4.1.2`. Use the replay on the stable candidate before acceptance or landing. An applicable replay already performed on that candidate can supply the result. Perform any new replay the commission expressly requires. Start with the bounded E.8 loop over the actual predecessor and proposed prose. For a way of reasoning, take the task the reader originally brought to the text. Trace what a reader could discover, justify or change from each account, including what they can obtain only by combining passages. Use the comparison to select the affected uses below. Pin each to its own grounds and the places on which it depends. A use can change at an unchanged instruction.

Treat a change as mechanical only when the smallest relevant comparison shows that every materiality value named in `E.8:4.1.2` is preserved. A genuinely bounded local semantic edit opens only its affected use probe and changed wording group; the physical size of the rewrite does not establish its scope.

If neither edition supplies the whole use, compare the steps, choices and grounds that each does supply. An earlier useful step can still have been lost. For anything both editions lack, return to the original task (§4.1). Where fulfilment of that task is at issue, check what remains due, applying §4.3.2, item 5, when an accepted source or decision is being implemented. Preserve the conclusion about unchanged work. Identify where the additional work is needed, even when every earlier use survived.

When the candidate keeps, merges, removes, profiles, reuses, externally supplies, or omits a narrower contribution, apply the same-situation decision in `E.8:4.1.3`. If reuse or a gap answers the working question, establish what is returned: a result of its own kind from the supplying product, a MethodDescription reference, direct-source evidence, or a named unavailable result. For an external result, verify the exact result and supplying product, receiving use, practical discovery route, material currentness or availability, and the statement that it remains outside the receiving framework; state maintenance only when it changes that use. Otherwise the package still has a gap or omission.

When the resulting stable set materially changes a promised problem family, verify the current `E.4.DPF.DA` D12 judgement for the resulting exact edition required by `E.8:4.1.3`. Reuse a matching current result when the exact edition, promised families, declared use, relied-on results, and relevant conditions did not change; E.19 asks for neither a duplicate package evaluation nor evidence that a revisit occurred.


Judge each affected use probe separately when its result can differ by exact predecessor or candidate-only basis, working use or relying work, expected first useful result, boundary, necessity, or evidence mode. One review may contain probes from both bases.

A grouped verdict such as `uses preserved or added` or `usability preserved` cannot substitute for those judgements. Inspect and repair a failed probe in repair mode, then verify it. In independent review, record only regressions, insufficiencies, invalid transfers, unsupported decisions and blockers. Neither form requires a per-probe progress record. When `E.8`, `E.21`, or another governing evaluation requires reusable dispositions or values, keep them in that evaluation's result rather than copying them into E.19 findings.

**Changed-wording check inside each affected prior-edition probe.** Keep the selected use probe as the outer unit. When a predecessor-bearing candidate materially rewrites a normative sentence or inseparable sentence group that carries the governed extension, action discriminator, first useful result, stop, or neighboring-pattern exit, judge that wording group under the dispositions below before closing the use probe. Keep sentences together only when they serve one reader task and must receive one disposition; split them when their extension, action, result, or route can differ.

For each changed wording group:

1. pin the old and candidate wording and the exact use it serves;
2. state in plain language the subject, concrete judgement, action or choice, visible result, and any stop or exit the use needs;
3. compare the old and candidate head and modifiers, modal force, admitted referents or actions, applicability boundary under its governing rule, and local interpretation burden. Check every widening or narrowing against that rule and the accepted change decision, independently of the reader-plausibility question in the next step;
4. if independent local evidence makes one rival reading plausible to the intended reader and its treatment can differ, test that case. Use the plausible-reader test to decide whether an explicit guard contributes to the final wording; the extension comparison remains required. Do not invent an alien or excluded case to fill the review form; and
5. apply the differential disposition. `preserved` requires no unauthorized widening or narrowing and no greater decoding burden. For each earlier way of reaching the required judgement or action, show how to reach it with the same preparation, permitted help and limits. A different available route may suffice where the choice of route is free. Where a choice must remain open until later, identify who is to make it and what must already have been done by then. The same reader may make both the early and the later decision. Show how to keep all the promised options open together and respond to whichever is chosen, using only information available at each step. To show that the reader can no longer do the work, find an allowed starting point that sufficed before and show why no permitted route now suffices. Check separately for a newly licensed conclusion or action the governing rule excludes. The old route may still work. Private campaign knowledge cannot fill the gap. Where effort matters too, compare the work each route requires. A claim about time actually spent needs evidence of use.

For a new action-guiding paragraph with no predecessor, do not invent history or a foil. Verify that the local wording exposes a recognizable situation, concrete judgement, action or choice, visible first result, and any independently grounded applicability or neighboring-pattern boundary needed for use. Follow that first result through the task wherever the paragraph contributes to a longer argument.

Formatting, typo, link, citation, or exact-reference corrections remain mechanical when the smallest comparison proves that no `E.8:4.1.2` materiality value changed. A bounded semantic edit checks only its affected wording group and use probe. Reuse an earlier hunk or language result only when the object and compared editions, changed scope, and assurance question match this extension, modal-force, applicability, and interpretation-burden test; idea presence or broad-use preservation is not enough. Complete the review in the same increment on the stable candidate before acceptance or landing. It requires neither per-edit review nor a new ledger, and the first finding does not trigger a handoff.

**Prior-edition differential.** For one candidate pattern edition × one prior-edition use probe, distinguish the applicable disposition when the governing decision needs it:

| Disposition | Semantic test and recoverability |
| --- | --- |
| `preserved` | The situation, judgement or action, result and boundaries that affected the prior use remain recoverable. Every material changed wording group retains its head-and-modifier extension, modal force, admitted valid cases, valid rule-defined exclusions, and no-greater-decoding-burden condition. The declared use remains admissible and replayable from the pinned editions. |
| `improved` | The required old use and every required changed-wording boundary remain preserved, and the same bounded comparison also demonstrates an action, result, boundary, affordability, or interpretation-burden gain. |
| `transferred` | A discoverable handoff leads through the named neighboring pattern or combination to the needed judgement or action and its result. A bare pattern ID or an unreachable step is `regressed`. |
| `intentionally retired` | An accepted decision drops a harmful or false old action and supplies the corrected positive action or boundary as the recoverability endpoint. |
| `regressed` | A required action, result, risk disclosure, cheap exit, or usable handoff is absent; or changed wording changes modal force, widens or narrows admitted referents or actions without an accepted basis, alters a rule-defined applicability boundary, or makes the reader decode more unstated ontology. Repair or an explicit retirement decision is required. |

A use classified as unsupported historical residue before replay receives no differential disposition and supports no compatibility claim. New evidence of a valid old use reopens that classification instead of restoring wording silently.

A required `regressed` probe prevents a positive conclusion, but it does not stop inspection of the remaining independent probes.

**Candidate-only adequacy.** Review one candidate pattern edition × one new intended-use probe against its exact candidate-only basis, never against invented history. Distinguish these outcomes when the governing decision needs them:

| Outcome | Semantic test |
| --- | --- |
| **adequate for the candidate-only use** | The intended reader can recognize the situation and use the candidate's guidance to obtain the result specified by the independent basis for this use. The entry makes the first move available. The developed text supplies the choices, grounds, connections and limits needed to finish. |
| **absent or insufficient for the candidate-only use** | The use is only promised, ambiguous or unsupported. The reader would have to invent a necessary operation or ask about a condition the text gives them no way to recognize. A correct first result or a successful worked case can expose precisely where the promised use still lacks guidance. |

A missing candidate-only decision or basis is `absent or insufficient`; it never licenses a fabricated prior edition. Absence for a required new use prevents a positive conclusion but does not stop the other independent probes. Missing optional breadth alone does not block a positive conclusion. It provides no grounds for breadth, transfer or exceptional-expression claims. If no exact new intended use is selected, no candidate-only check opens.

**Replay the positive Solution separately.** Judge the following over the candidate edition when their answers can differ:

1. the governed subject;
2. the recurring problem and ordinary failure;
3. an executable proposed move;
4. what that move establishes and how the developed Solution enables the reader to reach the result promised for the reviewed use.

Read the connected treatment from the practitioner's original question. Where the intended use spans kinds of holon, composition scales or levels of model abstraction, follow the relations that the conclusion requires. Can the reader recognize which conditions matter from the situation and use the stated grounds when those conditions change? When a particular occurrence is the subject, its own facts can settle the question. For a method, set aside the illustrations and identify where readers can recover the reasoning for the whole promised use. Return any missing step to the choice it affects.

**When the Solution uses a boundary or guard.** Judge each guard for which independent local evidence makes the exact rival reading plausible to the intended reader and whose presence affects what the reader can establish or do. Check whether any remaining guard merely supplies the outline that the positive Solution should state directly. Refine this question by boundary whenever boundaries can pass, fail, or route independently. This guard check leaves the rule-defined extension comparison above intact.

**When the Solution concerns a Method, work, or world-side change.** First distinguish content that defines, constrains, tests, or guides from an assertion of one actual occurrence. Method guidance alone triggers no fictive performer or Work. When an account asserts dated `U.Work`, verify the §4 actual-Work account; when it asserts a world-side change, identify the change relation, the pattern that defines it, and the things it relates. Keep the intended-reader position, any qualifying A.3.2 method-description episteme, actual performer, Work, and problem-facing result separate. A literal dated-Work claim is defective if an episteme, checklist, plan, prose, or intended-reader or representation position performs Work. Judge ordinary metonymy through `F.19`.

For the short entry, derive the first action and its result from what the situation and the entry supply. Check where the user can obtain any missing premise in time. When a concrete situation exposes a gap, identify which part of the intended range it affects. Finding labels such as `situation`, `move`, `result`, or `stop` does not show that a reader can use the instruction. Repair each failed item or record it as a finding that identifies the failure and how to repair it; do not replace the replay with one prose-quality impression.

**Replay each triggered enumeration or coordination under `F.19`.** Apply its contribution, coordination/list, and foregrounding rules in `F.19:4`, including the return to a defining or testing pattern when an FPF kind, relation, or structure remains hidden. Review a member separately only when its membership or contribution can fail independently or require a different repair. An unchanged series covered by the same rule needs no positive entry. A blanket `all lists are coherent` conclusion cannot replace the reading.

Desk replay is the ordinary way to check whether a changed passage still warrants an earlier use or supplies a new choice. With the stated preparation, definitions and conventions, work out what each supported reading entails at the first disputed step. Check the consequences through the affected branches. If the readings permit different conclusions or actions where the text must settle the matter, restore what distinguishes them. If the question concerns what practitioners actually infer or do, examine their work under the claimed conditions. Seek a fresh response only for a consequential gap that such a response can resolve or when independently required. A competent reader may also supply a proof or counterexample. Check that argument on its own grounds.

For a general rule, first recover the derivation under its stated conditions. What covers each branch? For a claimed minimum, establish that the value can be attained and rule out a lower value on the same terms. Exhibit a feasible choice if the commission requires one. A finite check needs grounds that any admissible failure would be represented and detected (C.39.QR:4.2). Once the reasoning settles the rule, add an optional trial only for a remaining question. Carry out any trial required in its own right. For a proposed application, a valid argument and established conditions at the site can warrant using the rule. To report what actually happened, select observations of the work. To attribute an improvement to the rule, select a comparison suited to the practitioners and conditions claimed. A practitioner survey, case study or action-research cycle can help where those observations answer the question. When the claim concerns the organization of a whole, establish the relevant relations between its parts. For another level of model abstraction, establish which assumptions and answers carry across. The same argument can cover several levels when its conditions hold at each. Select further work according to the consequence of being wrong. E.21 owns ordinal values and `PatternQualityStatus` for a full evaluation.

#### E.19:4.4 - Decision outcomes

Complete the selected review scope before making an admission, refresh, or return-for-repair conclusion. A first defect or already-negative conclusion does not end the search for other independently obtainable findings. If a condition makes the remaining questions impossible to judge truthfully or safely, report a partial result and identify the unexamined scope and the condition that prevents its review. Before using a reader's result for a wider finding, compare the task as given to that reader with the work the pattern promises. A reviewer who supplied a choice of parts can use the result to judge how well the reader applied that choice. If choosing the parts and establishing their joint suitability are also promised, recover the grounds for those judgements separately.

**Inspect, repair, and verify.** Complete every in-scope review application, repair every defect through the relevant authoring work, and perform focused verification over the affected questions. The changed pattern edition and focused-verification claims are the substantive evidence and remain distinct from the work that produced them. Constitute one aggregate E.19 result episteme only when a receiving admission/refresh decision needs it. Record only an unresolved blocker, a decision outside current authority or work that must transfer. Completed repairs need no parallel list.

**Independent findings.** Leave one compact C.2.1 findings-result episteme or handoff file containing all actionable in-scope defects and blockers, ordered by semantic impact, with repair direction precise enough that the author need not rediscover the diagnosis. If the selected questions reveal no defect, create neither an empty pass report nor positive checklist recital. The findings result is not the dated review work or an authority-bearing admission decision.

If a governing admission, refresh, `E.21`, `DRR`, publication, or release decision requires a durable conclusion or value, use its existing result. That result may cite E.19 findings or the repaired candidate; it does not turn per-question positive outcomes into a second review record.

**Precision-remediation order.** When a defect sentence combines a generic head, a claim-bearing qualifier, and pressure to compare values on mixed criteria, remediation SHOULD follow the precision-before-coarsening rule in `F.19:4`. That rule supplies the head/qualifier/comparison order and the recoverable precise interpretation required for a later Plain, didactic, or coarsened restatement.

**Kind-restoration verification.** A wording, naming, or F.19 phrase-level repair does not succeed merely because the old trigger word disappeared. Compare both versions for object kind, relation or claim kind, admissible use and scope. If the repair narrows, widens, splits, or changes them without an accepted decision, repair it or keep the defect unresolved. The repaired object, focused verification, or governing decision carries this evidence; E.19 does not require a per-repair pass account.

**Ordering and effort.** Put ontology, semantics, modularity, and SoTA defects in FPF-governed sections before compact low-signal formatting findings. If semantic defects are present, address them before mechanical edits; formatting and micro-typos must not dominate the work by volume.

### E.19:5 - Archetypal Grounding — perform the selected review

The situations in section 0.2 help a reviewer recognize which questions to select. The following constructed reviews show the comparison, conclusion and return for two different kinds of defect.

#### E.19:5.1 - Review and repair a source-change instruction

E.21:5.0 supplies the complete compact pattern `EX.1@source-pin-1`. It asks the user to record a source edition, the rule used and its effect on a decision, then concludes: "Reopen the decision whenever the source publishes any new edition." The present E.19 question is a bounded refresh review of that last instruction, read with the whole quoted pattern. The relying use is to keep a decision connected to its source grounds.

For this rehearsal on a quotation the reviewer selects PCP-BASE and PCP-REFRESH. The trigger determines which decisions receive attention. In a live normative pattern also check the practical consequences under PCP-PRAG and the changed obligation under PCP-NORM. Here the reviewer can test the repair directly.

The reviewer compares the trigger with the reliance described earlier in the pattern. In one constructed new edition the title changes while the used rule, applicability and limitations remain the same. The instruction reopens a decision whose stated ground is unchanged. In another edition the relied-on maximum inspection interval falls below the chosen interval. Here reconsideration is needed. The difference identifies the defect: publication of an edition is being used in place of a material change to the decision's basis.

The reviewer replaces the last instruction with:

> When a source changes, compare the used rule, its applicability and its stated limitations. Where a change bears on the decision, recheck it. Retain it if still justified. If the used rule or edition cannot be recovered, apply the existing stop-and-retrieve instruction before relying on it.

Keep the source traceable after a title change. Neither that change nor a new limit confined to another equipment class calls for reopening this schedule. With the other requirements still met, recheck a lower applicable limit. Retain a compliant interval and revise one that now exceeds it. The source-identity and stop-and-retrieve contributions remain intact. The review can close this bounded refresh question with the repaired instruction and that comparison. E.21's evaluation of the deliberately defective quoted edition remains an evaluation of its original text.

#### E.19:5.2 - Keep a pattern-quality conclusion within its authority

A different candidate adds this claim to its otherwise developed review guidance: "An admitted deployment pattern authorizes the team to deploy the system." The requested review concerns this new authority claim; the preceding account already explains the Method and its conditions.

PCP-BASE identifies a change from the quality of guidance to permission for a particular operation. PCP-NORM is selected because the new sentence asserts authority. The reviewer locates no project decision or authorization relation in the candidate's grounds: the supplied conclusion concerns the pattern edition. The claim therefore lacks the contribution that would permit the asserted deployment.

Under independent findings, the reviewer leaves the candidate unchanged and returns the exact repair: state that the admitted pattern supplies guidance for the deployment work, and identify the project's governing authorization before claiming permission to perform that work. The author replaces the sentence with: "Use the admitted pattern as guidance for preparing deployment. Establish whether the applicable terms already permit this deployment or require a decision by the responsible authority." Focused rereading preserves the useful Method guidance and separates the permission decision and its needed basis.

This defect requires a different comparison from section 5.1. There the relation from source change to decision grounds selected the refresh; here the subject and authority of the returned conclusion select its permissible use. Both reviews choose their depth from an actual claim, carry out the selected comparison and complete a repair or findings return. Their reasoning is available for analogous questions under the applicable profiles; observation of transfer by other reviewers requires those actual uses.

### E.19:6 - Bias-Annotation



These risks can arise when reviewing any FPF pattern or cluster.

* **Governance bias (Gov):** reviewers may over-prioritize compliance signals and under-prioritize teaching value.
  *Mitigation:* PCP‑BASE checks didactic grounding and internal coherence and prioritizes ontology and semantics.
* **Architecture bias (Arch):** internal package architecture can displace the problem-owning domain or practice.
  *Mitigation:* test EntityOfConcern, narrowed branch, and practical payoff against the domain/practice question and relevant SoTA under `CC-E19-7`.
* **Epistemic monoculture (Onto/Epist):** SoTA‑Echoing can become single-tradition name-dropping.
  *Mitigation:* use multiple traditions when the question or claimed breadth requires them; make substantive disagreement visible. Use F.18 for neutral durable naming when its use condition applies.
* **Pragmatic bias (Prag):** a pattern can be “correct” yet unusable.
  *Mitigation:* consequences and anti-patterns remain mandatory sections, surfacing material costs or limitations and grounded misuse or application boundaries under `E.8`; an already established boundary may be referenced.
* **Didactic bias (Did):** narrative quality can be mistaken for truth.
  *Mitigation:* conformance and SoTA‑Echoing sections bind claims to explicit requirements and lineage.

### E.19:7 - Conformance Checklist

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-E19-0 (Review, result, and decision remain distinct).** | The reviewer performs the review; the profile or checklist declares questions; the findings, review record, or optional aggregate result state review claims; intended-reader and representation positions specify audience or form; and an authority-bearing decision uses those claims under its own rule. If an account asserts actual review, repair, or verification `U.Work`, the §4 actual-Work account **MUST** hold at the scale claimed. Attribute an individual’s choice or judgement, or a contribution under a particular assignment, on grounds specific to that contribution. Keep any local system-role kind and separate System-classification judgment distinct, and route unresolved source *role* through `E.10.ROLE`. | Prevents editorial declarations and records from acting as reviewers or authority without burdening an ordinary review with unused identities. |
| **CC-E19-0a (MVPK face and View boundary).** | When a PCP inspects an MVPK face or projected publication form, apply no-new-claim and no-shadow-default to the claims and defaults carried by that face or form. Keep selected episteme, optional projection/construction, face, publication form, publication occurrence, rendering, and carrier distinct. Assert `U.View` membership only for the selected episteme when independent E.17.0 conformance has been established. Profile selection, projection, or compliance with these two checks supplies no membership. | Preserves publication/face discipline without turning E.19 into a View classifier. |
| **CC-E19-1 (Baseline triage is mandatory).** | Every configured PQG review **MUST** include **PCP-BASE** for the reviewed pattern or subset. When the baseline review is complete and finds no risk requiring another profile, the review may finish after any small mechanical defect is either repaired and checked or returned as an independent finding. This is only an `E.19` review boundary; it cannot support an `E.21` coordinate value, `PatternQualityStatus`, a claim that every coordinate is `4` or every coordinate is `5`, landing-quality claim, or improvement-movement claim without the complete `E.21` result required for that claim. | Ensures one shared triage floor without turning every review into a full audit or substitute quality measurement. |
| **CC-E19-2 (Profile selection covers the live risks).** | The review scope **MUST** name PCP-BASE, every risk-selected PCP, the risk selecting each additional profile, and any override. It **MUST** consider the entire current profile set, including profiles beyond the easiest visible family. When an override affects a later admission, refresh, or other governing decision, its false-positive reason and compensating check belong in that decision basis. Successful profile choices need no per-profile pass entries. An unselected profile requires no result row or durable disposition. | Makes review depth repeatable without a separate record of successful checks. |
| **CC-E19-3 (Delta-Class and actual impact for material changes).** | If the reviewed pattern change is **Δ-2/Δ-3** under E.15's actual-effect test, the governing change or decision result **MUST** carry its Delta-Class, actual dependent reach, a DRR pointer when a material content decision was selected, and the focused refresh, verification, or F.9 consequences that the changed use requires. E.19 repairs or reports a missing or false account; it does not duplicate a successful one. | Keeps evolution controlled while leaving change evidence with the change decision. |
| **CC-E19-4 (Conformance-claim coherence is enforced).** | The reviewer **MUST** establish the practical question from the request or the practice the pattern serves and compare it with what a practitioner can achieve by following the Solution and meeting its requirements. Inspect-repair-verify **MUST** align the reviewed pattern's Conformance Checklist, deontic clauses, admissibility constraints, and Solution with that use. Independent findings **MUST** identify each surviving incoherence and give concrete repair direction. | Preserves the CC as the enforceable conformance check set in both review forms. |
| **CC-E19-5 (Triage & noise discipline).** | The run **SHOULD** prioritize FPF-governed sections and deontic requirements (e.g. CC, content of deontic clauses and content of admissibility constraints, definitions, Relations, SoTA, modularity) and keep purely mechanical edits (e.g. RFC-form deontic cleanup) minimal. Template defects **MUST** be fixed before admission or a positive refresh conclusion but **MUST NOT** be used to skip semantic review. | Improves semantic trust without turning review into form-only compliance. |
| **CC-E19-6 (Review form and findings completeness).** | The review **MUST** choose one form from E.19:4.1 and inspect every independently answerable in-scope question even after the first defect, blocker, or negative conclusion. Inspect-repair-verify ends with every in-scope defect repaired and focused verification performed; independent review ends with one complete set of actionable defects and blockers plus concrete repair direction. A question that reveals no defect gets no durable pass entry. Early stop is allowed only when the remaining questions cannot be judged truthfully or safely, and then the unexamined scope and cause **MUST** be named. | Prevents both first-defect stopping and a third, report-producing review form. |
| **CC-E19-7 (Recognition text, assurance text, and self-containment).** | Admission or refresh runs for new and substantially revised patterns **MUST** check that a first-reading recognition text appears early enough for the intended reader, that the heavier assurance text appears second and the reader can find a usable entry before reaching it, and that the assurance text does not shift the recognition-text claim without making the change visible. The run **MUST** check for a recognisable working situation, what goes wrong if the pattern is missed, what the pattern buys, the first admissible action the user should take, and an ordinary `not this pattern when` boundary. For any FPF-governed typed declaration or modeling lens, the run **MUST** confirm that a short user-facing statement exposes the primary `EntityOfConcern`, relation record, or claim record and the minimal lens that keeps it reviewable. The run **MUST** also check that the primary `EntityOfConcern`, relation record, or claim record keeps one stable kind across title, opening function, declaration function, worked slices, and related-pattern or companion guidance named by value rather than drifting between the named primary `EntityOfConcern`, an act, a work-result record, and carrier-placement labels. When a broader umbrella name and a narrower operative branch are both used, the run **MUST** check that the recognition text makes that stack explicit enough to identify the umbrella, the active branch, the primary `EntityOfConcern`, the move, and the wider work or process that remains outside. The recognition text **MUST** start from a recognisable problem-owning domain or practice moment whenever that can be done without loss of precision, rather than opening first with internal package architecture or taxonomy language. Early FPF-governed technical terms **MUST** receive nearby pairwise plain glosses. For a family of transformations, the reviewer **MUST** establish that the reader can recover the relevant input, operation, result and what is preserved under the stated conditions. When the practitioner must choose a transformation, check how the explanation supports that choice. A direct derivation can establish a property across the full range. Use a worked contrast and distinguish ordinary from FPF-governed wording where the intended reader needs those distinctions. Any `SoTA-Echoing` used as explanatory grounding **MUST** identify what it changes in the practitioner’s conclusion, choice or boundary and where the explanation uses it. If SoTA or practice tradition has FPF-governed use, the run **MUST** check that primary-EntityOfConcern choice, narrowed-branch choice, and practical payoff remain answerable to the relevant domain or practice rather than only to internal package architecture. If a pattern claims universal or transdisciplinary usefulness, the reviewer **MUST** check that a first-time reader can recognize the intended range and find grounds for using the method across it. Use the explanation without its illustrations to check that range. Include contrasting situations when a difference the intended reader needs to recognize or act on would otherwise remain hidden. F.16 supplies a compact example format. Where A.8 requires its three-domain test, apply that test as specified. | Prevents architecturally correct but reader-opaque patterns and keeps broad claims from appearing only late in the assurance text. |
| **CC-E19-7a (Precise-language repair cannot leave inert recognition).** | If admission or refresh includes a precise-language repair, apply `F.19` to the changed span and use `E.10` only for compact FPF routing. Check that the intended reader can recover why the distinction matters, the reader use, and the pattern or rule contribution that carries any formal claim. Keep Plain or didactic wording ordinary when it adds no such claim; otherwise map it back to the repaired Tech reading. Add an exact assertion, predicate, `ClaimGraph`, or displayed identity only when it distinguishes truth, action, stop, or named reliance. If the Tech reading asserts dated Work, apply `CC-E19-0`. In inspect-repair-verify, restore any harmed working situation or first useful move; in independent review, record the harm. | Prevents type-correct cleanup from destroying practical guidance or forcing unused formal apparatus. |
| **CC-E19-8 (Whole-span precise-language repair).** | Apply `F.19` to the complete natural span, including predicates inside negation or modality, required operands and relational complements, referents, subject-predicate compatibility, coordination, lists, modifiers, guards, and governing-claim order. Use compact `E.10` cues to locate candidates and open `E.10.ARCH` or an exact subject pattern only while an FPF kind or relation remains unresolved. After a wording or syntax change, reread the sentence with the passages needed to interpret it. For a change that can affect the reasoning, follow the original question through the relevant premises and choices to every affected use, including unchanged passages elsewhere (§4.3.3). Check what a practitioner can now derive or devise. Inspect-repair-verify leaves repaired wording and focused verification; independent review records only a failed repair or blocker. | Keeps precise language semantic and usable without duplicating `F.19` as a phrase-by-phrase account. |
| **CC-E19-9 (Package-form, concrete pattern contribution, and package-relation function-word discipline).** | Use the package-form and relation cues in `E.10:0.2` to check whether the text preserves the actual package form, concrete pattern contribution, and package relation. If a repair introduces or retains a head already occupied elsewhere in FPF, verify intentional reuse or repair/report the collision. | Keeps concrete pattern contributions, package relations, review functions, and package forms legible without recording successful collision checks. |
| **CC-E19-10 (Reader-fit discipline).** | Check the reviewed pattern or subset for the intended FPF user, an explicit primary reader/concern/viewpoint when several readers are served, and separation of user guidance from package-development, review, evaluation, projection, integration, or release reasoning about the same pattern version. Part E patterns may govern authoring or review as their declared subject matter, but that does not admit development correspondence about the current version. Repair each leak or return its exact locus as a finding; sections with no leak need no scan recital. | Keeps reviews from accepting conceptually correct but reader-confused patterns. |
| **CC-E19-10a (Quality/projection carrier leakage).** | Check whether pattern prose, including Relations, Rationale, SoTA-Echoing, worked slices, examples, tables, and the Conformance Checklist, contains corpus projection, retrieval/cold-reader evidence, publication parity, integration evidence, `PatternQualityStatus`, all-`4`/all-`5` posture, or development correspondence about that pattern version. This is a sentence-function check, not a lexical search. Move such material to the applicable `E.21` result, E.19 findings, README/ToC/E.11, projection, publication, integration, or release result and retain only the pattern's admissible user-facing move or boundary. | Prevents quality and projection proof from becoming pattern prose. |
| **CC-E19-11 (Precision before relaxation).** | If remediation preserves or introduces a Plain, didactic, or coarsened restatement of a repaired FPF-governed sentence, the run **MUST** keep a more precise upstream interpretation recoverable and must not let the softened form become the only wording with authority-reference claim kind or admissible-use boundary. | Keeps later readability aids subordinate to an explicit more precise interpretation. |
| **CC-E19-12 (Integration impact is checked).** | Before publication or integration of a new or substantially revised subset, inspect related patterns and the concrete constraints or tests they supply, companion notes, Relations entries, and affected published sections. Repair each in-scope mismatch or return it as a finding and name any part that falls outside the review boundary. Successful synchronization remains in the changed sources and governing publication, integration, or release result. | Prevents an isolated local improvement without duplicating synchronization evidence. |
| **CC-E19-13 (Usability and proxy-to-value are checked).** | For a new or substantially revised subset, check recognition versus assurance text, first-minute situation, practical payoff, ordinary boundary, worked slices, primary reader/viewpoint, and the applicable `E.8`, `E.12`, `E.13`, `E.14`, `E.17.*`, `F.16`, or local-equivalent questions. Repair or report a usability defect. If a score, coordinate, benchmark, projection signal, or all-`5` posture is used as value evidence, the governing `E.13` result—not an E.19 pass account—must carry intended value, proxy use, gains, losses, minimally viable value slice, and reopen condition. | Prevents visible review success from replacing practical value. |
| **CC-E19-14 (Scenario, anti-case, and utility fit are checked when applicable).** | When the domain has a relevant scenario pack, anti-case corpus, pilot bank, utility tree, fitness catalog, or analogous common source, use its applicable cases and qualities. Repair a failing case or return the exact failure, missing source, or out-of-scope boundary as a finding; do not record cases that revealed no defect merely to prove consultation. | Keeps common validation sources active without a separate consultation record. |
| **CC-E19-15 (Packaging, concrete pattern contribution, package relation, and shipping fit are checked).** | Before a publication or integration claim, inspect the relevant package form, the definition, constraint, test, or other pattern contribution used, package relation, publication function and authority reference, and the actual publication and integration facts. Repair or report any mismatch. The governing publication, integration, or release result carries the successful state claim; E.19 does not repeat it. | Keeps shipping claims truthful without a second state account. |
| **CC-E19-16 (Domain-tightened profile depth is applied).** | When a domain-specific depth note such as semio `FIT-*` applies, use it to tighten the selected PCP questions. Repair or report any defect it reveals; do not add positive or not-found recitals to an E.19 result. | Keeps domain-specific depth operative rather than optional folklore or extra reporting. |
| **CC-E19-17 (Companion-material retention is justified).** | When a new or refreshed pattern subset keeps a long-lived companion, profile, check sheet, pattern-local companion row, review harness, or analogous selected non-pattern FPF kind-reference pair, the retention basis **MUST** make its companion function explicit: companion use question, concrete pattern contribution or selected non-pattern FPF kind-reference pair served, admissible companion-only use, one real breakage if absent, and retention, accepted-source-material-only, or removal condition when no such breakage exists. Use the governing retention or design decision; no separate E.19 pass account is required. | Prevents companion material from remaining by inertia or becoming hidden authority after the pattern body already carries the usable guidance. |
| **CC-E19-18 (Substantive solution and locus adequacy is checked).** | A new, refreshed, or materially repaired subset **MUST** receive a pattern-specific substantive adequacy check unless the change is purely mechanical. Check what a practitioner following it could actually do against the problem the pattern was commissioned to address. Check that it assigns claims to the correct governing loci, preserves kind boundaries and selected companion/projection functions, keeps SoTA grounding current enough, remains usable without excess apparatus, and worsens no content relation. Repair each in-scope failure or return it as a finding and name any needed wider boundary. Questions that reveal no defect need no separate account. | Prevents clean checklists and terminology from hiding wrong content. |
| **CC-E19-19 (Accepted-decision carry-through is checked).** | When the reviewed pattern, subset, or current change is claimed to implement an accepted `DRR`, repair findings, intake material, architecture source material, or other accepted source named by value, inspect each applicable decision against the reviewed loci or the named concrete pattern contribution, claim, companion, result, or source that carries it. Require exact predicate or defining `ClaimGraph` identity only when the decision or named reliance needs it. Repair or report partial, missing, wrongly rejected, wrongly routed, or wrongly classified carry-through. The accepted source remains the decision source; do not duplicate decisions expressed sufficiently, inherited unchanged, correctly absent, or outside the subset. Where the review concerns fulfilment of the original assignment, compare the combined result with that assignment too. Keep `E.17.ID.CR` units, `PublicationUnit`, publication forms/faces, source materials, and project-side review relations in their governing kinds. | Prevents accepted decisions from disappearing without making E.19 their second authority. |
| **CC-E19-20 (Project-side claims retain their own grounds).** | When reuse supports a project-side claim beyond the stated pattern-quality result, establish that claim under its applicable rule, retaining the required evidence or assurance and the exact contribution taken from E.19. Keep a separate project-side result when that rule or receiving use requires it. The E.19 result remains scoped to the reviewed FPF pattern edition or subset. | Keeps pattern review and project-side decisions under their respective rules. |
| **CC-E19-21 (Precise-language distribution is preserved).** | When the reviewed change repairs language or edits its rules, check the selected distribution: `F.19` owns the common whole-span semantic and pragmatic repair; `E.10` supplies compact cues and exact routing; `E.10.ARCH` opens only for unresolved ontological recovery; the subject patterns that define or test the recovered object or relation supply those rules; affected patterns keep only thin cues unless the recovered subject is their own EntityOfConcern. A review fails this row when an affected pattern grows a rival normal-pass algorithm, mandatory counterreading field, duplicate trigger registry, or check-internal attention mechanics. | Prevents pattern admission or refresh from duplicating the language method or reintroducing ungrounded guards. |
| **CC-E19-22 (EntityOfConcern and precise-language triage is applied).** | For the changed span and affected pattern texts, apply the review-specific continuity questions in §4.2.1 and the common `F.19` reading. Compare admissible use before and after independently of whether an explicit guard is warranted. Add formal identities only when truth, a live distinction, or named reliance needs them; apply A.3.1 and A.3.2 before claiming Method or MethodDescription, and `CC-E19-0` to dated Work. Use E.21 `PrecisionRestorationProfile` when that evaluation is active. | Prevents a type-correct rewrite from changing referent, path, use, or consumer behavior while keeping deep restoration auxiliary to the pattern claim. |
| **CC-E19-23 (Pattern-edition use-value replay preserves distinct outcomes).** | When `E.8:4.1.2` selects a material edition change, judge separately only the affected use probes and changed wording groups whose result can differ. Apply `F.19` to each group: compare its subject, predicate, participants, modal force, referents, operands, contribution, information order, and applicability boundary under its governing rule. Check widening and narrowing against that rule and the accepted change decision independently of reader-plausibility; use the plausible-reader test for explicit-guard contribution. Do not invent an alien case or guard. Replay the positive Solution and each coordination or enumeration member whose membership or contribution can differ. Reuse prior results only when object, editions, scope, and assurance question match. Use the applicable stable-candidate replay for acceptance or landing. Complete any separately commissioned fresh or independent performance under its own conditions. | Prevents broad-use preservation from hiding semantic drift while keeping bounded edits cheap. |

### E.19:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Why it fails | How to avoid / repair |
| ---------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------- | -------------------------------------------------------------------- |
| **Primary-EntityOfConcern drift** | The draft appears to govern one thing in the opening, another in the declaration block, and a third in the examples or related-pattern or companion guidance the text names by value. | Review cannot tell whether the pattern defines or constrains a `PublicationUnit`, an interpretive move, a work-result record, or a whole process, so later naming and boundary decisions become unstable. | Stabilise one primary `EntityOfConcern` early, keep its head kind explicit, and mark note, sheet, UI, rendering, or process labels as either examples of that object or separate related entities rather than stylistic substitutes. |
| **Reader-fit clean but pragmatically foggy** | The draft is addressed to the right reader in principle, but cold working readers still cannot recognise the situation, practical payoff, primary `EntityOfConcern`, relation named by value, claim record, or first useful move early enough. | The run passes reader-fit hygiene while failing pragmatic fit and first-minute usability. | Restore the working situation and the first decision the reader needs to make. Explain which distinction changes that decision and how its grounds can be recognized. Supply the missing argument or evidence. Use a worked case if the reader needs help recognising where those grounds apply. Give early claim-bearing terms a plain gloss and connect an explanatory source to the practical conclusion it supports. |
| **Architecture-clean but domain-thin** | The text is internally well placed in the package, but the primary `EntityOfConcern`, narrowed branch, or practical payoff are justified mainly through package architecture while the problem-owning domain, practice, or SoTA appears late or decoratively. | The pattern passes internal architecture checks while drifting away from the domain whose work it claims to improve. | Pull the problem-owning domain moment into the recognition text, make the narrowed branch and primary `EntityOfConcern` answerable to the relevant domain or practice, and require FPF-governed `SoTA-Echoing` to discipline the practical cases rather than merely bless them after the fact. |
| **Type-correct but inert precise-language repair** | A `F.19` repair, located or routed with `E.10` when needed, restores kind language but leaves the reader unable to say why the distinction matters, what use remains, which definition, constraint, or test carries a formal claim, or how Plain wording maps back to the Tech reading when both registers are used. | The review accepts typed wording while losing action guidance. | Restore the working situation, reader use, and the contributing pattern or rule; map Plain wording back to the Tech reading when both are used. Keep the explanation ordinary unless a live contrast or named reliance needs an exact assertion, predicate, `ClaimGraph`, or displayed identity. Apply `CC-E19-0` only if the repaired claim asserts dated Work. |
| **Expressive overread rebound after precise-language repair** | The pass makes the text more engaging, but the added Plain or didactic wording carries an ontological, evidence, causal, assurance, bridge, gate, work, decision, or admissibility claim not recoverable from the Tech reading or cited rule. | The review mistakes readability for recovered semantic work. | Keep the line ordinary when it only helps recognition. Otherwise recover the claim kind or admissible-use boundary through the Tech reading and cite the pattern or rule that defines or tests it; use a grounded non-use disposition only when the receiving use needs it, or return an incomplete rewrite. |
| **Profile or record as reviewer.** | A selected PCP, checklist, findings form, result episteme, or review record is said to have performed the review, repaired the pattern, admitted it, supplied assurance, or authorized downstream use. | Reviewer action, repair, result, evidence, and decision authority collapse. | Say ordinarily that a reviewer applies the questions and name the action performed. Profiles and checklists declare questions; findings and records state review claims. Apply `CC-E19-0` only when the claim deliberately asserts dated Work; add evidence, assurance, or decision relations only when they independently obtain. |
| **Verdict-only review** | Independent review ends with pass/fail or prose complaints but no complete actionable finding set, or repair-mode review reports defects without repairing and rechecking them. | Leaves later work to rediscover diagnosis or mistakes an intention to repair for a completed repair. | In independent review, record every actionable in-scope defect and blocker with precise direction; in inspect-repair-verify, repair and verify them. Questions with no defect get no durable pass recital. |
| **Single giant checklist** | Review becomes a long, unfocused ritual that few complete. | Increases cost; reduces fit and rigor in practice. | Use a minimal baseline plus risk-selected profiles; use `E.21` only when a pattern-version quality value is being evaluated. |
| **Template-only compliance** | All headings exist, but requirements are vague and untestable. | Looks uniform; fails enforceability and auditability. | Enforce normative clause hygiene and CC/Solution coherence. |
| **SoTA name-dropping** | SoTA-Echoing is a list of buzzwords with no stance. | Breaks evidence lineage; invites monoculture. | Trace what each source supports or challenges. For a positive SoTA claim, recover the comparison required by E.8 §11 and the reason to adopt, adapt or reject each contribution. |
| **Terminology drift by “synonym”** | Authors swap kernel terms for nicer-sounding words. | Increases ambiguity; harms cross-pattern composability. | Apply PCP-TERM and preserve established kernel terms. For a genuinely introduced term, use E.8 S-3's first-appearance gloss; use F.18 when a durable reusable name is needed. |
| **Lexical substitution accepted as repair** | The reviewed text no longer contains the trigger word, but the replacement changes the FPF kind, relation, current ontic slot, relation position, use relation, or claim kind, admissible use, or scope. | The review rewards surface cleanup while ontology drift remains or gets worse. | Apply F.19's `KindPreservationCheck` comparison; its separate result form is optional. If pre/post kinds or slots, relation positions, use relations, or claim kinds do not match and no accepted split/change decision supplies the change, keep the finding blocking. |
| **Form-only review** | Review time goes to formatting and micro-edits while the normative content, terms, Bridges, modularity, slot discipline and SoTA stance are barely checked. | Raises editorial cost without raising semantic trust. | Use the triage rule: treat FPF-governed sections as depth loci and keep mechanical cleanup subordinate to semantic correction. |
| **Checklist-clean but content-wrong** | The named profiles, lexical checks, and conformance rows are marked complete, but the repaired text no longer solves the stated problem, assigns a claim to the wrong locus, creates shadow authority, loses a selected companion or projection function, or adds needless boilerplate or support material. | Review accepts a locally tidy pattern while weakening the `FPF` guidance. | Apply substantive solution and locus adequacy: name local content questions, check the actual problem and the governing passages identified by value, ask what became worse, and widen the declared boundary by value when the fix belongs outside the initial reviewed pattern or subset. |
| **Architecturally right, didactically thin** | The family is admissible, but readers still need project notes to understand what the pattern really governs. | Trust in the pattern depends on external context rather than the pattern text. | Identify what the reader is having to infer from project notes. Restore that premise, operation or explanation to the accessible text or its named supplier. Show its use in a case where that makes the missing decision recoverable. |
| **Scenario-name grounding** | The situation has a name but the reader cannot establish the relation the claim requires. | An account of a different subject can sound clear while the commissioned question remains open. | Show the grounds for the decision about the subject in question. Compare expressions when the question concerns their content. For a change in availability or in the thing described, use evidence that establishes that change. |
| **Generic-head underspecification** | An FPF-governed phrase uses a generic head such as `note`, `view`, `guidance`, `output`, or `artifact`, but the run leaves that head uninterpreted. | Review discusses the sentence before the object kind is stable. | Use the F.19:4 head-kind and precision-before-coarsening rules, with the object's defining pattern where its kind remains unresolved. |
| **Qualifier-smuggled claim kind or admissible-use boundary** | A modifier such as `comparative`, `safe`, `interactive`, `reliable`, or `faithful` is doing the semantic work while the run treats the phrase as already precise. | The review blesses apparent precision without recovering the claim kind or admissible-use boundary. | Use F.19:4 to unpack the qualifier's claim kind, comparison criterion, and admissible or downstream-use boundary before accepting the phrase. |
| **Mixed comparison criterion** | One sentence compares or ranks publication-form, carrier, process, authority-reference, or project-record values without a shared governed comparison basis. | The ranking's criterion or condition remains unjustified; different object kinds alone do not invalidate a shared criterion. | Use F.19:4's precision-before-coarsening rule and its comparison/condition-basis test. |
| **Sentence-level shorthand drift** | A few innocent-looking words (“species”, “branch”, “flow”, “input/output”) quietly carry the claim kind or admissible-use boundary. | Review passes while key relations remain implicit or wrong. | Read the complete affected span through F.19. Recover any missing claim, relation, definition, constraint, test, package relation, or publication meaning only where it changes the current use. |
| **Package-form, pattern-contribution, and package-relation drift** | The text slides between `family`, `bundle`, `cluster`, `profile`, `overlay`, `suite`, `kit`, or `record` without showing that the ontology changed. | Reviews miss the difference between a concrete pattern-to-claim contribution, an authority reference, and a package relation because each local sentence still sounds plausible. | Require one intended package-function word, name the definition, constraint, test, or other pattern contribution used, check the package relation, and treat stylistic noun-swapping as a semantic defect. |
| **Reader-fit leakage** | Pattern sections explain why the pattern was isolated, what landing form is safest, or why merge or freeze is premature. | Review accepts a package memo disguised as a user pattern. | Move current-version package-development reasoning to its companion or governing publication, integration, or release result. Keep the user's action and any warranted applicability boundary; cite the subject pattern only for an actual separate release, policy, assurance, gate, action-selection, or adjudication claim. |
| **Quality-carrier leakage** | Pattern prose explains corpus projection, retrieval evidence, publication parity, integration evidence, `PatternQualityStatus`, all-`4`/all-`5` posture, or development correspondence about its own current version as if it were user guidance. | Review accepts quality proof or package evidence disguised as pattern content. | Move it to the governing E.21 result, E.19 findings, README/ToC/E.11, or projection, publication, integration, or release result; keep only the user-facing move or boundary justified by that evidence. |
| **Apparatus overwrap** | A simple claim, relation, object, action, or placement is wrapped in role-word, carrier, locus, flow, state, status, text, package, or process language that adds no new kind or user-facing action. | Review accepts bureaucratic prose as precision, or replaces it with prettier prose that loses the FPF kind. | Use F.19's apparatus/content distinction, contribution test, and `KindPreservationCheck` comparison. Retain content-bearing apparatus under its defining pattern; otherwise remove the wrapper and preserve the same EntityOfConcern, head kind, relation or claim kind, admissible use, and established FPF term. |
| **Companion material retained by inertia** | A companion note, profile, check sheet, companion row, or review harness remains attached to a pattern family after the pattern body already carries the usable guidance, but the text does not say what real breakage returns if that companion material is absent. | Companion material becomes permanent local folklore, hidden authority, or reader cost without a corresponding use gain. | State the companion-use question, governing source, companion-only use, real breakage if absent, and retention, accepted-source-material-only, or removal condition; otherwise fold the useful example into the pattern or keep it only in the accepted source material. |
| **Pattern-quality result as project certificate** | An `E.19` pass is cited as proof that a project release, safety claim, compliance state, work result, publication, or gate has passed. | Collapses FPF pattern-quality review into project-world evidence or gate authority. | Keep `E.19` as pattern-quality review; open `A.10`, `B.3`, `A.20`, `A.21`, `A.15`, or the pattern that defines or constrains the project-side claim being made. |

### E.19:9 - Consequences

| Benefits                                                                         | Trade-offs and mitigations                                                                   |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Repeatable admission decisions** — reviewers share a common review language.     | More explicit editorial work; mitigated by a small baseline and risk-selected profiles.        |
| **Higher trust in normative content** — CC becomes the enforceable conformance check set. | Authors must align prose and CC. Coherence checks help them do so.                  |
| **Controlled evolution** — reviewers detect and repair conceptual drift.              | Maintenance workload; mitigated by prioritizing high-dependency and high-risk patterns first. |
| **Less hidden drift** — terminology and cross-context reuse become explicit.     | Some drafts will be delayed; mitigated by early profile selection when the relevant risk is already visible.        |

### E.19:10 - Rationale

Patterns guide practitioners and explain the choices their use requires. A separate learning goal can call for a pedagogical companion (E.8:4.2.1.1). A collection of locally sound instructions can still be inconsistent as a whole. A common baseline with depth selected for the live risk and pattern kind helps detect those conflicts.

The baseline profile protects cross-pattern comparability and editorial sanity. Risk-selected profiles keep depth where it matters: norms, SoTA claims, cross-context reuse, terminology changes, staleness refresh, and reader fit. A pattern that is admissible in package terms but speaks to the wrong reader is still a review defect.

### E.19:11 - SoTA-Echoing — problem-first comparison of review approaches

**Working trade-off.** For one FPF pattern edition, detect semantic, ontological, practitioner-use, and source-currentness defects without making an ordinary review cost more than its likely harm warrants. **Design inference from the comparison.** Combine narrowly targeted tools, review by participants competent to judge contextual defects, subject reasoning for the range of a rule, practitioner evidence for transfer in use, and living-guidance methods for volatile claims. The table gives the contribution and limits of each source.

**Evidence binding.** If a current SoTA Synthesis Pack answers this exact review or refresh trade-off, cite it and keep this section consistent with it. Otherwise, use the source contributions below for the named review question and decision; source identity alone does not establish the quality of that decision.

| Current approach and source | Coverage and effort | E.19 decision | Where this changes E.19 |
| --- | --- | --- | --- |
| **Proportionate independent assurance.** UK Government Analysis Function, [*The AQuA Book*](https://www.gov.uk/guidance/the-aqua-book) (2025). | Scales assurance by consequence, complexity, novelty, reuse, longevity, and uncertainty; separates the analyst, independent assurer, and approver. Its validation questions address fitness for use as well as specification compliance; the required effort varies with the selected assurance depth. | **Adopt and adapt.** Use those factors to select depth and retain an independent-findings form. Do not import government roles, approval stages, or mandatory assurance records into an ordinary FPF review. | The depth rule in §4; the two-form choice in §4.1; risk-selected profiles in §4.3; result and decision separation in §4.4. |
| **Lightweight change review with bounded automation.** Google's Engineering Practices, [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html) and [Speed of Code Reviews](https://google.github.io/eng-practices/review/reviewer/speed.html); Sadowski et al. (2018), [Modern Code Review: A Case Study at Google](https://research.google/pubs/modern-code-review-a-case-study-at-google/), supplies bounded empirical evidence. | Current practitioner guidance favors self-contained reviewable changes and prompt feedback while preserving review quality. The study examines nine million reviewed code changes plus interviews and a survey. The evidence is code-specific; FPF's semantic replay remains a domain adaptation. | **Adapt, domain-bounded.** Keep one stable candidate, cheap mechanical checks, focused recheck, and a local-repair stop. Reject the code-review workflow and approval convention as FPF review semantics. | The local stop in §0.2; quick-pass automation in §4.2.1; stable-candidate and focused-recheck rules in §4.3.3. |
| **Practitioner-facing pattern validation.** Riehle, Harutyunyan, and Barcomb (2025), [Pattern Discovery and Validation Using Scientific Research Methods](https://doi.org/10.1007/978-3-662-70810-1_6), with the [authors' 2021 preprint](https://arxiv.org/abs/2107.06065) for the method; Iba (2021), [How to Write Patterns](https://hillside.net/plop/2021/plopourri/PLoP21_PLOPOURRI_Iba_Methodology4.pdf), supplies bounded writing and critique guidance. | Qualitative surveys, action research, and case studies provide methods for testing recurring applicability and transfer beyond the rule-of-three heuristic. Practitioner participation and observation add work beyond desk replay. | **Adopt selectively.** Use practitioner participation when uncertainty concerns how people actually use the pattern in the settings claimed. For a general relation or calculation, select the subject evidence under §4.3.3. Keep Iba for recognition, examples, consequences, and critique; do not treat critique culture alone as validation proof. | The recognition cases in §0.2 and their subject-specific transfer in §5; evidence escalation in §4.3.3; the breadth test in `CC-E19-7`. |
| **Living-guidance refresh.** Cheyne et al. (2023), [Methods for living guidelines: early guidance based on practical experience. Paper 1: Introduction](https://research-management.mq.edu.au/ws/portalfiles/portal/256300896/Publisher_version_open_access_.pdf). | Prioritises questions for living mode, varies surveillance frequency, updates the smallest recommendation affected by new evidence, and permits transition out of living mode. The approach improves currency but carries sustained cost and comes from clinical guidance. | **Adapt, domain-bounded.** Reopen the smallest affected FPF pattern or subset on a material trigger and stop continuous surveillance when its expected gain no longer justifies the effort. Keep the clinical governance and GRADE procedures outside the portable FPF method. | `PCP-REFRESH`; the bounded review object in §4.1; the reopen and stop rules. |
| **Narrow structural, ontology-tool, and retrieval checks.** [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html); Garijo, Corcho, and Poveda-Villalón (2021), [FOOPS!](https://ceur-ws.org/Vol-2980/paper321.pdf), with its [test catalogue](https://oeg-upm.github.io/fair_ontologies/doc/catalog.html); [RAGAS](https://aclweb.org/anthology/2024.eacl-demo.16.pdf) and [ARES](https://arxiv.org/abs/2311.09476) (2023–2024). | ISO 42010 supplies requirements for architecture-description structure and expression. FOOPS! tests selected FAIR-ontology properties. The retrieval evaluators distinguish context and answer relevance, faithfulness, and context adequacy. These are different properties and evidence relations; their outputs are not interchangeable pattern-quality scores. | **Retain only for the named property.** Use ISO 42010 as an architecture-description reference and FOOPS! only for an applicable machine-readable ontology. Select a retrieval evaluator against the required fixture properties; RAGAS/ARES illustrate that property split. A clean narrow check does not settle the remaining admission, usability, ontology, or source-currentness questions. | `PCP-BASE` structure checks; quick-pass automation in §4.2.1; `PCP-ENTRY-E4`; the no-project-certificate boundary. |

**What the comparison supports.** Start from the four kinds of defect above. A change can leave every reference intact and alter what a reader is entitled to conclude. A check of references alone will then give the same verdict on both texts. Even a correct derivation leaves open whether a practitioner used it. For each judgement still due, look for evidence that distinguishes success from such a failure. This explains why different parts of a review call for different means. The sources leave open whether another combination would give the same coverage at lower cost.

Ordinary E.19 use combines a lightweight stable-candidate review with cheap bounded automation, then scales review depth by likely harm, novelty, reuse breadth, and source volatility. It retains independent findings as a review form, tests breadth with practitioner evidence only when the claim warrants it, and refreshes the smallest triggered unit. The selected trade-off avoids running questions for absent risks while selecting reviewers with the competence, access and independence the semantic, practical or source judgement requires. A claim about a person’s experience needs grounds for that experience. To credit a reserved decision to any participant, establish the authority and what that participant actually decided. Practitioner studies and continued surveillance add effort only when the claimed breadth or currentness warrants it.

Reopen this choice if another approach detects the defects in all four families at least as well with less effort, or improves detection in one family with no loss in the others at the same effort. Revisit the trade-off when the harm, resources or priorities that settled it change.

When a receiving use requires a reusable E.19 result, it states the review claim for one FPF pattern edition or subset. Its EntityOfConcern, ClaimGraph, scope, applicable profiles, findings or aggregate cleared boundary, conclusion, and reopen condition state that pattern-quality claim.

A project-side claim beyond the stated pattern-quality result needs its own grounds and any evidence, assurance or decision required by the relevant project rule. Review, repair, verification, result publication, admission or refresh decision, and project-side reuse remain separately recoverable.

Reopen the affected result claim when a change to the reviewed text, accepted source, SoTA grounding, related pattern contribution, selected companion or projection function, profile trigger, review boundary, or claimed downstream use can change its conclusion or applicability.

### E.19:12 - Relations

* **Builds on:**

  * `E.8` (authoring conventions; canonical section order; SoTA-Echoing authoring requirements)
  * `F.19` (common whole-span precise-language repair, plausible-intended-reader guard test, coordination and list contribution, and the check of a wording change in context and through the uses it affects)
  * `E.10` (compact lexical cues and exact FPF routing)
  * `E.10.ARCH` (deep-only ontological recovery architecture after `F.19` and `E.10` leave an unresolved FPF object or relation)
  * `E.9` (design rationale records for changes that affect semantics)
  * `E.9.DA` (content-first adequacy check for one exact DRR before pattern drafting or host amendment. An ordinary bounded check returns precise findings or repaired text; a full coordinate result and exact assessment identities are added only when explicitly requested or used by a named later reliance. An E.19 finding may expose an upstream DRR defect, but an E.19 pass, return, or absence is not E.9.DA evidence.)
  * `E.22` (improvement-oriented quality-evaluation question framing; distinguishes floor blocker review, exceptional-improvement review, Pareto trade-off inspection, open-question discovery, and absorption impact before an E.19 review result is formed.)
  * `E.23` (repeated quality-improvement method; an E.19 profile can supply questions and findings inside such a loop, but E.23 governs repeated absorption, object-under-improvement re-evaluation, method-family selection, and stop, continue, switch-method, open-new-frame, or hold decisions.)
  * `E.15` (change between exact pattern editions; actual-delta classification, affected-reach repair, predecessor preservation, and proportionate verification)
  * `A.6.5` (slot discipline; SlotKind/ValueKind/refMode invariants)
  * `A.6.P` (direct relation and participant recovery when the claim remains unresolved)

* **Coordinates with:**

  * `A.13` and `A.15.1` (exact actual-performer recovery and independent review, repair, or verification Work); `A.2`, `A.2.1`, and `F.6` only when local classification or precise assignment-bound attribution is expressly consumed; `A.6.1` separately defines check applications and bindings
  * `A.3.2` and `E.10.ROLE` (the full `U.MethodDescription` membership test and recovery of an ambiguous source *role* without forcing a system-role kind, assignment, participant, or representation position)
  * `C.2.1` (finding, focused-verification, aggregate review-result, and optional record epistemes)
  * `A.10` for an implicit or required-replayable source-to-use account; `B.3` for a selected assurance claim about an E.19 result
  * `F.10` and `E.24.PUB` (status use/interpretation and publication occurrence/form/carrier; neither is review work or admission authority)
  * `F.8` (mint vs reuse decisions)
  * `F.18` (local-first naming when one durable reusable name is needed)
  * `F.9` (cross-context alignment discipline)
  * `F.15` (conceptual harness and regression framing)
  * `E.17` (MVPK publication and face discipline; an MVPK face, projected publication form, projection/construction, publication occurrence, rendering, and carrier remain distinct)
  * `E.17.0` (independent conformance required before the selected episteme has `U.View` membership; E.19 profile checks and no-new-claim/no-shadow-default compliance create no membership)
  * `E.11` (pattern-entry discoverability discipline, for `PCP-ENTRY` only as a review hook, not as a semantic prerequisite)
  * `E.13` (pragmatic utility and proxy-to-value alignment when a pattern-quality pass, score, coordinate value, checklist result, benchmark, projection signal, or release posture is being used as value evidence)
  * `E.21` (scoped pattern-quality characteristic space, coordinate evidence discipline, `PatternQualityStatus`, and stop condition; E.19 findings may become evidence only through the exact E.21 assessment application. Final coordinate values and `PatternQualityStatus` belong to a separate E.21 result episteme, not the E.19 profile or result.)
  * `A.6.7` (`MechSuiteDescription` suite-level semantics)
  * `E.20` (mechanism-introduction and governing-definition changes when its trigger applies)
  * `A.15.3` (`SlotFillingsPlanItem` P2W planned-baseline seam)
  * `G.11` (refresh/decay orchestration principles, where applicable)

### E.19:End
