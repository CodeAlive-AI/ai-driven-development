## C.32.ADR - Architecture Decision Record Projection

> **Type:** Architecture publication pattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.ADR:1 - Problem frame

Use this pattern to publish a project architecture proposal for discussion or to tell readers which project architecture decision is in force and, where needed, how to act on it. A team can use an ADR, a decision memo, a trade-study record or a certification rationale. For a decision in force, identify the `ArchitectureDecisionRelation@Project` or the equivalent decision under the project’s governing practice.

Primary working reader: an architect or architecture-responsible practitioner preparing a decision record for developers, reviewers, maintainers, operators, certifiers, or future architects.

Typical entry phrases:

```text
"The project decision is made; now we need an ADR that future developers can use."
"The record must show options, decision, rationale, consequences, and confirmation without becoming the decision itself."
"This is not a software project; can a trade-study memo play the ADR role?"
"The ADR package must link to architecture views without duplicating the whole architecture description."
"A future team must know when this decision is superseded or violated."
```

**First use.** Take one question the intended reader must settle. Trace the relevant terms and any exceptions to the proposal or effective decision. Show when they apply, why and where to check its scope after a revision (for the seller’s commitment and the developers’ choices, see [C.32.PAD §5](92-c-32-pad---project-architecture-decision-after-candidate-syn.md#c32pad5---archetypal-grounding)). Link to the alternatives, consequences, work split, instructions and checks those readers need. For a decision in force, identify the governing act and any successor.

The primary `EntityOfConcern` is `ArchitectureDecisionRecordProjection@Project`: the way you select and present material from `ArchitectureDecisionDescription@Project` in a record or package for particular readers. Here “projection” concerns what they can use from that account. Select this pattern only when the work is to publish or package that decision description for a declared reader use; generic ADR advice that cannot be mapped to decision-section functions stays outside C.32.ADR.

`ArchitectureDecisionRecordProjection@Project` is not a new `U.*` kind and not a new root publication ontology. It publishes a project decision description for the declared reader use. Use `E.24.PUB` for actual publication and `E.17` when a source-backed face and source return are needed; use `C.32.PAD` for the decision relation.

A project can publish a record-shaped text that hides the actual architecture decision, or copy architecture descriptions, diagrams, and method material into a record without telling the reader what decision was made and what work must change.

A decision record can be small, readable, updateable, and tied to candidate synthesis, selected structures, architecture characteristics, method-use instructions, work split, confirmation evals, and source-return.

Start with the proposal readers are to discuss or the decision they can act on. Establish its status and choose the content readers need to examine, use or reopen it. For an effective decision, make the PAD decision relation recoverable.

Readers of a proposal should be able to identify the open question and their part in resolving it. A notice of adoption can identify the effective decision and its scope. To act on or reconsider the decision, readers may also need its grounds and consequences, what changes in their work, how to check the implementation and when to reopen the choice.

Use `C.32.PAD` when the decision content needs development; drafting its record can support that work without a second artifact. Keep an unresolved proposal visibly proposed. Use the subject pattern when the current question is architecture-description adequacy, a general MVPK face, evidence, assurance, gate passage, local choice, performed work or pattern authoring. Use the pattern for the next question named in `Relations`.

The first useful output is the readable decision record. `ArchitectureDecisionRecordProjection@Project` can organize its content when a structured account is useful; include the fields needed by the declared use:

```text
ArchitectureDecisionRecordProjection@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureDecisionRecordProjectUseRelationRef?: U.RelationRef governed by the exact record-use, publication-use, or work-use pattern
  projectionId:
  architectureDecisionRelationRef?: identify the effective decision here or by value when reporting that it was made
  architectureDecisionDescriptionRef: the recoverable content and its status, including a proposal when that is what is published
  publicationCarrierRef:
  publicationScopeRef:
  intendedReaderRefs:
  status:
  sectionFunctionRows:
    - sectionFunction:
      sectionHeadingOrCarrierSlot:
      sourceDecisionSlotRefs:
      requiredReaderUse:
      omittedByDesign?
      sourceReturnCondition?
  architectureDescriptionRefs:
  methodAndWorkRefs:
  confirmationOrEvalRefs:
  supersedesRecordRefs?
  supersededByRecordRef?
  updateOrReopenCondition:
  publicationUseRefs?
```

Here `@Project` is a compatibility and retrieval cue only. It does not make the projection a project, project work, or the architecture decision relation. When this record projection is local to one project, `projectWorkOccurrenceRef` identifies the exact composite `U.Work`, while `architectureDecisionRecordProjectUseRelationRef` identifies the direct relation by which the record is published for, relied on by, or otherwise used in that work under the corresponding subject pattern. The decision relation, its description, the publication projection, any publication occurrence, and the composite project work remain separately identifiable.

### C.32.ADR:2 - Problem

ADR practice is useful because it makes architectural decisions small enough to read and update. It is also easy to misuse. A record can become a substitute for the decision relation, a loose essay about architecture, a copied architecture description, or a method prescription with no recoverable target structure.

C.32.ADR treats ADR as a publication projection. The project decision relation belongs to `C.32.PAD`. The architecture description belongs to `C.30.AD` and related view patterns. The method description or pattern-use recommendation belongs to `A.15`, `E.8`, and `E.11.PUR` when those claims are live. The ADR-like record publishes a decision description for a declared reader and use.

For a principle framework, use C.32.ADR only in the exceptional case where the accepted framework-architecture answer is also a project architecture decision with the `ArchitectureDecisionRelation@Project` and `ArchitectureDecisionDescription@Project` required by this pattern. Its prior basis may then cite the accepted answer and the exact `E.9` DRR that records it. Apply the governing terms to establish whether the authorized selection also gave the answer effect or a further decision was required. `E.4.PFAD` profiles the framework-specific content. An ADR-like publication may project the question, selected answer, alternatives, rationale, consequences, status, links, and supersession conditions for declared readers. That projection remains separate from the answer, its acceptance, the DRR, framework realization, pattern quality, and publication adequacy. When the principle-framework answer is not a project architecture decision, publish the selected decision episteme or reader-specific projection through `E.24.PUB`, with `E.17` when its face/source-return conditions apply; do not use C.32.ADR.

Which questions must this publication answer for its readers? Start with one task a reader needs to perform. From the headings try to locate what the reader needs for that task, even if it is just the status and scope of a decision. Repeat for the other intended uses. Where a reader needs to check an implementation or reconsider the decision, follow the record through to the required evidence, conditions for revision and source of authority.

Engineering trade studies, safety-certification rationales, design review memos, BIM decision logs and method-governance records can each carry a proposal or an effective decision. Identify what the intended reader can review, authorize or act on and what gives the document that effect. Choose the sections that supply the grounds for that use.

### C.32.ADR:3 - Forces

| Force | Tension |
|---|---|
| Reader economy | The record should be short enough to use, but not so short that decision content disappears. |
| Section variation | ADR templates and engineering memos differ, while the decision functions must remain recoverable. |
| Publication and decision separation | The record publishes a description of the decision; it does not become the decision relation. |
| Architecture and method coupling | A record often needs to cite both target structures and required developer methods. |
| Evolution | Readers need to know which decision applies. Those checking it also need to detect violations and know when to seek a change. |
| Cross-domain use | Software ADR practice must generalize to other holon kinds without importing software-only assumptions. |

### C.32.ADR:4 - Solution

Publish the content and status the intended readers need. A consultation draft can give them the proposal to examine. Where the governing rule makes an authorized signature on that document effective, the signed document can also establish the decision, its scope and effective time. Identify the authority, act and applicable rule for that use. Two copies with the same proposed design can therefore warrant different actions. Whether an installation already implements the decision is a further claim about that installation.

Use the following steps for the purposes the record must serve ([§4.1](93-c-32-adr---architecture-decision-record-projection.md#c32adr41---required-section-functions)).

1. Name the publication carrier and intended readers. Use a file or other carrier for the Markdown ADR, decision memo, trade-study record, engineering change note, certification rationale, design-review record, or other decision-description form.
2. For a proposal, identify what readers can discuss and what action could adopt it. For an effective decision, give the decision and its description by reference or by value, with its applicable status. Use C.32.PAD to develop missing decision content.
3. Keep the account as short as the intended use allows. Work back from what readers must be able to establish, do or justify. At each step find the instruction, facts and scope they would need from the record or from sources they can already use. Give them access to any fuller architecture or Method description they need. Try leaving something out. Can they still answer each question with what remains, in time to act? Repeat after each omission ([C.30.ASV §4.3](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv43---small-triage-output)). A record from which nothing more can be dropped may still have a shorter equivalent. If a minimum matters, specify the allowed forms and what counts towards size. For a finite list, try the smaller alternatives, including different combinations of fields and references. To claim a minimum, rule out every smaller way of meeting the same needs under the same access conditions. If you cannot, give the account you have justified and leave the minimum open.
4. Choose headings or carrier positions that make the needed decision functions recoverable. A separate mapping table is useful only when the relationship would otherwise be unclear.
5. For a comparison, record the alternatives actually considered and any [limits on the search](92-c-32-pad---project-architecture-decision-after-candidate-syn.md#c32pad41---decision-readiness) that affect the conclusion. Distinguish a proposal that never reached review from one the reviewers rejected. Date later proposals separately and check the conditions for reopening the decision. If no comparison was needed for an adopted choice, explain what settled it. In a consultation, identify the alternatives still open and what else readers can propose.
6. Carry the outcome that has been reached. A consultation can invite a choice among open options. For an adopted decision, identify the selected architecture option, bounded exception or supersession from PAD.
7. Explain the rationale, consequences and accepted losses the reader needs to understand the decision. Include the trade-offs between architecture characteristics and the limits the design must respect.
8. When the record guides implementation, state what the decision fixes and which choices remain with the developer. Take a proposed local change, or devise one by varying a choice the decision leaves open. Follow its effect on the required result and on anyone who depends on it. Keep the decision fixed and vary the circumstances to which a condition or exception might apply. For each variation, derive which changes are allowed from the decision and again from the record and the rules and facts the developer can use at that point. Check both ways for a prohibition lost or a permission withheld. If two circumstances still look alike but call for different rulings, identify what would distinguish them in time. Make the distinction and any applicable exceptions available before that choice. For one implementation, trace its choices. If developers can vary the implementation, try a different one and show why the grounds suffice throughout the permitted range. Where teams choose independently, [establish compatibility](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) across the choices they may combine, or identify where and when they must agree ([C.32.PAD §4](92-c-32-pad---project-architecture-decision-after-candidate-syn.md#c32pad4---solution)).
9. Carry the confirmation, evaluation or violation-detection conditions needed by the decision's use. If the reader must detect a violation, follow a required effect or action to where a failure or omission could be distinguished from compliance (§8, `NoConfirmationPath`). Identify what the reader would need to inspect there. Use `C.32.ACE` for evaluation framing, `C.16` for measurement, `A.10` for a needed account of the sources and their use that a reviewer must be able to reconstruct, and `B.3`, `A.21` or the governance rule for the respective assurance, gate or authority claim. Preserve the support each claim requires.
10. Carry the applicable publication and source-return boundaries. Use `E.24.PUB` for publication occurrences and audience availability, `E.17` when a source-backed face and source return are needed, and `C.30.AD` for architecture-description claims.
11. State the current status. Identify any superseding decision and the conditions for updating the record that readers need. Preserve the history subject to the applicable archival policy.

#### C.32.ADR:4.1 - Required section functions

Select the following functions by the declared reader use, retaining what is needed to understand, apply, check or reconsider the decision. Explain a consequential omission when the reader could otherwise infer a missing option, instruction or confirmation. The table does not require a heading or an omission statement for every inapplicable function.

| Section function | What the record must let the reader recover |
|---|---|
| Identity and status | Record id, title, status, date or version, relation to superseded or superseding records. |
| Problem frame and decision question | The bounded architecture question, described holon, context, and current reader use. |
| Forces and architecture characteristics | The architecture characteristics, constraints, concerns, and trade-offs that made the decision nontrivial. |
| Candidate options | Candidate options, rejected options, bounded exception, or stated reason no candidate-set question is live. |
| Decision outcome | The option still under consideration or the option adopted, its affected structures, and what the reader can act on at this status. |
| Rationale | Why this outcome is acceptable now, including accepted losses and protected guardrails. |
| Consequences | Expected effects on structures, methods, teams, costs, risks, evidence, operation, and later change. |
| Method-use instruction | What each team has to make possible or keep working, what it owes other parties, which interactions are ruled out, which interfaces, limits or other results the decision fixes, where teams choose the means and which procedure, if any, is prescribed. For a prescription, name its source, who issued it, who can change it and the work it covers. |
| Work split | Prospective allocation or instruction content through the plan, policy, commitment, permission, decision, responsibility, authority, or other direct relation that states it. If no applicable predicate is admitted, record the missing governor; keep an unresolved application premise distinct. Also show readiness or gate exits and the source-return condition. Professional titles are audience cues, not ownership predicates. |
| Confirmation or eval exit | How the decision can be checked, evaluated, monitored, or found violated. |
| Publication boundary | Links to architecture descriptions, views, evidence, assurance, and source material without making the ADR the source object. |

#### C.32.ADR:4.2 - ADR package use

When readers need navigation among several records, provide a package map or an adequate existing index that identifies active, proposed, superseded and related records. A package map is a publication navigation aid. It does not merge decisions, replace PAD relations, or decide record priority by file order alone.

When one decision changes another, use explicit supersession or amendment links. Do not rewrite history by deleting the old record unless the project has a governed archival policy.

### C.32.ADR:5 - Archetypal Grounding

**Example of recording a choice left to developers.** A team adopts event delivery. The decision fixes how consumers recognize the same event across consumers and retries. Developers choose the local storage layout. To assess another layout, they need to recover which identifier survives a retry, where the rule applies and any exceptions. They can then check whether a change to storage could make a repeated delivery look like a new event. A separately commissioned notice of adoption can be complete once it identifies the effective decision and its scope.

**Manufacturing trade-study record.** A fixture decision is published as a trade-study memo. It names the variants, the products that can share a base and the accepted setup time. The architect asks designers to check location accuracy and tool access together. The decision leaves adapter design to them (C.32.PAD §5). Preserve that freedom in the memo, along with the evidence and the condition for reopening the choice.

**Checking a certification rationale.** A record can cite the approved design and still leave a certifier unable to tell which design was installed. Where that distinction matters, trace the cited evidence to the configuration actually examined and check whether it covers the installation in question. Keep the grounds for evidence validity and the confirmation path accessible. Use `A.10` for recovery or replay of the support and `B.3` for assurance.

**Example of recording a prescribed method.** Under its project charter the review board adopts an evidence handover procedure for all final reviews in the release. The record cites the decision and the Method description. It explains how the procedure keeps each finding linked to the evidence the next reviewer will need. A team proposing a different procedure takes it to the board for approval. To report what a reviewer actually did, recover the review Work and its result.

### C.32.ADR:6 - Bias-Annotation

| Risk handled | How C.32.ADR handles it |
|---|---|
| Template-first writing | The record recovers actual decision content and status; a template helps only where its functions serve the reader. |
| Publication-as-decision drift | For a proposal, show what remains open. For a decision in force, show which authorized act gave it effect. A signature on this record can serve that purpose where the rule so provides (§4). |
| Architecture-copy drift | Architecture descriptions are cited through `C.30.AD`; the record carries only decision-relevant references. |
| Method prose drift | Show what the developers must do differently and which choices they keep (§4, step 8). Qualify the instruction through `A.15`, `E.8`, or `E.11.PUR` when live. |
| History loss | Status and supersession are record functions; old records stay recoverable unless governed archival policy says otherwise. |
| Software-only overread | ADR-like projection is generalized by section function and reader use, not by software tool convention. |

### C.32.ADR:7 - Conformance Checklist

| Requirement | Required result |
|---|---|
| `CC-ADR-1` | The projection identifies the proposal under discussion or the decision in force. A claim of adoption cites the decision relation or makes the act, authority, scope and effect recoverable by value. |
| `CC-ADR-2` | The record's publication carrier, intended readers, scope, and status are explicit. |
| `CC-ADR-3` | Needed decision functions are recoverable through headings or carrier positions; an explicit mapping is added only when useful. |
| `CC-ADR-4` | For the stated use, can readers recover the question, status and any outcome reached, and the grounds, consequences, options, checks and update conditions they need? Can they tell what the decision fixes, which rules or commitments apply and what remains a proposal, including any suggestion by the writer? |
| `CC-ADR-5` | When the record guides implementation, can developers recover what the decision fixes and what they can decide locally, including when another team can also make changes? For a prescribed method, can they identify who required it and under what authority? |
| `CC-ADR-6` | Architecture descriptions, views, evidence, assurance, gate, method, work, and publication claims exit to their subject patterns. |
| `CC-ADR-7` | Readers can tell options actually considered from new suggestions in the record. Describing an option does not establish the adequacy of its description or the authority of its evidence. |

### C.32.ADR:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| `BlankTemplateADR` | A filled template leaves readers unable to tell what is proposed or what gives a reported decision its force. | Develop or recover the decision content with `C.32.PAD`, using the same draft if useful. Publish its status rather than treating completed template fields as a made decision. |
| `ArchitectureDescriptionDump` | The ADR copies diagrams, views, or model text and the decision outcome is hard to find. | Keep the record small; cite architecture-description refs and restore decision outcome, rationale, consequences, and work effects. |
| `OptionsInventedInRecord` | The ADR lists options that were not part of candidate synthesis or accepted decision basis. | Check which options informed the decision. Correct a false attribution in the record. Identify a later proposal as such. Reopen under the decision’s conditions and authority (C.32.PAD). |
| `MethodInstructionHiddenInRationale` | A decision requires developers to change their practice, but the instruction is buried in rationale prose. | Where developers will look before making the change, state what they must do, when and what they can still choose (§4, step 8). Trace that instruction to the exact plan, policy, commitment, permission, decision, responsibility, authority, or other direct relation that states it, with Method refs, intended Systems, expected structure effect, and readiness or gate exit. If no applicable predicate is admitted, return the missing governor; keep an unresolved application premise distinct. Do not manufacture a current assignment or performed Work. If performance later occurs, recover every performer's A.13 core and independently admit the Work under A.15.1; add F.6 only when precise assignment-bound attribution is current, and add only the other direct relations that independently obtain. |
| `NoConfirmationPath` | Future teams cannot tell whether the decision holds or has been violated. | Identify a required effect or action. Consider how it could fail, including through an omission. Trace where a reviewer could distinguish performance from failure and what evidence would be available there. Cite the applicable checks, limits, sources and any rule for amendment or supersession. Use the receiving evaluation or governance pattern. |
| `PackageOrderAsGovernance` | The latest file by number is treated as active without explicit status or supersession. | Add package map or status fields; make active, proposed, superseded, and related relations explicit. |

### C.32.ADR:9 - Consequences

| Consequence | Benefit | Cost |
|---|---|---|
| ADR is a publication projection. | Readers can trace the choice through PAD to whoever made it. Authority needs its own grounds. | Authors must maintain the relation between record and decision. |
| Section functions are stable even when headings vary. | Software ADR, engineering memo, and certification rationale can be compared by function. | Local templates must preserve the needed decision functions; a separate mapping is optional. |
| Method and work effects are visible. | Developers can act on the decision instead of only reading rationale. | Records may need exact method refs and work-split refs. |
| Supersession is explicit. | Future readers can distinguish history from current decision. | Record packages need simple upkeep. |

### C.32.ADR:10 - Rationale

ADR practice is valuable when it makes architectural decisions communicable and revisitable. It becomes weak when a record is treated as the decision itself or when a template substitutes for decision work.

C.32.ADR therefore uses the record as a projection. `C.32.PAD` governs the decision relation; the record publishes its description for a declared reader. Drafting can help develop that decision without establishing it by itself. This preserves the ADR practice of keeping records small and updateable, while adding FPF kind control for architecture descriptions, method descriptions, evidence, assurance, gate, publication, and performed work.

The pattern also generalizes ADR practice beyond software by using section functions rather than software-specific carrier assumptions. A record can be a Markdown file, engineering memo, or certification rationale if it projects the decision description and keeps receiving claims with their subject patterns.

### C.32.ADR:11 - SoTA-Echoing

These sources inform the section functions, projection boundaries, and update conditions used below.

| Source to inspect | Why this source is load-bearing here | Transfer into ADR projection | Blocked overread |
|---|---|---|---|
| Michael Nygard, `Documenting Architecture Decisions` (`https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions`) | Foundational practitioner source for small decision records with context, decision, status, and consequences. | Preserve the small-record and future-reader practice. | The ADR record is not the decision relation or the architecture description. |
| MADR 4.x (`https://adr.github.io/madr/`) | Current Markdown ADR practice with options, outcome, status, links, and confirmation. | Use options, outcome, links, and confirmation as section functions rather than fixed FPF ontology. | "Any decision" scope is not imported as architecture-decision kind expansion. |
| ISO/IEC/IEEE 42010:2022 official standard (`https://www.iso.org/standard/74393.html`; IEEE page `https://standards.ieee.org/ieee/42010/6846/`) with the 42010 companion site as secondary reading (`https://iso-architecture.org/42010/`) | Current official source for architecture descriptions, viewpoints, views, correspondence, and rationale. | Keep architecture views as cited description refs inside the ADR projection. | A 42010 architecture description is not an ADR projection and not a PAD relation. |
| 2026 ADR violation-detection research (`https://arxiv.org/abs/2602.07609`) | The study reports higher LLM violation-detection accuracy for explicit, code-inferable decisions and lower accuracy for implicit or deployment-oriented decisions that depend on deployment configuration or organizational knowledge. | Make confirmation, violation-detection scope, and non-code source refs explicit. | LLM-detectability is not evidence, assurance, or gate passage. |
| Current FPF `E.8`, `E.17`, `E.24.PUB`, `A.15`, `A.10`, `B.3`, `C.30.AD`, and `C.32.PAD` | Existing FPF patterns define or constrain pattern form, publication, method work, evidence, assurance, architecture description, and decision relation. | Keep ADR projection thin and typed. | ADR projection does not duplicate pattern language, MVPK, method, evidence, assurance, gate, or description doctrine. |
| NASA Systems Engineering Handbook, decision analysis and trade-study practice (`https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf`) plus domain certification-rationale practice where governed locally | Non-software engineering decisions are commonly recorded through trade studies, engineering memos, review records, safety cases, or certification rationale. NASA supplies a source for alternatives, criteria, assumptions, recommendation, impacts, and decision documentation. | Generalize by record function and reader use rather than by Markdown file convention. | Non-software record form does not change the PAD decision relation or section functions. |

**Source-currentness boundary.** Recheck a source row when ADR template practice, decision-record tooling, violation-detection practice, architecture-description practice, FPF publication patterns, or project governance changes the section function or update rule used by C.32.ADR.

### C.32.ADR:12 - Relations

- **Builds on:** `C.32.PAD`, `C.32.P2S`, `C.30.AD`, `C.30.ASV`, `E.17`, `E.24.PUB`, `A.15`, `E.8`, `E.11.PUR`, and `C.32.ADA`.
- **Decision boundary:** Use `C.32.PAD` for the project architecture decision relation. C.32.ADR publishes an `ArchitectureDecisionDescription@Project`; it is not generic ADR guidance and not a second decision authority.
- **Structural-information boundary:** ADR-like projections may cite `C.33` or `C.34` to show what readers can infer about the arrangement, which distinctions the account omits and whether the difference matters to their use of the decision. Cite `C.35` for the exact generated or discovered result, the organization concerned and the status of its actual or proposed claim, including any unresolved basis, its next-use condition, and the limit or return. Resolve representation, publication-form, or carrier questions separately when the receiving use depends on them. The ADR projection publishes a decision description; use `C.32.PAD` for the decision relation and `C.35` for the cited result's admissible architecture use.
- **P2S docking:** P2S may cite an ADR projection as one stage where decision, rationale, method expectation, and source-return are published for readers; ADR does not carry the whole architecturing flow.
- **Architecture-description boundary:** Use `C.30.AD` and `C.30.ASV` for architecture-description and view adequacy. ADR carries refs and reader-use slices, not full description authority.
- **Pattern and method boundary:** Use `E.8` when the published object is an FPF pattern, `E.11.PUR` for pattern-use recommendation, and `A.15` for method and work claims.
- **Publication boundary:** Use `E.24.PUB` for publication occurrences, forms, carriers, bounded use and audience availability; add `E.17` when an MVPK face and source return are needed.
- **Evaluation boundary:** Use `C.32.ADA` for decision adequacy, `C.32.ACE` for evaluation framing and `C.16` for measurement. Evidence claims retain their direct support; use `A.10` for a needed replayable source-to-use account, `B.3` for assurance and `A.21` for a gate claim.
- **Package boundary:** A record package map aids navigation among records. It does not decide active architecture by file order; PAD relations and status refs remain governing.

### C.32.ADR:End
