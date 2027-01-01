## A.14 - Mereology: Components, Portions, Aspects & Phases
> **Type:** Kernel mereology and part-whole relation discipline pattern
> **Status:** Stable

**At a glance.** Use A.14 when wording such as *part*, *member*, *portion*, *aspect*, or *phase* could hide different claims. Recover whether the subject is a constructive part, belongs to a collection, is an amount of the same stuff, is one aspect, or is the same holon during a proper time interval before downstream architecture, Work, assurance, or U-kind admission relies on it.

**Use this when.** Use this pattern when a text says that something is part of something else, belongs to a collection, is some amount of the same stuff, is an aspect of one holon, or is the same holon during a time interval, and choosing the wrong relation would change identity, aggregation, responsibility, evidence, or structural grounding.

**What goes wrong if missed.** Teams count members as components, portions as components, aspects as separate wholes, or phases as separate objects; constructive traces and Working-Model relation claims then ground the wrong EntityOfConcern.

**What this buys.** One relation catalogue that keeps constructive components and constituents, measured portions, bearer-dependent aspects, proper temporal phases, and collection belonging under each collection's own rule distinct without inventing a catch-all *aspect* or *member* vocabulary.

**Not this pattern when.** Use the direct pattern when the current question is only a Characteristic (`A.17`), its measurement (`C.16`) or its place in a space (`A.19`), viewpoint or view (`E.17.0`/`E.17.1`), representation or projection (`C.29` or its direct projection pattern), temporal claim without a `PhaseOf` relation (`C.27.TA`), constructive trace (`C.13`), Working-Model assurance grounding (`B.3.5`), meta-holon transition (`B.2`), or general U-kind admission (`E.24.UK`).

### A.14:1 - Problem frame

Start with the use of the word in the sentence. What inference or action needs that relation? Work back to what would make it hold, such as incorporation in a whole or admission to a collection (§4). To count listed spares, trace how the inventory includes or drops an item. To replace a failed part, locate it in the assembly and inspect its connections. These inquiries may lead to the same item and different wholes or collections. Identify each candidate part and whole, or entity and collection, before choosing a relation. Use their normal identity rules. A local system-role kind, Method, Work occurrence, view, or trace does not become a structural part merely because the text calls it one; use its own pattern unless a separate part claim is established.

Four recurring questions then matter:

1. **Quantities vs. parts.** Engineers routinely need “some of the fuel”, “the first 10 pages”, or “a 30% subset of data”. A question about extent can concern just the selected expression or data. For **PortionOf**, establish both holons and their parthood as well as the measure and boundary conditions (§5.1). Apply any relevant conservation law. State any separately obtaining structural relation independently.

2. **Selected concern vs. structural aspect.** Engineers also say “the thermal aspect”, “the safety view”, or “the inspection slice”. A Characteristic, viewpoint, representation, selected partition, or time window does not become a world-side part by that wording. `AspectOf` is used only for a bearer-dependent structural part distinguished under a named facet rule.

3. **Change vs. replacement.** “The prototype **before calibration**” may be a proper temporal restriction of the same continuing pump. By contrast, “v2 of the spec” first opens C.2.1 identity and, for two different epistemes, its independent edition-continuity test; “shift 1 vs. shift 2” first opens A.15.1 Work-part or occurrence law. None of those labels selects `PhaseOf` by itself.

4. **Belonging vs. construction.** “Vehicle 12 belongs to Fleet North” uses the fleet's own rule. That sentence alone makes neither the vehicle a constructive part nor the fleet an acting System, and it does not prohibit either separate claim.

### A.14:2 - Problem — what breaks without these distinctions?

If we only have “generic partOf” plus Component/Constituent, five classes of errors appear:

1. **Conservation errors.** Counting “20 L of fuel from Tank A” as a component supplies no measure, additivity or conservation account for additions and removals. Establish the common measure and boundary under :5.1, then reconcile the remaining fuel with the actual additions and removals under the applicable conservation law.

2. **Aspect creation by wording.** A selected Characteristic, view, projection, partition rule, dashboard slice, or concern label is turned into a world-side part without identifying the aspect, bearer, facet rule, or identity condition.

3. **Temporal smearing.** Flattening “before/after” for one enduring holon into a timeless whole collapses history; treating two changed epistemes or two Work occurrences as temporal pieces of that holon collapses identity and occurrence history. Resolve those identities and Work relations before temporal aggregation (B.1.4) or Method composition (B.1.5).

4. **Identity confusion.** Modelling a “new version” as a component or phase lets a label decide identity. For an episteme, first compare the C.2.1 identity triple and then test edition continuity separately; for another enduring holon, apply its direct identity rule to determine whether the same individual persists or a reidentification question opens.

5. **System-role leakage.** A local system-role kind, assignment, or relation-position label is put into a part tree (“the PumpRole is part of the plant”), making structural reasoning brittle.

### A.14:3 - Forces

| Force | Tension |
| --- | --- |
| **Expressiveness vs. parsimony** | Portion, aspect, and phase claims need usable direct relations, while the catalogue must not turn every concern word into a part kind. |
| **World-side structure vs. analysis** | A bearer-dependent aspect must be stateable, while Characteristics, views, projections, partitions, and time windows keep their own meanings. |
| **Universality vs. domain nuance** | One relation discipline must serve physical systems and epistemes, while measurement, facet rules, and time behave differently by subject. |
| **Identity vs. change** | Preserve the holon's identity through allowed change, while making reidentification explicit when its rule fails. |
| **Readable claim vs. assurance** | The ordinary relation sentence must stand on its own, while a named assurance use may require a `sum`, `slice`, or `set` account. |

### A.14:4 - Solution — extend the mereology catalogue

**A.14 defines three additional direct sub-relations of `partOf`:**

1. **PortionOf** — a measured part of a whole under one extensive measure and boundary rule.
2. **AspectOf** — a bearer-dependent structural part distinguished under a named facet rule.
3. **PhaseOf** — the same holon restricted to a proper time interval.

Two neighboring distinctions govern how these relations are used:

- **Keep local kinds, Methods, and Work out of structural part trees.** Do not treat a local system-role kind or a Method as a structural part. A separately identified System or Episteme may have its own direct part relation; use method-composition patterns for submethods and A.15.1 for Work parts and occurrences.
- **Use the collection's own belongs-to rule.** State who or what may belong, what makes belonging begin and end, and how recurrence and past belonging are handled. FPF does not use one public `MemberOf` relation for unlike collections. Belonging alone establishes neither holonhood nor parthood, and it does not rule out a separately grounded constructive part relation after all six A.1 matters pass.

The classical pair **ComponentOf** (structural, discrete) and **ConstituentOf** (conceptual, logical/epistemic) remain as in the kernel; § 6 distinguishes them from **PortionOf**, **AspectOf**, **PhaseOf**, and collection belonging.

**Is the contributor itself part of the whole?** Identify the particular assembly or body of content at issue. For a structural claim, locate the candidate in that arrangement. Which connections or constraints integrate it there? For a content claim, trace which assertion, rule or expression the construction incorporates, and how. Could the same contribution arrive from outside? Find what would distinguish that supply from incorporation. A source may remain external while a rule taken from it forms part of the argument. To establish a history of inclusion, use the construction rule to find what would bring the part in, what would remove it and [whether a later inclusion begins a new occurrence](../06-cluster-a-iv-a---signature-stack-boundary-discipline/12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel43---select-an-identity-rule-that-survives-repetition).

### A.14:5 - Formal cores (normative semantics)

#### A.14:5.1 - PortionOf — metrical part of a measurable whole

**Intent.** Capture “some of the same stuff/extent”, governed by a measure that adds up.

**Applicability.** Any `U.Holon` that carries an **extensive** measure μ on the chosen scope
(examples: mass, volume, length‑of‑text, byte size, wall‑time budget).

Several expressions of one episteme can have different text lengths, pagination or encoded sizes. Attach the measure to the selected expression or carrier state, using C.2.1 and E.24.PUB to keep its identity separate from the episteme. An A.14 `PortionOf` claim additionally requires independently admitted part and whole holons. Ordinary counting within an expression can use that expression domain's rules directly.

**Primitive.** `PortionOf(x, y)` means: *x is a measured part of y of the same kind of stuff/content, allowing x = y; the strict case is ProperPortionOf under POR-2*.

**Axioms (A14‑POR‑\*)**

* **POR‑1 (Partial order).** PortionOf is reflexive, antisymmetric, transitive on its domain.
* **POR‑2 (Metrical dominance).** If `x ProperPortionOf y` then `0 < μ(x) < μ(y)` for the agreed μ.
* **POR‑3 (Additivity on disjoint portions).** Suppose `PortionOf(x,y)` and `PortionOf(z,y)` with `x ⟂ z` (no overlap). For a join admitted under the same additive measure and boundary rule, `μ(x ⊔ z) = μ(x)+μ(z)`. To admit that join as a portion, establish its holon identity and parthood. Either it is `y` itself or it must also satisfy POR‑2. Equal measures alone leave open a nonempty remainder of zero measure.
* **POR‑4 (Kind integrity).** x and y must share the same **measure kind** and **unit** (or a declared conversion).
* **POR‑5 (Boundary compatibility).** For physical wholes, the whole’s boundary encloses the union of its portions; cross‑boundary “leaks” are interactions, not portions.

Check POR-2 separately for the chosen measure. To test a proposed portion, delimit x and the remainder r independently of the amount sought. Establish that they cover y without overlap and that the measure adds over this division (C.13 §4.1.1). This gives `μ(y) = μ(x) + μ(r)` even before deciding which measured parts qualify as portions. A nonnegative remainder gives `μ(x) ≤ μ(y)`. If `μ(y)` is finite and both terms are positive, this proves `0 < μ(x) < μ(y)`. Where the decomposition is unavailable, justify the comparison separately.

If a proposed proper part has zero measure or the same measure as the whole, use a measure that distinguishes the portion and remainder, or retain the separately justified part relation under its own pattern.

**Didactic tests.**

- ✔ A 5 kg region of a 20 kg billet — PortionOf while the region and billet are admitted holons within that boundary.
- ✔ Take two such disjoint regions of the same billet. If their union is also admitted as a holon and part of the billet, its mass is 10 kg. It meets POR‑2.
- ✔ “The report text rendered on pages 1–10” — measure the span within the selected expression under fixed pagination. For a count in tokens, segment the whole once and assign each token to one span under a common boundary rule. Use PortionOf when the span and whole text are independently admitted holons and satisfy the same-content, measure and boundary rules.
- ✘ “The pump module of the plant” as an integrated structural part — use **ComponentOf** for that claim, not PortionOf.
- ✘ “The Methods section of the paper” as a conceptual part of its argument — use **ConstituentOf** for that claim, not PortionOf.

Either object may also support a separate PortionOf claim when it satisfies the same-stuff/extent, measure and boundary conditions above.

#### A.14:5.2 - PhaseOf — temporal part of the same holon

**Intent.** Capture “the same holon during a sub‑interval”, preserving identity through change.

**Applicability.** An enduring `U.Holon` with a recognised **holon identity** whose rule admits this restriction. Exclude Methods and use A.15.1 for Work (CC‑PHA‑5).

**Primitive.** `PhaseOf(x, y)` means: *x is y itself restricted to a proper time interval*. Identify that temporal part of the holon; a time-limited use of y or a claim about y retains its own applicability rule.

**Axioms (A14‑PHA‑\*)**

* **PHA‑1 (Strict temporal parthood).** `PhaseOf` is irreflexive, asymmetric, and transitive on proper temporal restrictions of one continuing holon. In particular, `PhaseOf(y,y)` is false: a whole-lifetime or self-reference is not a proper temporal part.
* **PHA‑2 (Proper interval and same holon).** `PhaseOf(x,y)` requires the interval of x to be a proper sub-interval of y's interval and the holon-identity rule to hold throughout both. It does not require x to be a maximal cell of a partition.
* **PHA‑3 (Nesting and overlap are allowed).** Temporal restrictions of the same holon may nest or overlap. A week may be part of a year-long phase, and a diagnostic window may overlap a calibration window. Those facts are not contradictions and do not by themselves select an aspect or partition.
* **PHA‑4 (Selected partition is an additional claim).** When a use needs exhaustive non-overlapping cells, declare one holon, one interval to be covered, one analysis aspect or partition rule, and the selected family of `PhaseOf` values. Only cells of that same explicitly selected partition must be pairwise non-overlapping and jointly cover the declared interval. Another aspect or rule may select a different, overlapping family.
* **PHA‑5 (Identity through change).** Properties may vary between phases while the holon's complete identity rule holds continuously. For an episteme, this includes its unchanged C.2.1 identity triple; a stable name or theorem statement alone does not establish that identity.
* **PHA‑6 (Identity failure).** If the holon-identity criterion fails, do not assert **PhaseOf** across that boundary. Apply the subject's identity and continuation rules; use **B.2** only for a whole-reidentification claim and declare MHT only after its conditions hold.

**Didactic tests.**

- ✔ “PumpUnit\#3 restricted to a proper interval **before** calibration” — PhaseOf(Pump\#3\_pre, Pump\#3).
- ✔ If `PhaseOf(Pump#3@week-32, Pump#3@2026)` and `PhaseOf(Pump#3@2026, Pump#3)`, transitivity also gives `PhaseOf(Pump#3@week-32, Pump#3)`. A high-vibration diagnostic window may overlap a calibration window for the same pump; neither is thereby a cell of one selected partition.
- ✔ “Specification episteme E during τ₂” — PhaseOf(E@τ₂, E) when E@τ₂ is identified as a proper temporal restriction of E itself and the C.2.1 identity triple remains unchanged. ✘ “Spec v2” — if a C.2.1 discriminator changed, identify another episteme and test `EpistemeEditionRelation(E_v1,E_v2)` separately; the label proves neither identity nor continuity.
- ✘ “Shift 1 of the same batch run” — use A.15.1 `TemporalPartOf_work`, `EpisodeOf_work`, `OperationalPartOf_work`, or another Work-part or occurrence relation whose predicate obtains.
- ✘ “Prototype vs. production unit” — identify each holon and any separately established relation. The labels alone select neither **PhaseOf**, **ComponentOf**, **ConstituentOf**, nor MHT.

#### A.14:5.3 - AspectOf — bearer-dependent structural part under one named facet rule

**Intent.** State that one identified bearer-dependent structural part is an aspect of its bearer under a named facet rule.

**Participants and qualifier.** `x` and `y` occupy the `U.Holon` parthood domain: `x` is the aspect and `y` its bearer. Each must already satisfy its applicable holon-kind and identity rule; `AspectOf` does not grant systemness, agency, or independent-whole status. The qualifier `f` names the facet rule used in this occurrence; it does not introduce a universal `U.Facet` kind.

**Primitive.** `AspectOf(x, y; f)` means: *x is the bearer-dependent structural part of y distinguished under facet rule f*. The notation shows the required qualifier; the public sentence may remain “x is an aspect of y under the f rule.”

**Obtaining conditions and properties (A14-ASP-*).**

- **ASP-1 (Identified occurrence).** To look for x, start with the property or contribution at issue. Follow how y makes that contribution or comes to have that property. In thought, change a part or how the parts fit together. Trace the effect to locate a possible structural part x. Check how x depends on this bearer. Using the proposed facet rule, say what has to persist for x to continue. Where the bearer could remain the same through different changes, try to distinguish a change that would preserve this part from one that would end it (§5.3, ThermalEnvelope-7). Name x, y, f, the relation occurrence, and the aspect-identity rule. The facet rule states what distinguishes x from the rest of y and what change preserves or ends this aspect.
- **ASP-2 (Structural dependence).** `AspectOf(x,y;f)` implies `ut:StructPartOf(x,y)`, `x != y`, and asymmetry for that occurrence. It implies none of ComponentOf, ConstituentOf, PortionOf, PhaseOf, collection belonging, or independent systemhood.
- **ASP-3 (Facet-local and non-transitive).** An occurrence under f gives no occurrence under another facet. `AspectOf` is not assumed transitive through another bearer or facet; state every relied-on relation directly.
- **ASP-4 (Bearer and aspect identity).** If the bearer is reidentified, or f and the aspect-identity rule no longer identify x, the old occurrence ends. A changed view, diagram, name, or measurement does not by itself change the world-side occurrence.
- **ASP-5 (Neighbor boundary).** A measured quality routes to `C.16`/`A.19`; a viewpoint or view to `E.17.0`/`E.17.1`; a representation or projection to `C.29` or its direct projection pattern; a selected temporal window to `PhaseOf` or `C.27.TA`; a selected partition to the pattern governing that structure. None creates `AspectOf` by selection alone.

**Didactic tests.**

- ✓ To find what limits heat loss from Reactor-7, follow the paths heat can take across its boundary. Inspect what limits transfer along those paths and how the pieces fit together. In this constructed case, Reactor-7 and ThermalEnvelope-7 are independently admitted holons. Here the thermal-boundary rule requires an enclosure without gaps. It distinguishes ThermalEnvelope-7 as the enclosure of insulation panels, seals, and boundary interfaces that constrains heat transfer across the reactor boundary. `AspectOf(ThermalEnvelope-7, Reactor-7; thermal-boundary)` obtains while that enclosure and Reactor-7 continue. Compare two changes under that rule. If the enclosure remains gap-free throughout a panel replacement, the aspect persists even though the panel list changes. If a gap opens, that occurrence of the aspect relation ends even if the panels remain connected elsewhere and the gap is later closed. Dismantling the enclosure, replacing the facet rule with a different boundary or reidentifying Reactor-7 also ends it. A changed temperature reading or dashboard view does not.
- ✗ “Safety is an aspect of the design” when *safety* is only a Characteristic, concern, viewpoint, or heading. Recover that claim first.
- ✗ “Pump-7 during warm-up is its thermal aspect.” Use `PhaseOf` for the proper temporal restriction and `A.19` for a measured thermal Characteristic when those claims obtain.

#### A.14:5.4 - CT2R-LOG and Compose-CAL handshake

- A direct structural parthood claim is usable without this assurance handshake. For each assertion check whether B.3.5 is prescribed or someone with authority to choose it has done so. The terms can give that choice to the recipient. If the profile covers this claim, link the claim through `tv:groundedBy` to its applicable current C.2.1 `Γ_m.sum` or `Γ_m.slice` construction-trace episteme and declare `validationMode=axiomatic`.

  The direct relation pattern decides whether the occurrence obtains and how it is identified; the relevant entity pattern decides identity through change. The trace only reports that basis.
- **PortionOf** uses the measured-portion `slice` account in `C.13:4.1.1` when B.3.5 is elected: identify the portion and whole, delimiting boundary, same-stuff/content basis, extensive measure and compatible unit. The aspect profile of `slice` has different conditions.
- **AspectOf** uses one current `C.13 slice` trace when that assurance branch is elected. The trace names the aspect, bearer, facet rule, relation occurrence, and identity conditions.
- **PhaseOf** is temporal parthood and shall not be grounded through `Γ_m`. Its assurance follows the same-holon and proper-interval criteria, the separately declared selected-partition rule when one is claimed, and `Γ_time` ordering (`B.1.4`).
- A collection's own belongs-to relation remains distinct from constructive parthood (`CC-MEM-2`). State its participants, what makes it obtain, and whether later belonging is the same occurrence or a new one under the collection's pattern. A direct claim needs no B.3.5 fields.

  If B.3.5 covers the assertion of belonging, declare `validationMode=axiomatic` and link the assertion through `tv:groundedBy` to one current `C.13 set` trace that reports the relation that already obtains. The trace supports neither a ComponentOf inference nor a universal prohibition on separately grounded parthood.

Two identity tests apply before relying on a trace. The same listed constituents can form a different whole when their direct assembly relations or rule differ. Conversely, a permitted constituent replacement can preserve the same whole. An equal input list, a repeated trace, or `validationMode=axiomatic` decides neither case.

### A.14:6 - Choosing a relation (decision table)

| You want to say... | Use | Why |
| --- | --- | --- |
| “This is a piece of the same stuff or extent.” | **PortionOf** | Establish both holons and parthood of the same stuff or content within one boundary. Use one extensive measure and compatible units. For a proper portion check `0 < μ(x) < μ(y)` separately (§5.1). Apply any relevant conservation rule. |
| “This is a discrete structural part inside the whole.” | **ComponentOf** | The part is structurally integrated; amount and facet selection do not decide it. |
| “This is a logical or content part of a conceptual whole.” | **ConstituentOf** | The claim concerns conceptual or epistemic assembly. |
| “This dependent structural part is one aspect of this bearer under this facet rule.” | **AspectOf** | Name the aspect, bearer, facet rule, occurrence, and identity rule; a Characteristic, view, projection, partition, or time window is not enough. |
| “This is the same entity during a proper sub-interval.” | **PhaseOf** | The same holon and its identity rule hold over a proper temporal restriction. |
| “This item belongs to that collection.” | **The belongs-to rule defined for that collection** | Name the entity and collection, state what makes belonging begin and end, and distinguish recurrence. Belonging establishes neither parthood nor its impossibility. |
| “This System is classified by a local work-facing kind, has an assignment to that kind, or participates in a direct relation.” | The corresponding local system-role-kind classification, `U.SystemRoleAssignment`, or direct relation participation; use A.6.5 when the relation needs reusable participant typing. | Kind classification, assignment occurrence, and relation participation are not parts. |

> If the sentence is about system-role-kind classification or assignment, how action is done, or what happened when, use `A.2`/`A.2.1`, `A.3.1`, or `A.15.1` as appropriate. For an episteme, use A.14 for content parthood, for a measured portion when §5.1 applies to the epistemes themselves, or for a proper interval of one unchanged C.2.1 identity; changed claims, EntityOfConcern, or effective reference scheme identify another episteme, and any historical continuation uses C.2.1 `EpistemeEditionRelation` only when its predicate obtains.

### A.14:7 - Archetypal Grounding

| Relation | Physical or engineering-design example | Text, publication, or episteme example or boundary |
| --- | --- | --- |
| **PortionOf** | 50 L within the 200 L fuel stock in Tank-A. Both holons and their part relation are established under one volume measure and boundary. | Text on pages 1–10 of one 120-page expression under fixed pagination, with the text span and whole independently established as holons. Token count is a separate measure. |
| **ComponentOf** | Impeller I37 is a component of Pump #37 because it is coupled to the shaft inside the casing and moves water through the assembled pump. A matching impeller on the shelf is a spare for this pump. | Locating Figure 2 on the poster identifies a region. For a component claim, establish which physical item is integrated into the poster and how. Trace the figure’s contribution to the argument separately. |
| **ConstituentOf** | In this controller’s design model, the specified speed-correction law maps measured speed error to the drive command. The law is a constituent of the model because its command derivation incorporates that mapping. To establish what the installed controller calculated, identify the implementation and inputs it actually used. | In this proof that `n(n+1)` is even for every integer `n`, the first step establishes the local lemma that one of two consecutive integers is even. The final step uses that lemma to show that their product is even. The lemma as established here is a constituent of this proof. |
| **AspectOf** | ThermalEnvelope-7 AspectOf Reactor-7 under the thermal-boundary rule; `A.14:5.3` shows the bearer, enclosure, occurrence, identity, preservation, and ending conditions. | A selected view, concern, heading, or projection of an episteme is not AspectOf. For a describing episteme, first apply CC-A14-0a (§9.1). Use this relation only if a bearer-dependent structural aspect, facet rule, occurrence, and aspect identity are independently established. |
| **PhaseOf** | PumpUnit-3 restricted to a proper interval before calibration, with the same holon identity. | One unchanged theorem episteme restricted to a proper interval while its C.2.1 identity remains fixed. |
| **Collection belonging** | “Vehicle 12 belongs to Fleet North under its registration rule.” The rule supplies beginning, ending, recurrence and history; the claim establishes neither holonhood nor parthood. | The same discipline applies to collections of epistemes. A listing can evidence existing membership. It creates membership only under a constitutive rule whose conditions hold. |

### A.14:8 - Bias-Annotation

A.14 corrects parthood bias: ordinary words such as *part*, *member*, *phase*, *aspect*, *section*, *version*, *module*, *function*, *role*, and *ingredient* can hide different objects or relations. Recover whether the source means component, constituent, measured portion, bearer-dependent aspect, proper temporal phase, collection belonging, local system-role-kind classification, assignment, Method, Work, evidence, or transformation.

It also corrects analysis and representation bias. A Characteristic, viewpoint, view, projection, selected partition, dashboard slice, diagram, table row, or time window may describe or foreground something about a bearer without becoming a world-side structural aspect. `AspectOf` begins only after the aspect, bearer, facet rule, relation occurrence, and aspect identity are established. Publication or construction traces report such a claim; they do not create it.

### A.14:9 - Conformance Checklist - type guards

#### A.14:9.1 - Global firewall and scope

| ID            | Requirement                                                                                 | Purpose                                                 |
| ------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| **CC-A14-0** | A local system-role kind **MUST NOT** occur as a node in any `partOf` chain by kind identity; a `U.System` classified by that kind remains eligible for holon mereology on its independent system identity. `U.Method` **MUST NOT** occur in A.14 structural `ComponentOf` or structural `partOf` chains by method identity alone; A.3.1 and B.1.5 define submethod assembly. If an admission predicate establishes a different entity, such as a `SystemRoleKindDescription`, Work occurrence, `U.SystemRoleAssignment` occurrence, `SystemRoleKindRelationStructure`, method relation structure, or episteme, name that entity, assertion, and subject-pattern locator. | Keeps local system-role kinds out of holon mereology by kind identity and keeps method holarchy out of structural component mereology while preserving admitted entities. |
| **CC‑A14‑0a** | `U.MethodDescription` / `U.WorkPlan` and other describing epistemes **MAY** participate in `partOf` only as `U.Episteme` nodes: content `ConstituentOf`, `PortionOf` when the epistemes themselves meet :5.1, or `PhaseOf` for a proper interval of one unchanged C.2.1 identity. A changed C.2.1 discriminator identifies another episteme; claim historical continuation only through an independently obtaining `EpistemeEditionRelation`. They **MUST NOT** be asserted as `ut:StructPartOf` of any `U.System`. | Allows episteme structure and temporal restriction without smuggling Methods or automatic edition continuity into structure. |
| **CC‑A14‑0b** | A collection-belonging relation **MUST NOT** be inferred or auto-rewritten as any `partOf` sub-relation. This non-inference does not prohibit a separately grounded constructive part relation for the same entities. | Separates collection belonging from parthood without assuming they can never coexist. |
| **CC‑A14‑0c** | `SerialStepOf` / `ParallelFactorOf` **MUST NOT** appear in any `partOf` chain or table in A.14; model order and concurrency potential via **A.15** and direct method-composition patterns such as `B.1.5`. If a node linked by those relations is also a submethod, state that `U.Method` claim separately before using method holarchy. | Prevents the “order‑as‑structure” and “edge-as-part” category errors.       |

#### A.14:9.2 - PortionOf guards

| ID                                 | Requirement                                                                                                                                                               | Purpose                                 |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| **CC‑POR‑1 (Domain)**              | `PortionOf(x,y)` is valid only if the modelling scope declares an **extensive measure** μ for y. `ProperPortionOf` additionally requires the strict inequality in :5.1/POR-2; check it independently of additivity. | Prevents “portion” without a measure.   |
| **CC‑POR‑2 (Kind)**                | x and y **SHALL** share the same μ‑kind and compatible units (or an explicit conversion).                                                                                 | Prevents apples‑to‑oranges addition.    |
| **CC-POR-3 (Monotone additivity)** | For disjoint portions `x ⟂ z` with `PortionOf(-,y)`, whose join is admitted under the same measure and boundary rule: μ(x ⊔ z) = μ(x)+μ(z). | Check the join’s admission as a portion separately (POR‑3). For boundary flows, additions or removals apply the relevant conservation rule. |
| **CC‑POR‑4 (Boundary)**            | For physical systems, the whole’s boundary encloses the union of portions; cross‑boundary flows are **not** portions.                                                     | Distinguishes stock vs flow.            |
| **CC‑POR‑5 (Non‑replacement)** | When replacing a measured portion of y, state the removed and inserted amounts under their applicable measure and boundary rules, and test y's identity under its governing rule. Add **ComponentOf** or **ConstituentOf** only when that separate structural or content relation obtains. | Avoids inferring another relation from a measured replacement. |

#### A.14:9.3 - PhaseOf guards

| ID                                    | Requirement                                                                                                                                                      | Purpose                                |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| **CC‑PHA‑1 (Proper interval & holon identity)** | `PhaseOf(x,y)` requires `x ≠ y`, a proper sub-interval of y's interval, and the complete identity rule for y valid throughout both restrictions. Identify x as the temporal restriction of y itself under §5.2; an interval of use alone is insufficient. | Excludes self/whole-lifetime phasing and prevents re-identification by stealth. |
| **CC‑PHA‑2 (Nesting & overlap)** | Nested or overlapping `PhaseOf` values for one holon **MAY** obtain. Do not infer a partition, aspect difference, or holon difference merely from overlap. | Keeps universal temporal parthood consistent and permits ordinary windows. |
| **CC‑PHA‑3 (Selected partition)** | If a claim selects an exhaustive partition, it **MUST** name one holon, covered interval, aspect or partition rule, and family of phase cells. Only cells of that same selected partition are required to be pairwise non-overlapping and jointly cover the declared interval. | Makes coverage and non-overlap local to the claim that needs them. |
| **CC‑PHA‑4 (Identity failure)** | If the holon-identity criterion fails, **PhaseOf** does not span that boundary. Apply the subject's identity and continuation rules; a claimed **Meta‑Holon Transition** must independently satisfy B.2. | Keeps temporal parthood separate from whole reidentification. |
| **CC-PHA-5 (Episteme & Work boundary)** | `PhaseOf` **MAY** restrict one unchanged `U.MethodDescription` episteme to a proper interval only after its C.2.1 identity triple remains fixed. Changed description epistemes use `EpistemeEditionRelation` only when C.2.1's historical-continuation predicate obtains. Work intervals, episodes, performed parts, retries, resumptions, and later occurrences **SHALL** use A.15.1's relations; generic `PhaseOf` is not their substitute. `PhaseOf` never applies to a local system-role kind by kind identity or to `U.Method`. | Keeps episteme identity, edition continuity, and Work-temporal law with their subject patterns. |

#### A.14:9.4 - AspectOf guards

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-ASP-1 (Participants and rule)** | Name the aspect and bearer in the `U.Holon` parthood domain, the facet rule, the relation occurrence, and the aspect-identity rule. The relation grants neither systemness nor independent-whole status. | Prevents an aspect label from admitting its own object. |
| **CC-ASP-2 (Obtaining)** | The facet rule must state what distinguishes the aspect and what change preserves or ends it. A chosen concern, Characteristic, viewpoint, view, projection, partition, label, or temporal window establishes no `AspectOf` occurrence. | Keeps selection and description from becoming world-side parthood. |
| **CC-ASP-3 (Relation properties)** | `AspectOf(x,y;f)` implies one asymmetric `ut:StructPartOf(x,y)` occurrence with `x != y`. Infer neither another facet occurrence, transitivity, ComponentOf, ConstituentOf, PortionOf, PhaseOf, collection belonging, nor independent systemhood. | Keeps the relation facet-local and non-omnibus. |
| **CC-ASP-4 (Identity and assurance)** | Bearer reidentification or failure of the facet and aspect-identity rule ends the old occurrence. A direct claim needs no B.3.5 fields; after profile election it uses one current `C.13 slice` trace and `validationMode=axiomatic`. | Keeps occurrence identity and optional assurance separate. |

#### A.14:9.5 - Grounding and validation (normative)

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-GND-1** | A direct `ut:StructPartOf` assertion is usable without this assurance profile. When a party entitled to choose the profile selects B.3.5 for this assertion, or an applicable rule, agreement or commission prescribes it, the assertion must use `validationMode=axiomatic` and link through `tv:groundedBy` to its applicable current C.2.1 `sum` or `slice` construction trace. The trace reports independently grounded participants, direct relation occurrences, the construction rule, and identity or reidentification conditions. | Makes an elected assurance basis inspectable without making it the relation's truth-maker. |
| **CC-GND-2** | For epistemic edges (`ut:EpiPartOf` and its sub-types), retain the independently established content-part basis. When a party entitled to choose the profile selects B.3.5 for the edge, or an applicable rule, agreement or commission prescribes it, supply the support references and `validationMode` required by the applicable epistemic branch. Preserve any evidence reference independently required by the receiving use. | Harmonises evidence treatment for epistemic edges. |
| **CC-GND-3** | The public query Standard remains `?x ut:PartOf+ ?y`; to infer a relation between endpoints, check each edge and the composition rule. Paths through `AspectOf` give no automatic `AspectOf` conclusion (ASP-3). Alias, trace, or validation mode creates or reidentifies no occurrence. | Preserves one query surface without moving authority into assurance apparatus. |

*Note.* Property names and trace semantics are defined in CT2R-LOG and Compose-CAL.

#### A.14:9.6 - Collection belonging and separately grounded parthood

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-MEM-1** | State collection belonging with the predicate defined for that subject. Name the entity, collection, collection identity rule, what makes belonging begin and end, whether it can recur, and how past belonging is said. | Keeps unlike fleets, corpora, communities, populations, collections of products and collections of publication series under their own rules. |
| **CC-MEM-2** | From collection belonging alone infer neither a constructive part relation nor holonhood. Also do not infer that either is impossible. | Separates non-implication from universal prohibition. |
| **CC-MEM-3** | If the same collection independently passes all six `A.1` matters and a constructive part relation obtains, publish that second claim under its direct pattern. A direct belonging sentence needs no B.3.5 fields. When B.3.5 assurance is elected for it, use `validationMode=axiomatic` and one current `C.13 set` trace; the trace reports the collection, entities, relation occurrences, rule, and identity conditions. | Keeps collection belonging, constructive parthood, assurance, and collective action separate. |

#### A.14:9.7 - CT2R‑LOG handshake (Working‑Model → Assurance)

| ID                 | Requirement                                                                                                                                                              | Purpose                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| **CC-A14-10** | A published direct relation may remain usable without B.3.5 fields. When B.3.5 covers that assertion by prescription or authorised choice, link the assertion to the grounds for its branch and declare the corresponding mode (B.3.5 §9.2, S‑3). For structural parthood, use the applicable current `sum` or `slice` construction trace. For collection belonging, use one current `C.13 set` trace under the collection's own rule. Both branches require `validationMode=axiomatic`. The direct relation and identity tests remain decisive. | Keeps direct use lightweight while making an elected assurance posture inspectable. |
| **CC‑A14‑11**      | **PhaseOf** edges **SHALL NOT** use Γ_m for grounding. The relation record **SHALL** provide identity and proper-interval criteria per **CC‑PHA‑1/2**; a selected exhaustive partition additionally follows **CC‑PHA‑3** and references **Γ_time** when ordering matters. | Keeps temporal parthood distinct from construction and partition-specific constraints.       |

#### A.14:9.8 - Relation-use decision procedure

**Step 0 — Recover the claim.** If the sentence concerns system-role-kind classification or assignment, Method, Work, evidence, a Characteristic, viewpoint, view, projection, partition, or temporal claim without parthood, use that direct pattern. A.14 is not selected merely because ordinary speech says *part* or *aspect*. State different obtaining relations as separate claims.

**Step 1 — Does the claim concern measured stuff or extent?** For **PortionOf** establish both holons, common stuff or content and parthood within the same boundary. State the extensive measure, units and additivity conditions. For a part distinct from its whole require `0 < μ(x) < μ(y)` (§5.1, POR-2) even when additivity holds.

**Step 2 — Does the claim concern a discrete integrated or conceptual part?** Establish integration in this structure or incorporation in this content (§4). Use **ComponentOf** or **ConstituentOf** accordingly. Do not use PortionOf merely because the part can also be measured.

**Step 3 — Does §5.2 admit this holon during a proper sub-interval?** If yes, use **PhaseOf** after the holon-identity and interval tests. Another episteme or Work occurrence uses its own identity and relation patterns.

**Step 4 — Is it a bearer-dependent structural aspect?** Trace the property in question to how the bearer is put together. Which changes would preserve the proposed part and which would end it (§5.3)? Use **AspectOf** only after naming the aspect, bearer, facet rule, relation occurrence, and aspect-identity rule. If the source names only a Characteristic, viewpoint, view, projection, selected partition, concern, or time window, return that claim instead.

**Step 5 — Does the entity belong to a collection?** Use the belongs-to rule defined for that collection after naming the entity, collection, beginning, ending, recurrence, and history conditions. Infer neither part nor holonhood and do not infer that separately grounded parthood is impossible. If collective action is current, apply all six A.1 matters separately.

**Spot-tests.**

| Smell | Likely error | Fix |
| --- | --- | --- |
| “20% of the chassis” | A percentage substitutes for the structural or measured-extent predicate. | Establish ComponentOf for an integrated part; state a separate PortionOf claim for same-stuff extent under its measure and boundary conditions. The percentage alone establishes neither. |
| “Chapter 2 is 15% of the book” | A text measure is used to infer the composition of an argument. | Determine which edition and measure give the reported proportion. For a claim about the argument, identify the premise, inference or result the chapter contributes and how it belongs to the whole account. A chapter containing publisher information can contribute to the measured length without supplying a premise. Assert either relation when the question calls for it and its own grounds hold. |
| “Safety is an aspect of the design.” | Characteristic, concern, viewpoint, or structural aspect remains unresolved. | Recover the claim. Use AspectOf only with an identified aspect, bearer, facet rule, occurrence, and identity condition. |
| “The dashboard slice is an aspect of the reactor.” | A view or projection is made into a world-side part. | Use the view, publication, or representation pattern; add AspectOf only for an independently established reactor aspect. |
| “Spec v2 overlaps v1.” | A version label is asked to decide identity and phase. | Compare C.2.1 identities and test edition continuity; use PhaseOf only for one unchanged episteme over a proper interval. |
| “Team is part of the project.” | The sentence leaves the relation open. | Find out whether the team is listed, undertook work, performed it or is integrated into a whole (§4). Use the affiliation rule for membership. For a claimed whole apply all six A.1 matters and establish the part relation separately. |

#### A.14:9.9 - Mereology in composition and aggregation

| Receiving use | Mereological hooks (what A.14 supplies) | Key effect |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| **System aggregation decision (B.1.2:4)** | Add measures of disjoint portions only under :5.1 and the selected whole-characteristic rule in B.1.2:4.4. Establish ComponentOf and boundary integration separately. AspectOf remains facet-local structural parthood; PhaseOf requires its own holon identity and temporal restriction. | Supports justified quantitative roll-up while preserving the distinct component, aspect and phase claims. |
| **Γ\_epist (B.1.3)** | ConstituentOf composes claim-bearing parts such as arguments or sections. Measure text or data extent on its selected expression or carrier; a separate PortionOf claim requires :5.1. For an AspectOf proposal, first apply CC-A14-0a. A describing episteme there can enter this composition through its content. Where AspectOf is admissible it requires an independently admitted episteme-dependent structural aspect under a declared facet rule. A viewpoint, view, heading, or projection remains with E.17 or C.29. PhaseOf may restrict one unchanged episteme to a proper interval. | Preserves provenance and prevents description choices from creating episteme parts. |
| **Γ\_ctx / Γ\_time (B.1.4)** | **PhaseOf** supplies proper temporal restrictions, including nested or overlapping windows. A separately selected partition supplies non-overlap and coverage only for its own cells. Order/dependencies live in **Γ\_ctx** and method graphs (A.15/B.1.5). **PortionOf** is orthogonal (quantities inside steps/runs). | Ensures chronological consistency without turning every temporal restriction into one partition. |
| **Γ\_method (B.1.5)** | Γ\_method composes Methods rather than A.14 structural parts. A recipe-labelled claim-bearing episteme is a **MethodDescription** only when its `EntityOfConcern` is one admitted `U.Method` and it makes at least one substantive claim about that Method as a way of doing under A.3.2. A graph may represent those claims; use C.29 when a separate mathematical-representation choice, transfer, or reliance question remains. A recipe can specify a quantity without identifying any actual resource portion. Apply §5.1 to a claimed portion. | Separates recipe composition from structure. |
| **Γ\_work (B.1.6)** | Account for consumption under the resource-balance rule. To identify a particular portion as well, test `PortionOf` for the time it belonged to the stock (§5.1). Establish both holons and parthood within the boundary under one extensive measure. For “consumed 5 kg from Tank A”, the mass alone cannot identify which fuel was withdrawn. | Connects the portion identity to the consumption delta. B.1.6 supplies the resource-balance account. |

### A.14:10 - Common Anti-Patterns and How to Avoid Them

- **Member as component.** A person, team, document, or object belongs to a collection and is then counted as structurally integrated.
- **Aspect by label.** A Characteristic, concern, viewpoint, view, projection, partition, heading, dashboard slice, or time window is called an aspect and entered into a part tree. Recover the claim; require the full AspectOf occurrence when structural parthood is intended.
- **System-role expression as part.** A local kind, assignment, or relation position is put into a part tree instead of using its direct pattern.
- **Method composition mistaken for equipment assembly.** A torque check can be a submethod of a wheel-fitting Method when that procedure requires the check before releasing the wheel. The wheel is a physical component of the vehicle after installation. Use A.3.1 and B.1.5 for the reusable action and its composition, A.15.1 for the check actually performed and A.3.2 for the written procedure.
- **Portion without measure.** Some fuel, data, time, or text is named as a portion without measure kind, unit, boundary, and additivity conditions.
- **Phase as replacement or lineage.** Another episteme, version label, or Work segment is treated as PhaseOf without applying C.2.1 or A.15.1.
- **Diagram or trace as relation.** The presence or form of a breakdown, graph, table or trace is taken as proof of parthood or identity. Inspect its content and the applicable relation and identity rules; the content may supply grounds, while the representation alone establishes no occurrence.

### A.14:11 - Pedagogy aids (non-normative)

**Practitioner checklist**

1. What is the sentence about? Follow the sentence to the step that uses it. Derive what that step needs from the stated facts and the rule for the claimed relation. Where this fails, identify the missing premise. To check a parts list, compare the rule for listing an item with what connects it to the assembly (§4). Which relation does the sentence claim?
2. Does every PortionOf have a declared extensive measure, unit, boundary, and additivity condition? For a proper portion, have you checked `0 < μ(x) < μ(y)` separately (§5.1)?
3. For AspectOf, identify the bearer and the part that depends on it. Which changes would preserve that part, and which would end it (§5.3)? State the facet rule, occurrence and identity rule. A Characteristic, view, projection, partition or time window alone identifies no such part.
4. Does each `PhaseOf` identify a restriction of one continuing holon to a proper sub-interval (§5.2)? Use C.2.1 for distinct epistemes and A.15.1 for Work.
5. Does every collection claim use its own belongs-to rule without inferring or prohibiting a separate part relation?
6. Which entity and part relation does this tree represent? Trace how a component is integrated into the structure or a constituent is incorporated in the content (§4). For a submethod or a part of performed Work, establish its contribution under the appropriate Method- or Work-composition rule. For a role, assignment, view or trace, establish any claimed parthood independently.

### A.14:12 - Consequences

**Benefits**

- **Predictable composition.** Additive portions, facet-local aspects, same-holon phases, and explicit collection rules keep unlike claims separate.
- **Analysis does not create ontology.** Characteristics, viewpoints, views, projections, partitions, and time windows remain usable without being turned into structural parts.
- **History without confusion.** Aspect and phase identity changes are explicit; collection history stays with the collection's rule.
- **Readable first use.** A practitioner can state the direct component, constituent, portion, aspect, phase, or belongs-to sentence before any elected assurance account.

**Trade-offs and mitigations**

- **More distinctions.** Authors must name a measure for PortionOf, a facet and identity rule for AspectOf, or a proper interval and holon identity for PhaseOf. The decision table and practitioner checklist organize that first relation choice.
- **Aspect judgement.** Distinguishing a structural aspect from a Characteristic, view, projection, or temporal claim requires judgement; neighboring patterns provide the stop and route.
- **Optional assurance effort.** Add a `sum`, `slice` or `set` trace where the selected B.3.5 branch, an applicable rule or an agreement calls for it. Elsewhere an author may still use a trace to explain the construction (C.13 §1).
- **Escalation discipline.** When the holon's identity rule fails, use the direct reidentification pattern rather than preserving an AspectOf or PhaseOf occurrence by label.

### A.14:13 - Rationale

A.14 exists because part-whole words carry identity, aggregation, measure, facet, time, and assurance commitments. The pattern keeps those commitments in the direct relation instead of letting everyday nouns, concerns, views, diagrams, or breakdown tables decide ontology. Component, constituent, portion, bearer-dependent aspect, proper phase, and collection-belonging claims can then support downstream work without smuggling Characteristics, viewpoints, local kinds, assignments, Methods, Work, or publication claims into mereology.

### A.14:14 - SoTA-Echoing

The collection-belonging rule uses a constructional question: what is the collection, what gives it identity, and which relation obtains? A subject-specific rule supplies the belonging predicate.

| Source line | Useful contribution | Limit | A.14 decision and destination |
| --- | --- | --- | --- |
| Partridge et al., [the constructional turn](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/partridge-et-al-taking-a-constructional-turn-to-radically-enrich-a-top-ontologys-foundation.pdf), and [BORO C-FORS 2025](https://research.borosolutions.net/boro-ontology/) | Set, sum, tuple, and assembly constructors have different outputs, dependence, and identity conditions. | BORO's extensional, 4D, and unrestricted-composition commitments are not FPF defaults. | **Adapt.** The collection rule in §4 and `CC-MEM-1` distinguish a collection's own belongs-to rule from a `C.13 sum`; `CC-MEM-2/3` require a separate constructive-part claim rather than deriving or prohibiting it from belonging. |
| Florio and Linnebo, [constructional ontology](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/florio-linnebo-introduction-to-constructional-ontology.pdf), and Borgo and Righetti, [applied constructional ontology](https://doi.org/10.3233/FAIA250480) | Givens, constructors, inputs, and construction processes must be distinguished; set, sum, and ordered-pair constructions are not interchangeable. | The applied work is exploratory and does not supply FPF's domain-facing identity, admission, use, or history rules. Its plural membership is not a world-side belongs-to predicate. | **Adopt the explicit-choice obligation; reject predicate import.** The decision table and Step 5 ask for the entity, collection, and its own beginning, ending, recurrence, and history conditions. |
| Kit Fine, [*Towards a Theory of Part*](https://doi.org/10.5840/jphil20101071139) | Composition comes before derived part claims, and different operations have different application, identity, presence, and character principles. | Fine's broad use of *part* can also cover set elements or sequence places; that umbrella is too broad for a practitioner-facing FPF relation. | **Adopt operational priority; narrow the public result.** `CC-MEM-2` blocks both the inference from belonging to parthood and the inference that parthood is impossible; `CC-MEM-3` admits the second claim only after all six `A.1` matters pass. |
| Kit Fine, [*The Identity of Social Groups*](https://doi.org/10.5334/met.45) | Structured groups can persist through changing manifestations, and the same participants need not identify the same group. | An identity-through-change rule does not make a register, corpus, product series or collection of series a structured whole. | **Adopt the identity questions, not automatic embodiment.** `CC-MEM-1` requires the collection's identity and belonging history; the A.1 gate remains separate. |



The resulting collection alternatives are distinct:

- **Selected:** an ordinary subject-specific belongs-to sentence plus the collection's own rule.
- **Rejected:** one generic `MemberOf`, because it collapses formal inclusion, classification, participation, collection belonging, and constructive parthood.
- **Rejected for present public use:** one qualified generic collection-belonging predicate, because its qualifiers must recreate every subject rule.
- **Retained as a separate possible claim:** constructive parthood, but only when its direct relation obtains and all six `A.1` matters pass.

A.14 supplies no immediate cross-domain query key for all belongs-to relations; use `F.18` to name a narrower relation when repeated query, comparison, or declaration use justifies that extra vocabulary.

The other relations draw on the following bounded contributions. The cited models have different domains and identity commitments; A.14's rules are FPF adaptations.

- **Measured parts.** Krifka's historical [*Nominal Reference, Temporal Constitution and Quantification in Event Semantics* (1989)](https://semantics.uchicago.edu/kennedy/classes/s13/aspect/krifka89.pdf), §2, ties measurement to a specified part structure and restricts addition to non-overlapping parts. Tao's [*An Introduction to Measure Theory*](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-126-tao5-measure-book.pdf), §1.4.3, supplies the general limit: a nonempty set can have zero measure, so proper inclusion need not give strictly smaller measure. **Adapt:** :5.1 keeps POR-2 as an independent condition and gives one sufficient finite-measure case; POR-3 applies only to admitted disjoint joins. Same-stuff/content, compatible units, boundary identity and any conservation law remain separately stated conditions of the FPF use.
- **Temporal parts.** [BFO 2020](https://raw.githubusercontent.com/BFO-ontology/BFO-2020/master/21838-2/owl/bfo-core.owl), `BFO_0000139`, defines transitive temporal parthood between occurrents. The [OWL-Time Recommendation (2017)](https://www.w3.org/TR/2017/REC-owl-time-20171019/), §§4.2.23–4.2.35, distinguishes strict interval inclusion, equality and overlap. **Adapt:** :5.2 applies proper temporal restriction to a continuing holon under its own identity rule. That holon domain, identity condition, partition-only coverage and non-overlap, and identity-failure return are FPF choices. OWL-Time supplies interval relations; the subject pattern supplies holon identity.
- **Engineering product identity and composition.** [ISO 15926-2:2003](https://www.iso.org/standard/29557.html), §5.2.6 (accessible [standard excerpt](https://www.normsplash.com/Samples/ISO/123263834/ISO-15926-2-2003-en-2.pdf), pp. 108–113), distinguishes simple composition from arrangement and assembly, and functional continuity from matter/energy continuity. The same tank can satisfy both object criteria; a stream can instead have path-based identity. Its temporal-whole-part relation belongs to its own 4D model of possible individuals. **Adapt:** choose the identity criterion and composition relation before asserting a part claim. FPF's specific PortionOf conditions and resource conservation accounts come from :5.1 and the applicable domain, not from a blanket rule about all stocks or consumables in ISO 15926.
- **Engineering-model versions.** OMG's [*Systems Modeling API and Services 1.0* (March 2026)](https://www.omg.org/spec/SystemsModelingAPI/1.0/PDF), §§7.1.1–7.1.2 and 7.2.3, distinguishes a continuing `DataIdentity`, separately identified `DataVersion` values and commit history. **Adapt:** identify the compared endpoints and the history being asserted. These software identities do not supply C.2.1's episteme-identity test.
- **Provenance and research versions.** The historical [PROV-DM Recommendation (2013)](https://www.w3.org/TR/2013/REC-prov-dm-20130430/), §§5.2, 5.4 and 5.5, distinguishes revision, derivation, alternate and specialization relations. [Zenodo versioning](https://zenodo.org/help/versioning) distinguishes a version DOI from the concept DOI for all versions; its [file-correction policy](https://help.zenodo.org/docs/deposit/manage-files/#modify-files-after-publication) also permits bounded corrections without changing the DOI. **Adapt:** recover the content and provenance of each endpoint. FPF uses the C.2.1 identity triple and independently obtaining `EpistemeEditionRelation` for distinct epistemes; A.14 reserves `PhaseOf` for a proper temporal restriction of one unchanged episteme.

The catalogue keeps direct component, constituent, portion, bearer-dependent aspect, phase, and collection-belonging claims distinct, while a separately grounded constructive part claim remains possible without another universal relation vocabulary.


#### A.14:14.1 - Aspect branch application


For AspectOf, A.14 adapts the constructor-and-identity questions of Partridge et al. and Florio and Linnebo's Core Constructional Ontology: which bearer, facet rule, dependent aspect and identity conditions make this structural part? The bearer/facet conditions and required `StructPartOf` relation are FPF choices. Fine's historical composition-first treatment motivates identifying the composition operation before the part claim. A.14 adapts that line in `A.14:5.3`, the decision procedure, and `CC-ASP-1` through `CC-ASP-4`; `C.13 slice` remains an optional report, not the constructor of the aspect.

The alternatives are routed rather than renamed: measured Characteristic (`C.16`/`A.19`), viewpoint or view (`E.17`), representation or projection (`C.29` or its direct pattern), selected partition, and temporal restriction (`PhaseOf`/`C.27.TA`). Identify the relation before reusing the word *aspect*.


### A.14:15 - Relations

- **Builds on:** `A.1`, `A.7`, `B.1`, `B.2`, `C.13`, and `B.3.5` for holon identity, strict distinction, gamma-flavour separation, meta-holon transition, constructive grounding, and Working-Model assurance.
- **Coordinates with:** `C.16` and `A.19` for measured Characteristics; `E.17.0`/`E.17.1` for viewpoints and views; `C.29` and direct projection patterns for representations; `C.27.TA` for temporal claims; and `A.2`, `A.2.1`, `A.3.1`, `A.3.2`, `A.15`, `A.15.1`, and `A.3.4` when wording concerns a local kind, assignment, Method, Work, or transformation rather than parthood.
- **Used by:** architecture, description, evidence, and U-kind admission patterns when their structural claim depends on a parthood relation.

### A.14:End
