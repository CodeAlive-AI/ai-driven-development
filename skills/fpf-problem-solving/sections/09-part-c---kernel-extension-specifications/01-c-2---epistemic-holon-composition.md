## C.2 - Epistemic holon composition (KD-CAL)

> **Status:** Stable

**Use this when** you need to combine epistemes for a claim and intended use, or determine what an epistemic change or proposed substitution preserves.

**First useful result.** Start with the conclusion the recipient needs for the intended use. For a synthesis, work back to the premises and connections that could warrant that conclusion (B.1.3:4.4). A separate claim about each part can need different grounds from a claim about what those parts can do together. When choosing the parts or models is itself at issue, use C.39.SA:4 to decide which distinctions to retain. For a proposed change, recover its source and proposed result. Establish the scope, support dependencies and preservation conditions needed for the conclusion. Return the justified synthesis or change assessment, including any unresolved condition. An adequate synthesis need not have a common numerical R. Apply the F–G–R assessment or CL substitution conditions when the receiving operation uses them. If the question is only which episteme is meant, C.2.1 can suffice; identification or publication alone does not require a KD-CAL assessment.

**Scope & exports.** A substrate-neutral calculus for composing **epistemic holons** (`U.Episteme`) and reasoning about their change and equivalence.

Exports:

1. Three distinct **assessment aspects**—**Formality F**, **ClaimScope G**, **Reliability R**—for one claim-bearing episteme and stated use.
2. A **pairwise ladder** of **Congruence Levels (CL 0…3)**.
3. Four **Δ-moves** (*Formalise, Change the claim scope, Calibrate/Validate, Congrue*).
4. **Composition rules** (Γ_epist) for aggregates.
5. Propagation laws for CL through mappings and notation relations.

C.2.1 identifies an episteme by its claim content, EntityOfConcern, and effective reference scheme under `EpistemeConstitutionRelation`.

Empirical grounding and edition are separate C.2.1 relations. Viewpoint selection and `U.View` conformance use E.17.0; expression construction and scheme changes use A.6.3.RT.OE/A.6.3.RT; use C.29 when a question about choosing, transferring, or relying on a mathematical representation remains unresolved; publication uses E.17/E.24.PUB; a carrier remains a distinct entity.

Every F–G–R computation names the claim and its `U.ClaimScope`. If a path changes scope, notation, kind, reference plane, source-local meaning, model-use basis, or evidence basis, it names the actual relation traversed and applies only the loss that relation declares.

**Formality F** is the assessment of expression properties governed by **C.2.3**. KD-CAL uses the properties required by the receiving operation, with any local ordered summary explicitly declared. It supplies no universal rank of languages or logics.

### C.2:1 - Problem Frame

**`U.System`** (physically embodied and acting) and **`U.Episteme`** (knowledge holon) are two admitted holon kinds. When several accounts bear on one conclusion, use KD-CAL to identify what each account contributes and what connects those contributions. As the primary composition pattern for `U.Episteme`, it lets the reader establish (a) which expression properties an episteme supplies for the receiving use (**F**), (b) where its claim is asserted to apply (**G**), (c) how well that claim is warranted for the receiving use (**R**), and (d) how closely **two** epistemes coincide (**CL**). C.2.1 supplies the constitution test: claim content, one EntityOfConcern, and one effective reference scheme. Grounding, edition, viewpoint, view, representation, publication, form, and carrier remain neighboring objects or relations governed by their respective patterns.

### C.2:2 - Problem

A proof is treated as evidence that an actual system meets its assumptions, or a program as if it entailed a theorem. Warrant becomes opaque when support and its applicable currentness conditions are not explicit. Attributing performed Work to a standard conceals the system that performs it. Aggregation can hide a missing necessary premise, erase complementary support, or conceal contrary evidence behind an unjustified score. KD-CAL keeps constitution, input meanings, any scales used, and support dependencies explicit.

### C.2:3 - Forces

* **Universality vs domain idioms.** One calculus must cover physics theories, legal codes, safety specs, algorithms, and formal proofs without flattening their differences.
* **Meaning vs materiality.** The same claims can appear on different carriers. When a historical use depends on a particular source, its provenance must remain recoverable.
* **Deductive vs empirical.** Axiomatic certainty and empirical trust have different evidence-continuity profiles; both must compose.
* **Abstraction vs enactment.** Epistemes constrain action; **systems** act. The calculus must keep the roles distinct.

### C.2:4 - Solution

#### C.2:4.1 - Coordinates, constitution, and neighboring relations

**KD-CAL assessments for one episteme and use.**

* **Formality F.** The relevant properties of the expressed claim or argument: terms, predicates, semantics and inferences. Litmus: *does this expression supply what the receiving interpretation, execution or check needs?* An expressed derivation and evidence that it passed a checker remain distinguishable.
* **Claim scope (G).** Set-valued applicability over `U.ContextSlice`, with ∩/SpanUnion/translate algebra. Litmus: *where is the claim asserted to apply, and under which assumptions?* An applicable C.2.2 warrant model routes congruence-loss penalties to R; formality and scope changes use their own operations.
* **Reliability R.** Warrant for this claim and receiving use. Litmus: *what supports this conclusion, under which assumptions, and what limits it?* **R-claims MUST identify the grounds that support the claim for the receiving use.** A numerical R requires the B.3/C.2.2 meaning, scale, and model; otherwise retain separate support and a bounded reasoned conclusion. A proof under axioms needs no empirical score, and F cannot be substituted for R. Relevance windows and B.3.4 currentness rules apply where the relied-on support consumes them.

 **Congruence Level (CL), pairwise ladder.**
- `CL‑0` **Opposed/Disjoint** (contrastive; no substitution).
- `CL‑1` **Comparable / Naming‑only** (label similarity; no substitution).
- `CL‑2` **Translatable** (structure‑preserving correspondence in a declared fragment with **stated loss**).
- `CL‑3` **Near‑identity** (the declared invariants match).

*CL is a characteristic of a relation between two epistemes; it is not a fourth member of the F–G–R assurance tuple and it is not a characteristic space of its own.*

**KD-CAL substitution constraint:** plane preservation and **CL ≥ 2** are necessary for a substitution under this calculus; substituting **type‑structure** additionally requires **CL = 3**. These conditions do not establish suitability for the proposed use.

State the substitution, direction, correspondence rule, and tolerated loss under the pattern governing the proposed use, and establish reliance separately.

When local meanings cross semantic contexts, first test the F.9 Bridge predicate on the F.17 cells for those local meanings; keep the obtaining Bridge, bounded-use claim, and reliance result distinct. A CL value establishes no local system-role-kind membership or assignment.

**Constitution and neighboring relations.** For a KD-CAL F–G–R assessment, recover F, G, and R for one claim and use of one C.2.1 episteme. The episteme's claim content, EntityOfConcern, and effective reference scheme identify the episteme through `EpistemeConstitutionRelation`. F characterizes the claim's form; G is the separate `U.ClaimScope`; R relies on evaluation, evidence-use, and assurance relations. Empirical grounding and edition remain separate C.2.1 relations. Viewpoint selection and view conformance remain under E.17.0; expression construction and scheme changes use A.6.3.RT.OE/A.6.3.RT. Use C.29 when a question about choosing, transferring, or relying on a mathematical representation remains unresolved. Publication occurrence, form, and carrier remain under E.17/E.24.PUB. When reasoning between notations, establish their correspondence and the preservation or loss that the inference depends on. Apply C.2.2's R-only penalty rule when its warrant model applies; changes to formality or scope use their own governing operations.

#### C.2:4.2 - Four Δ‑moves (epistemic motion)

* **ΔF — Formalise.** Make the expression property needed by the receiving use explicit or stricter: resolve terms, supply a predicate or semantics, or express a required derivation. Name the changed property; a different calculus alone establishes no increase.
* **ΔG — Change the claim scope.** Which conditions does the new claim cover that the old one did not? Which are lost? Gains alone widen G (ΔG+), losses alone narrow it (ΔG−). When both occur, the scopes are incomparable by inclusion (A.2.6 §7.6). Changing the granularity of a decomposition affects G only if it changes the set of covered slices. For the level of abstraction of a model, use B.5.MR.
* **ΔR — Calibrate / Validate.** Revise warrant through support that bears on the claim: proof or reasoning, calibration, severe tests, or monitoring as applicable. State what the contribution changes. A formalization alone is ΔF, not an R increase; choosing new inquiry is a separate decision.
* **ΔCL — Congrue.** Establish or revise the congruence relation between **two** epistemes and state its warranted level (CL 0…3) under the declared correspondence rule.
  Moves compose into **paths**. A CL chain minimum retains only the ordered congruence meaning justified by the relation family; it is not a numerical reliability loss.

#### C.2:4.3 - Composition (Γ_epist) and propagation

Let **Γ_epist** compose epistemes `{Eᵢ}` for one declared claim and use. B.1.3 supplies the synthesis/compilation Method; B.3 and C.2.2 govern warrant and scale discipline.

* **R (Reliability).** First distinguish indispensable premises, alternative sufficient arguments, complementary evidence, different scope slices, and counterevidence. Identify duplicated data and shared assumptions or bias. A numerical fold requires warranted input meanings, compatible scales, dependencies, and a receiving model. Neither series nor parallel syntax supplies a default minimum or maximum, and there is no universal cap at the best support line. Where no common model is justified, retain separate contributions and limitations in a bounded reasoned synthesis.
* **F (Formality).** Assess the expression properties needed from the essential constituents and their connecting inferences under C.2.3:15.1. The composition must preserve the claimed properties. A minimum is only a conditional bound on a shared local ordered scale with an established composition rule, not a universal value for the whole. Formalization changes its stated properties; neither an axiomatic mode nor a `line=formal` tag converts them into empirical warrant.
* **G (Claim scope).** Intersect the conditions that required premises place on the same slice. For successive stages, trace the possible outputs to the next stage’s conditions and, for a delivery guarantee, establish completion by any promised deadline (A.2.6 §7.2). Keep the grounds for each supported area. Use `SpanUnion({G_path})` for independently supported areas under A.2.6 §7.3 and C.2.2's type-before-scope rule. A new source can strengthen the grounds on the same slices. Exclude unsupported slices and make any gains and losses explicit (§4.2).
* **CL (Congruence).** Keep each traversed mapping and the ordered meaning of its declared CL visible. A chain minimum is usable where that relation's congruence rule justifies it. A notation, scope-translation, kind, plane, source-local, model-use, or evidence-reuse relation contributes only its own warranted loss. A numerical Φ needs its receiving model; a monotone table or clipped output does not supply one.

For example, two necessary independent conditions with probabilities 0.9 each have conjunction probability 0.81, not minimum 0.9. Conversely, a limited complementary source need not reduce the support already available. A credible contrary result changes the affected conclusion. A theorem A ⇒ P remains valid as a formal result while evidence violating A can defeat its use as assurance of an actual system.

Γ remains defined on holons and respects the core's identity and boundary discipline. Its support account establishes neither a new action permission nor the worth of acquiring further evidence.

#### C.2:4.4 - What **must not** be conflated (normative guards)

* **Representation structure ≠ carrier.** Files, PDFs, or repositories are **carriers** outside the episteme; they never count as parts of `U.Episteme` (**see C.2.1:4.1–4.2, :4.6, and :11 item 11**).
* **Work and guidance.** Systems perform Work. An existing synthesis can answer the recipient’s question when its premises, connecting inference and grounds apply. To credit a participant with developing the synthesis, establish what they contributed. Supplying a premise, choosing the connection, checking the argument and communicating it can be different contributions. Credit the work the commission calls for.
* **CL is a qualitative ladder of preservation classes.** Do not average its values.

### C.2:5 - Archetypal Grounding

**Composition rule.** *Compose knowledge by Γ_epist with explicit support roles, dependence, scope, input meanings and any scales used. Use the receiving model for any R calculation; where no common model is justified, retain a bounded synthesis with its separate support and limitations. Identify the episteme by claim content, EntityOfConcern, and effective reference scheme; keep empirical grounding, edition, viewpoint selection, view conformance, representation, publication form, publication occurrence, and carrier in their own direct relations.*

**System case.** In a battery pack the pumps, sensors and controller form a thermal subsystem. The design team uses a heat-flow model and a fast-charge operating envelope to decide whether the subsystem can keep the cells within the specified temperature range. “This pump, as a component of the cooling loop, delivered the required flow on the bench. To accept cooling of the pack, I still need the flow through the installed loop and the heat it removes under the specified charge conditions.” To combine the sources for that decision, trace each premise. The bench report establishes a test result for the pump. The installed flow path and operating conditions govern how much of that flow reaches the cells, and the heat-flow model connects the resulting heat removal to the cells’ temperature under fast charge. A validated bound on that temperature under the specified conditions could also settle the decision directly. The model describes the pack. When the installed loop operates, coolant carries heat away from the cells. A.1, A.14, A.22 and A.3.4 govern the system account, B.1.6 its resource balance and C.16 its measurements.

**Episteme case.** A water authority asks about mean summer air temperature in its river basin in 2041–2060 under a specified forcing scenario. In this climate projection the basin’s climate is the EntityOfConcern. The equations and parameterisations supply claims about it. The reference scheme fixes the basin boundary, aggregation period and meaning of the reported temperature. A separate `U.ClaimScope` names historical forcings, resolution, and assumptions. Any empirical-grounding occurrence names the grounding holon and covered claim subgraph separately. Its representation may include domain equations and a tabular schema; reasoning between them uses their correspondence and any preservation limits. When composing radiation, cloud, and ocean-mixing contributions, identify which assumptions the projection requires and what each hindcast tests. Shared models or data do not establish independent confirmation. An aggregate R needs the domain quantity and dependency model; otherwise retain the separate tests, assumptions, scope limits, and any disagreements. F describes the required expression properties of the essential constituents and their connections, including the interpretation of the coupled equations.

### C.2:6 - Bias‑Annotation

* **Metric worship.** Treating `[F,G,R]` as ends rather than means; mitigation: state the supporting grounds and limits for the claim and its use.
* **Category slip.** Equating a notation, view, publication form, or carrier with claim content, EntityOfConcern, effective reference scheme, or an empirical-grounding participant; mitigation: apply C.2.1 constitution and then the pattern governing the neighboring relation.
* **Analogy inflation.** Presenting naming similarity as identity; mitigation: establish the correspondence and preserved invariants. A claimed CL retains its rung and the substitution limits in §4.1.

### C.2:7 - Conformance Checklist

1. **C2-1 (Episteme constitution and neighbors).** Every `U.Episteme` **MUST** satisfy C.2.1 constitution through claim content, one EntityOfConcern, and one effective reference scheme. Empirical grounding and edition are stated through their separate C.2.1 relations. Viewpoint selection and `U.View` conformance use E.17.0; expression construction and scheme changes use A.6.3.RT.OE/A.6.3.RT, with C.29 for an unresolved question about choosing, transferring, or relying on a mathematical representation; publication occurrence, form, and carrier use E.17/E.24.PUB. None is treated as an episteme slot or identity component merely because a record or notation places it beside the constitution values.
2. **C2-2 (Assessment meaning).** When a KD-CAL F–G–R assessment is stated or used, `[F,G,R]` **SHALL** be recoverable for one claim and use, with a brief rationale. Identifying or publishing an episteme does not by itself require this tuple. F names the relevant expression-property assessment under C.2.3; a local rank requires its declared scale and mapping and is not a global F value. Where R has no justified numerical model, retain its unquantified support and bounded conclusion. Formal validity needs no empirical score. CL is declared for **pairs only**.
3. **C2‑3 (Composition).** Authors **SHALL** identify support roles and dependencies under B.1.3/C.2.2 before combining inputs. Any numerical R or loss **MUST** have justified meanings, scales, assumptions, and a receiving model under B.3; no universal min/max or F-to-R conversion applies. Otherwise return separate support and a bounded synthesis. F requires the properties of the essential constituents and their connections to support the claimed whole under C.2.3; G uses applicable path intersections and supported SpanUnion under A.2.6. For reuse that depends on a changed value or mapping, the actual operation or relation and its warranted limitations **MUST** remain recoverable; do not hide contrary evidence or unsupported scope.
4. **C2‑4 (Cross-notation use).** Cross-notation reasoning **MUST** recover the source and target expressions, their correspondence, and the preservation needed by the inference. A `NotationBridge` edge may record these relations and their limitations. State CL where the receiving rule uses it, including the KD-CAL substitution constraint in §4.1.
5. **C2‑5 (Work performer).** The performer of `U.Work` **MUST** be a System. Keep any guiding episteme distinct from that performer.

### C.2:8 - Consequences

**Benefits.** A compact map for knowledge epistemes; visible support dependencies and limitations; useful formal and qualitative results alongside justified calculations; disciplined reuse across domains with stated correspondence and preservation limits; consistent separation of meaning from material carriers.
**Trade-offs.** Authors must identify the support relation and any calculation model; multi-notation work keeps its relation-specific basis. Some useful syntheses have no common scalar. *Mitigation:* the C.2.1 constitution test and the patterns governing neighboring objects and relations keep the ordinary entry brief while preserving recoverable precision.

### C.2:9 - Rationale

KD-CAL composes C.2.1 epistemes through the relations among their claims and support. Claim content, EntityOfConcern, and effective reference scheme keep episteme identity stable; assessment of expression properties (**F**), claim scope (**G**), warrant for the claim and use (**R**), and pairwise congruence (**CL**) remain distinct in composition. Direct grounding, edition, view, representation, publication, and carrier patterns prevent category collapse. **G** concerns the claim’s applicability; changing decomposition detail changes G only if it changes that applicability.

### C.2:10 - Relations

* **Depends on:** `C.2.1 U.Episteme: Constitution, Empirical Grounding, and Edition Relations` for episteme identity, the constitution relation, and the separate grounding and edition relations; `E.17.0` for viewpoint selection and `U.View` conformance; `A.6.3.RT.OE`/`A.6.3.RT` for expression construction and scheme changes; `C.29` for an unresolved question about choosing, transferring, or relying on a mathematical representation; and `E.17`/`E.24.PUB` for publication occurrence, form, and carrier.
* **System-related claims:** system composition, boundary, state, conservation, resource, and measurement claims use `A.1`, `A.14`, `A.22`, `A.3.4`, `B.1.6`, and `C.16` as applicable. KD-CAL composes **epistemes** and feeds assurance lenses in Part B.

### C.2:11 - Worked mini‑examples

* **Formalization (ΔF).** Recasting a **variational free-energy** narrative into a typed calculus can make its variables, assumptions and inferential relations explicit. State those changes and any corrected scope. A correspondence between biological and ML formulations still needs its own mapping and preservation basis; formalization alone establishes neither that correspondence nor an empirical gain (**R**).
* **Complementary hindcast evidence.** Two hindcast lines supporting a climate projection may address different errors, reuse data, or cover different conditions. Identify those relations before combining them; a maximum may select one attested argument only under that declared meaning, not measure their combined corroboration. Keep disagreement and unsupported scope visible. This illustration supplies no climate-specific reliability model.
* **Preservation across notations.** Suppose a rendering of a **type-theoretic specification** in a semi-formal DSL omits a declared source invariant. State the correspondence, omitted invariant and resulting limit on inference. On the KD-CAL ladder this preservation loss is below CL 3 and cannot justify type-structure substitution under §4.1. A transported theorem requires preservation of the invariants its proof uses.

### C.2:End
