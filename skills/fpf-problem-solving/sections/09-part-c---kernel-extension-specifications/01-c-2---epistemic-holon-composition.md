## C.2 - Epistemic holon composition (KD-CAL)

> **Status:** Stable

**Use this when** you need to combine epistemes for a claim and intended use, or determine what an epistemic change or proposed substitution preserves.

**First useful result.** Start with the conclusion the recipient needs. Work back to the premises and connections that could warrant it (B.1.3 §§4.3–4.4). Must the recipient also produce a particular kind of evidence (§4.3)? A claim about what parts do together can need grounds missing from every separate account. If you must choose the parts or models, use C.39.SA:4. For a change, compare the source and proposed result. What must the change preserve? Return the conclusion, its scope, support and unresolved conditions. Use F–G–R or the CL substitution test where the receiving operation needs it. Identification alone may stop at C.2.1.

**Scope & exports.** A substrate-neutral calculus for composing **epistemic holons** (`U.Episteme`) and reasoning about their change and equivalence.

Exports:

1. Three distinct **assessment aspects**—**Formality F**, **ClaimScope G**, **Reliability R**—for one claim-bearing episteme and stated use.
2. A **pairwise ladder** of **Congruence Levels (CL 0…3)**.
3. Four **Δ-moves** (*Formalise, Change the claim scope, Calibrate/Validate, Congrue*).
4. **Composition rules** (Γ_epist) for aggregates.
5. Propagation laws for CL through mappings and notation relations.

For each F–G–R computation name the claim and its `U.ClaimScope`. Along a path, identify each relation traversed and apply only the loss it warrants (§4.3).

### C.2:1 - Problem Frame

A **`U.System`** is physically embodied and can act. For example, a controller can switch on a pump. A **`U.Episteme`** is a knowledge holon. It can state the result of a pump test. KD-CAL combines accounts. To infer what several systems do together, trace the claim to what each account establishes and what must hold between the systems. For cooling in the installed assembly, how does the flow in the bench test bear on the heat removed in operation? Establish the physical connections with the relevant system and domain methods (§5).

### C.2:2 - Problem

A proof can leave its assumptions untested in the actual system. A program may be taken to entail a theorem. Credit may go to a standard instead of the system doing the work. A score can hide a missing premise, complementary support, contrary evidence or the expiry of an essential test.

### C.2:3 - Forces

* **Universality vs domain idioms.** One calculus must cover physics theories, legal codes, safety specs, algorithms, and formal proofs without flattening their differences.
* **Meaning vs materiality.** The same claims can appear on different carriers. When a historical use depends on a particular source, its provenance must remain recoverable.
* **Deductive vs empirical.** Axiomatic certainty and empirical trust have different evidence-continuity profiles; both must compose.
* **Abstraction vs enactment.** Epistemes constrain action; **systems** act. The calculus must keep the roles distinct.

### C.2:4 - Solution

#### C.2:4.1 - Coordinates, constitution, and neighboring relations

**KD-CAL assessments for one episteme and use.**

* **Formality F.** Do the terms, predicates, semantics and inferences in this expression meet the needs of interpretation, execution or checking? Use C.2.3. Distinguish an expressed derivation from evidence that it passed a checker. Declare any local scale. There is no universal rank of languages or logics.
* **Claim scope G.** Where is the claim asserted to apply, under which assumptions? Use sets of `U.ContextSlice` with ∩, SpanUnion and translation. Under the applicable C.2.2 warrant model only R takes a congruence-loss penalty. Assess changes in F and G separately.
* **Reliability R.** What warrants this claim for this use? **R-claims MUST identify the grounds for that use.** Check assumptions, limitations, relevance windows and B.3.4 currentness where applicable. Apply §4.3 before calculating R. A level of formality cannot substitute for warrant. A proof under axioms needs no empirical score.

 **Congruence Level (CL), pairwise ladder.**
- `CL‑0` **Opposed/Disjoint** (contrastive; no substitution).
- `CL‑1` **Comparable / Naming‑only** (label similarity; no substitution).
- `CL‑2` **Translatable** (structure‑preserving correspondence in a declared fragment with **stated loss**).
- `CL‑3` **Near‑identity** (the declared invariants match).

*CL describes the relation between two epistemes. It has no separate characteristic space and sits outside F–G–R*.

**KD-CAL substitution constraint:** plane preservation and **CL ≥ 2** are necessary for a substitution under this calculus; substituting **type‑structure** additionally requires **CL = 3**. These conditions do not establish suitability for the proposed use.

Name the account to replace and its proposed substitute. Trace the recipient’s inference back to the quantities, relations and rules it uses. Work from what the substitute supplies to what the recipient needs. State the direction of transfer. Establish what corresponds to each required item or how to obtain its contribution another way. Try the inference within the precision and exceptions allowed for this use. State the correspondence rule and tolerated loss under the governing pattern. Check the grounds for relying on the account separately.

When local meanings cross semantic contexts, first test the F.9 Bridge predicate on the F.17 cells for those local meanings; keep the obtaining Bridge, bounded-use claim, and reliance result distinct. A CL value establishes no local system-role-kind membership or assignment.

**Constitution and neighboring relations.** Assess one claim and use of one episteme at a time. Under C.2.1, claim content, one EntityOfConcern and one effective reference scheme identify that episteme through `EpistemeConstitutionRelation`. Recover empirical grounding and edition separately. Section 10 locates the rules for views, expressions, mathematical representations, publications and carriers. For a change of notation, establish the correspondence and what the inference needs preserved.

#### C.2:4.2 - Four Δ‑moves (epistemic motion)

* **ΔF — Formalise.** Make the expression property needed by the receiving use explicit or stricter: resolve terms, supply a predicate or semantics, or express a required derivation. Name the changed property; a different calculus alone establishes no increase.
* **ΔG — Change the claim scope.** Which conditions does the new claim cover that the old one did not? Which are lost? Gains alone widen G (ΔG+), losses alone narrow it (ΔG−). When both occur, the scopes are incomparable by inclusion (A.2.6 §7.6). Changing the granularity of a decomposition affects G only if it changes the set of covered slices. For the level of abstraction of a model, use B.5.MR.
* **ΔR — Calibrate / Validate.** Revise warrant through support that bears on the claim: proof or reasoning, calibration, severe tests, or monitoring as applicable. State what the contribution changes. A formalization alone is ΔF, not an R increase; choosing new inquiry is a separate decision.
* **ΔCL — Congrue.** Establish or revise the congruence relation between **two** epistemes and state its warranted level (CL 0…3) under the declared correspondence rule.
  Moves compose into **paths**. A CL chain minimum retains only the ordered congruence meaning justified by the relation family; it is not a numerical reliability loss.

#### C.2:4.3 - Composition (Γ_epist) and propagation

Let **Γ_epist** compose epistemes `{Eᵢ}` for one declared claim and use. B.1.3 supplies the synthesis/compilation Method; B.3 and C.2.2 govern warrant and scale discipline.

* **R (Reliability).** Separate essential premises, sufficient alternatives, complementary evidence, distinct scope slices and contrary evidence. Check for shared data, assumptions and bias. To calculate R, justify input meanings, scale compatibility, dependencies and the model for this use. Series and parallel arrangements alone justify no minimum, maximum or cap at the best individual support. Without a common model keep the separate grounds and limits.
* **F (Formality).** Check the properties required of the essential expressions and their connecting inferences. Establish that the whole preserves the claimed properties (C.2.3:15.1). Use a minimum as a bound only on a common ordered scale under a rule warranting it. Neither an axiomatic mode nor a `line=formal` tag supplies empirical warrant.
* **G (Claim scope).** Intersect the conditions that required premises place on the same slice. For successive stages, trace the reachable outputs into the next stage. To guarantee delivery, show how the participants can choose and finish with the information, means and authority they will have, meeting any promised deadline (A.2.6 §7.2). Keep the grounds for each supported area. Use `SpanUnion({G_path})` for independently supported areas under A.2.6 §7.3 and C.2.2's type-before-scope rule. Stronger support on the same slices leaves G unchanged. Exclude unsupported slices. Identify any gains and losses (§4.2).
* **CL (Congruence).** Keep each traversed mapping and the ordered meaning of its declared CL visible. A chain minimum is usable where that relation's congruence rule justifies it. A notation, scope-translation, kind, plane, source-local, model-use, or evidence-reuse relation contributes only its own warranted loss. A numerical Φ needs its receiving model; a monotone table or clipped output does not supply one.

When both conditions are necessary for success, their joint probability bounds the probability of success **from above**. Every success lies in the overlap. If the two conditions together suffice, every occasion in the overlap is a success. [B.1.3 §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/04-b-1-3---knowledge-aggregation-synthesis-and-target-scheme-co.md#b1343---invariant-standard-how-the-quintet-applies) derives the bounds when dependence or sufficiency is uncertain. Independence permits multiplication for the overlap. For that product to give the probability of success when both conditions are necessary, the overlap must also suffice up to events of probability zero.

A limited complementary source need not weaken existing grounds. Reconsider affected conclusions in light of contrary evidence. A proof of `A ⇒ P` can stand when evidence against A defeats its application.

**What if a premise changes?** Find each inference that used it. Follow the effect into each use, keeping the grounds of each alternative together ([B.5.RR §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr43---derive-what-follows-after-the-change)). A conclusion can survive on different grounds.

**Which grounds must travel with the conclusion?** Start with what the recipient must be able to produce. If a change only withdraws support, cross out every argument that needs a lost premise, including all uses of a shared source. For each request, group the changes the recipient cannot distinguish in time. Can they still give one answer warranted throughout that group? If they must also give reasons, a proof by cases can work. Establish that the cases exhaust the possibilities and show how the answer follows in each. If they must produce evidence, what can they obtain and supply by the deadline? To hand over one existing report now, cross out any report unavailable or invalid in a case still possible on their information. They must be able to identify and deliver a survivor. With none left, a proof that every case has a valid report cannot secure that handover. If a check or observation is allowed, try one they can make throughout the group. Regroup all possible histories by what the agent choosing next can still distinguish in time, allowing for an inconclusive result or no reply where possible. Can they supply the required evidence in each group, perhaps after further checks? Different findings can call for different evidence. If a branch runs out of time or means, try a different plan. To choose what to retain, [keep what will let the recipient serve any of the groups](132-c-40-op---maintain-opportunities-and-stepping-stones.md#c40op441---which-alternatives-and-tests-must-we-keep-for-a-later-choice). For withdrawals identified before handover, or for deciding which uncertain sources to check under the conditions given there, use [C.29.1 §4.4.2](61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn). If a change introduces contrary evidence, reconsider the force of the surviving arguments too.

Γ respects holon identities and boundaries. Assess permission to act and the value of further inquiry separately.

#### C.2:4.4 - What **must not** be conflated (normative guards)

* **Representation and carrier.** A particular file or sheet can carry the expression. It remains outside the episteme (C.2.1 §§4.0.9, 4.1–4.2, 4.6 and §11 item 11).
* **Work and guidance.** Systems perform Work. Use an existing synthesis when its premises, inferences and grounds apply. To credit its development, distinguish which participants supplied the premises, chose the connection, checked the argument and communicated it. For actual use, find where the recipient relied on the contribution. The same report can arrive too late for one decision and supply the grounds for the next.
* **CL is a qualitative ladder of preservation classes.** Do not average its values.

### C.2:5 - Archetypal Grounding

*What claim must hold here? Which premises do we need together? Which share a source? Where does each apply? Who established the connection, and on what grounds? What can we infer without a common measure of support? Which argument can I still make if a premise changes?*

**System case.** In a battery pack the pumps, sensors and controller form a thermal subsystem. Can it keep the cells within the specified temperature range during fast charge? “This pump, as a component of the cooling loop, delivered the required flow on the bench. To accept cooling of the pack, I still need the flow through the installed loop and the heat it removes under the specified charge conditions.” The installed flow path and operating conditions govern how much of that flow reaches the cells, and the heat-flow model connects heat removal to cell temperature over the fast-charge operating envelope. A validated bound for these conditions could settle the question directly. The model describes the pack. When the installed loop operates, coolant carries heat away from the cells. A.1, A.14, A.22 and A.3.4 govern the system account, B.1.6 its resource totals and C.16 its measurements. Use C.29.BB with the physical law for a heat balance.

**Which reports will the next team need?** Suppose five reports establish the bound directly for particular charging settings. The next team can retrieve only the ones we keep. Initially at most one report can be withdrawn. The team learns of any withdrawal before choosing. They must then present one valid report for whichever setting is requested.

* A covers low and medium. B covers medium and high. C, D and E cover low, high and medium respectively.
* Low forces us to keep A and C. High requires B and D. At medium A and B already give two choices. We can omit E ([C.29.1 §4.4.2](61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn)).
* Now allow a calibration fault invalidating A and B together as an alternative to a single withdrawal. The team still learns which reports became invalid. Keep E too. It could be the only valid report for medium. The argument from installed flow could still settle the temperature question. A request for the report still needs the report. If the same fault could hide the loss, first find a report known to hold across the possibilities the team cannot distinguish (C.40.OP §4.4.1).

**Now suppose the next team can still check a calibration.** They have kept A through D. C and D are confirmed. A and B each depend on approval of the same calibration. No further withdrawals are possible. The team must say whether it holds a valid report for a setting to be named later and supply one if so. Low and high are covered. Only medium needs a check. One verdict on that calibration settles both reports. If A and B instead depend on separate calibrations and all outcomes are possible, either approval suffices but one refusal leaves the other decisive. Secure both answers if you have to ask in advance. A confirmed E would save both inquiries (C.29.1 §4.4.2). A new trial could support the temperature claim. Check whether the recipient may accept a new report.

**Episteme case.** A water authority asks about mean summer air temperature in its river basin in 2041–2060 under a specified forcing scenario. In this climate projection the basin’s climate is the EntityOfConcern. The equations and parameterisations supply claims about it. The reference scheme fixes the basin boundary, aggregation period and meaning of the reported temperature. A separate `U.ClaimScope` states the scenario, resolution and assumptions of the projection. Specify the historical forcings for each hindcast. Any empirical-grounding occurrence names the grounding holon and covered claim subgraph separately. Can the authority get the basin mean from the table? Trace a column to the temperature in the equations and find out how the values were averaged. For an area mean, find how much of each cell lies in the basin. Check whether the cell’s reported mean applies to that portion, or estimate its mean separately on stated grounds. Multiply each applicable mean by its share of the basin area and add the products. Check that the pieces cover the basin once and that the summer periods and time weights agree. With only unweighted totals for unequal areas, check whether the model determines the missing contributions. If they still matter, seek the underlying values or a justified estimate. When composing radiation, cloud, and ocean-mixing contributions, identify which assumptions the projection requires and what each hindcast tests. Shared models or data do not establish independent confirmation. An aggregate R needs the domain quantity and dependency model; otherwise retain the separate tests, assumptions, scope limits, and any disagreements. F describes the required expression properties of the essential constituents and their connections, including the interpretation of the coupled equations.

**Selecting or combining.** Selecting the stronger of two comparable arguments can identify one argument to present. It leaves their combined support to be established under §4.3.

**Changing notation (§4.1).** Suppose a translation makes some variables explicit but drops a required type invariant. Do the remaining rules together still entail it? If they do not, identify the loss. The translation falls below CL 3 for type-structure substitution. Check separately which proofs still go through without the invariant. A claim of correspondence between fields needs grounds for the mapping, and a more explicit notation alone supplies no empirical gain.

### C.2:6 - Bias‑Annotation

* **Metric worship.** Alongside `[F,G,R]`, give the grounds and limits for this use.
* **Category slip.** Use C.2.1 to distinguish what constitutes an episteme and what grounds it. Identify its notation, view, publication form and carrier separately (§10).
* **Analogy inflation.** Test correspondence and preserved invariants before relying on similar names. Apply the CL limits in §4.1.

### C.2:7 - Conformance Checklist

1. **C2-1 (Episteme constitution and neighbors).** Every `U.Episteme` **MUST** satisfy C.2.1 constitution (§4.1). State empirical grounding and edition through their separate relations. Apply the rules in §10 for viewpoints, views, expressions, mathematical representations, publications and carriers. Appearance beside a constitution value in a record supplies no additional identity component or episteme slot.
2. **C2-2 (Assessment meaning).** Any stated or used `[F,G,R]` **SHALL** be recoverable for one claim and use with a brief rationale. Identifying or publishing an episteme does not by itself require this tuple. For F use C.2.3. Declare the scale and mapping for any local rank. Formal validity needs no empirical score. CL is declared for **pairs only**.
3. **C2‑3 (Composition).** Authors **SHALL** identify support roles and dependencies under B.1.3/C.2.2 before combining inputs. Any numerical R or loss **MUST** have justified meanings, scales, assumptions and a receiving model under B.3. Otherwise return separate support and a bounded synthesis. No universal min/max or F-to-R conversion applies. F requires the properties of the essential constituents and their connections to support the claimed whole under C.2.3. For G, intersect the scopes of premises that must hold on the same slice. Where one stage supplies the next, trace the reachable results and establish what the chain can deliver (§4.3). Combine independently supported areas by SpanUnion under A.2.6. For reuse that depends on a changed value or mapping, the actual operation or relation and its warranted limitations **MUST** remain recoverable; do not hide contrary evidence or unsupported scope.
4. **C2‑4 (Cross-notation use).** Cross-notation reasoning **MUST** recover the source and target expressions, their correspondence, and the preservation needed by the inference. A `NotationBridge` edge may record these relations and their limitations. State CL where the receiving rule uses it, including the KD-CAL substitution constraint in §4.1.
5. **C2‑5 (Work performer).** The performer of `U.Work` **MUST** be a System. Keep any guiding episteme distinct from that performer.

### C.2:8 - Consequences

**Benefits.** The recipient can see which support survives a change of claim, scope or expression.

**Trade-offs.** Establishing the dependencies and any calculation model costs work. A bounded synthesis with separate grounds can suffice when no common scalar is warranted.

### C.2:9 - Rationale

Two expressions can convey one claim with quite different demands on the reader. Two arguments can warrant that claim over different ranges, or draw on one vulnerable observation. Separate F, G and R so a change in one respect need not overwrite the others. CL answers the further question of correspondence between two accounts.

### C.2:10 - Relations

* **Depends on:** `C.2.1 U.Episteme: Constitution, Empirical Grounding, and Edition Relations` for episteme identity, the constitution relation, and the separate grounding and edition relations; `E.17.0` for viewpoint selection and `U.View` conformance; `A.6.3.RT.OE`/`A.6.3.RT` for expression construction and scheme changes; `C.29` for an unresolved question about choosing, transferring, or relying on a mathematical representation; and `E.17`/`E.24.PUB` for publication occurrence, form, and carrier.
* **System-related claims:** system composition, boundary, state, conservation, resource, and measurement claims use `A.1`, `A.14`, `A.22`, `A.3.4`, `B.1.6`, and `C.16` as applicable. Use C.29.BB for a balance across a boundary. KD-CAL composes **epistemes** and feeds assurance lenses in Part B.

### C.2:11 - Further applications of §4

For a change of notation, trace what the inference must retain (§4.1). To combine evidence, establish which premises must hold together and where the arguments depend on one another (§4.3). See §5 for applications.

### C.2:End
