## B.1.3 - Knowledge Aggregation (Γ_epist): Synthesis and Target-Scheme Compilation

> **Status:** Stable

**At a glance.** Combine claims and their grounds into one account. What will the recipient be able to conclude, and what could they reconsider if a source withdrew its finding?

**Use this when** a synthesis or its transfer to another reference scheme depends on how claims, models, datasets or arguments are combined. Keep the sources, mappings, conflicts, order and time qualifications open to inspection.

**Not this pattern when.** Use C.2.1 for episteme identity and edition continuity, A.14 for a proper temporal restriction of one unchanged episteme, A.15.1 for Work parts or occurrences, B.1.4 for a bounded aggregation of already recovered order or temporal relations, and B.3 for the assurance claim that consumes the aggregate.

**What changes in practice.** Start from what the recipient needs to establish. If the conclusion is still open, take a finding from one source. Try applying it to the subject and conditions in the question. What could make that answer wrong? Check those possibilities against the other findings (§§4.3–4.4). Use an existing argument directly if it settles that question in light of the evidence and no separate check is required. For a synthesis of evidence, work back to the premises, sources and dependencies to combine. State what they establish together and why. For transfer, check what survives a change of grounds (§4.5). To devise a method across schools use C.39.SMS. Use B.1.3 for the support that account needs.

**Mereology and identity (A.14/C.2.1).** Use **ConstituentOf** for semantic parts. Measure a text or data split on its selected expression or carrier under C.2.1 and E.24.PUB; use **PortionOf** only when those measured entities independently meet A.14:5.1. Use `PhaseOf` only for a proper interval of one unchanged C.2.1 episteme. When a MethodDescription or document episteme's claim content, EntityOfConcern, or effective ReferenceScheme changes, identify another episteme and assert `EpistemeEditionRelation` only when its historical-continuation predicate obtains. Work segmentation uses A.15.1; no **ComponentOf** is used here.

> **Γ\_epist** composes epistemic holons into a single episteme. Preserve provenance and show how each contribution supports or limits the result. B.3 governs assurance calculations.

### B.1.3:1 - Problem frame

* **Holonic foundation.** In the FPF, a `U.Episteme` is a holon whose identity is **knowledge-bearing** (A.1). It can be a **statement/claim**, a **model**, a **theory**, a **specification**, a **dataset with semantics**, or a **compiled claim-bearing synthesis**.
* **Strict Distinction (A.7).** We separate:
  **structure** (what the episteme comprises), **order** (argument flow), **identity and history** (C.2.1 identities and edition relations), **proper temporal restriction** (A.14), **work** (what was spent to produce/validate it), and **values** (objectives/criteria). Γ\_epist composes the episteme's **structure and semantics**. Use Γ\_ctx, Γ\_time, or Γ\_work for the corresponding questions after recovering their required inputs.
* **Mereology (A.14).** For knowledge composition we primarily use **ConstituentOf** (logical or semantic parts), **UsageOf** or **ReferenceTo** (external reliance), and each collection's belongs-to rule for collections such as anthologies or corpora. We do **not** use **ComponentOf** (physical) in Γ\_epist.
  `PhaseOf` may restrict the **same unchanged episteme** to a proper interval when its C.2.1 identity triple remains fixed. Distinct labelled versions or revisions require distinct C.2.1 identities when a discriminator changes and an independently obtaining `EpistemeEditionRelation` for any claimed historical continuation.

  Credit work to the systems that performed it (§4.2). The knowledge they produce has no work-facing system role or assignment.
* **Assurance (B.3).** Keep **F** (Formality), **G** (ClaimScope), and **R** (Reliability) distinct. Identify the meaning, scale, and receiving use of each value before calculating with it. A mapping's **CL** summarizes one relation's fit; its ordinal rank is not a numerical loss of reliability. Preserve provenance and make any unsupported inference or semantic crossing visible. Formality or mode does not supply a missing warrant model.
* **Order/time flavours.** Argument sequences may need **Γ_ctx** (non-commutative ordering of premises to conclusion). Knowledge evolution first uses C.2.1 to identify epistemes and any obtaining edition relations; B.1.4/**Γ_time** may then aggregate already recovered temporal restrictions, relation order, deprecation, or update windows for a bounded use. The aggregation creates neither identity nor continuity. Open B.2 when the recovered facts leave a question about whether the existing whole still carries the current claim or a new whole must be identified; new wording or explanatory gain alone is not MHT.

### B.1.3:2 - Problem

Naive aggregation of knowledge holons causes recurring failures:

1. **Unsupported confidence folds.** Averaging incomparable scores can hide conflict; a compulsory minimum can discard useful complementary support or overstate the probability of several necessary conditions. Both violate B.3 when their inputs and dependency model are unjustified.
2. **Provenance erasure.** Merges that drop sources, methods, or links break **A.10 Evidence Graph Referring** and make results unauditable.
3. **Semantic drift.** Combining mismatched concepts without explicit **mappings** and their interpretation limits can change or obscure the resulting claim despite its formal appearance.
4. **Order blindness.** Arguments with essential **dependency order** (premise ⇒ lemma ⇒ conclusion) are treated as sets; non‑commutativity is lost and results become non‑reproducible.
5. **Semantic-context chimeras.** Combining claims whose local senses or reference schemes differ, without mappings and—when meanings cross—an F.9 Bridge plus a separately warranted bounded-use claim, corrupts claims and inflates **R**.
6. **Category errors.** Applying a physical quantity’s addition rule to truth, or averaging ordinal formality, ignores the value’s meaning and scale. Use A.18 for admissible scale operations, C.16 for measurement and B.3 for the warranted support inference.

### B.1.3:3 - Forces

| Force                                      | Tension                                                                                                                      |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------- |
| **Conservatism vs. Synthesis** | Refuse unsupported assurance gains ↔ retain the contribution of complementary and alternative support. |
| **Universality vs. Domain nuance** | A common composition account across domains ↔ domain-specific semantics and evidence patterns differ. |
| **Provenance fidelity vs. Cognitive load** | Keep the **full trail** of sources and methods ↔ avoid overwhelming authors with bookkeeping.                                |
| **Order/time discipline vs. Flow** | Respect argument **order**, episteme identity and edition relations, and any proper temporal restriction ↔ keep composition usable for day-to-day synthesis. |
| **Parsimony vs. Fit** | Small rule set (A.11) ↔ explicit mappings, use-specific limitations, and justified loss models where needed. |

### B.1.3:4 - Solution — **Terms, operator family, invariant Standard, core rules**

*Which claim do we need about which subject? What does each source contribute to it? What do the arguments share? Which conclusions survive the disagreements? What will the recipient still be able to infer and revise in the new terms?*

#### B.1.3:4.1 - Terms

* **U.Episteme** — a claim-bearing knowledge holon. C.2.1 identifies it through the participant-determined `EpistemeConstitutionRelation` over `<claim content, EntityOfConcern, effective ReferenceScheme>`. These three participant identities determine its identity. Claim content and ReferenceScheme are epistemic constituents; EntityOfConcern is the independently governed subject related through aboutness.

  Empirical grounding uses the separate `EpistemeEmpiricalGroundingRelation`, while text, code, figures, datasets, SCR/RSCR references, publication forms, and presentation carriers remain separately governed provenance, representation, publication, or carrier material.
* **Constitution participants and typed positions.** When the receiving use needs a reusable designation of the EntityOfConcern, C.2.1:4.2.1 supplies `EntityOfConcernSlot` with `ValueKind=U.Entity` and `refMode=U.EntityRef`. It is a participant meaning in the relation declaration, not an internal slot of the episteme. Claim content and effective interpretation rules remain necessary constituents without being additional SlotKinds. A receiving relation declaration that needs `ClaimGraphSlot` or `ReferenceSchemeSlot` must supply each independently governed ValueKind and A.6.5 SlotSpec; the constituent name alone provides neither.
* **Evidence/Provenance Graph** — an A.10 descriptive account whose edges cite independently established direct support, source, measurement or use relations. Display labels such as `evidences` do not create generic relation kinds.
* **Semantic mapping** — the correspondence rule used by this composition. When it crosses semantic contexts, identify the source and receiving F.17 `SchemeSenseCell` values and an obtaining F.9 `Bridge`; keep the proposed use, direction, use-specific rule, permitted loss, and reliance separate. Retain a **CL** summary when the receiving rule uses one, including the applicable KD-CAL substitution or cross-notation reasoning rule in C.2. CL alone neither grants the use nor supplies a numerical penalty.
* **Source and carrier record (SCR)** — a recoverable account of which sources and carriers materially contributed to one identified synthesis or compilation result, and what each contributed. Keep the source versions, methods and carrier information needed to reconstruct that aggregation. The account may be expressed as prose, a table or a graph.

  An account meeting C.2.1's episteme criterion is one `U.Episteme`: its claim content records those participation facts, its EntityOfConcern is the aggregate, and its effective ReferenceScheme determines their interpretation. Apply C.2.1 to its identity: a corrected participation claim changes the episteme, while another layout can express the same claims. Working notes can precede that completed account.
* **Semantic context** — Plain shorthand for the local interpretation basis recovered from one F.17 `SchemeSenseCell` as `<ReferenceScheme, LocalSenseClaim>`. It is not another operation argument or entity. Crossing between two such contexts uses F.9 and the separate bounded-use and reliance steps above.

> **Collection membership.**
> • A collection's rule establishes which epistemes belong to it; belonging is not a semantic argument link and does not by itself make a holon. Use **ConstituentOf** for logical or evidential composition.

#### B.1.3:4.2 - The operator family

Γ_epist has two companion operations with different semantic questions and the composition conditions below. Their declarations contain the values on which the result depends. A performer, local system-role kind, or assignment is not an operator argument: the fold can be specified before staffing and applied in Work performed by different Systems without changing its result semantics. This preserves the design/run distinction under A.15.

When one operation application matters, use A.6.1 for that application and its argument and result bindings.

**Who did the work?** Supplying records, choosing a mapping, justifying it and applying it can be different contributions. Establish the one at issue. Missing attribution for an input or component need not prevent identifying the performer of another contribution or of the whole (§5.1). To establish who used a result follow its actual use (A.10 §4.6).

A claim about who performed the compilation need not identify an assignment. For dated `U.Work` establish each credited System's A.13 basis at the scale of the claim. Apply A.15.1 to the performance history, enacted Method, temporal extent and containing System. Add F.6 for assignment-bound attribution. Omit an unused assignment identifier from a short account only where all relations it uses remain recoverable.

An operation result binding says which value the application returned; it establishes neither production nor first existence of that value, publication, release, acceptance, nor a carrier. Open A.15.PROD or the publication patterns only when one of those separate questions is current.

**Synthesis (design-time semantic fold).** Compose input epistemes into a draft aggregate. The displayed signature is a family template. An operation declaration states which receiving claim, use and composition rules are fixed and how varying values are supplied; it determines the result's claim content, EntityOfConcern and interpretation basis from its admitted inputs. Its domain is restricted by the applicable conditions in :4.4. Ordinary bounded synthesis may state this basis in its explanation without a separate operation declaration.

```
Γ_epist^synth : ( D_know : DependencyGraph< U.Episteme > ) ⇀ U.Episteme
```

* **Domain.** `D_know` designates source epistemes and the relations used in their composition: governed **ConstituentOf**, **UsageOf** and **ReferenceTo** relations; support and derivation relations under their predicates; and collection belonging under each collection's rule. It also identifies the mappings used by the fold. Those relations must independently obtain; graph labels do not establish them.
* **Result.** One synthesized episteme whose claim content, EntityOfConcern, and effective reference scheme satisfy C.2.1. Its ClaimGraph integrates the retained content. Keep material source contributions recoverable, adding the SCR when the receiving use requires reconstruction of the aggregation. State its formal basis, scope, and supported conclusion with limitations.

  Calculate an aggregate R only where B.3 and C.2.2 establish the input meanings, scales, and dependency model. Otherwise keep support separate and return a bounded reasoned synthesis. Neither a higher formality level nor an axiomatic mode requires an invented numerical score or an irrelevant empirical study.

**Compilation (target-scheme fold).** Map one synthesized episteme into one target reference scheme. Recover the operative target rules through C.2.1:4.1.1 and fix them as `S` for this compilation operation. Establish which rules the recipient applies. A source name alone may leave that open (§5.1).

Compare S with the source scheme by its interpreted rules, their domains and dependencies under C.2.1:4.1.1. A different spelling or encoding can express the same rules. A changed semantic rule or domain identifies a different target scheme even when a selected answer agrees; this compilation then identifies the result with that target S.

```text
Γ_epist^{compile,S} : ( E_synth : U.Episteme ) ⇀ U.Episteme
```

`S` is fixed in the operation's declaration. The declaration states how input claims are mapped into `S` and the conditions for admitting the result. The partial arrow means that an identified input episteme alone does not establish an admissible compilation: the mapping, preservation, and reliance conditions in :4.5 must hold. An unresolved interpretation or required mapping leaves the affected compilation unresolved.

* **Domain.** One synthesized episteme whose retained claims can be interpreted in `S` under the declared mapping. For every meaning that crosses semantic contexts, the fold also relies on source and receiving `SchemeSenseCell` values, an obtaining F.9 Bridge, and a separately stated bounded-use claim. Reliance on that claim requires the A.10 evidence-provenance path and same-use `RelianceDisposition` under F.9:4.2: `pass` supports the named use; `degrade` supports only its named narrower use. A named assurance claim additionally requires a B.3 result supporting that same bounded assurance use.
* **Result.** One compiled episteme with explicit mapping and loss information and a C.2.1 identity determined by its claim content, EntityOfConcern, and effective target scheme `S`. The result is not thereby a publication, release, carrier, or accepted artifact.

**When the target must be replaceable.** A receiving use that selects or substitutes a target scheme within one operation needs an independently governed range for that argument. Use C.3 to identify the candidate rules, their identity criterion, and the membership condition required by that use; then declare the argument and its binding conditions under A.6.1.

Range membership does not establish that the chosen scheme can express this input's claims or that a proposed mapping preserves the required meaning. Those application conditions still need :4.5.

E.24.UK:4.2c supplies no admitted general `U.ReferenceScheme` range. Fixing one `S` permits the compilation above without claiming that general range; changing the fixed rules requires reconsidering the declaration, mappings, and affected results.

**Relationship to Γ_ctx / Γ_time.**
If the knowledge fold depends on **argument order**, the internal fold uses **Γ_ctx** for the sequence. If a **temporal storyline** matters, first identify each episteme and any obtaining C.2.1 edition relation; then use B.1.4/**Γ_time** to aggregate only the recovered temporal restrictions, relation order, or applicability windows required by the use.

Γ_epist composes selected episteme inputs, not a label-defined current slice. If the result changes claim content, EntityOfConcern, or effective reference scheme, C.2.1 identifies another episteme. Use B.2 only when construction facts leave a separate existing-whole versus candidate-new-whole question.

#### B.1.3:4.3 - Invariant Standard (how the Quintet applies)

* **IDEM (singleton identity and source-repetition discipline).** Folding a single episteme while preserving its claim content, EntityOfConcern and effective ReferenceScheme returns that same episteme. Repeating the same source or data creates no additional evidence or accidental assurance upgrade.
* **COMM/LOC (Local commutativity / locality).** Reordering independent contributions does not change a result under its declared model. A derivation or other order-dependent argument uses **Γ_ctx**; source order does not establish statistical independence.
* **WLNK (Weakest-link bound).** An unsupported indispensable premise limits the conclusion that needs it. Before using a numerical minimum, establish from the quantity and dependency model whether it gives the value, an upper bound or a lower bound. For the probabilities of necessary conditions below it gives an upper bound. WLNK does not impose minimum over every cited source or every argument.
* **MONO (Monotonicity).** A monotonicity claim names the support change and the model under which it holds. Duplicate data, a contrary result, a changed target population, or the failure of a necessary assumption is not simply “more support”.

**How likely are two conditions to hold together?** Establish probabilities `p` and `q` for the two conditions over the same population of occasions (B.3 §4.4). Every occasion on which both hold counts towards each. Their joint probability `j` therefore cannot exceed `min(p, q)`. Adding the two probabilities counts their overlap twice. Hence `p + q − j` is the probability of at least one and cannot exceed one. This gives

`max(0, p + q − 1) ≤ j ≤ min(p, q)`.

These bounds use only the two probabilities. Any value in the interval gives nonnegative probabilities `j`, `p − j`, `q − j` and `1 − p − q + j` for both, the first alone, the second alone and neither. Narrow the interval when the evidence constrains their dependence. Independence gives `j = p × q`. With estimates, allow for their joint uncertainty.

If success requires both conditions, its probability is at most `j`. How much of that overlap can still end in failure? Let `d` bound the probability of the joint event “both hold and the function fails” from above. Subtract `d` from a lower bound `L` on the overlap. Success has probability at least `max(0, L − d)`. When the conditions together suffice, take `d = 0`. A bound can settle a threshold without a point estimate (§5.2).

If the bound instead concerns failure **among** the occasions with both conditions present, call that conditional bound `e`. At least a fraction `1 − e` of the overlap succeeds. Thus `L × (1 − e)` is a lower bound on success, also valid with zero overlap where it gives zero. To establish a positive target `t` by this argument, we need `L ≥ t` and `e ≤ 1 − t/L`. When that fails, ask which bound is too loose or what other argument could settle the claim.

**Formality and calculation.** Ordinal comparisons remain ordinal. A quantitative calculation requires commensurate inputs and a model for the proposed operation, including any mapping loss; a table of numbers alone is insufficient. Formal derivations state their logic and assumptions, and constructive derivations their proof basis. When no common aggregate is justified, a qualitative synthesis can still give a complete, useful answer to a bounded question.

To design the synthesis, first say what could count for or against the requested conclusion. Follow each needed inference to a premise, observation or rule that can supply it. Identify which contributions are semantic parts of the resulting argument and which sources establish or qualify a premise from outside it. A report about a component and a claim about the enclosing system can contribute together when the system's use of that component warrants the inference. Try a different arrangement with the same local finding. If it changes the conclusion, retain the distinguishing condition or limit the inference. End a branch where an applicable source or general argument supplies the required ground. To teach the synthesis, change a source or use. Check whether each inference still has its premises. For a missing one, follow the work that could establish it to the observation or rule it needs. Look for a source reporting that observation or justifying that rule. If none is available, show what the remaining grounds still support. Explain which earlier contributions still apply and why.

#### B.1.3:4.4 - Core rules for epistemic aggregation (design‑time synthesis)

When computing **Γ_epist^synth(D_know)**:

**1. Provenance preservation.**
   Take the union of the **provenance and evidence graphs**, keeping enough information to distinguish the sources. Trace possible duplicates back to the observations, derivations or source editions they represent. Count each established contribution once while retaining each use of it. If identities remain uncertain, check what follows under each possible grouping. Equal values alone need not come from one observation. Keep every claim in the aggregate traceable to its sources and methods. Preserve the material sources and methods on which each retained claim relies, including contrary evidence that bears on it. For a claim about all eligible contributions or about their absence, give the selection rule and establish why a missing contribution cannot change the result. A complete register, an applicable general argument or a sufficient bound can establish that coverage. A question about one documented contribution can be settled by that contribution.

**2. SCR construction.**
   Keep a recoverable account of every material source contribution, method, mapping and dependency. Include carriers and source versions where their identity, currentness, integrity or participation matters to the named use. When that use requires reconstruction of the aggregation, retain the SCR and the information needed for that reconstruction.

   Use the developing record to expose a missing source, shared data or an unsupported inference. Keep contrary contributions visible under rule 4. Pass the recoverable account with the aggregate or through resolvable references. When a source changes, reconsider the retained claims that depended on it. For several uses, follow A.10 §4.6c and [identify the direct uses](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10144---confirm-direct-reliance-before-following-reach), including choices that affected what could enter this synthesis. For a change the recipient will have to assess later, see §4.5.

**3. Object alignment.**
   Identify the result's one **EntityOfConcern**. Reuse the same already identified entity when the inputs concern it. A governed least common ancestor in a domain taxonomy may support that identification, but the calculation does not create the entity. If the claim requires a collection, relation occurrence, or other joint subject, identify that entity under its pattern and show that its identity rule obtains. A list, dependency graph, shared label, or mapping cannot create a joint subject; if none is governed, stop with the missing composition governor instead of inventing a generic composite entity.

   Record the semantic mappings, their limitations, and any **CL** summary required by the receiving rule, without merging homonyms.

**4. Recover the support relation before combining.**
   For the claim and scope, distinguish:

   * **Indispensable premises:** the conclusion requires each named premise. A missing or defeated premise blocks that inference, not every narrower conclusion.
   * **Alternative sufficient arguments:** each sufficient argument can support the conclusion; expose shared premises, datasets, assumptions, and failure causes. Different argument names do not prove independence.
   * **Complementary evidence:** a source may constrain a rival explanation, magnitude, uncertainty, or applicability without being a necessary premise. A limited additional study need not lower the existing support.
   * **Different scope slices:** retain their populations, outcomes, conditions, and time extents separately unless an explicit transport or combination rule supports the joint claim.
   * **Counterevidence:** retain credible results that conflict with the proposed conclusion. Weak support, absence of decisive support, an uninformative study, and evidence against a claim have different consequences.

   Trace agreement back to data and methods. Count shared evidence once. What possible explanation of one finding would also account for the other? Check which assumption, source of error or selection of observations they share. Follow the effect of that shared condition through each method. Could both omit or misclassify observations, or shift their estimates in the same direction? Check whether the available records or error bounds allow that explanation. Where one result can rule out an explanation still possible under another, give the consequence for the receiving claim. If none fits both findings, examine the conflict under rule 6. If the alternatives cover the possibilities and every surviving explanation warrants the claim, the combination can settle it even when neither result suffices alone. See §5.1 for a comparison where the evidence still leaves more than one explanation open.

**5. Compose under the receiving model, or synthesize without a score.**
   Assess F under C.2.3 from the expression properties of essential constituents and their connecting inferences. A minimum applies only under a justified composition rule on a shared local ordered scale; it concerns that expression assessment, not R. Form G through the applicable C.2.2/A.2.6 scope rules; adding a study does not by itself extend applicability. For R, name the target quantity, compatible scales, dependencies, and warranted operation under B.3/C.2.2. This can justify a bottleneck minimum, a sufficient-argument choice, a probabilistic calculation, or a statistical synthesis; none is the universal default.

   For a relied-on mapping, retain its use limitations and any CL summary consumed by the receiving rule. A numerical loss function needs a receiving model that establishes its meaning, units, calibration or derivation, and assumptions. An ordinal CL rank, a monotone penalty table, or clipping to [0,1] supplies none of these. If no such calculation is justified, retain the separate support and mapping limitations in a reasoned synthesis; no penalty table or new study is required merely to return that result. A receiving assurance threshold applies only to the quantity and use for which it was justified.

**6. Conflict detection and disposition.**
   Recover what each source asserts about the same subject under the same conditions. Can the assertions hold together? Check the scope of a disagreement about magnitude separately from the direction of the effect. A difference between estimates can arise from uncertainty even when the underlying quantity is the same. Resolve a scope or interpretation difference only where the evidence establishes it. Otherwise retain explicit links between conflicting assertions and narrow, qualify or withhold the affected conclusion. A numerical synthesis needs a model that accounts for the disagreement. Open B.2 only if construction facts leave a separate whole-reidentification question after the existing-whole explanation check.

   **When a report can change the work**, keep the proposal on which a forecast depended. Trace what the recipient changed after receiving it (C.43 §4.1.1). A prediction about carrying out the original proposal and an observation under a revised one can both hold. To assess the original prediction, look for evidence under its stated conditions. To assess the revision, compare the courses of work on a common basis, including what the warning itself set in motion.

**7. Handling axiomatic and world-facing support.**
   Retain each episteme's support and any mode declaration needed by the receiving use:

* For an **axiomatic** input, empirical R may be N/A. Keep the proof, its conclusion under the stated axioms, and its formal validity; `line=formal` is a useful tag, not a conversion rule. **Do not set R to F.** A local ordinal formality summary describes only its declared ordinal meaning. Any value proposed for an R calculation needs a receiving model establishing meaning, scale, conversion, and assumptions; rescaling a formality rank into [0,1] is insufficient.
* For a **postulative** input, retain its warrant and empirical or other support as applicable. Apply a B.3.4 currentness or decay policy only to the support whose use consumes that policy; changing the mode creates neither evidence nor a conversion model.
* When the receiving use requires a mode classification, apply its rule to the support operative in the claimed conclusion. Under the axiomatic/postulative distinction, if all operative inputs are axiomatic, the conclusion is axiomatic; an operative postulative input makes that conclusion postulative. Keep any formal subclaim separately usable. A proof about a model supports a claim about a real system only with the needed model-to-world assumptions; evidence violating those assumptions remains visible.
* **What could a proof and a trial miss together?** For a claim about every operation, establish that the model covers the behavior in scope, that the proof's assumptions hold there and that its conclusion entails the result needed in use. Try to keep the proved property true while varying the result for the recipient. If the test compares against the same model, it can share the omission. Identify what the recipient must obtain. Seek grounds that distinguish obtaining it from merely satisfying the model. If that distinction needs observation, [observe the receiving work](../05-part-a---kernel-architecture-cluster/38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a44---solution---one-bounded-comparison) where the outcomes would differ. Reuse the proof where its grounds hold. Establish each remaining case separately or narrow the conclusion (§5.2).
* **Constructive derivations.** State the chosen proof basis and the correspondence needed by the conclusion. An induction proof may use its stated non-UF foundation. A UF-based equivalence claim supplies the required equivalence or isomorphism witness and the structure that the receiving theorem needs preserved. A lossy mapping cannot transport a theorem that depends on an erased distinction. If the required proof basis or correspondence is unavailable, leave that inference unresolved while retaining independently supported conclusions. A CL summary describes mapping evidence; it establishes neither equivalence nor theorem transport.

**8. Order-aware arguments (optional).**
   If the conclusion depends on premise or derivation order, identify the ordered relations and positions, declare the **OrderSpec**, and retain the branch, join and independence conditions needed by the argument. Use B.1.4:4 to check the bounded aggregation and its determinacy under those conditions.


**9. Account for resource use separately.**
   When the receiving question requires a resource account for computation or collection, use B.1.6/**Γ\_work** and reference that account separately from the epistemic support.

#### B.1.3:4.5 - Core rules for target-scheme compilation

When computing **Γ_epist^{compile,S}(E_synth)**, retain the fixed rules `S` and the mapping used for this input:

**1. Reference-scheme bindings.**
   For each operative concept, unit and claim, trace how the source establishes it and what the recipient could infer in **S**. Check that the intended inference still holds within its required scope and that the new wording respects its limits. Where a case just outside the source conditions is possible, try it. If the wording extends the claim to that case, restore the condition or withhold that transfer. Map every operative concept, unit and claim into **S**. Record the mapping, its limitations and any **CL** summary required by the receiving rule. For a meaning that crosses semantic contexts, name the source and receiving `SchemeSenseCell` values, the obtaining F.9 Bridge, the proposed use, direction, use-specific rule, and permitted loss; establish reliance separately.

   C.2.1 identifies the compiled episteme from its resulting claims, EntityOfConcern, and target scheme. A changed identity discriminator identifies another episteme; it does not by itself open a whole-reidentification question.

**2. Re-express the assurance basis.**
   Re-express F, G and the support account in **S**. Preserve the formal conclusion and empirical limitations separately. Recalculate R or mapping loss only with the meanings, scales and model required under B.3/C.2.2. Otherwise retain the separate support and bounded synthesis. A change of expression or formality adds no warrant by itself.

**3. Compilation trace.**
   Carry the recoverable source-contribution account with the compiled episteme or through resolvable references. Add carrier hashes or other reconstruction details when the receiving claim requires carrier integrity or replay of the compilation. Require independent re-hash verification when the receiving claim needs independent carrier-integrity evidence under B.3 or an applicable B.3.3 assurance profile. A level label alone does not select that check. The trace establishes neither publication nor release.

**4. Order/time hooks.**
   If the compiled conclusion depends on derivational order, carry the ordered relations, positions and **OrderSpec** required by that use. If it selects knowledge for a time-bounded use, name the C.2.1 episteme identity and link to the already recovered proper temporal restriction, edition relation order, applicability window, or B.1.4/**Γ_time** aggregation used.

**Could the recipient still revise the conclusion?** Work back from a change they might have to assess. If you express an intermediate concept without naming it, take a step that depends on it. Trace the step in both accounts to the source claims that can support it, separately or together. Try withdrawing one of those sources. Compare the answers they could derive under each account. Reassess each argument that used a corrected result. Identify the alternatives with independent grounds. An unsupported conclusion need not be false.

**When each required point has alternative sources**, there is a short test. Hold the claim and use fixed. Take the same finite set of records. In each account ask what must be established. For each point ask which records, taken one at a time, would establish it. Put them in one group. A record can serve several points. Suppose the support suffices exactly when every group has at least one remaining record. Start with full support in both accounts and assume for now that any records can be withdrawn separately or together. Keep all other contributions and the rules fixed.

1. Take one group in the receiving account. Suppose just those records are withdrawn. Does the original account also lose support? It does exactly when this group contains a whole original group. Otherwise you have found a loss in transfer.
2. Do this for every receiving group. If all pass, any loss of support in the receiving account entails a loss in the original. Every withdrawal that empties a receiving group takes a whole original group with it. This is B.1.1 §4.4 applied to lists sufficient for **loss**. Reverse the comparison to catch unwarranted gains.
3. The smallest group exposing a difference in either direction gives the fewest withdrawals needed to separate the accounts. Any difference requires emptying at least one such group. If each record has one source and any set of whole sources can withdraw, use sets of sources in place of sets of records (§5.3). For linked withdrawals ask whether the restriction permits losing the entire receiving group while keeping at least one record from each original group. One feasible withdrawal proves a loss. To exclude that direction rule it out for every receiving group. A smallest single group need no longer give the minimum withdrawal.

**What can we leave out of a later notice of withdrawals?** Suppose the recipient already knows the original groups and the only question for the notice is whether support remains. Return to arbitrary withdrawals. Drop duplicate groups and every group that contains another as a proper subset. Retaining a record in that subset satisfies the containing group too. The groups left are exactly the minimal losses of support under inclusion. Withdrawing one such group defeats support. No proper subset of that withdrawal contains a whole group. Conversely every loss that defeats support contains a group.

Could the sender report just the number withdrawn in each of several classes of records? Each record belongs to one class. Try exchanging two records in the same class **everywhere** in the list of minimal losses. Do we get the same family of sets, possibly in a different order?

* If every such exchange preserves the family, the counts suffice. Any two withdrawals with the same counts can be matched by exchanges within the classes. Each preserves whether the withdrawal contains a minimal loss. Find a withdrawal matching the counts and use its answer. If none fits, resolve or report the discrepancy.
* Conversely, if the counts suffice, exchanging two records in a class preserves the answer on every withdrawal. It must also take a minimal loss to a minimal loss. If a proper subset of the exchanged withdrawal defeated support, exchanging back would give a proper subset of the original withdrawal that also defeated support. A change in the family thus exposes a distinction the counts must retain.
* To find the largest possible classes, put together records that pass the pair test. If the first exchanges with the second and the second with the third, perform those two exchanges followed by the first again. That exchanges the first and third and preserves the family. Thus the classes fit together. No admissible class can cross them.

This shortens the notice for that question only (§5.3). Retain the source account. [Identifying the evidence that still warrants the claim](17-b-3---is-this-claim-supported-for-this-use-trust-and-assuran.md#b348---preserve-time-currentness-and-designrun-distinctions) may require names.

**Could we always name one surviving argument from the counts?** Keep the finite setting above. Assume the counts are our only news of withdrawals, any withdrawal is possible and we know how to build an argument from sufficient records. We must report loss of support or name particular records still sufficient. Apply the exchange test first. If any exchange fails, the counts cannot even settle whether support remains. Otherwise check each class again. Does any minimal loss contain two records from that class?

* If so, withdraw just that loss except for one of the two. Support remains. Now keep the other one instead. The counts agree. Any argument that could be named on those counts would use only records surviving both withdrawals. Those are exactly the records outside the minimal loss. They do not suffice.
* Otherwise each minimal loss uses at most one record per class. Keep only the classes with zero withdrawals. If these still support the claim, use them to give the argument. If they do not, some minimal loss lies entirely in classes with withdrawals. In that loss exchange each record for an actually withdrawn one in its class. These exchanges can all be made because the classes are distinct. By the exchange test the result is still a minimal loss. The actual withdrawals therefore defeat support. This tells us which records to rely on without learning the other names.

For restricted withdrawals, use **all** the withdrawals still possible on the reported counts. If none fits, check the notice and the restrictions. If every one defeats support, report the loss. A mixture of loss and survival defeats a rule using only those counts. If every one preserves support, set aside every record withdrawn in **any** of them. What remains is exactly what an argument named on those counts can rely on. Can you build one from it? For groups of alternative sources, the remaining records must meet every group. If one of three interchangeable records has been withdrawn, each pair of possible withdrawals has a common survivor but all three together have none. Intermediate exchanges need no longer be possible. For other sufficient arguments, [find the minimal losses](31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion) when support survives additions, or test the answers themselves under the applicable inference rules.

Compare groups directly even when many arguments can support the claim (C.39.SMS §4.4). If you have a complete list of **alternative sufficient arguments**, take the premises of each original argument alone. Can the recipient still justify the conclusion? If every such combination is allowed and support survives additions in both accounts, this test suffices. Every adequate collection contains the premises of at least one of those arguments. A recipient who can use them can still reach the conclusion with the other material present. Otherwise compare conclusions on allowed combinations, including counterevidence. Check both directions for equivalence. When the losses are known, set aside every argument that used a lost premise. Return a surviving argument with its mappings and grounds when you can identify one. With partial information, first establish that at least one withdrawal fits the report (A.10.1 §4.4). Distinguish knowing that some argument survives from knowing which one to present. For the latter, find one that survives every withdrawal still compatible with the report. If none survives in a particular case, work back from the missing points to what the recipient could still establish (§4.4). A correction can also introduce counterevidence or change a rule. Reassess the affected inferences under that change.

### B.1.3:5 - Archetypal grounding

#### B.1.3:5.1 - Episteme — **Heterogeneous evidence into a guidance statement**

This is an evidence-composition case, not a clinical recommendation. The receiving question concerns a treatment's pain outcome for an identified acute low-back-pain population within six weeks. The population and outcome, not a label or taxonomy operation, identify the subject.

* **Inputs:** `E₁` is a randomized trial, `E₂` an observational study, and `E₃` a mechanistic model. Retain their designs, findings, uncertainty, assumptions, and scope. A bare “R=0.84/0.55/0.60” list has no declared common quantity here and cannot support a numerical aggregate. Likewise, “medium/wide/narrow” is not a substitute for ClaimScope.
* **Synthesis:** record the source findings and the protocol, dataset or analysis details on which the synthesis relies. Include carrier information when the receiving use needs it. Establish any dosage or outcome mapping from its measurement basis; units named mg and IU do not themselves establish a conversion. Keep chronic cohorts and different outcomes separate unless a warranted transport relation supports the receiving claim.
* **Necessary-premise case:** if the proposed inference requires an outcome mapping that is unsupported, withhold that mapped inference. Retain the trial's narrower source-scale conclusion rather than discard every source.
* **Complementary case:** a limited `E₂` may help assess a confounding explanation left open by `E₁`; `E₃` may constrain a mechanism without establishing the clinical effect size. Explain those contributions and their limits. The minimum of three unexplained scores neither captures them nor defeats the existing trial conclusion.
* **Dependence case:** if two reports reuse a cohort or share an outcome-measurement bias, do not count them as two independent confirmations. Different designs alone are insufficient to establish different biases.
* **Contrary-result case:** a credible `E₂` result conflicts with `E₁` in an overlapping subgroup. Keep the disagreement. Different baseline severity is a possible explanation only to the extent supported by the sources. Narrow or qualify the guidance claim; do not average the conflict away or call it an uninformative study.
* **Completion:** return the bounded guidance statement with its distinct supporting contributions, contrary result, scope, and unresolved interpretation. No common quantitative model has been supplied, so no aggregate R is returned. Whether another study is feasible and worth its total burden is a separate question (C.11.DUA §4.2). Use C.19.2 for the effort of applying a method and C.11 for a choice among options. This synthesis can finish without choosing a study.

**Completion of the case.** Use the following invented findings only to illustrate the synthesis. `P` is the trial's enrolled acute low-back-pain cohort; `S` is its identified high-baseline-severity subgroup. `E₁` reports lower pain at six weeks with intervention X than with its comparator, both in P and in S. Suppose the authors of `E₂` use a separate observational cohort to estimate that six-week contrast for S. The comparison assumes their transfer to S is warranted. In this constructed case, its reported uncertainty interval excludes the range of benefit supported for S by `E₁`. The estimates disagree on the size of the effect in S. Both could still indicate benefit. The designs and enrolled people differ, and the sources have not resolved confounding or another explanation of the difference. `E₃` supplies a mechanism compatible with benefit but no clinical effect estimate. No common quantitative support model is available.

The resulting guidance statement is: “The trial supports lower recorded pain at six weeks for X versus its comparator in P. The trial and the observational estimate disagree about the size of the six-week contrast for the target subgroup S. Report the two subgroup estimates with their respective designs. As a possible explanation of benefit, the mechanistic model E₃ shows how the effect could occur while leaving its size and the conflicting subgroup findings unresolved.” The source-contribution account retains all three contributions.

A supported explanation of the disagreement or a corrected source result reopens the affected claim. A request for another population opens a separate question and synthesis. Identify the new claim, its subject and scope (C.2.1; A.2.6), and establish the evidence or warranted transport needed for that use. The request alone leaves the result for P unchanged. This is a completed bounded synthesis of the fictional findings, not advice to use X.

For **Γ_epist^compile**, map the retained claims into the journal's scheme, carry the same limitations and any justified recalculation, and preserve the source-contribution account with any SCR or carrier-integrity details required by the receiving use. C.2.1 identifies the target-scheme episteme “Guidance Statement v1.0”; later journal publication remains a separate occurrence.

**Can we credit the compilation?** The name of the journal alone leaves its interpretation rules open. Suppose a researcher shows how the team mapped the outcomes of anonymous records under those rules. The editorial office’s work history establishes that it compiled the statement even though the editor of one entry is unknown. “The engineer compiled the guidance” would require evidence about that engineer’s work. The office’s contribution and the researcher’s explanation do not establish it (§4.2).

#### B.1.3:5.2 - Episteme — **Controller proof and a real protective function**

* **Inputs.** The team designs the controller's behavior as [acceptance tests](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). The team also has a hazard analysis, test logs and a proof of controller property P under assumptions A. If an earlier specification records an obligation, keep its scope and authority. Preserve each source's formal basis and support. No common R scale follows from the labels or formality levels.
* **Formal receiving question:** “Does A entail P in the stated model?” Retain the valid proof and its assumptions as the useful result. An empirical study is not needed to turn that result into an invented empirical R; F describes the expression properties; the probability that the actual controller is safe needs its assurance basis.
* **What reaches the installed system?** Suppose a recorder must preserve the last complete measurement when the next write is interrupted. The controller must select the address of that record. The proof establishes that selection under A. A trial that compares only the selected address with the model's prediction can pass even if the write also damages the previous record. In the recorder test, interrupt the write and read the selected record back. Compare it with the last complete measurement. If it differs, the controller's selection may still be right. Check which writes can affect the retained data (§4.4, rule 7).
* **How far does the proof reach?** Establish that the installed controller implements the model under the conditions of use. If the logs reveal a case outside A, the theorem A ⇒ P still holds. Use other evidence to check protection in that case. A successful read in one trial establishes that result for the trial. To rely on it across interruptions, establish what covers the other writes and interruption times.
* **Threshold case:** a receiving acceptance clause requires a justified probability of at least 0.95 for the real protective function. Substituting a high F or its rescaled value cannot meet it. A declared ordinal checkability comparison remains usable as an ordinal comparison. Acceptance can follow from a justified lower bound at or above the threshold. An upper bound strictly below it establishes failure to meet the clause. Where neither conclusion follows, return the narrower formal result and identify the unresolved system assurance.
* **What is already ruled out?** Suppose the recorder can recover the last complete measurement only by selecting its address and reading the intact record there. For the population of interrupted writes covered by the clause, suppose the probability of selecting that address is 0.9 and the probability that the record there stays intact is also 0.9. Under independence the probability of both is 0.81. The function can succeed only when both hold, so its probability is at most 0.81. This rules out even a proposed threshold of 0.85. The probability of success equals that of the conjunction exactly when the probability of failure with both conditions present is zero. Without independence the probability of both lies between 0.8 and 0.9. Even one necessary condition with probability 0.9 rules out the 0.95 threshold. The formal proof remains available under its own assumptions.
* **What would suffice?** Consider the proposed threshold of 0.85 separately, with the same marginal probabilities but without assuming independence. Suppose joint observations and an applicable argument establish an overlap of at least 0.88. Then a conditional failure bound of `1 − 0.85/0.88 = 3/88` within that overlap would suffice. A bound of 0.03 there gives at least `0.88 × 0.97 = 0.8536`. This lower bound alone would leave 0.95 open. The upper bound of 0.9 from either necessary condition rules it out. A failure rate measured on a different mix of writes would need grounds for transfer (§4.3).

For **Γ_epist^compile**, map the retained claims to the certification scheme. Where local meanings differ, identify source and receiving `SchemeSenseCell` values, test the F.9 Bridge, state the bounded certification use and permitted loss, and establish relied-on use separately. C.2.1 identifies the resulting episteme. Certification, authorization, a publication occurrence, and system protection remain separate claims.

To make the target choice explicit, fix `S_cert` with two interpretation rules: “proved under A” states `A ⇒ P` in the named model; “protection established in service” states that the installed system delivers the protective function in the named operating conditions. The proof input can be compiled into the first statement with A retained. It cannot supply the second statement without the model-to-world and assurance basis already identified above.

Reformatting the document that describes these two rules leaves `S_cert` unchanged. If another target reads “proved” as an unconditional claim about the installed system, that is a different scheme: the earlier mapping of the proof is inadmissible there, while the original theorem remains available.

Selecting that target within one replaceable-scheme argument also requires the declared range membership; matching its document format establishes neither membership nor an admissible mapping.

#### B.1.3:5.3 - Knowledge composition and system aggregation

| Aspect | Knowledge composition (B.1.3:4) | System aggregation decisions (B.1.2:4) |
| --------------- | ---------------------------------------------------------------- | -------------------------------------------- |
| What is combined? | Claims, models, datasets and arguments, with their provenance and semantic relations | Proposed or established relations among parts and material portions, their assembly and contributions across the boundary. Use the aggregation or inference rule for the particular characteristic of the whole (B.1.2 §§4.1–4.4) |
| Conservatism | Support roles, dependence, and mapping limits under the named B.3 model; no invented aggregate | Use WLNK where the physical model warrants a weakest-part bound. For alternatives, check what can disable them together and who can engage a working one in time |
| Fit | Semantic mappings and their calibration evidence, with a separately warranted receiving use | Interfaces, crossings and compatibility choices under B.1.2:4.3 and their relation rules |
| Order/time | Argument order; C.2.1 episteme identities and edition relations; A.14 proper temporal restrictions; B.1.4 aggregation of recovered order or temporal relations | A.15.1 for assembly Work and its temporal parts; A.14 for proper phases of enduring carriers; B.1.4 for aggregation of recovered order or temporal relations |
| Work/cost | Resources spent in synthesis, compilation or validation Work, aggregated under B.1.6 | Resources spent in assembly or operation Work, aggregated under B.1.6 |

**Example of a lost distinction.** In [B.1.2 §5.0](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1250---who-chooses-the-test) a team needs a test at a particular input. Suppose now that two laboratories each report separate tests at 9 and 10. Each record identifies the version, input and result. For this version the developer needs a report on **each input**, from either laboratory. An editor groups the records by laboratory. The recipient now checks for a report from **each laboratory**.

With all four records, or after any one withdrawal, both checks succeed. Suppose both records for 10 are withdrawn. Both laboratories are represented but the developer must recover a result for 10. Withdrawing both records from one laboratory would leave both inputs covered yet fail the recipient's check. Two withdrawals are necessary and sufficient to expose a difference. If withdrawals are by laboratory, either laboratory covers both inputs. The recipient's rule requires both laboratories. Losing one laboratory now separates the accounts in one event.

**Back to the transfer.** Keep the link from record to input when reports must establish input coverage. The recipient can regroup the records even if the publication sorts them by laboratory. If a fresh test is needed, use B.1.2 §4.3 to decide whether the recipient can secure that test. If the test ran, establish separately whose result informed the decision.

**Could the notice give counts alone (§4.5)?** The two minimal losses for the developer are both records for 9 and both for 10. Exchanging laboratories at the same input preserves this family. Report the number withdrawn at each input. Either count reaching two defeats coverage. Counts by laboratory alone can conceal that failure. If each laboratory withdraws one report, both could have withdrawn 9, or one could have withdrawn 9 and the other 10. Exchanging the inputs at just one laboratory changes the family.

Now require all four reports. Each single withdrawal defeats coverage. Any exchange permutes the four minimal losses, so the total number withdrawn suffices. Return to the original question if a recipient needs to recover a particular test result or attribute it to a laboratory.

### B.1.3:6 - Proof obligations (normative)

**At synthesis (Γ\_epist^synth):**

1. **PO‑SYN‑PROV.** The **provenance/evidence graph** MUST be preserved (union with de‑duplication); every retained claim remains traceable to its material sources and methods. An SCR MUST be retained when required to reconstruct the aggregation for its named use.
2. **PO-SYN-OBJ.** The result **MUST** name one EntityOfConcern already identified under its pattern. If the synthesis depends on several inputs as a joint subject, its collection, relation, or whole identity **MUST** be independently governed; a list, graph, label, or mapping is insufficient. Every semantic mapping used by the fold **MUST** be declared with its limitations and any **CL** summary required by the receiving rule.
3. **PO-SYN-CL.** Every mapping used in the support account **MUST** retain its use limitations and any CL summary consumed by the receiving rule. A numerical loss **MUST** have a receiving model establishing its meaning, scale, derivation or calibration, and assumptions; ordinal ranks and monotonicity alone are insufficient. The summary neither establishes an F.9 Bridge nor grants use.
4. **PO‑SYN‑R.** The result **MUST** distinguish indispensable premises, sufficient alternatives, complementary support, scope slices, and counterevidence where present. When it makes a claim covering every eligible contribution, the grounds for coverage must support that claim. An aggregate R **MUST** have warranted input meanings, scales, dependencies, and an operation under B.3/C.2.2. Otherwise retain separate support and a reasoned bounded synthesis. Neither F nor a mode tag supplies an R conversion.
5. **PO-SYN-CONFLICT.** The result **MUST** retain credible contrary evidence and distinguish an established scope or interpretation difference from an unresolved conflict. Narrow, qualify, or withhold the affected conclusion accordingly. B.2 applies only to a separately grounded whole-reidentification question.
6. **PO-SYN-ORDER.** If the conclusion depends on order, the ordered relations, positions and **OrderSpec** MUST be recorded. The aggregation MUST satisfy B.1.4:4 for its declared use, including applicable branch, join and independence conditions; determinacy is relative to those conditions.
7. **PO‑SYN‑NOWORK.** When a resource account is required, use B.1.6 and reference its result separately; resource expenditure does not itself establish epistemic support.

**At compilation (Γ\_epist^compile):**

1. **PO-COMP-SCHEME.** The operative target rules **MUST** be identified and fixed in the compilation declaration. If the receiving operation instead accepts a replaceable scheme argument, its independently governed range and binding conditions **MUST** be declared and satisfied for that use. Every active concept and unit **MUST** have an explicit mapping; a cross-context meaning use **MUST** name the F.9 Bridge, separate bounded-use claim, permitted loss, and the A.10 path and same-use `RelianceDisposition` required by F.9:4.2. A named assurance claim additionally requires its B.3 result for that same bounded assurance use.
2. **PO-COMP-ASSUR.** The formal basis, scope, and support account **MUST** be re-expressed in the target scheme without losing their limitations. Any recalculated R or loss **MUST** satisfy the receiving model; otherwise preserve the separate support and bounded conclusion.
3. **PO-COMP-SCR.** The compiled episteme **MUST** keep its material source contributions recoverable. Retain the SCR and the hashes, versions or dates required by a named reconstruction, currentness or carrier-integrity use. This obligation does not assert release or publication.
4. **PO-COMP-ID.** The output **MUST** be identified through its C.2.1 claim content, EntityOfConcern, and effective target scheme. A changed discriminator identifies another episteme. B.2 is opened only for an independently current existing-whole versus candidate-new-whole question, never as a substitute for this identity rule.
5. **PO‑COMP‑ORDER/TIME.** If derivational order is essential, the **OrderSpec** MUST be referenced. If temporal selection is essential, name the C.2.1 episteme identity and reference the already recovered proper restriction, edition-relation order, applicability window, and B.1.4/**Γ\_time** aggregation consumed.

### B.1.3:7 - Conformance Checklist (normative)

| ID            | Requirement                                                                                                                                                         | Purpose                        |
| --- | --- | --- |
| **CC‑B1.3.1** | Every knowledge constituent supplied to Γ\_epist MUST be a `U.Episteme` holon; **ComponentOf** is forbidden; use **ConstituentOf**, **UsageOf**, or **ReferenceTo** for their different claims; use a collection's belongs-to predicate only for collections. | Prevent category errors. |
| **CC‑B1.3.2** | Material sources, methods and their contributions MUST remain recoverable with the aggregate. Preserve any SCR details required by the receiving use. A claim to complete coverage identifies which contributions qualify and what warrants its reach. | Preserve source contributions and required reconstruction grounds. |
| **CC‑B1.3.3** | Any aggregate R MUST follow the justified input meanings, scales, support dependencies, and receiving model. No default min, max, or F-to-R conversion is supplied; absent a common model, retain a bounded synthesis and separate support. | Prevent unsupported assurance and preserve useful non-aggregate results. |
| **CC-B1.3.4** | Contrary evidence MUST remain visible. An established scope or interpretation difference may separate claims; an unresolved conflict must qualify, narrow, or defeat the affected conclusion. Use B.2 only for a separately grounded whole-reidentification question. | Keep the practical effect of disagreement visible. |
| **CC‑B1.3.5** | Any mode declaration consumed by the receiving use **MUST** follow that use's rule and the support operative in the claimed conclusion. Under the axiomatic/postulative distinction, an operative postulative input makes that conclusion postulative; separately supported formal subclaims remain usable. | Preserve the relevant warrant distinction without substituting a tag for support. |
| **CC-B1.3.6** | A cross-context meaning use names explicit mappings, source and receiving F.17 cells, an obtaining F.9 Bridge, a separate bounded-use claim and permitted loss, and the A.10 evidence-provenance path and same-use `RelianceDisposition` required by F.9:4.2. A named assurance claim additionally requires its B.3 result for that same bounded assurance use. **CL** alone never grants the use. | Make semantic crossing inspectable. |
| **CC-B1.3.7** | An order-dependent conclusion MUST meet PO-SYN-ORDER and B.1.4:4. If an episteme history matters, C.2.1 endpoint identities and any obtaining `EpistemeEditionRelation` MUST be named; any proper restriction or B.1.4/**Γ_time** aggregation MUST cite only already recovered temporal relations. | Preserve order, identity, continuity, and temporal integrity. |
| **CC-B1.3.8** | Keep design-time synthesis, target-scheme compilation, one operation application and its returned value, dated Work, performer and any relied-on assignment, production or first existence, publication, carrier, release, and acceptance separately governed. | Preserve semantic and practical boundaries. |

### B.1.3:8 - Anti‑patterns & repairs

| Anti‑pattern             | Symptom                                           | Repair                                                                                     |
| ------------------------ | ------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Unsupported folding** | Incomparable scores are averaged, minimized, maximized, or converted from F | Identify support roles, scales, dependencies, and the receiving model. If none warrants aggregation, retain separate support and a bounded synthesis; do not hide counterevidence. |
| **Provenance amnesia** | Sources, methods or SCR links disappear | Restore the provenance and reconsider affected reliance. Repeat the affected synthesis when its claims, mappings or support calculation depended on what was lost. |
| **Homonym merge** | Different concepts share a name | Recover the local meanings and the proposed correspondence. For a crossing apply the next row. |
| **Unsupported semantic crossing** | Local senses or schemes are mixed without a tested correspondence and use boundary | Declare the mappings; for cross-context meanings identify the F.9 Bridge, separate bounded-use claim, permitted loss, and the A.10 path and same-use `RelianceDisposition`. Retain the additional B.3 result when a named assurance claim is current. |
| **Version soup** | Labels or time slices mix unchanged epistemes, distinct epistemes, edition continuity, publication, and Work history | Apply the C.2.1 identity triple first; test `EpistemeEditionRelation` separately; use A.14 only for a proper restriction of one unchanged episteme and A.15.1 for Work. Then aggregate only the recovered temporal relations the current use needs. |
| **Work stuffing** | Compute/curation cost blended into reliability | Remove the unsupported inference from resource expenditure to warrant. Use B.1.6/**Γ\_work** only when a separate resource-aggregation claim is current. |
| **Orderless proof**      | Derivation steps treated as a set                 | Add **OrderSpec**; compose with Γ\_ctx inside Γ\_epist.                                    |
| **Synergy by narrative** | A new theory or whole is claimed from explanatory gain alone | First identify the synthesized episteme through C.2.1. Open B.2 only if construction and identity facts leave an existing-whole versus candidate-new-whole question. |

### B.1.3:9 - Consequences

**Benefits**

* **Traceable composition.** Every retained claim remains tied to its sources; the **SCR** identifies the carriers needed to reconstruct the aggregate.
* **Qualified synthesis.** Useful formal and complementary support is retained; dependency assumptions, contrary evidence, and mapping limitations constrain the resulting claim.
* **Target-scheme results.** In the chosen reference scheme, can the recipient draw the warranted conclusions and revise them when sources change? Compare which combinations of sources still suffice (§4.5). Release and publication remain separate.
* **Separate composition questions.** Separates **semantic folding** (Γ\_epist) from **order** (Γ\_ctx), **time** (Γ\_time), **spend** (Γ\_work), and **emergence** (B.2).

**Trade‑offs**

* **Mapping overhead.** Establishing correspondences and their limitations costs time and makes interpretation differences inspectable.
* **No forced single score.** Heterogeneous support may remain separate. This makes some comparisons less compact but avoids fictitious assurance and preserves a useful bounded conclusion. B.2 applies only to an unresolved whole-reidentification question.

### B.1.3:10 - Rationale (informative)

* **Epistemic composition is not physical addition.** A missing necessary premise, a complementary study, and a contrary result do different work. The receiving claim and dependency model determine their combination; minimum is not universally conservative.
* **Provenance supports reliance.** Losing a source or SCR link can defeat reconstruction or warranted use while the episteme keeps the same C.2.1 identity. Restore the missing provenance and reconsider the affected reliance. Identify another episteme only when claim content, EntityOfConcern or effective ReferenceScheme changes; source or method claims that form part of the claim content are subject to that same rule.
* **Interpretation matters.** Declared reference schemes and local senses let a reader identify reinterpretation. F.9 governs any cross-context Bridge; C.2.1 governs the resulting episteme identity.
* **Synthesis without a common score.** Explain the joint inference (§4.3), including the support, dependencies, mappings and timing it uses. This can establish a conclusion without imposing a common score. [Gutierrez, Glymour and Davey Smith, *Evidence triangulation in health research* (2025)](https://link.springer.com/article/10.1007/s10654-024-01194-6) support comparing design assumptions and shared biases, checking target-question comparability, and using qualitative comparison when quantitative pooling is unwarranted. This methodological contribution does not supply a universal R formula or make a further study mandatory.
* **What can test a correspondence?** [Fernando et al., *Validating a High-Performance Cloud Object Store with Lightweight Formal Methods* (2026)](https://www.amazon.science/publications/validating-a-high-performance-cloud-object-store-with-lightweight-formal-methods) report using executable reference models in tests of Amazon S3 Express One Zone, including continuing checks across deployments. Adopt that comparison in §4.4, rule 7. Where the model itself may omit part of the intended result, also check what a recipient obtains (§5.2). A further observation, where needed, can reveal a missing check despite agreement with the model. Reconsider its coverage when the installation or use changes. The recording example is a separate construction.

### B.1.3:11 - Relations

* **Builds on:** C.2.1 (episteme identity and independently obtaining edition relations), A.6.1 (semantic operation declarations and application bindings), A.14 (ConstituentOf, collection belonging under each collection's rule, and proper temporal restriction of one unchanged carrier), A.7 (Strict Distinction), and A.15/A.15.1 (Method/Work alignment and Work-temporal law). A.12 is used only when an acting-side distinction is current.

  For attribution of a dated synthesis or compilation apply §4.2 (A.13 and A.15.1, adding F.6 for assignment-bound attribution).
* **Coordinates with:** B.1.1 §4.4 for alternative supports and losses, B.1.2 §4.3 for obtaining a replacement, B.1.4 (Γ\_ctx/Γ\_time inside knowledge folds), B.1.6 (Γ\_work for compute/collection spend).
* **Coordinates with:** F.9 for cross-context Bridges and bounded-use claims; A.10 for reliance accounts and the same-use `RelianceDisposition` required for relied-on Bridge use; B.3 additionally when a named assurance claim is current; A.15.PROD when production, first existence, or completion is current; and E.17/E.24.PUB for publication, form, and carrier. B.2 is used only when construction facts leave a separate whole-reidentification question after the existing-whole explanation check.
* **Used by:** B.3 assurance uses the aggregate's formal basis, scope, and support account, including any justified R calculation and mapping limitations; use C.11.DUA to appraise a demand for more evidence, C.19.2 for the effort of applying a method and C.11 for a local choice.

> **One‑sentence takeaway.**
> **Γ\_epist** traces each claim to its sources, combines their contributions as their meanings and dependencies warrant even without a common score, and tests what recipients can still infer and revise in their own terms.

### B.1.3:End
