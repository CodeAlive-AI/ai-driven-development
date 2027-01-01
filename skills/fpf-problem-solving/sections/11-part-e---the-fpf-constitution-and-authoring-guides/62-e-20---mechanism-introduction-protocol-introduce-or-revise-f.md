## E.20 - Mechanism Introduction Protocol: Introduce or Revise FPF Mechanisms

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative

### E.20:1 - Problem frame

FPF is **open-ended** by design. Authors can add new `U.Mechanism` definitions, suite compositions and wiring modules informed by the best-known practice for the problem. Introducing or revising a mechanism often affects several subject patterns, specification sections and extension blocks across Parts A/E/F/G. They can drift apart in several ways:

* semantics appear in the wrong governing locus (e.g., Part G wiring starts carrying mechanism meaning),
* suites degrade into “meta‑mechanisms” or hidden gates,
* planned baselines in exact `U.WorkPlan` content are conflated with dated performed Work,
* token drift breaks public references, or
* the corpus accumulates dangling references and non-normative drafting commitments without a governing definition.

This protocol tells authors how to assign each change to its governing definition. Making those definitions and the extension points visible keeps repeated introductions consistent with the kernel.

**Use this when.** Use E.20 when a proposed FPF change introduces or revises mechanism meaning, suite denotation, suite closure, suite conditions, suite pins, suite protocol semantics, planned-baseline pins, wiring semantics, governing-definition assignment, public or canonical naming or the denotation of a citeable token.

**First useful move.** Start with what a user must be able to obtain. Trace the required use back to the operation, rule, binding or reference that needs to change (§4.1). Check whether the same rules and names would still cover it. Classify the edit with MIP trigger triage: `MIP not triggered`, `local wording or alias-docking only`, or `MIP-run manifest required`. If a manifest is required, name a single governing definition for each changed item before writing the pattern text.

**When the change also involves a transformation flow.** Use `E.18` for transformation-flow structure, paths, valuations and crossings, `A.20` for internal step validity, `A.21` for a gate profile application and decision, and `E.20` to assign mechanism meaning to its definition. Open each of the other three only when its own claim is present.

**After a wording or publication correction.** If E.20 rules out a misleading word, face, alias or source label, name the governing definition, canonical location, alias-docking relation or non-trigger stop that remains available to the author. Classifying the vocabulary or publication face alone leaves the authoring move unspecified.

**Subject and relation separation.** Keep the selected transformation-flow structure, paths and crossings (`E.18`), its mathematical description (`E.18.2`), MVPK publication faces (`E.17`), internal CV status and witness (`A.20`), gate profile application and decision (`A.21`), evidence or provenance relation (`A.10`/`G.6`), work plan or work occurrence (`A.15`), and mechanism-definition assignment (`E.20`) distinct.

An MVPK face, `DecisionLog`, evidence value, provenance reference, MIP manifest, or work witness does not supply another subject's project-side value unless an exact dependent-use assertion and its defining or constraining `ClaimGraph` establish that relation.

**Smallest affected locus.** Start with the smallest affected `PathSlice` or crossing in `E.18`, CV step in `A.20`, profile application and bounded action decided in `A.21`, or governing mechanism definition in `E.20`. When that locus is sufficient, keep the change there, without widening it to the whole flow or unrelated claims, loci or EntitiesOfConcern.

**Do not merge these pairs.** Keep `CV.Status` distinct from `GateDecision`, `E.18` `Check` locus distinct from `GateCheckKind`, MIP manifest distinct from `DecisionLog`, `ViewpointMap` distinct from graph semantics, `PathSlice` distinct from a work run, and `GateProfile=Lite` distinct from `PublishMode=Lite`.

**What the manifest establishes.** A complete MIP-run manifest is not a substitute for the governed mechanism result. The cited `U.Mechanism` episteme must recover `<content, EntityOfConcernRef, effectiveReferenceScheme>` and the A.6.1 content needed by the receiving use. Realization, refinement, bridge, evaluation, evidence-use, and publication relations remain neighboring claims under the patterns that govern those relations.

**What goes wrong if missed.** A suite can start defining mechanism meaning, declaration-local WorkPlan rows can start carrying enactment witnesses or gate decisions, a wiring module can carry kernel semantics, or a token rename can break citations while looking like harmless cleanup.

**What this buys.** Assign the change to the right governing definition. This keeps mechanism, suite, planning, wiring and lexical continuity distinct.

**Not this pattern when.** For a currentness, typo, reference or old-label cleanup, if meaning, token denotation and public and canonical names all stay the same, record the current governing locus and stop. If the question concerns runtime gate passage, gate decision, approval, suite-as-mechanism, plan-as-enactment, or performed work, use the applicable gate, suite, planning, or Work pattern for that question. A MIP-run manifest is not a runtime gate, gate passage, approval packet, or binary pass/fail decision.

### E.20:2 - Problem

Without an explicit authoring protocol, introducing a mechanism or mechanism family can cause five problems:

1. **Governing-definition ambiguity** causes partial changes: a suite claims a member while the designator only reserves a name or leaves the A.6.1 declaration or its edition unresolved.
2. **Boundary erosion** occurs: suite descriptions start to define mechanism semantics; method wiring starts to redefine kernel meaning; publication/telemetry becomes a hidden tail.
3. **Plan/enactment confusion** appears: planned slot fillings start to carry launch values, witnesses, or gate decisions.
4. **Terminology drift** breaks citations: renames happen silently; tokens fragment across registers; downstream references become unstable.
5. **Review becomes non‑local**: reviewers must piece together each introduction across several patterns, making training, review, and refresh unreliable.

### E.20:3 - Forces

| Force | Tension |
|---|---|
| **Extensibility and kernel stability** | Authors need to add mechanisms while keeping kernel reference points minimal and citeable. |
| **One governing definition vs cross-locus reach** | Each mechanism meaning, suite change, WorkPlan planned-baseline change, wiring module, or token migration needs one governing definition while a mechanism introduction often spans suites, plans, wiring, and lexicon. |
| **Didactic usability vs inspectability** | Authors need to see which rule to change. Where the distinction is easy to miss, an example can show how to locate that rule. Declarations, obligations and pins must remain checkable where they are defined. |
| **SoTA evolution and semantic integrity** | Methods evolve quickly. Mechanism meaning SHALL NOT change silently through a wiring update. |
| **Local naming freedom and global reference continuity** | Contexts need local labels. References must remain stable across editions and refactors. |

### E.20:4 - Solution — the Mechanism Introduction Protocol (MIP)

#### E.20:4.0 - Terminology note (disambiguation)

MIP maps authoring changes to their governing definitions. Its manifest records the assignment and, when a correction changes use, what must not be inferred from suites, plans, wiring, aliases or gates. A manifest is not an approval packet, gate, runtime decision or pass/fail result.

MIP governs **how changes are assigned to their governing definitions**, not how systems execute.

**MIP trigger triage.** Classify the proposed edit before requiring a manifest:

* **MIP not triggered:** currentness, reference, typo or old-label cleanup that changes no mechanism, suite, planned-baseline, wiring, governing-definition, or citeable-token semantics and leaves the public and canonical names unchanged.
* **Local wording or alias-docking only:** wording clarifies an already-governed mechanism relation, or `F.18` alias docking preserves citeability of an old token without changing its meaning, renaming it or changing the canonical name.
* **MIP-run manifest required:** the edit changes mechanism meaning, suite denotation, suite closure, suite conditions, suite pins, suite protocol semantics, planned-baseline pins, wiring semantics, governing-definition assignment, public or canonical naming, or what a citeable token denotes.

Only the third outcome uses the manifest in `E.20:4.2`. For the first two, name the current governing locus or alias-docking relation when the text will be published. For either non-triggering case, the published content should not carry MIP-run vocabulary except as a short non-trigger note.

##### E.20:4.0.1 - Mint vs reuse

**Mints:**
* **MIP** — Mechanism Introduction Protocol (this pattern).
* **MIP-run** — an authoring event that applies this protocol to a change set, captured as a short manifest (recorded as a DRR-linked change record or an equivalent citeable change record).

**Reuses:**
* A.6.1 `U.Mechanism` epistemes, their `MechanismDefinitionRef` designators, reference-reservation stubs, A.6.7 `MechanismDeclarationRef` member references, suite descriptions (`MechSuiteDescription` and specializations), exact A.15.2 `U.WorkPlan` epistemes and their declaration-local A.15.3 planned-filling rows, alias docking (F.18), RSCR triggers (G.Core), and PQG profiles (E.19).

#### E.20:4.1 - Step 1: Classify the introduction

First establish what a user of the declaration or suite must be able to obtain after the proposed change. Trace that result through the operations and handovers it needs. Which current rule excludes a required use, admits a forbidden one, or leaves a decision to be made? A new binding can enable a use already covered by the operation laws. A promise about several operations together may require changing the suite protocol while all member declarations remain valid. If the user requested only a correction to an existing reference, its resolution can settle the matter.

Classify each change by its governing definition:

1. **New declared operation family.** The `EntityOfConcernRef` names an operation family not previously declared at the selected governing locus. When adding a worked application, compare the operations it needs with the declaration. If the declaration already covers them, the illustration alone changes no mechanism. For a change to the declaration, see item 2.
2. **New mechanism declaration or semantic edition.** Identify the resulting A.6.1 declaration from its content, subject and effective reference scheme. For a revision, use the new-declaration criterion below.
3. **Neighboring mechanism-relation change.** A realization, refinement, conservative extension, equivalence, bridge, evaluation, evidence-use, or publication relation changes while the mechanism content does not.
4. **Suite change** (membership, conditions, spec pins, or suite protocols).
5. **Planned-baseline change** (new or revised declaration-local planned-filling rows inside one `U.WorkPlan`, or changes to their pins).
6. **Wiring change** (new or revised Part-G extension modules, SoTA method packs, or selectors).
7. **Terminology migration** (renames, token splits or merges, or register changes).
8. **Deprecation, supersession, or retirement** (status change, successor relation, and preserved citeability; apply E.20:4.9.1).

**Mechanism-kind boundary.** `MechanismDefinitionRef` is a designator. Minting it neither creates a `U.Mechanism` episteme nor admits a new U-kind. A new U-kind claim requires E.24.UK; a new mechanism episteme must satisfy A.6.1 identity and content; a new transformation-flow structure requires E.18.

**A.6.1 compatibility.** Mechanism identity is `<content, EntityOfConcernRef, effectiveReferenceScheme>`. Identity-bearing content comprises direct subject and range fields, `OperationAlgebra`, `LawSet`, `AdmissibilityConditions`, Applicability, and an optional `SignatureManifest` when dependency replay matters.

An operation index may be derived from the declaration-local `operationDesignator` values; it is not another content group. Each operation's arguments and results remain A.6.1 `ArgumentDeclaration` and `ResultDeclaration` content. A.6.5 SlotSpecs remain exclusive to a `RelationSignature` for an already governed direct relation. Realization, refinement, extension, bridge, evaluation, evidence-use, and publication relations are governed separately.

**New-declaration criterion.** A different `EntityOfConcern` gives a different declared operation family here. Resolve a changed `EntityOfConcernRef` before drawing that conclusion. A change to the claim content or effective interpretation gives a distinct declaration. To treat it as [a later edition](../09-part-c---kernel-extension-specifications/02-c-2-1---u-episteme-constitution-empirical-grounding-and-edit.md#c2145---relate-distinct-episteme-editions-explicitly), establish that its authoring used the earlier declaration as the source for this revision and that what changed and what stayed fixed meet the applicable continuity rule. A changed neighboring relation alone can reopen reliance while leaving the declaration unchanged.

One MIP-run MAY span several classes. The author SHALL assign each changed item to its governing definition below.

#### E.20:4.2 - Step 2: Declare the governing-definition assignment map (mandatory)

Use §4.1 to separate changes that can take effect under different rules. Follow each affected use back to the statement that would have to change to permit or exclude it. If one proposal alters both an operation and how a suite uses it, assign the two changes separately and check them together under §4.6. For every new or modified change item, the author SHALL name **exactly one governing definition** and make the change there. In FPF, that governing definition is a citeable, patchable `PatternId`, `PatternId:SectionPath`, `PatternScopeId = G.x:Ext.*`, or `DRRId` (E.9). The core MIP-run manifest in a citeable change record is limited to:

* each changed item,
* its governing definition,
* its canonical location (expressed as `PatternId:SectionPath`, `PatternScopeId`, or `DRRId`, not as prose).

Conditional manifest fields appear only when the corresponding claim is present:

* a forbidden reading or move only when its independently grounded correction changes use under F.19,
* the change class(es) from E.20:4.1 when needed to disambiguate the assignment,
* new or changed citeable tokens, including a `MechanismDefinitionRef` or a public operation, argument, or result designator, when token denotation or citeability changes,
* the actual-effect Delta-Class (`Δ-0` to `Δ-3`) and affected-reach estimate from E.15 when the run is plausibly `Δ-2` or `Δ-3`,
* intended RSCR trigger types when a refresh or regression-wiring claim is present, and
* the PQG (E.19) profile set when the run crosses an E.19-governed review boundary.

**Part-G wiring.** If the canonical location is a Part‑G wiring module, it SHALL be cited as a `PatternScopeId` (`G.x:Ext.*`) and the module SHALL declare `GoverningPatternId`. The module supplies only bindings. Its cited pattern governs meaning.

**Canonical governing-definition map (normative):**

| Change kind | Governing definition | Canonical location | Forbidden move |
|---|---|---|---|
| `U.Mechanism` identity and content: exact `EntityOfConcernRef`, effective reference scheme, direct subject and range fields, operation algebra, laws, admissibility, Applicability, and optional dependency manifest | **Mechanism-subject pattern under A.6.1** | Designated mechanism-subject pattern | A suite, plan, wiring module, card layout, or MIP manifest does not supply mechanism semantics; neighboring relations stay with their direct patterns. |
| Suite membership, conditions, spec pins, and suite protocols | **Suite-subject pattern** | `A.6.7` or `A.6.7.<FamilyKey>` | SHALL NOT carry mechanism semantics, acceptance thresholds, gate criteria, DecisionLogs, or publication tails into the suite. |
| Planned baseline pins (planned slot fillings, material edition-pinned refs, and a time selector when applicability or selection depends on it) | **One `U.WorkPlan` and the planned-filling rows kept inside it** | `A.15.2` plus `A.15.3` rows that point to declaration members defined by their own patterns | SHALL NOT embed launch values, witnesses, or gate decisions in planning, or give a row independent identity. |
| A SoTA pack of source-grounded method, comparator, or generator candidates and their synthesis | **SoTA-pack subject pattern** for the pack; the cited subject patterns for the definitions used | `G.2` for claims, family cards and handoffs; the cited CHR/CAL, method, provenance or evaluation definition for its semantics | SHALL NOT treat a candidate card or wiring module as an introduced definition, or rephrase a source update as kernel semantics. |
| Wiring that binds SoTA packs into flows or tasks | **Extension module governing definition** | `G.x:Ext.*` (`GPatternExtension` with explicit `PatternScopeId`) | SHALL NOT mint new semantics; SHALL bind only. |
| Token renames and drift management | **Lexical subject pattern** | `F.18` (alias docking) plus registers per E.10/F.17 | SHALL NOT silently rewrite tokens or break citations. |
| Change-cause taxonomy and regression triggers | **RSCR subject pattern** | `G.Core` | SHALL NOT invent ad hoc “reason kinds” scattered in patterns. |
| Project specializations of a mechanism | **Project specialization pattern** | `P.*` patterns (using `⊑/⊑⁺`) | SHALL NOT mutate kernel membership to express project variants. |

**When a change has no named governing definition.** Any proposed change that cannot name a governing definition from the table above SHALL be treated as a non-normative drafting note or candidate intake and SHALL NOT be relied upon as an FPF architectural commitment. Such material may exist only in a source note marked non-normative until assigned to its governing definition.

#### E.20:4.3 - Step 3: Resolve the designator before dependent use

When a change introduces a `MechanismDefinitionRef`, create one resolvable target at the subject-pattern locus before another declaration cites it. Distinguish two target states:

1. **Reference-reservation stub.** This is a draft authoring episteme, not `U.Mechanism`. It reserves the designator, names the intended operation-family EntityOfConcern, cites the subject pattern, and lists the missing A.6.1 identity or content needed for introduction. A publication may expose the stub as a candidate. A suite may cite it only in a position designated for candidates; the stub cannot satisfy admitted suite membership, closure, planned-baseline, wiring, gate, reuse, or import claims.
2. **Introduced mechanism episteme.** `MechanismDefinitionRef` resolves to one A.6.1 `U.Mechanism` episteme with recoverable identity and sufficient content for the receiving use. Only this state can fill a position whose ValueKind is `U.Mechanism`. For suite membership use `MechanismDeclarationRef` resolving to this declaration and its explicit or uniquely determined published edition (A.6.7).

A card, table row, file, or register entry may publish either state. Its layout and publication identity do not determine which state obtains.

#### E.20:4.4 - Step 4: Complete mechanism semantics

An introduced mechanism has the A.6.1 identity tuple:

```text
<content, EntityOfConcernRef, effectiveReferenceScheme>
```

Its minimum semantic content for ordinary reuse names:

* direct `SubjectKind` and `RangedValueKind`, with `ResultKind`, `SliceSet`, and `ExtentRule` only when current;
* `OperationAlgebra` with one A.6.1 `OperationDeclaration` per reused operation and one declaration-local `ArgumentDeclaration` or `ResultDeclaration` for every typed argument or result position, including its meaning, exact ValueKind, binding designation rule, binding predicate, and any semantic cardinality;
* `LawSet`;
* `AdmissibilityConditions`;
* Applicability through exact claim scope, selected time, reference plane when current, and mechanism-specific conditions;
* `SignatureManifest` only when actual imported or provided declaration content must replay.

An operation index may be derived from the declaration-local operation designators for retrieval; it is not another content group. Argument and result declarations remain inside their A.6.1 operation declaration and never become A.6.5 SlotSpecs.

Refinement, conservative extension, equivalence, bridge use, mechanism realization, evaluation, evidence use, method use, dated work, description, representation, and publication remain neighboring objects or relation occurrences. A MIP-run names their subject patterns. It does not copy the neighboring objects or relations into the mechanism declaration.

Identify a distinct episteme when its claim content, EntityOfConcern or effective reference scheme changes. Apply [C.2.1 §4.5](../09-part-c---kernel-extension-specifications/02-c-2-1---u-episteme-constitution-empirical-grounding-and-edit.md#c2145---relate-distinct-episteme-editions-explicitly) to any claim of succession. A change confined to a neighboring relation occurrence or publication preserves that identity. Use the current numbered A.6.1 conformance checklist. E.20 has no separate checklist-ID family.

If a suite or family claims shared operation-member vocabulary across several mechanism declarations, apply E.20:4.5.

#### E.20:4.5 - Step 5: Keep operation-member names consistent across a suite

Use this step only when a suite or family claims that several mechanism declarations use a common vocabulary for operations, arguments or results by design. Repeated spelling by itself does not establish that claim.

1. The suite-subject pattern SHALL name one citeable vocabulary locus and the member mechanism declarations to which the shared terms apply. That vocabulary coordinates names only; it creates no `OperationDeclaration`, `ArgumentDeclaration`, `ResultDeclaration`, ValueKind, binding predicate, or actual binding.

2. Each member mechanism SHALL declare every current operation, argument, and result locally under A.6.1, including its exact meaning, ValueKind, designation rule, binding predicate, and cardinality. A cited shared term or equal spelling imports none of those semantics.
3. When a public shared term is introduced, renamed, split, or merged, update the shared vocabulary locus and every affected declaration or alias route. When only one declaration changes meaning, keep the change local unless the intended shared denotation also changes. Apply E.20:4.9 whenever citeability changes.

The shared vocabulary keeps the suite term consistent. Each A.6.1 operation member retains its declaration-local semantics. The vocabulary supplies neither an operation position nor an actual application binding.

#### E.20:4.6 - Step 6: Suite integration (if the mechanism is a suite member)

If the introduction changes a suite (`MechSuiteDescription` or specialization):

1. **Membership set semantics (WF‑MS‑1).** Resolve each `MechanismDeclarationRef` to its selected declaration edition. Count members by what these references designate. Repeating a member under another name still violates set membership. List order carries no semantics.
2. **Ordering is only in protocols.** Express any order that matters in `suite_protocols`.
3. **Protocol closure (WF‑MS‑2).** Each `ProtocolStep` resolves to a selected member edition and a declaration-local operation. Alternatives listed as members must meet the suite's membership and edition rules. For a joint use, establish which operations and results must be compatible in the same configuration. Where one supplies another, use A.6.7 to check the handover. One feasible handover establishes a possible route. For a promise to handle every admissible output, determine who can select a branch, when the selection binds and what that participant can then distinguish. The selected branch must work for all outputs still possible on the information available at that point. A single receiving operation may already accept them all. Where branches join, follow their inputs back to the same permitted configuration. Two acceptable results belonging to different orders or editions can pass their local checks and still fail to provide the promised combined result. For a dated delivery check the actual handover. For an agreed risk allowance use its criterion.
4. **No hidden tails.** Required stages (e.g., normalization/aggregation/Γ‑fold) are explicit protocol steps; do not hide them inside other steps.
5. **Guard/gate separation.** Suites and mechanisms SHALL NOT publish `GateDecision`/`DecisionLog`. `AdmissibilityConditions` and tri‑state `GuardDecision` remain governed by the mechanism definition; `OperationalGate(profile)` acceptance thresholds and pass/fail criteria remain gate/acceptance concerns.
6. **Suite is descriptive only (WF-MS-3/4).** A suite states membership, conditions, pins, and suite protocols. It does not restate `U.Mechanism` identity-bearing content. Any publication or telemetry continuation remains outside the suite protocol and requires its own exact publication or flow assertion and predicate.

**Kernel stability rule (recommended).** When a change would add a required stage to a kernel suite, prefer a **suite variant** to changing kernel membership. If mutation is unavoidable, pair it with terminology continuity (E.20:4.9) and RSCR triggers (E.20:4.10).

#### E.20:4.7 - Step 7: Planned baseline & P2W planning-to-work boundary (if planning changes)

If the mechanism introduction changes what one `U.WorkPlan` pins, the WorkPlan edition is the identifiable planning object. Examples of pins that may change include selected comparator specifications, method descriptions, a time selector and guard pins.

1. For a future use of an existing declaration member, introduce or revise `SlotFillingsPlanItem` rows as declaration-local ClaimGraph content inside that WorkPlan edition under A.15.3. Use ordinary A.15.2 plan content when only a method or suite choice is being stated.
2. Give no row an independent kind, record identity, edition, specialization lineage, canonical target, or successor relation. Changing identity-bearing row content changes the WorkPlan's claim content and requires identifying the resulting WorkPlan under A.15.2. Establish edition continuity separately under C.2.1 §4.5.
3. Keep the declaration-local planned-filling content planning-only:
   * positive intentions for planned values or designations, using the selected member's ValueKind, designation rule and semantic cardinality under A.15.3;
   * no launch values;
   * no `FinalizeLaunchValues` witnesses;
   * no gate decisions or decision logs; and
   * conditions, including time, only when they change applicability or value selection, as specified in A.15.3:4.2; retain material edition pins under A.15.3:4.6 rather than implicit “latest” or “current” resolution.
4. Resolve each row through the declaration edition and member selected under A.15.3:4.1–4.4. For an operation argument or expected result, cite the A.6.1 mechanism edition, operation designator and `ArgumentDeclaration` or `ResultDeclaration`; no Description wrapper is required. If the member's meaning or actual-use rule is undefined, return `missing-governor`.
5. When a receiver needs one row, cite it only through the WorkPlan edition and its stable local-content locator. The locator does not make the row independently resolvable.

The WorkPlan states the planned fillers. To compare a run with the plan, identify the operation and its place in the plan, if any. Establish which inputs and results satisfy the declaration’s rules for actual use from observations or records of that run. If the intended operation may have been skipped or replaced, check what ran instead and what would establish the omission. The run can have taken place even if a required witness is unavailable.

#### E.20:4.8 - Step 8: Wiring & SoTA updates (keep method evolution out of kernel)

For a method, comparator, selector or other SoTA-sensitive choice, retain the relevant source contributions and the editions used. A sufficient direct source reference can support the choice.

1. Use a G.2 synthesis pack when the receiving synthesis or Part-G use needs that result. Its handoffs reach the subject definitions used for the choice: G.3 for CHR, G.4 for CAL and G.5 for registry/dispatch. The pack preserves grounds and references; those definitions and admission conditions remain applicable.
2. If a WorkPlan changes, pin the chosen source or pack refs in that WorkPlan. Use declaration-local rows only for existing members under E.20:4.7; when comparing with execution, establish what the System actually used (§4.7), including any substitute. Keep the plan used for the comparison and record a change under the applicable change rule.
3. When flow/task binding or dispatch is current, put that logic in wiring modules (`GPatternExtension`) with an explicit `PatternScopeId` and declared subject pattern.
4. A wiring rule can specify how to bind, select, dispatch or cite a method pack. The executing System can use a value fixed in the plan. When attribution matters, establish who made that choice or which binding rule settled it. The planner may have recorded a choice made by the requester. For a choice left open, identify the alternatives available at the time and which participant or participants selected the method. The wiring rule may not redefine the mechanism's identity-bearing A.6.1 content. When wiring names a bridge, realization, evaluation, evidence-use or publication claim, apply the pattern governing that relation.
5. If a source update changes the mechanism's signature or laws, the author SHALL change the mechanism-subject pattern under the A.6.1 definition template and SHALL emit the affected RSCR triggers under E.20:4.10.

#### E.20:4.9 - Step 9: Terminology continuity (alias docking)

If the introduction renames any public token or changes canonical naming:

1. Use lexical alias docking (F.18) so old tokens remain citeable.
2. Update registers and twin labels per lexical discipline.
3. To avoid silent rewrites, the MIP-run manifest SHALL state the alias relation and the successor relation.

##### E.20:4.9.1 - Deprecation / supersession / retirement (preserve citeability)

If the change class includes deprecation, supersession, or retirement (E.20:4.1 #8), the author SHALL preserve reference continuity and state the status change:

1. **Preserve each identifiable target.** A deprecated `U.Mechanism` episteme, reference-reservation stub, suite description, exact WorkPlan edition, or wiring module SHALL remain resolvable at its canonical location. Deprecation MUST NOT remove it and break citations. A declaration-local planned-filling row is not another canonical target.
2. **Keep the public token citeable.** A deprecated token such as a `MechanismDefinitionRef`, suite token, WorkPlan token, public local-content locator, or wiring token SHALL remain citeable. If a successor token or name is introduced, alias-dock the old token under F.18 (E.20:4.9). A local-content locator still resolves only through its WorkPlan edition and creates no independent row identity or edition.
3. **Declare a successor or state that none is current.** Apply that obligation to the deprecated mechanism episteme, reference-reservation stub, suite description, WorkPlan edition, wiring module, public locator, or alias under its direct supersession or deprecation pattern. A changed planned-filling row contributes to changed WorkPlan claim content; it has no separate successor relation.
4. **Update the definition that owns each change.** Make each needed change to suite denotation, closure, condition, pin, protocol semantics, WorkPlan content, or wiring semantics at its definition locus in E.20:4.2. Prefer a suite variant to an unannounced change in kernel membership.
5. **Emit RSCR triggers.** Deprecation or supersession SHALL emit typed RSCR triggers and extend the regression envelope (E.20:4.10), including checks for dangling references and alias coverage.

#### E.20:4.10 - Step 10: RSCR triggers + regression envelope

The author SHALL emit typed RSCR triggers through the RSCR subject pattern when a MIP-run changes any of the following:


* mechanism signatures, laws or other conditions that change which uses or results the declaration admits,
* suite membership/protocols,
* planned baseline pins,
* shared operation-member vocabulary or declaration-local operation, argument, or result designators,
* terminology/alias docking that changes citeable tokens,
* or other reference loci

The author SHALL extend the regression envelope over the affected uses:

* reference resolution for changed citeable references;
* membership set semantics and protocol closure when a suite changes, including when the declaration a member refers to changes for that use. Trace any newly possible output into the receiving operation under §4.6. Check also whether any result on which the suite relies can no longer be obtained. Recheck compatible conditions and usable handovers for any promised joint use;
* guard/gate separation when that boundary changes; and
* the P2W planning-to-work boundary when planned-baseline content changes.

**Trigger identifiers.** Trigger kind identifiers (e.g., `RSCRTriggerKindId`) SHALL be selected from the RSCR trigger catalogue governed by `G.Core`. Check what actually changed against the definitions in G.Core §4.3.4. A changed law can require revisiting a comparison even while a plan still names the earlier edition. Report a changed edition pin only if the pin changed. If no kind covers a required cause, refer it to G.Core (§4.3) before issuing that trigger. Authors SHALL NOT create ad hoc trigger kinds (“reason kinds”) in individual patterns or modules.

**Recommended manifest contents.** The MIP-run manifest SHOULD list emitted trigger types and changes to the regression envelope as checkable items.

#### E.20:4.11 - Step 11: Apply PQG profiles (E.19) and close the run

Every MIP-run SHALL be reviewed using PQG (E.19) with:

* **PCP‑BASE** always, and
* the triggered profiles implied by the change class (at least):
  * **PCP‑SUITE** if any suite locus changed,
  * **PCP‑P2W** if any planned-baseline locus changed,
  * **PCP‑TERM** if any new terms/renames are introduced,
  * **PCP‑SOTA** if SoTA packs are introduced/modified,
  * **PCP‑NORM** if the run introduces/changes normative requirements or conformance items,
  * **PCP‑DEONT** if RFC keyword clauses are introduced/modified (or if invariant/predicate vs deontic form is ambiguous),
  * **PCP‑BRIDGE** if cross-context reuse, crossings, or bridges are introduced or changed,
  * **PCP‑REFRESH** if refresh-sensitive claims (SoTA lists, “current practice”, enumerations) are touched,
  * plus any applicable modularity / boundary / normativity profiles required by the delta.

**MIP-run outcomes (normative set).**
A reviewed MIP-run SHALL be closed as one of:

1. **Proceed (single change set).**
2. **Proceed via governing-definition split** (mandatory when semantics were placed under the wrong governing definition; split the change so that each edit is made at its governing definition).
3. **Proceed via suite variant** (preferred when kernel stability is threatened by adding new required stages).
4. **Block with explicit missing condition.** State what would resolve it. This includes a missing mechanism declaration (retain the reservation and identify the open decision in the DRR) or unestablished joint feasibility despite complete declarations.
5. **Reject** (violates invariants such as suite-as-gate, plan-as-enactment, or governing-definition ambiguity).

### E.20:5 - Archetypal Grounding

**Optional citation, no suite or mechanism change.** A suite description adds only an optional citation of an already-introduced `U.Mechanism` episteme by its `MechanismDefinitionRef`. Its admitted membership, denotation, closure, conditions, pins, protocol semantics, and relied-on neighboring relations remain unchanged. Name the suite-governing locus and stop. This citation opens neither a new mechanism declaration target nor a MIP-run manifest. A membership addition instead uses the suite-change branch.

|  | Working rule | Add a mechanism to an existing suite *variant* | Introduce a new mechanism family + suite |
|---|---|---|---|
| **Scene** | Mechanisms evolve: new stages appear, methods mature, and planning records need to remain citeable. | A team needs a further stage in an existing suite variant without changing the kernel suite. A declared mechanism outside the variant already supplies the operation. The team also wants the choice fixed in a plan and bound for execution. | A new domain needs a mechanism family or species not yet present in any existing mechanism-profile cluster (for characterization: `A.19.*`), plus a suite that composes several distinct mechanisms with a P2W hook. |
| **Definition-locus assignment** | Each changed item has one governing definition. Make the change there. | 1) The target in the next row already exists. Resolve the declaration and its edition. 2) Add that member and its step to the variant at the suite definition. 3) Pin the variant in one WorkPlan. 4) Bind the chosen method through a `GPatternExtension`. | 1) Add the new operation-family declaration and archetypal grounding under the subject pattern. 2) Add `A.6.7.<FamilyKey>` describing the suite. 3) State suite-specific planned values inside one WorkPlan. 4) Here the team also publishes a synthesis and binds it for use, so add the corresponding SoTA packs and wiring modules. |
| **Resolvable target first** | No suite treats a dangling designator or reservation stub as an introduced mechanism. | Resolve the existing declaration in the required edition. Admit the mechanism only if it has been introduced. A reservation alone leaves membership open. | Create each mechanism target first; then publish suite membership by `MechanismDeclarationRef` with resolvable editions. |
| **Suite discipline** | Suites are descriptive: membership, conditions, pins, protocols; not mechanisms and not gates. | Add the stage to the variant’s `suite_protocols`. Here the protocol must provide a receiver for every admissible output of the preceding stage. Can the new stage take them all? If it cannot, who may choose a receiver, and can that person or system choose one in time that accepts every output still possible on the information available (§4.6)? Publication and telemetry remain outside the suite. | The new suite defines shared conditions and allowed pipelines and tests the transfers under §4.6 without duplicating mechanism semantics. |
| **P2W planning-to-work boundary** | One exact WorkPlan is the planning record; §4.7 governs its declaration-local rows, while the execution evidence may establish some or all of the values actually used. | The WorkPlan pins the chosen suite variant and any method or specification references; use declaration-local rows only for existing members under A.15.3. No row carries launch values or decision logs. | Declaration-local rows for existing members under A.15.3 state planned fillers and pins that downstream flows cite through the exact WorkPlan edition. |
| **SoTA updates** | A new method need not change the kernel. Who chose it and what remains to be bound? | Here the requester chooses. The plan fixes the scoring method by an edition-pinned reference. The `GPatternExtension` binds that method for execution. The kernel definition still applies. A method change calls for checking both plan and wiring. | The family ships method packs and wiring modules; the identity-bearing content of each introduced `U.Mechanism` remains at its mechanism-subject pattern. |

### E.20:6 - Bias-Annotation

This protocol emphasizes stable definitions and recoverable dependencies. Select its detail by the change: an optional citation can stop at its governing locus, while changed membership, laws or admissibility require their own subject repair.

### E.20:7 - Conformance Checklist (normative)

**Conformance use.** This checklist tests the governing-definition assignment guidance already stated in the Solution. It is not the first entry text for ordinary use or a mandatory full-corpus check; an item is applied only when its corresponding trigger triage, manifest, declaration target, suite, planning, wiring, lexical, RSCR, PQG, or deprecation move is present. Before applying an item, name the Solution guidance it tests. When that use is absent, treat the item as orientation only or as inapplicable.

**Conformance groups.** Ordinary E.20 use starts with trigger triage and stops at the current governing locus in the first two cases of §4.0. A public rename or change of planned pins can trigger a run with the same mechanism. Manifest-core items apply only when a MIP-run is triggered. Publication and assurance items apply only when citeability, reference-reservation stubs, alias docking, RSCR, PQG, or deprecation continuity is part of the current claim. When a claim concerns crossing, launch or work enactment, use the gate, planning, or work loci and keep E.20 to governing-definition assignment.

| ID | Requirement | Purpose |
|---|---|---|
| **CC-E20-0 (MIP trigger triage).** | Every proposed mechanism, suite, planned-baseline, wiring, governing-definition, or citeable-token edit is classified as `MIP not triggered`, `local wording or alias-docking only`, or `MIP-run manifest required` before E.20 is cited to start a MIP-run. | Prevents pure currentness cleanup from becoming a false runtime gate or expanded authoring event. |
| **CC-E20-1 (Governing-definition assignment declared).** | Every MIP-run **SHALL** provide a MIP-run manifest that lists each changed item, exactly one governing definition, and the canonical location; each changed item **SHALL** be written in that canonical location. | Prevents “floating commitments” and semantic placement errors. |
| **CC-E20-2 (Resolvable mechanism target).** | Every `MechanismDefinitionRef` resolves either to an explicitly non-mechanism reservation stub or to an introduced A.6.1 `U.Mechanism` episteme. Only the latter can fill a position requiring an admitted mechanism. For suite membership use an edition-resolved `MechanismDeclarationRef`. | Eliminates dangling references and card-form semio-bias. |
| **CC‑E20‑3 (Suite discipline preserved).** | An edited suite **SHALL** preserve membership set semantics and protocol closure, expose the required steps, and keep gate decisions, logs and publication records with their owners. For a promised joint use, apply §4.6 to the shared configuration, any required transfers and the information and authority available when the protocol requires a choice. | Resolves each operation and makes a claimed handover usable without assigning approval to the suite. |
| **CC-E20-4 (Shared operation-member vocabulary preserves declaration locality).** | If a suite or family claims shared operation, argument, or result vocabulary, one citeable shared locus **SHALL** name its exact member declarations, and every member **SHALL** define its own A.6.1 operation members and binding semantics. Equal spelling or a shared-term citation imports no declaration member or actual binding. | Prevents vocabulary drift without collapsing declaration-local semantics into a suite lexicon. |
| **CC-E20-5 (P2W planning-to-work boundary preserved).** | If a planned baseline uses `SlotFillingsPlanItem` rows, they **SHALL** remain declaration-local content inside one exact `U.WorkPlan`, state planned values or designations for existing declaration members under A.15.3, and include time only when it affects applicability or selection. They **SHALL NOT** assert actual applications or bindings, or contain enactment witnesses, launch values, or gate decisions. No row has an independent identity or edition. | Keeps planning and enactment distinct and replayable. |
| **CC‑E20‑6 (Kernel stability handled).** | If a kernel suite would gain a new required stage, the change **SHOULD** be expressed as a suite variant; if mutation occurs, it **SHALL** include continuity measures (alias docking and explicit delta). | Minimizes E.15 impact radius of kernel edits. |
| **CC‑E20‑7 (Source-supported choice and semantic owner).** | Retain the sources and editions supporting a method/comparator choice. Use SoTA packs, WorkPlan pins and wiring modules when their receiving synthesis, planning or binding/dispatch use requires them. A mechanism-meaning change belongs in the mechanism-subject pattern under A.6.1. | Preserves source support and prevents silent semantic shifts through wiring. |
| **CC‑E20‑8 (Terminology continuity).** | Any rename changing citeable tokens **SHALL** use alias docking and register updates; silent rewrites are non‑conformant. | Preserves reference stability. |
| **CC‑E20‑9 (RSCR triggers + regressions).** | A triggered MIP-run that changes semantics or citeable references **SHALL** emit RSCR triggers and extend the regression envelope over its affected reference, suite, guard/gate, or planned-baseline uses under E.20:4.10. | Makes changed loci and regression obligations explicit and testable. |
| **CC‑E20‑10 (PQG coverage).** | Every MIP-run **SHALL** be reviewed under PQG (E.19) with PCP‑BASE and the triggered profiles implied by the change. | Normalizes review and refresh. |
| **CC‑E20‑11 (Deprecation preserves citeability).** | Any deprecation, supersession, or retirement action **SHALL** preserve citeability of the deprecated token. Affected mechanism epistemes, reservation stubs, suite descriptions, WorkPlan editions, wiring modules, and public locators or aliases remain independently resolvable where applicable and state the direct successor relation or its absence under E.20:4.9.1. A planned-filling row has no independent resolvability, edition, or successor obligation; its local-content locator resolves only through the exact WorkPlan edition. | Prevents broken citations and orphaned semantics without reifying WorkPlan-local content. |

### E.20:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Why it fails | Repair |
|---|---|---|---|
| **Wiring carries semantics** | Part G extensions start redefining what a mechanism “means”. | Meaning becomes edition-fragile and non-local. | Move semantics back to the mechanism-subject pattern; keep extensions as binding only. |
| **Suite becomes a meta-mechanism** | Suite text defines ops/laws or embeds thresholds/decisions. | Collapses suite, mechanism, and gate kinds; creates hidden gate behavior. | Restore suite as description-only; push thresholds to acceptance/gate kind. |
| **Plan becomes enactment** | Declaration-local planned-filling rows contain launch values, witnesses, or decisions. | This destroys the P2W planning-to-work boundary and prevents replay of what was planned versus what occurred. | Keep those rows inside the exact WorkPlan with planned values or designations and only the conditions required by A.15.3; actual application, Work and gate claims retain their separate grounds. |
| **Kernel churn by convenience** | New required stage is added directly to kernel suite membership. | Expands the E.15 impact radius; destabilizes citations. | Prefer suite variant; if not possible, pair with alias docking and explicit deltas. |
| **Token drift by silent rename** | “Just rename UNM to ...” without aliasing. | Breaks citations and downstream reasoning. | Use F.18 alias docking; update the registers. |
| **MIP as gate surrogate** | A MIP-run manifest is treated as a runtime pass/fail result or gate passage. | Governing-definition assignment is being mistaken for project execution or gate decision. | Keep MIP as authoring-side governing-definition assignment; use `A.21` for gate decisions and `A.15` for work or enactment claims. |
| **Governing-definition ambiguity** | “We’ll put it somewhere later.” | Leaves incompleteness and drift invisible. | Name the governing definition up front; otherwise treat as non-normative. |

### E.20:9 - Consequences

**Benefits**
* Mechanism introductions become **trainable and reviewable** because authors can apply the same rule to assign each changed item to its definition.
* Assigning each mechanism meaning to one subject pattern reduces drift. Its semantics stay with that definition.
* Keeps suites descriptive and the P2W planning-to-work boundary inspectable.
* Supports SoTA evolution without destabilizing kernel meaning.

**Costs**
* Introductions use more explicit assignment records (governing-definition map, PQG coverage).
* Some changes will be split into multiple governed edits, which takes additional authoring work.
* Kernel stability discipline can feel “slow” when a team wants a quick mutation.

### E.20:10 - Rationale

Mechanism declarations are high-leverage epistemes: a small change can affect suites, planned baselines, wiring modules, evaluations, and evidence uses. Without a protocol, the corpus tends toward semantic duplication across governing loci, so a reader cannot recover which declaration or neighboring relation changed.

Authors can follow the protocol without tooling. The stable mapping from each change to its governing definition supports later review and refresh.

### E.20:11 - SoTA-Echoing

| SoTA source idea | FPF invariant | Reader use | Rejected shortcut |
| --- | --- | --- | --- |
| Mechanism semantics in A.6.1, effects-handler practice, and refinement-style declaration discipline require an explicit operation, law, admission, and applicability locus. | `U.Mechanism` identity is `<content, EntityOfConcernRef, effectiveReferenceScheme>`; direct subject and range fields, operation algebra, laws, admission conditions, Applicability, and an optional dependency manifest are identity-bearing content. Each reused operation carries declaration-local argument and result declarations; an operation index may be derived from operation designators, while A.6.5 SlotSpecs remain `RelationSignature` content and realization, bridge, evaluation, evidence-use, and publication relations remain neighboring. | When a mechanism is introduced or changed, make the A.6.1 declaration target resolvable before suites, plans, or wiring cite it; state each operation member in its exact operation declaration and handle every neighboring claim under its direct pattern. | Treating suite vocabulary, wiring prose, a card layout, or a MIP manifest as mechanism semantics. |
| Source-informed method evolution needs recoverable grounds and a stable owner for mechanism meaning. | Use G.2, G.10 and G.11 when synthesis, release or refresh is current. A source reference can suffice for a bounded choice; a selected pack retains its own requirements. For example, SLSA v1.2 illustrates provenance and attestation, RO-Crate 1.2 illustrates research-package publication, and the 2024 QDax paper illustrates QD-library practice. A domain claim may need a different source, such as a survey of that domain. Use the source and edition on which the claim depends. | Retain the source or pack contribution and apply the affected refresh or shipping rule. Edit the mechanism-subject definition when its meaning changes. | Hiding a semantic change in wiring or requiring unused packs and plans for a sufficient definition repair. |
| Open-ended and set-valued method evolution may return candidate sets, archives, or selector outputs. | C.18, C.19, and G.5 preserve set-return and selection boundaries; MIP must not force one approved mechanism too early. | Keep candidate mechanisms, selected sets, abstain/reject states, and archive semantics in their receiving loci until a mechanism-governing definition is selected for introduction. | Collapsing open-ended exploration or selector output into one prematurely approved mechanism. |
| Mechanism-related refresh uses explicit pins and trigger kinds rather than restating method semantics. | G.11-style refresh uses edition pins, policy pins, `PathSliceId`, and RSCR trigger kinds; refresh wiring enables comparable reruns but does not redefine the method. | When a mechanism change affects refresh, name the pins and RSCR trigger kinds and keep method semantics in the mechanism or SoTA-pack locus. | Letting refresh wiring become a second method definition. |
| Stable identifiers and modular vocabularies preserve reference continuity. | Names, aliases, lexicons, and stable identifiers preserve citeability; they do not establish mechanism law, admissibility, evidence, or gate fit. Trace each operation and its admissibility conditions to the A.6.1 declaration. A suite can constrain their joint use. A pack can justify a choice and a wiring module can bind it (§§4.6–4.8). | Use alias docking and lexicon updates to preserve references, then return mechanism meaning to the definition that supplies it. | Treating ontology or vocabulary modularity as sufficient mechanism introduction. |

### E.20:12 - Relations

**Builds on:**
* **E.8** (pattern structure and normative authoring discipline)
* **E.10 / F.17–F.18** (lexical registers, twin labels, alias docking)
* **E.19** (PQG/PCP profile-based review)
* **E.15** (change between exact pattern editions, actual-delta classification, affected reach, and edition continuity)

**Coordinates with:**
* **A.6.1** (`U.Mechanism` definition template governance)
* **A.6.7** (`MechSuiteDescription` integrity)
* **A.15.2/A.15.3** (exact `U.WorkPlan` identity and declaration-local planned-filling content)
* **E.18** (`TransformationFlowStructure` values that cite planned baselines)
* **G.Core** (RSCR trigger catalogue)
* **G.2** (SoTA synthesis packs)
* **G.x:Ext.\*** (wiring modules via `GPatternExtension`)

**Constrains:**
* Any change set that introduces or revises mechanisms, suites, planned baselines, or wiring in a way that changes citeable loci.

### E.20:End
