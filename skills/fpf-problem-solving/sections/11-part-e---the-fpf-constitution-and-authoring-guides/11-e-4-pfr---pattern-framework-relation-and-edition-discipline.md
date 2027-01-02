## E.4.PFR - Pattern-Framework Relation and Edition Discipline

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative.

**Use this when** you need to establish what two passages define or constrain for the same use, even if they currently give the same answer. You may also need a stable row for one relation when maintaining a framework, comparing editions, assessing a change, repairing a publication or dependency, or updating the work. The relation may concern patterns, framework editions, publication or access carriers, source packs, decisions, generated carriers or quality results.

**Begin with the assertion.** With only two passages, try using each for the same job. Trace a step in that job to what it needs. Compare what each passage supplies with the rule for accepting it (§§3.1, 3.3, A.6.P §4.1). State the subject assertion in ordinary C.2.1 form. Name the subject or claim, identify the relation function and the ClaimGraph that defines or constrains it, and give the polarity and current fact or condition. If two passages appear to set the same rule, compare their contributions (§3.1). Stop there if the assertion answers the question. A maintainer or tool may need a standard record (§3.2). For a question about the premise or criterion actually used, establish the use under §3.5 even if nobody needs a record. For a requested family of bases see §3.6.

**Primary object.** A subject assertion to establish or reuse, optionally represented by one `PatternFrameworkRelationRecord@Context` for a named framework-maintenance use.

The assertion, relation row, pattern description, relation kind or occurrence, framework edition, publication occurrence, form, carrier, access route, source use, Work, evidence, assurance, and currentness result remain distinct.

**Primary reader.** A framework author or maintainer who must state one relation or edition claim now and decide whether a named maintenance use justifies a reusable row. A tool may consume the row. That fact alone does not make the tool an actor in the subject claim represented by the row.

Ordinary authoring stays light. Edition and framework-maintenance consumers can compare relation functions, inspect compatibility and dependency effects, preserve blocked stronger readings, and reopen only affected uses.

**When to stop or use another method.** If a readable subject assertion closes the task, use C.2.1 and stop.

Use E.11.PUR for pattern-use recommendations, E.17 and E.24.PUB for publication, C.33 and C.34 for selected-structure capture and preservation, C.35 for exact-result admission to an intended architecture use, and the exact subject pattern for the direct relation.

For direct source reliance or bounded source selection and synthesis, use the source route in E.4.DPF:4. Use G.2 only for a broad, refreshable CG-Frame pack.

E.4.PFR does not define a generic governance relation, pattern owner, mandatory relation-record layer, workflow, runtime route, API call, build dependency, or performed Work.

### E.4.PFR:1 - Problem frame

Pattern frameworks need several relation functions. One pattern may specialize another. A local framework edition may depend on a domain-framework edition or selected Core content in an FPF edition. A publication occurrence may expose a selected set through a carrier. A skill pack or MCP-backed service may provide access to that set. A generated graph may suggest candidates. A quality result may evaluate a pattern version.

Those claims differ in subject, predicate, identity, use, evidence, and change behavior.

### E.4.PFR:1.1 - Problem

Calling two patterns “related” can hide which rule an author would have to revise and whose work would be affected. Two passages can even give identical advice while their authors disagree on which change would put a new rule into effect. Requiring a PFR row for every reference adds work and can encourage readers to mistake a reference for authority.

### E.4.PFR:2 - Forces

| Force | Tension |
| --- | --- |
| Ordinary affordability | A direct assertion should remain one sentence when no maintenance receiver needs a row. |
| Stable maintenance form | Edition-impact, comparison, publication/dependency repair, and refresh may need consistent fields across many assertions. |
| Relation economy | Compact rows help inspection but can hide which ClaimGraph defines or constrains the relation. |
| Dependency pressure | Edition dependency is useful but is not compatibility, specialization, recommendation order, publication grouping, derivation, or evaluation. |
| Compatibility pressure | Framework editions need compatibility, deprecation, supersession, and refresh boundaries without becoming software packages. |
| Actual-use truth | Definition, citation, or adjacency must not be mistaken for formal-premise use or criterion selection. |
| Conflict and replay | A high-cost receiver may need a closed candidate family and pairwise result, while ordinary use should not pay that cost. |
| Generated structure pressure | Search and graph outputs can suggest relations but cannot decide their meaning or admission. |
| Preservation | Source, carrier, publication, access, Work, evidence, assurance, authority, and currentness meanings must survive relation cleanup. |

### E.4.PFR:3 - Solution

Select the lightest form that answers the receiver’s question or supports the next action. Use §3.1 to establish the assertion, §3.5 to identify a premise or criterion actually used, and §3.6 for the specified questions about possible bases.

#### E.4.PFR:3.1 - Lane 1: ordinary subject assertion

Name the subject or claim, identify the relation function and the ClaimGraph that defines or constrains it, and state the assertion’s polarity and the current facts or constituting history.

A pattern identifier, heading, field, file or other carrier may help locate that ClaimGraph. None of these determines who can change the rule.

**When two passages seem to define the same relation**, compare the participants, what makes the relation hold, what counts as the same occurrence and the use at issue. What does each passage settle? Distinguish a description from what it describes, a record format from the claim it carries, and the choice of a method from the result of applying it. For a specialization, identify the inherited rule and the narrower conditions. Follow a quotation to its source.

If both still appear to set the rule for this use, suppose the passages diverge (E.9 §4.1). Under each proposal, which passage would guide a correction to the other? Where could a change to the rule originate? When would it take effect and which cases would a maintainer have to reconsider? If the two claims about what determines the rule cannot both hold, resolve that conflict in the architecture decision. Today's answers can agree while that dispute remains open. Defer only the change that depends on its resolution. If the rules themselves could require incompatible answers in an application, use A.7.2 §4.1.

Use Lane 3 (§3.5) for a claim about actual use of a formal premise or selection of a criterion. A request to establish which bases could suffice (§3.6) can stand on its own. When neither question arises, stop after the subject assertion unless a maintenance task needs a record (§3.2).

Create no PFR row, actual-use predicate assertion, candidate universe, basis analysis, scope/time placeholder, edition pin, witness wrapper, evidence or assurance result, accepted-use record, or relation occurrence merely to make the sentence look complete.

#### E.4.PFR:3.2 - Lane 2: optional relation-specific maintenance row

Choose the smallest stable form the named receiver consumes.

Use `PatternFrameworkRelationRecord` when a cross-relation comparison or maintenance index needs common endpoint, relation-function and use fields.

Use `FrameworkEditionDependencyRecord` when an edition-impact or refresh receiver needs the relied-on content, dependency reason, direction, and refresh fields.

Choose one by default. Either form faithfully represents an already identified assertion and creates no relation.

Choose each view for the task that consumes it. One practitioner may need both views, or different practitioners may need one each. Both cite the same `subjectAssertionRef` and derive their overlapping values from it. Use `genericRelationRecordRef` when the consumer needs to follow the dependency record to the generic row.

Rebuild both views when the assertion changes. Never maintain duplicate facts independently.

```text
PatternFrameworkRelationRecord@Context:
  relationId
  sourceRef
  targetRef
  relationFunction
  governedUse
  subjectAssertionRef?
  relationFunctionClaimRef?
  dependencyOrEditionEffect?
  preservationOrAdmissionRef?
  blockedStrongerReading?
  sourceReturnCondition?
  refreshOrSupersessionCondition?
```

`relationFunctionClaimRef`, when present, resolves the defining or constraining ClaimGraph used by the subject assertion. It is not an owner field, pattern-authority assertion, provenance claim, or actual-use predicate.

`subjectAssertionRef` is present only when the receiver needs stable reference to the C.2.1 assertion that the row represents.

Source and target remain the endpoints for this relation function. Row order creates no direction.

Dependency, specialization, publication, source reuse, quality, access, preservation, admission, and refresh retain their existing semantics. A PFR row translates none into derivation, evaluation, evidence, assurance, permission, authority, Work, or relation occurrence.

Use these companion forms only for their named maintenance receivers:

```text
FrameworkEditionDependencyRecord@Context:
  subjectAssertionRef
  dependencyPredicateClaimRef
  directionConstraintClaimRef
  genericRelationRecordRef?
  dependentEditionRef
  reliedOnEditionRef
  reliedOnContentRefs
  namedUse
  dependencyDirection
  dependencyReason
  refreshConditionRefs
  compatibilityClaimRefs?

FrameworkPackageManifest@Context:
  frameworkEditionRef
  selectedPatternSetResultRef
  relationRecordRefs
  dependencyAndEditionRecordRefs
  editionStatus
  deprecationOrSupersessionRefs?
  sourcePackRefs
  qualityEvidenceRefs
  refreshPlanOrCurrentnessRefs
  firstEntryCarrierRefs
  blockedRuntimeOrBuildReading?
```

`blockedStrongerReading` and `blockedRuntimeOrBuildReading` are optional. Include a rejected reading only when it passes F.19:4.4's independent-ground, plausible-reader and contribution test, and state the smallest clear correction. Leave the field absent when no such correction is needed. A tabular consumer may keep an empty column.

The dependency record mirrors one already stated direct dependency and cites that assertion through `subjectAssertionRef`. It names one dependent edition, one relied-on edition, the exact content from that relied-on edition, the named use, direction, reason, and refresh conditions as one unit.

If one edition has several direct dependencies, write one record per dependency, distinguishing uses and relied-on content for the same edition pair or use a keyed collection of those records. Never pair parallel edition and content lists or read them as a cross-product. A useful aggregate is only a projection over those direct records, not a second maintained truth.

The record contains no compatibility boundary. `compatibilityClaimRefs`, when present, points only to a separately stated pairwise compatibility claim because a named maintenance receiver needs that connection. The reference does not create or complete the compatibility claim.

Populate `genericRelationRecordRef` when a receiving task requires a link from the dependency record to the generic row. When both views exist, derive their overlapping values from `subjectAssertionRef` and refresh them together.

Deprecation and supersession likewise remain separate assertions. A package manifest may index them when its named maintenance use needs those refs.

The manifest is a package-like index for a domain principle framework or local practice framework when authors need one. It indexes whichever generic relation rows or dependency-specific records its named operation consumes. Either list may be empty, and one indexed form never requires its duplicate. When the operation needs both linked views, the manifest may index both without making either a second semantic source.

The form of FPF uses E.4.FPF and its `FPFEditionRebuildabilityRecord`. A manifest entry, relation row, identifier, citation, or file path creates neither the referenced object nor any relation.

#### E.4.PFR:3.3 - Relation functions keep their own semantics

| Relation function | Admissible use | Exact defining or constraining locus |
| --- | --- | --- |
| Pattern-use recommendation | Recommends or sequences a candidate pattern use for a concern. Actual application remains separate. | `E.11.PUR` |
| Specialization | Narrows parent content through exact inherited content plus child delta and stated use boundary. | parent content and `E.8` |
| Framework-architecture answer: initial pattern-relation choices | Asserts each direct relation among selected initial patterns whose truth changes the selected architecture answer or its stated consequences, using the predicate that defines that relation. In the `E.9` DRR, state which relations were selected and why. Add a PFR row only when a named maintenance use needs a stable representation. | the pattern that defines or constrains each asserted relation, `E.9` for the selected answer, and `E.4.PFAD` for its framework-specific profile |
| Publication relation | Makes selected content available through a publication occurrence, form, unit, view, carrier, readme, preface, card, or table of contents. | `E.11`, `E.17`, `E.24.PUB` |
| Access relation | Describes bounded access to selected framework content or guidance through a skill pack, MCP-backed service, retrieval route, or assistant integration. | `E.24.PUB` for the exact availability claim, `E.11` for entry and `E.17` for what the presentation carries. Use `C.35`, `A.15`, `A.10`, `B.3`, `E.9`, or `G.11` only when their distinct output is current |
| Framework edition dependency | States that one dependent edition's content or result for a named use requires exact content from one relied-on edition. Removing that content or changing it in a way relevant to the use would invalidate the dependent content/result or require that use to be reopened. The dependency assertion makes no compatibility claim. | E.4.PFR:3.4 for the defining predicate, `E.5.3` only for allowed direction and Core acyclicity, and `G.11` only for currentness and refresh |
| Framework edition compatibility | States whether the two editions in the pair support a named overlapping use across a stated difference or interface, with its impact and reopen condition. If the basis is insufficient, make no positive compatibility claim. | C.2.1 assertion identity and E.4.PFR:3.4 |
| Preservation relation | States which parts, relations and constraints in the source the reader can recover from the carrier, edition, profile or projection, and which conclusions that match warrants in each direction for the licensed use. If a step requires approval, can the reader still tell whose approval it requires? | `C.34`, with `C.33` for local carrier loss |
| Generated-result architecture-use admission | States whether an exact generated or discovered result may enter the intended architecture use, with its truthful kind, the organization concerned and the status of the actual or proposed claim, including any unresolved basis, next-use condition, and limit and return. | `C.35` |
| Quality framing, evaluation, or improvement | Frames a question, evaluates FPF/DPF/pattern adequacy, or records repeated improvement. | `E.22`, `E.2.DA`, `E.4.DPF.DA`, `E.21`, `E.23` as selected for the object being framed, evaluated or improved |
| Selected-set result declaration | States the selector-facing result kind, exact scope, selection or inclusion conditions, members, ordering, named use when required, and basis pins. It establishes no availability occurrence. | Use `G.5` for this declaration. If publication is separately current, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the publication occurrence and audience availability. |
| Source or decision reuse | Uses an exact source line, SoTA pack, DRR, selected answer, accepted decision, or evidence/source claim by value for a bounded use. | the exact source contribution and its bounded use; `G.2` when that contribution comes from a SoTA pack; `E.9` for the DRR and selected answer; the exact separate acceptance decision plus its authority relation or local rule for accepted-decision reuse; `A.10` only for an evidence-use claim |
| Direct subject relation | States one exact relation or classification under its defining predicate and current case facts. | the exact subject pattern and C.2.1 assertion identity |

The direct assertions, not a PFAD or PFR row, state the architecture-bearing relation facts. The `E.9` DRR records their selection and rationale. `E.4.PFAD` adds no relation or second decision result.

An optional PFR row may point to the assertion it represents for maintenance, but it neither creates that relation nor becomes a condition for accepting the answer.

There is no `Subject-pattern relation`.

When earlier prose says that one pattern contains the defining content for or governs a value, claim, boundary, relation, record form, or use, recover the subject assertion and identify its relation function. Preserve genuine non-pattern ownership, legal or institutional authority, source attribution, evidence, and other direct relations.

#### E.4.PFR:3.4 - Edition and package discipline

A local practice framework may depend directly on a domain framework, on Core claims in an FPF edition, or on both. A domain framework may depend on Core claims. Identify each supplier for the work that actually uses it.

Identify that FPF edition and its required Core claims separately, as E.4 specifies. E.4.FPF governs the FPF edition.

Core does not depend on domain or local frameworks. Incorporate an accepted transdisciplinary contribution through a deliberate Core amendment whose content no longer depends on those frameworks.

Framework-edition dependency obtains for one dependent edition, one relied-on edition, exact content in the relied-on edition, and one named use only when the dependent edition's current content or result for that use requires the relied-on content. Removing it or changing it in a way relevant to the use would invalidate the dependent content/result or require that use to be reopened.

Name the decision, calculation or other use that requires the supplying claim. In a chain of editions, trace the particular content through each use. If an intermediate edition uses the changed rule only for a different operation, the chain alone gives no reason to revise the final user's operation. If the intermediate result needed by that user relies on the rule, check whether the result still serves that use. Honor any separate commitment to check a new edition when adopting it.

Several grounds may support the same decision. Establish which grounds must hold together and which can each support the decision on their own. If either of two accepted routes suffices, losing one leaves the result available through the other. Losing both reopens it. If the user has to justify the decision again, what could they tell in time about which route survived? If they cannot tell, can they still justify the decision by covering both cases? Trace any premise they share. When planning a revision, take each way the decision can still be justified and ask what the proposed changes would take away from it. If the changes together remove a required ground from every way, look for a further basis or reopen the decision. Find these ways from the reasoning itself. Neither of two interchangeable suppliers need appear as individually indispensable in the dependency records. A proposed substitute becomes a ground for the decision once it is qualified for this use and in effect. A separate promise of conformance to a named edition still requires checking that edition.

> `Domain@D` uses selected Core relation semantics in `FPF@C` as required constraints on framework review. Without those semantics, or after a relevant change to them, the affected review guidance cannot remain current without recheck. `Domain@D` therefore depends on `FPF@C` for that content and use. The edition labels are illustrative. An actual assertion identifies the claims used, as in §4.2.

E.5.3 tests the permitted direction and acyclicity of the identified imports. G.11 governs the edition pin, currentness and refresh condition. A permitted direction, joint publication or a shared use of two editions is insufficient to establish a dependency.

Compatibility answers whether the two editions in the pair can support an overlapping use despite a stated difference or interface. Trace the operation for which compatibility matters. Are the editions to be used together or is one to replace the other? In the latter case, try the same job with each, keeping the required result fixed. What does each supply, require or permit at their point of contact? Vary what the difference leaves open. For joint use, trace what each edition supplies to the operation that uses both. Check whether the meanings, timing and limits of use there allow the practitioner to use both contributions together. For replacement, compare what the practitioner can still do or justify with each edition. Can they obtain the intended result throughout the claimed range while keeping any agreements that apply? To refute a guarantee try a permitted case where they cannot. State the compatibility claim separately and only when current:

> `Domain@D` and `FPF@C` are compatible for framework review across relation-semantics interface I. Difference X changes no admitted review operation within boundary B; reopen when I, X, B, or either edition changes.

If that basis is insufficient, state the unresolved pair, overlap, or impact and make no positive compatibility claim. A dependency record may cite the independently stated compatibility claim only when a named maintenance consumer needs the link.

Both claims may obtain for the same pair. Neither is shorthand for the other. Deprecation and supersession are also separate claims and are indexed only when current.

Do not import binary compatibility, runtime import, build, module-call, API permission, or performed-work semantics. An edition label alone establishes no dependency, compatibility, deprecation, supersession, or refresh result.

Keep these neighboring objects distinct:

- a selected pattern-set result and its stable public identity when one is needed;
- a publication occurrence and an access carrier;
- a relation row, a dependency pin, and an edition status;
- a source-pack pin, a quality result, a refresh plan, and a first-entry carrier.

They are not members of one type. Listing an access means—for example, a skill package, MCP endpoint, API route, or assistant integration—records only the exact access claim that obtains. It creates no framework dependency, method order, tool permission, or authority.

Use G.5 for selector-facing set-result declaration, E.17 for a source-backed publication face and return to source, E.24.PUB for the publication occurrence and audience availability, G.11 for currentness, and C.33 or C.34 when a carrier is used as architecture or preservation evidence.

#### E.4.PFR:3.5 - Lane 3: exact actual rule-content use

Use `derivedUsingRuleContent(dependentContent, baseContent)` only when one identified derivation claim used the exact nonempty base subgraph as a formal premise under a declared inference rule or application to produce the exact dependent ClaimGraph.

Use `evaluatedAgainstRuleContent(dependentContent, baseContent)` only when one identified criterion-selection claim selected the exact base for one bounded evaluation claim concerning that dependent ClaimGraph.

`RuleContentBasisFindingDefinition@R7` declares both predicates. Definition, constraint, applicability, consultation, influence, source use, evidence, evaluation Work, result, sufficiency, assurance, reliance, permission, and publication are independent.

For a derivation, find the inference and the premises it used. For an evaluation, find which criterion was selected in the assessment or the record governing it (A.6.0 §4.6a). A different criterion may have given the same result. If the evidence leaves actual use open, say so. Each positive or negative actual-use assertion is an ordinary C.2.1 episteme. It names exact subject `S`, dependent graph `U`, base subgraph `B`, mode, exact derivation or evaluation-and-selection claim identity, bounded receiving use, effective scheme, and only independently current scope, time, interpretation, source, or witness qualifications.

A same-scheme use invents no Bridge. The serialized form is a representation, not a relation occurrence or new kind.

#### E.4.PFR:3.6 - Optional high-cost basis analysis

Open a basis analysis only for a named automated candidate comparison, reproducible cross-edition replay, same-subject conflict whose resolution can change the cell disposition, named receiver action, requested family or grounds, or bounded reliance/assurance receiver.

One analysis is one C.2.1 episteme identified by `<AnalysisClaimGraph, BasisAnalysisQuestion@QGroup, effective ReferenceScheme>`.

The question includes every independently current discriminator: `S`, `U`, derive/evaluate mode, bounded receiving use, the identities of the actual-use claims, the effective scheme, optional exact ClaimScope, and the exact temporal-policy branch. Include the receiving edition whenever changing it can change candidate applicability, cell disposition, receiver’s action, requested family or grounds.

The analysis ClaimGraph carries a finite candidate universe for the requested result. If you must find candidates, start with a rule that could yield the conclusion or a criterion that could decide the evaluation. Work back to its premises and look for those claims in the permitted sources. Try other applicable rules and combinations. When the task calls for all candidates, account also for sufficient extensions within the declared range (§4.5). Keep bases that matter individually or jointly to the disposition, action or requested family and its grounds. Check proposed exclusions together. It carries a closure claim only when the enumeration rule, source boundary, completeness evidence, qualification window, and exclusion argument are exact.

Each candidate is a finite nonempty set of semantic-base subgraphs used conjunctively. Each `CandidateEvaluation` keeps exactness, applicability, acceptance, witness, sufficiency and minimality independent, with supporting claim refs and a reconsideration condition for every unresolved or negative axis.

Establishment follows `RuleContentBasisFamilyAlgebra@R8` in A.6.0 §4.6b. Exactness, applicability and sufficiency are required. Acceptance and witness are required only by the receiving contract. The candidate is established when all required axes are true. Any false required axis defeats it even if another is unknown. If no required axis is false and at least one is unknown, establishment is unresolved.

Optional minimality is a separate answer and never filters a sufficient candidate. Duplicate graphs under one scheme collapse to one semantic atom while retaining source qualifications. Independently sufficient bases remain separate alternatives; jointly necessary bases remain one conjunctive alternative.

Derive-mode sufficiency requires derivation of the exact proposition under the named inference rules without undeclared premises. Evaluate-mode sufficiency requires the criteria and facts needed to obtain the bounded result under the named evaluation rule, including a negative result.

These candidate tests establish neither R7 actual-premise use nor actual criterion selection. A minimal-family request adds a separately qualified minimality answer.

Compatibility is pairwise, not a candidate property. Every overlapping established pair whose resolution can change the cell disposition or the required family, its use or the grounds for either receives an exact result naming both alternatives, overlap, supporting claims, and, when conflicting, incompatible consequences. Open the bounded E.9 question for a conflict and record the decision when made.

Candidate axes, pairs, conflicts, and receiving-edition distinctions enter the analysis only under that same effect test.

The temporal partition is maximal and non-overlapping under the selected policy and this candidate set. A no-time-dependence policy yields one atemporal cell. Changes to scope, temporal policy, candidate inclusion, or applicability reopen only the assertions and cells whose disposition, use, requested family or grounds can change.

**Where can the answer change?** For finitely many changes, mark the start and end of the period in question and every time a relevant condition, basis or rule takes effect, changes or expires. Examine each intervening period and the boundary instants themselves. An ending and a beginning at the same time can leave a gap or an overlap there. Join adjacent pieces wherever the same applicability, grounds and required answers hold throughout and the policy permits it. If a condition can vary within a piece, establish the result across that variation or refine the division. A reading at a single instant settles only what it represents.

Apply conflict precedence, then exactly one disposition in each cell:

| Disposition | Truth condition |
| --- | --- |
| `established-conflict` | The established family is nonempty and a required pair has established incompatible consequences. |
| `established-with-open-candidates` | The family is nonempty and no conflict is established. At least one of these conditions holds: the universe is open, a candidate establishment is unresolved, or a required pair is unresolved. |
| `established-compatible` | The family is nonempty, the universe is closed, every candidate establishment is settled, and all required pairs are compatible. |
| `open-no-established` | The family is empty, and either the universe is open or at least one candidate establishment is unresolved. |
| `closed-insufficient` | The family is empty, the universe is closed/nonempty, and every candidate decisively fails. |
| `missing-candidates` | The universe is closed/empty and a supported absent-needed-content claim names the exact needed content, subject/use, search boundary and reconsideration condition. |
| `closed-empty-unresolved-need` | The universe is closed/empty without that supported needed-content claim. |

An unknown axis on a defeated candidate does not make establishment unresolved. Unknown optional minimality does not open the family disposition.

The compatibility conclusion concerns the required pairs. A further claim that three or more conditions can hold in one realization needs grounds for the joint realization. With no required pair, all required pairs are compatible by vacuous truth. The closed-empty branches differ in the supported need claim, not in how many candidates were found.

The basis answer is non-permissive. A downstream A.10 bounded-reliance claim or B.3 assurance result cites the exact analysis edition or cell-answer subgraph and supplies the evidence, attempted use and disposition required by its own rule. Include currentness and any live rival when they change that use or conclusion.

Neither the bounded-reliance claim nor the assurance result grants permission, gate passage, decision, Work, actual use, publication, or authority. When a reverse consumer lookup is needed, derive it without inserting it into the upstream ClaimGraph.

#### E.4.PFR:3.7 - Bootstrap and stopping rule

A direct C.2.1 assertion always precedes optional PFR representation. The selected generic row or dependency-specific record cites the assertion and its exact defining or constraining ClaimGraph only when the named maintenance receiver needs that form.

Neither representation can provide circular evidence for its own semantics.

After each assertion, check whether the question is answered, including any separate inquiry under §§3.5–3.6. Stop once it is answered and no further form is needed for the named use. At a stop there is no pattern for the next question. When reconsideration is needed, state the condition or question and name a candidate pattern whose entry accepts it. Do not model the pattern as receiver or destination.

### E.4.PFR:4 - Archetypal Grounding

#### E.4.PFR:4.1 - Ordinary subject assertion without PFR

For example, suppose that `selectedConstituentRef` at a CGUS locus points to `result-42`. Check the locator, the membership of that result in the selected structure and its use at this locus under A.22.CGUS §4.2. To check whether it qualifies as a `ChoiceResult`, use C.11 §§4.2.3–4.2.5. Suppose a buyer asked for all nondominated offers, those for which no other offer is at least as good on every criterion and better on at least one. The chooser recorded `choose now` and explained, under the stated comparison rule, why exactly two offers qualify. One reference can point to the result of that comparison with both offers retained.

Correcting a misplaced reference leaves the comparison rule intact. Both judgements about `result-42` can stand as ordinary assertions. No owner field, PFR row, formal derivation claim or basis analysis is needed.

If a later Core relation-function maintenance replay must enumerate every CGUS position whose constituent-kind assertion cites a defining ClaimGraph, add one compact row for this position with the governed use, subject assertion ref, and exact C.11 definition ClaimGraph ref. The named replay receiver needs a PFR row. The importance of the relation alone does not require one.

**Example of a conflict about revision.** Consider a shortlist based on price and delivery. Suppose two teams each propose their own pattern as the sole place to define which offers to remove. Both would remove an offer if another costs no more, arrives no later and improves on at least one of those terms. Of two offers at the same price with delivery in two and three days respectively, buyers would retain only the two-day offer. Suppose only the first definition is amended to require improvement on both. For those same offers, buyers following the first proposal would now keep both. Those following the second would still keep only the two-day offer. The proposals already disagree on the effect of that single amendment.

**Example with joint publication.** Suppose the rule takes effect only when the teams publish both passages together. One draft requires improvement on both terms. The other requires improvement on at least one with no loss on the other. The first team says to correct the second from the first. The second says to correct the first from the second. The editors face a conflict even while every buyer continues to use the previous edition.

**Resolving the conflict.** Suppose the teams agree to define the rule in the first passage, use the second as an illustration and approve each revision jointly. Before joint publication, bring the illustration into line with the agreed definition. When the amendment takes effect, reconsider any shortlist that must meet the revised rule. A comparison made under a specified earlier edition can remain correct for that edition.

#### E.4.PFR:4.2 - Framework edition dependency

Start with the readable dependency assertion. The edition labels below are illustrative. `FPF@C1` contains the cited Core claims:

> `CodexProcessFramework@L1` depends on `FPF@C1` for local process authoring: its revision guidance applies E.8:4.1.2, item 6, which requires repair of stale direct consumers in the same authoring increment; its evaluation guidance applies E.21:4.3's rule for an adjacent-value rationale in each coordinate result. Removing or materially changing either claim reopens the corresponding local guidance. Changing the selected FPF edition also requires checking these dependencies.

A local review manual uses the evaluation guidance to judge scores. If the direct-consumer repair rule changes, revisit the local revision guidance. The manual's score judgement can still use the adjacent-value rule if its grounds hold. If that rule changes, trace the change through the local evaluation guidance to the manual. Adopting a different pinned Core edition still calls for the edition checks specified above.

Suppose the manual accepts either a signed assessment under the named edition or an independently validated repeat assessment on the same scale. Either can support the score decision while it remains valid. Withdrawal of the signed assessment matters immediately if the repeat is only planned. If both assessments use the same faulty scale, agreement between them cannot rescue the score. A request specifically for the signed assessment under that edition still needs the signed assessment.

Choose the representation from the receiver's job. A cross-relation comparison may use one generic PFR row. An edition-impact or refresh receiver may use one dependency-specific record. This receiver needs the relied-on content and refresh fields, so it uses only the dependency record:

```text
FrameworkEditionDependencyRecord@CodexProcessFramework:
  subjectAssertionRef: CodexProcessFramework-CoreDependencyAssertion
  dependencyPredicateClaimRef: E.4.PFR:3.4-framework-edition-dependency-predicate
  directionConstraintClaimRef: E.5.3-local-to-Core-direction-and-Core-acyclicity
  dependentEditionRef: CodexProcessFramework@L1
  reliedOnEditionRef: FPF@C1
  reliedOnContentRefs: ["FPF@C1 E.8:4.1.2 item 6", "FPF@C1 E.21:4.3 adjacent-value rationale rule"]
  namedUse: local_process_authoring
  dependencyDirection: CodexProcessFramework@L1 -> FPF@C1
  dependencyReason: the selected Core rules are required constraints on the affected local guidance; removing or relevantly changing them invalidates or reopens that guidance
  refreshConditionRefs: [FPF_edition_change_or_material_change_to_either_relied_on_claim_as_stated_above]
```

When a cross-relation task needs the generic view as well, add one `PatternFrameworkRelationRecord` and give both forms the same `subjectAssertionRef`. The two tasks may have different recipients. Set `genericRelationRecordRef` if the dependency task must follow the link to the generic row.

In the generic row, `relationFunctionClaimRef` points to the E.4.PFR:3.4 dependency predicate, `dependencyOrEditionEffect` states the E.5.3-constrained direction, and `refreshOrSupersessionCondition` cites the G.11 refresh condition.

Derive the two records’ shared endpoints, use, direction/effect, and refresh condition from the subject assertion. A change to that assertion refreshes both views together. Neither carries an independently maintained copy of the dependency fact.

If this same pair also has a supported compatibility result for an overlapping use, state that C.2.1 assertion separately. Add its ref to `compatibilityClaimRefs` only when the named edition-impact receiver must traverse from this dependency record to that claim.

The dependency record proves neither dependency nor compatibility, and E.5.3 does not own either edition.

#### E.4.PFR:4.3 - Source and decision reuse

Suppose a maintainer needs to find the nutrient-monitoring guidance to reconsider after a source-pack selection changes. The following row indexes its bounded source use for that maintenance task:

```text
PatternFrameworkRelationRecord@HydroponicCucumberDomain:
  relationId: PFR-HC-SRC-001
  sourceRef: G2-HC-nutrient-source-pack
  targetRef: HC.NutrientMonitoringPattern@draft
  relationFunction: Source or decision reuse
  governedUse: the solution uses selected source-pack claims by value for nutrient-monitoring guidance
  subjectAssertionRef: HC-NutrientSourceUseAssertion
  relationFunctionClaimRef: exact G.2 bounded source-use ClaimGraph
  preservationOrAdmissionRef: C.33-source-pack-summary-loss-note
  sourceReturnCondition: reconsider when including an omitted rival horticulture tradition could change the selected source answer or bounded nutrient-monitoring use
```

A hydroponic framework may separately carry a dependency on Core content in an FPF edition, publication relation to its all-in-one carrier, access relation to a grower-assistant skill pack, specialization relation for a narrowed authoring pattern, and quality relations for evaluated drafts. Each remains a different assertion and optional row.

#### E.4.PFR:4.4 - Genuine overlap conflict

For the same assessment and value 70, one rule gives a pass from 70 upwards, another only from 80. The automated recipient requires the two bases to be checked for compatibility. Each is exact, accepted, witnessed and independently sufficient for a verdict under its own rule. If the rules apply to different periods there may be no conflict. Where both govern the same verdict within the same scope at the same instant, they yield opposite answers. Lane 1 can state the conflict but cannot give that receiver a stable closed family-plus-pairwise result.

The basis analysis retains both alternatives, records the exact pairwise conflict, returns `established-conflict`, and leaves unrelated work available. It selects no winner, grants no permission, and changes no actual-use fact.

#### E.4.PFR:4.5 - Establishment, minimality and a total answer

Can the advertised premises yield the requested conclusion, and would a smaller set also suffice? Consider two independent propositions p and q in ordinary propositional logic, with no further assumption fixing p. Both `{p}` and `{p,q}` yield p by using the premise p directly. Both bases can be established when the other conditions their use requires are met. Remove p: q could be true while p is false, and with no premises p could also be false. Thus `{p}` is inclusion-minimal, while `{p,q}` contains a sufficient proper subset. If the receiver requires a minimal family and that additional search is incomplete, the minimal-family answer stays qualified while establishment of these two bases survives.

| Bounded cell case | Exactly one disposition and retained distinction |
| --- | --- |
| Closed universe {{p},{p,q}}, required axes true, both yield p and their required pair is compatible | `established-compatible`; removing either base can leave that disposition intact. Removing both loses it. Removing either changes the reported family. |
| Closed universe with one otherwise sufficient candidate and an unknown witness required by this receiver | `open-no-established`; the missing witness leaves the conjunction unresolved. |
| Closed universe with one candidate whose exactness is false and required witness unknown | `closed-insufficient`. False exactness defeats the candidate. |
| One established candidate in an open universe | `established-with-open-candidates`; retain the candidate while admitting further alternatives may matter. |
| Two independently sufficient, established bases with known incompatible consequences for the same overlapping use | `established-conflict`, even if another candidate is unresolved; neither established basis is deleted. |
| Closed empty universe and an exact supported absent-needed-content claim | `missing-candidates`. |
| Closed empty universe with no supported claim that content is needed | `closed-empty-unresolved-need`. |

In evaluate mode, criterion “value ≥ 80” and an applicable exact value 70 suffice to obtain `fail` under that evaluation rule. With the other required axes true, the candidate is established even though the evaluated object fails.

The criterion/value set's sufficiency says nothing about whether a particular evaluation selected and used it. Lane 3's actual-use predicates need their own facts.

### E.4.PFR:5 - Bias-Annotation

**Scope.** The assertion-first discipline is **Universal within this pattern's subject**: every claimed relation starts as a readable assertion with its subject, relation function, basis, polarity, and current facts.

The reusable row, dependency record, package manifest, and high-cost basis analysis are **limited** tools for a named framework-maintenance use whose next action needs them. None is a prerequisite for ordinary relation prose.

| Lens | Boundary |
| --- | --- |
| **Gov** | A row or analysis grants no authority, acceptance, permission, or reliance. |
| **Arch** | Assertions, relations, records, editions, publications, carriers, and access routes stay distinct. |
| **Epist** (Epistemological and Ontological) | A representation cites an assertion but neither creates the relation nor proves more than its bounded basis. |
| **Prag** | Stop after the direct assertion unless a named next action needs more structure. Keep high-cost analysis exceptional. |
| **Did** | Lead with the readable assertion and introduce optional machinery only through a concrete receiving use. |

The first drift is reading too much into relation words. Terms such as *depends*, *uses*, *supports*, *governs*, or *profiles* are treated as if they settled relation function. Recover the assertion about the subject and the relation it states. Use F.19:4.4 to decide whether a stronger reading needs an explicit correction.

The second drift is to require a standardized row before an assertion can count. Keep the direct assertion as default and demand a named receiver for every row.

The third drift is treating a framework edition like a software package. Compatibility, endpoints, and access carriers are useful, but framework relations are not build imports, module calls, APIs, runtime routes, permissions, or performed Work.

The fourth drift is to mistake definition, citation, evidence, or later sufficiency for actual formal-premise use or criterion selection and to give every actual-use claim a complete analysis. Keep actual use exact and open analysis only for its high-cost receiver.

### E.4.PFR:6 - Conformance Checklist

| Check | Passing condition |
| --- | --- |
| CC-PFR.1 Assertion first | Every load-bearing claim has an exact subject, relation function, defining or constraining ClaimGraph, polarity, and current basis. Where two passages appear to set one rule, their respective effects on a revision are clear or the disputed choice is identified. A PFR row is optional. |
| CC-PFR.2 Named row receiver | Every row names a framework-maintenance, impact, comparison, repair, or refresh use that changes action. Otherwise delete the row and retain the assertion. The optional blocked-reading fields follow §3.2. |
| CC-PFR.2a Smallest receiver form | A cross-relation consumer uses the generic PFR row. A dependency-impact or refresh consumer uses the dependency-specific record. Provide each view its task requires. When both are used, even by different recipients, derive shared values from the same assertion and refresh them together. Link them where the receiving task uses that link. |
| CC-PFR.3 No owner field | No generic subject-pattern relation, owner field, pattern agency, authority, receiver, or destination is asserted. |
| CC-PFR.4 Function before label | Relation function is selected by what the claim does, not by word similarity, adjacency, table position, or graph direction. |
| CC-PFR.5 Dependency separated | Framework-edition dependency remains separate from compatibility, specialization, publication, recommendation, preservation, derivation, and evaluation. |
| CC-PFR.5a One direct dependency per record | Each `FrameworkEditionDependencyRecord` names one dependent edition, one relied-on edition, and that dependency's content refs, use, direction, reason, and refresh conditions together. Several dependencies use separate or keyed records. Any aggregate is a derived projection, never parallel lists or a second maintained truth. |
| CC-PFR.5b Dependency predicate recoverable | Each positive dependency assertion names the dependent edition, relied-on edition, exact relied-on content, named use, and the case fact that makes the content required. Removing the relied-on content or changing it in a way relevant to the use invalidates the dependent content/result or reopens the use. The assertion and any record cite the E.4.PFR:3.4 predicate. |
| CC-PFR.6 Stable direction | E.5.3 constrains allowed dependency direction and Core acyclicity only after dependency is identified. It cannot establish the relation. G.11 supplies currentness and refresh only. |
| CC-PFR.7 Compatibility independent | A positive compatibility claim names both editions in the pair, overlapping use, difference or interface, impact, and reopen condition. Insufficient basis yields no positive compatibility claim. |
| CC-PFR.7a Optional link only | A dependency record cites `compatibilityClaimRefs` only for a named maintenance consumer and only after the pairwise compatibility assertion exists independently. The reference creates neither claim. |
| CC-PFR.8 Carrier meanings preserved | Publication, access, preservation, admission, source, Work/tool, evidence, assurance, and currentness claims keep their exact patterns and identities. |
| CC-PFR.9 Actual-use truth | `derivedUsingRuleContent` or `evaluatedAgainstRuleContent` cites the exact actual-use claim and satisfies its truth condition. |
| CC-PFR.10 Analysis threshold | Candidate-family analysis exists only for a use specified in §3.6, such as a named comparison, replay, consequential conflict, requested family or grounds, or bounded reliance or assurance and includes only candidates, axes, pairs, conflicts, and receiving-edition distinctions that matter individually or jointly to the requested disposition, family, grounds or use. |
| CC-PFR.11 Analysis closure | The candidate universe, contract-required axes, candidate establishment results, required pairwise results, temporal cells and established family determine exactly one §3.6 disposition. Any false required axis defeats a candidate despite other unknowns. Optional minimality remains separate. Recompute the affected results together for changes to those answers (§3.6), using the exact RuleContentBasisFamilyAlgebra declaration edition. |
| CC-PFR.12 Non-permissive boundary | A basis answer supplies no authority, permission, gate passage, Work, actual use, evidence, assurance, or reliance by implication. |

### E.4.PFR:7 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair |
| --- | --- | --- |
| Related-pattern flattening | A relation list hides subject, function or predicate. | Recover the subject assertion and its predicate first. Add a relation-specific row only for a named PFR receiver. |
| Mandatory row for every relation | Representation burden becomes an ontology and ordinary authoring becomes record-first. | Use Lane 1. Open Lane 2 only above its receiver threshold. |
| Pattern owner or governor | A pattern locator becomes a semantic owner, authority, or relation participant. | Cite the ClaimGraph that defines or constrains the relation and state the subject assertion. |
| Dependency as specialization | Edition reliance is read as child-pattern inheritance. | Use the exact dependency assertion. Add a dependency-specific record only when a named dependency-impact or refresh receiver needs it, and state specialization separately if it also obtains. |
| Compatibility folded into dependency | A dependency sentence or record carries `compatibilityBoundary` and makes one relation stand for two claims. | State dependency and pairwise compatibility separately. Add only an optional ref from the dependency record when a named maintenance consumer needs the link. |
| Compatibility by version label | An edition number is assumed to settle compatibility. | Identify both editions in the pair and inspect the overlapping use, difference or interface, impact, and reopen condition. Otherwise make no positive compatibility claim. |
| Generated graph as authority | A search or graph artifact decides relation meaning. | Apply C.35 when the exact generated or discovered result is to inform architecture work, and test the exact subject predicate independently. |
| Callable route as dependency | A skill, endpoint, or assistant integration is treated as framework dependency, method order, permission, or Work. | State only the exact bounded access relation. Keep runtime/tool/work/currentness claims separate. |
| Source prose as basis truth | "supports" is read as formal-premise use, evidence, or sufficiency. | Separate the source contribution and its bounded use from actual-use predicates, evidence, and candidate evaluation. For a contribution from a SoTA pack, use its G.2 source-use account. |
| Silent conflict winner | One established basis displaces another in the same cell without checking their consequences. | Retain both. For a required overlapping pair, identify what follows from each for the same use. Where the consequences are demonstrably incompatible, return `established-conflict` and open the bounded E.9 question. Otherwise use §3.6, including its provision for unresolved pairs. |
| Analysis as permission | A compatible or established family is treated as authorization or reliance. | Use the separate A.10/B.3 and authority/permission claims required by the attempted use. |

### E.4.PFR:8 - Consequences

**Benefits.** Readable assertions remain cheap. Named maintenance receivers gain stable rows for relation comparison, edition impact, publication/dependency repair, and refresh.

Dependency and pairwise compatibility can change independently and reopen only affected claims. Actual use, candidate bases, conflicts, and downstream reliance become inspectable without adding governance kinds or owner relations.

**Costs.** Any selected generic row or dependency-specific record must resolve an existing assertion and exact ClaimGraph rather than citing a heading. High-cost analysis requires complete candidate and pairwise work. Existing record-first schemas and owner fields need repair.

**Limits.** E.4.PFR neither defines every subject relation nor decides source acceptance, evidence, assurance, permission, actual Work, publication, or currentness. A row cannot repair missing subject semantics. A basis analysis cannot manufacture a candidate, actual-use claim, or authority result.

### E.4.PFR:9 - Rationale

Descriptions of FPF pattern ecosystems state predicates, constraints, dependencies, publication and access arrangements, quality relations, and source uses. The patterns do not act on one another. A sequence of pattern descriptions may describe a method or constrain a separately admitted transformation-flow structure, but displayed order alone performs no Work and admits no Transformation or flow.

The assertion-first rule follows C.2.1 identity and A.22.CGUS declarativity. It avoids building a second ontology of pattern ownership while retaining exact relations already supplied by the Core. The PFR row is a projection for its named maintenance use. The subject assertion and defining or constraining ClaimGraph supply its semantics.

The three-lane split also controls cost. Use Lane 1 whenever it closes the task. Lane 2 adds standardized form only for a consumer. Lane 3 separates actual-use truth from optional basis analysis and keeps its output non-permissive.

### E.4.PFR:10 - SoTA-Echoing

| Source and status | Useful pressure | FPF mutation and boundary |
| --- | --- | --- |
| Dyad changelog, Components, and Analyses documentation, moving `/stable/` pages observed with release 3.2.0 dated 2026-07-08 | Current implementation comparator: reusable component declarations and connections remain distinct from analyses, solution objects, and generated artifacts. | Use the separation to stress declaration, actual use, analysis, and carrier boundaries. The moving pages are neither edition-pinned source nor FPF ontology; no Dyad object or dependency enters FPF. |
| Semantic Versioning 2.0.0 and Chen et al., *Breaking Changes in Software Ecosystems: A Systematic Literature Review* (2026) | Compatibility requires explicit boundaries and impact inspection rather than labels alone. | Adapt compatibility, deprecation, supersession, and impact discipline to framework editions. Reject binary/build dependency semantics. |
| Nazar, *Software Product Line Engineering: Adoption, Tooling and AI Era Challenges* (2026) | Related product families need core assets, variability, and evolution discipline. | Adapt stable-Core and variation reasoning to FPF/domain/local framework editions without making them software product lines. |
| Riehle, Harutyunyan, and Barcomb, *Pattern Discovery and Validation Using Scientific Research Methods* (2021) | Mined or proposed patterns require validation before reuse. | Generated or discovered results proposed for architecture use remain candidates under C.35. Exact subject assertions and source-use decisions remain separate. |
| ISO/IEC/IEEE 42010:2022 | This architecture-description standard distinguishes architecture, description, viewpoints, and views. | Use only for the C.30.AD architecture-description boundary. General entity/description and structure/description separation already comes from C.2.1, E.10.D2, A.22, and A.22.CGUS. ISO 42010 does not found a parallel description ontology. |

### E.4.PFR:11 - Relations

- **Builds on:** C.2.1 for subject-assertion and analysis-episteme identity, A.6.P and A.6.RCD for exact relation recovery and reusable predicate definition, A.6.0 for `RuleContentBasisFindingDefinition@R7`, A.6.5 for the boundary that keeps predicate parameters outside SlotSpec, and A.6.6 for claim-scoped basedness. This pattern's §3.4 defines framework-edition dependency. E.5.3 constrains only its allowed direction and Core acyclicity.
- **Coordinates with:** E.4 for framework-family architecture, G.5 for `JointUseSet` and other selected-set results without importing their membership into edition relations, E.4.FPF for FPF form and carriers, E.9 with the E.4.PFAD profile for a framework-architecture answer, C.32.PAD only for an exact project architecture decision, E.11.PUR for recommendation, E.11 for discovery, E.17 for a source-backed publication face and return to source, E.24.PUB for the publication occurrence, form, carrier, audience, bounded use, and availability, and F.18 for names after the value is settled.
- **Coordinates with:** G.11 for edition pins, currentness, and refresh after a dependency is established, never for the dependency predicate. Use E.22, E.2.DA, E.4.DPF.DA, E.21, and E.23 for quality framing, evaluation, and improvement. Use F.1 or F.0.2 for source selection or comparison, G.2 for a broad refreshable pack feeding G.3–G.5, E.9 for DRR and selected-answer reuse, and the exact separate acceptance decision and its authority relation or local rule for accepted-decision reuse. Use A.10 and B.3 for downstream evidence, reliance, and assurance, C.33 and C.34 for selected-structure capture and preservation, and C.35 for exact-result admission to an intended architecture use.
- **Does not replace:** any direct subject pattern, C.2.1 assertion, publication or source decision, evidence or assurance result, authority or permission claim, Work, Method, Transformation, transformation-flow structure, or registered edition.

### E.4.PFR:End
