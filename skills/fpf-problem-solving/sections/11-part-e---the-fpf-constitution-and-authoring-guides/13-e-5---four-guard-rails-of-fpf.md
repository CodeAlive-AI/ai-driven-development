## E.5 - Four Guard‑Rails of FPF

> **Status:** Stable

### E.5:1 - Problem frame
Use this pattern when authoring or revising Core concepts or their Tooling and Pedagogy forms. Four recurring risks require different checks:

1. **Implementation dependence** — changing the tool would change how readers identify or use the concept. Look for assumptions supplied by the tool, even when it goes unnamed.
2. **Notation lock-in** — after a change of expression, can the reader still recover the claim and perform the operation it supports?
3. **Dependencies** — for the stated use, identify what each instruction needs from another. Is that direction allowed, and could the imports together form a cycle?
4. **Disciplinary bias** — does each practice supply the assumptions needed to draw the proposed conclusion or act on it?

These risks undermine Pillars **P-1 Cognitive Elegance**, **P-4 Open-Ended Kernel** and **P-5 FPF Layering**. Use E.5.1–E.5.4 for the corresponding detailed rules.

### E.5:2 - Problem
Core definitions can become tied to transient tools or one notation, acquire dependency cycles, or present domain-specific assumptions as universal. Authors need constraints that preserve reusable meanings while allowing concrete examples and different forms of expression.


### E.5:3 - Forces

| Force | Tension |
|-------|---------|
| **Abstraction vs Concrete Use** | Keep concept definitions stable while illustrating them with useful examples from real situations. |
| **Universality vs Convention** | A familiar notation can be convenient, but tying a cross-domain rule to that notation limits its use elsewhere. |
| **Modularity vs Integration** | Authors want readers to find related work in either direction while keeping Core meanings independent of tools and teaching material. |
| **Cross-Domain Use vs Perspective** | Claims intended for several domains can reflect contributors’ disciplinary and cultural assumptions. |

### E.5:4 - Solution — the Four Guard‑Rails
Every Core, Tooling, and Pedagogy artefact must obey these **four guard-rails** at its own layer.

**Scope.** These guard-rails regulate concepts, claims and their relations. Abstract Core definitions exclude incidental tools, formats and workflows.

A rule about a named publication form, protocol or grammar may retain the syntax necessary for that subject under E.5.1, with its edition/use boundary.

Linting and automation remain outside Core and are optional unless a separate operational contract requires them. They preserve the governed conditions rather than define the concepts.

| # | Guard‑Rail | Protects against |
|---|------------|------------------|
| **GR‑1** | **DevOps Lexical Firewall** | Pull of implementation, governance, automation, and DevOps concerns |
| **GR‑2** | **Notational Independence** | Notation lock‑in |
| **GR‑3** | **Unidirectional Dependency** | A claim relies on a family that may not supply it, or imports form a cycle. |
| **GR‑4** | **Cross‑Disciplinary Bias Audit** | Disciplinary monoculture |

For the detailed rule behind each guard-rail, see **E.5.1 – E.5.4**.

### E.5:5 - Archetypal Grounding (System / Episteme)

The columns name what the practitioner is judging. In GR‑3 follow the dependence of one instruction on another in doing that work.

| Guard‑Rail | `U.System` example | `U.Episteme` example |
|------------|-------------------|----------------------|
| GR‑1 | Test whether a description format belongs in the definition of a system. If the pump drawing is exported from CAD to PDF while the same assembled pump moves the water, the export has changed its representation. The working pump still meets the same physical recognition criteria. | Test whether a proof checker belongs in the definition of an episteme. A proof text can still state its claim when the checker is unavailable. Whether that proof was successfully checked by the named program is a further question about a particular check. |
| GR‑2 | The assembly record for pump P17 lists impeller I4 as an installed component. Spare I5 is still in stores. For the installed-parts count, a diagram of P17 preserves the table's boundary if it gives the same membership for every item: I4 counts, I5 does not. | An inspection claim states that the gauge error on this block is at most 0.1 mm at 20 °C. In the formula and in the graph, find the error bound, the temperature condition and the cited calibration. If the graph drops the temperature, restore ‘at 20 °C’ from the calibration before using the graph to report the bound. For preservation of the whole F–G–R assessment, check its formality and warrant as well as its scope in each expression. |
| GR‑3 | A sizing guide uses Core’s rule for identifying the parts of an assembled system. Take away the guide. Can a Core reader still tell what would establish membership? If only the guide gives the criterion the Core rule needs, restore it in Core. The assembly facts come from the job. | A learning guide uses the Core definition of R‑score. A Core reader may follow a return link for an illustration and can interpret the definition without it. |
| GR‑4 | The author limits “the earlier check settles acceptance” to the diameter criterion and the shaft state the measurement covers. A bound on one side can be combined with a check on the other. | The author establishes what the register’s date field records and limits the conclusion to that date until there are grounds for using it as the date of the event. |

### E.5:6 - Conformance Checklist

| ID | Requirement | Purpose |
|----|-------------|---------|
| **CC‑GR.1** | A Core pattern **SHALL** name the guard-rails whose interpretation, realization or interaction changes its design or use, and explain that relation. | Makes material rule interactions recoverable. |
| **CC‑GR.2** | Core, Tooling and Pedagogy respect GR-1 through GR-4 at their own layer. Implementation and runnable teaching remain in their sources. Necessary subject-defining syntax follows E.5.1 and interpretation/mapping follows E.5.2. | Preserves both portability and applicable concrete-subject rules. |
| **CC‑GR.3** | A change to a guard-rail's governing meaning **REQUIRES** an E.9 Design-Rationale Record stating the reason and Pillar impact under the E.3 precedence model. | Grounds a changed constitutional obligation while preserving E.9's ordinary editorial branch. |
| **CC‑GR.4** | The aggregate of guard‑rail rules **MUST** remain internally consistent and acyclic. No guard‑rail may override another without explicit precedence edges. | Check the proposed action against the rules together (E.3 §4.2). Acyclic priorities prevent circular overrides. If the rules leave a conflict unsettled, hold the affected action and find who can resolve it. |
| **CC‑GR.5** | Every Core pattern **MUST** make its primary EntityOfConcern or primary relation recoverable at first mention. Declare **CHR:ReferencePlane** (`world` \| `concept` \| `episteme`) when the defining rule or receiving use requires that distinction. | Preserves the intended referent and any plane-dependent interpretation. |

*The guard-rails and their interpretation are defined in Core. A reliable check can establish the particular property it tests in a submitted instance. A word scan can flag a passage for examination. The meaning of the passage and the authority to accept a change follow from the applicable rule and practice. Executable checks belong in Tooling or Pedagogy.*

### E.5:7 - Consequences

| Benefits | Trade‑offs / Mitigations |
|----------|-------------------------|
| **Long‑term integrity** – stops slow drift of the Core toward jargon, notation lock‑in, and hidden cycles. | Authors must check the applicable guard-rails before submission. |
| **Stable yet evolvable ecosystem** – Core meanings can remain stable while Tooling and Pedagogy change independently. | Contributors may find the guard-rails restrictive in the early stages of a contribution. Try changing one tool, expression, supplier or assumption. Follow what that changes in the claim or in the reader’s ability to use it (E.5.1–E.5.4). |
| **Trust & auditability** – readers can inspect the declared meaning, dependency and bias boundaries. | Review adds work. The four rules identify what the review covers. |

### E.5:8 - Rationale
The four guard-rails turn abstract Pillars into constraints on wording, notation, dependency and bias. Grouping them here gives newcomers one entry to the applicable rule, identifies any needed amendment, and supplies shared requirements for optional automated checks.

They instantiate Pillars **P-1**, **P-2**, **P-4** and **P-5** and follow the precedence order defined in **E.3**.


### E.5:9 - Relations

* **Comprises:**
  * `pat:guard/devops‑firewall` (E.5.1) – GR‑1
  * `pat:guard/notational‑independence` (E.5.2) – GR‑2
  * `pat:guard/unidirectional‑dependency` (E.5.3) – GR‑3
  * `pat:guard/bias‑audit` (E.5.4) – GR‑4
* **Depends on:**
  * `pat:constitution/pillars` (E.2)
  * `pat:constitution/principle‑taxonomy` (E.3)
* **Constrains:** every Core, Tooling, and Pedagogy artefact and all DRRs.

### E.5:End
