## E.1 - Vision & Mission

> **Status:** Stable


### E.1:1 - Problem frame

Use this charter when proposing an FPF rule or artifact and deciding whether it serves the framework's purpose. Identify the work the proposal would affect, show which core invariant the rule supports, and state a measurable stakeholder benefit or justify its omission. Use §4's short route. Section 5.2 illustrates the decision. When the claim also proposes a material realization or physical intervention, check whether the proposed action is feasible with the resources available under the stated constraints (CC‑Vision.1). Section 5.1 illustrates how this differs from proving a construction or establishing that it was built.

Engineers, researchers and learners can use FPF to compare claims, reach a decision or implement a change. An organization may use the same grounds to answer a question or act as a whole. A shared vocabulary is useful only where it helps a named use; the charter does not by itself demonstrate improvement over a domain's existing practice.

### E.1:2 - Problem
When a claim crosses domains without its meaning, basis or conditions, the receiver can repeat work or rely on an inapplicable result. A proposed common rule can repair that problem, but can also add learning and maintenance cost. Decide from the affected use rather than assuming that a shared framework is always superior.

### E.1:3 - Forces

| Force                           | Tension                                                                 |
| ------------------------------- | ----------------------------------------------------------------------- |
| **Conceptual Unity**            | Freedom to evolve ↔ invariant principles that prevent vocabulary drift. |
| **Rigor vs Agility**            | Formal verifiability ↔ rapid, iterative exploration.                    |
| **Universality vs Specificity** | Shared conceptual grounds ↔ methods suited to a problem. |
| **Didactic Clarity**            | Human comprehension ↔ abstract purity and density.                      |
| **Physical Grounding** | Proposed material realization or physical intervention ↔ a feasibility basis for that action under its resource and physical constraints. |

**Mission Statement**

> *Enable people, technical systems including AI agents, and organizations, working on their own or together, to turn an idea into a well-grounded answer or a decision within their authority. Where the aim is to change the physical world, enable them to produce a reproducible, auditable change through incremental, falsifiable cycles.*

**Vision Statement**

> *Make reliable reasoning accessible across disciplines: combine the relevant shared grounds and reusable methods of FPF Core with suitable domain methods, and keep decisions traceable to their premises, evidence and revisions.*

### E.1:4 - Solution — Shared Grounds and Reusable Methods
FPF helps practitioners construct and revise ways of doing from explicit shared grounds. Its first principles are cross-domain starting commitments that govern the framework's architecture, use, evaluation and development, including the distinctions, inferences and grounds for claims used in reasoning. The constitutional and defining patterns explain these commitments and their scope. A premise introduced in one task model has the scope justified for that model; using it does not establish a framework-wide commitment. All eleven pillars in E.2 retain their role as FPF's constitutional first principles. For example, P-2 gives human comprehension priority over theoretical or tooling purity, and P-7 directs proofs, metrics and models towards real-world objectives.

The Kernel is the subset of Core content that defines admitted universal meta-concepts and their relations. The eleven pillars are constitutional requirements outside that subset; they govern the Kernel and other Core content. P-2 and P-7 therefore remain first principles without becoming Kernel definitions. Broader Core content also explains reusable methods. Describing a method does not establish that someone can perform it or has performed it. Practitioners use domain methods to perform the subject work; domain evidence supports bounded claims about the suitability of a method or its result for the intended use. These grounds and methods remain open to justified revision under the invariants below and E.2.

FPF expresses these shared grounds and reusable contributions through:

1. a **Kernel** of admitted universal meta-concepts and the rules that define their meanings and relations;
2. **patterns** that explain reusable methods, state their conditions and grounds, and apply or extend shared distinctions without replacing their governing meanings;
3. a **pattern language** (*Architectural* ► why/ how; *Definitional* ► what) with embedded **Conformance Checklist (CC)**;
4. **Design Rationale Records (DRRs)** that preserve the grounds for changes to FPF and make them available for audit;
5. three **core invariants** that every artefact must honour

   * **Evolvability** — change is expected and governed;
   * **Cross‑Scale Coherence** — keep the shared distinctions when reasoning about a part and its whole. For each rule of composition, identify the kinds of part and whole, what the parts contribute and how they interact. Derive the property of the whole. Show what someone who knows that result can still tell about the parts and how they interact, and which differences the rule hides;
   * **Didactic Transparency** — each element exposes its reasoning path.

Start with one affected use of a proposed rule or artifact. For a claim across uses, apply E.2 §4 to the other uses and the grounds they share.

1. Identify whose work the proposal would change, the finding, decision or action at issue, and the difficulty it addresses or the opportunity it opens. What would the practitioner do with the proposal that was previously difficult, unreliable or out of reach? If the intended benefit is a capability, say who could then do what, with which support.
2. For a normative rule, name at least one core invariant and explain the rule's contribution in that use. A copied invariant label is insufficient; if the contribution is unresolved, retain the proposal and return the missing argument or case before treating it as charter-conformant.
3. State the artifact's intended measurable benefit, its comparison basis and how it could be checked, or the reason a benefit statement is inapplicable. To find a measure, try the work with the proposed rule and with a feasible alternative. Find where they first differ for the intended beneficiary. Follow that difference through to the intended benefit. Try counting, timing or otherwise observing what improves and what it costs. Could the reading improve while the intended result gets worse? Distinguish an aim or supported prediction from an observed result. Withdraw an unsupported outcome claim or obtain the evidence needed by that claim; do not substitute conformance for benefit.
4. Apply only the additional feasibility and lexical conditions that the claim activates. State any remaining gap and the next useful action. A changed benefit basis or invariant argument reopens the affected claim, not unrelated conclusions.

### E.1:5 - Conformance Checklist

| ID              | Requirement                                                                                                                                          | Rationale                                       |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| **CC‑Vision.1** | A claim proposing practical material realization or a physical intervention **MUST** name the action, relevant resources, conditions and constraints, and a feasibility basis sufficient for the intended decision. | Keeps practical proposals materially grounded at the point where realization is claimed. |
| **CC‑Vision.2** | Every normative rule **MUST** demonstrably support at least one core invariant (*Evolvability, Cross‑Scale Coherence, Didactic Transparency*).       | Keeps the Canon lean and purpose‑driven.        |
| **CC‑Vision.3** | Abstract Core definitions **MUST** exclude incidental implementation dependence under E.5.1. Exact syntax **MAY** remain when necessary to state the conformance condition of the named publication form, protocol or grammar, with its edition/use boundary. | Preserves portable concepts and usable rules about concrete forms. |
| **CC‑Vision.4** | A conformant artefact **MUST** state an intended measurable benefit for an affected participant or group, or justify omission. Identify the beneficiary in the work at issue, such as an engineer, a research service or a group of learners. A claim about capability identifies whose capability would change. | Aligns success with stakeholder trajectories.   |

Mathematical constructions retain their validity and composition conditions. Material feasibility becomes an additional question when a claim proposes realizing a construction materially or intervening in a physical system. A missing manufacturing method, resource or constraint basis leaves that proposed action unresolved; a physical expression of a mathematical object establishes no realization of its elements.

An in-principle feasibility claim does not assert that production occurred. Work, change, entity inception and production completion require their separate bases under A.12, A.15.1 and A.15.PROD when those claims are made.

#### E.1:5.1 - Three questions about construction

* **Mathematical product.** A construction of R² × R³ needs its defined elements, product operations and mathematical laws. With no proposed material realization, it needs no manufacturing actor or resource budget. Printing the construction on paper produces a carrier, not physical copies of all its elements.
* **Proposed pump assembly.** An engineer proposes assembling a named shaft and housing with a required clearance of 0.05–0.10 mm. The feasibility claim cites the manufacturing/assembly method, available equipment and materials, and the tolerance calculation supporting the stated clearance under those conditions. If the equipment capability or tolerances are unknown, return that missing basis before claiming feasibility for the decision. A valid drawing alone is insufficient.
* **Manufactured pump.** Claiming that pump P17 was produced additionally needs the assembly Work and change, and the independently applicable inception/completion facts. In an illustrative trace, a measured 0.07 mm clearance can support that one completion criterion; it supplies neither the whole production account nor an untested performance claim. A.12, A.15.1 and A.15.PROD govern those occurrence claims, while any actual composition retains its composition rules.


#### E.1:5.2 - Decide a proposed reuse rule and its benefit

An engineer proposes instruction R1: “Trace the earlier conclusion to the subject or edition examined, the use it supported and the grounds it relied on. Follow those grounds back to their sources and other contributions. Compare the earlier subject and edition, question and use, sources and dependencies, and the evidence of validity and currentness with what this decision requires. Reuse the result for the parts of this decision those grounds still support. Reopen the question where they fail or may no longer hold.” The artifact is a short instruction with that comparison and a filled case.

R1 supports **Didactic Transparency** by making the reason for reuse or reopening inspectable, and **Evolvability** by identifying which changed premise reopens the result. Its intended measurable benefit for the engineer is fewer invalid reuse decisions than the simpler rule “reuse the result with the same label.” The scope of the following evidence is only this stipulated desk comparison:

| Same task: decide whether the result may be reused | Label-only rule | R1 |
| --- | --- | --- |
| The label matches. The earlier finding was adequately supported for this very use. Its subject, edition, question and sources are unchanged, and all the grounds it depends on still hold. | Reuse. | Reuse after the comparison. |
| The label matches. The claim concerns night-shift access, but the only supporting observation now covers day-shift staff and the service they used closes before the night shift begins. | Reuse the claim about night-shift access. | Reopen night-shift access before relying on the claim. |

There is one invalid reuse under the label-only rule and none under R1 in these two cases. This supports the stated failure-prevention argument; it is not an observation of reader behavior or proof that review is faster. The added comparison has a cost. If a receiver claims “R1 makes all reviews 20% faster” without observations, remove that outcome claim and retain the bounded aim, or select a task-matched inquiry before making it. If the proposed rule merely requires a new label and says “supports Evolvability,” return the missing continuity or change-handling contribution; the label alone does not satisfy CC-Vision.2.

R1 can guide the stipulated reuse decision. Admission to FPF requires the charter argument; a team adopting R1 uses its own decision authority. A change of population reopens applicability when the grounds relied on do not already cover the target. A claim about actual reading cost or invalid reuse decisions can be investigated through E.12. A proposal whose contribution to a core invariant is still unclear needs that argument before admission.

### E.1:6 - Consequences

*Intended gains* — Make cross-domain claims easier to recover, make their support traceable, and help learners use the concepts. An artifact states and supports its benefit; this charter is not evidence that those gains have already occurred.
*Trade‑offs* — Authors face an initial learning curve and must trace every rule to an invariant; traceability is required to prevent variant sprawl.

#### E.1:6.1 - SoTA-Echoing — connect conformance to intended use

**Practice question.** Does a well-formed, traceable rule deserve adoption when its contribution and stakeholder benefit remain unclear? The selected line couples rule conformance with a bounded intended-use argument. The simpler default checks required fields and invariant labels, accepting the artifact when that trace is complete. That default is inexpensive and can suffice when the substantive argument is already established and unchanged; it cannot establish the argument for a new rule by itself.

The [NASA Systems Engineering Handbook's product verification and validation distinction, §§5.3–5.4](https://www.nasa.gov/reference/5-0-product-realization/) supplies the substantive line: requirements conformance and satisfaction of stakeholder expectations in intended use answer different questions. **Adapt** that distinction to CC-Vision.2/4 and §4 steps 2–3. The handbook concerns engineered products; its authority neither admits an FPF invariant nor proves the universal value of a reasoning framework. The conformance-only shortcut is the compared local default, not NASA's complete method.

The [GOV.UK Service Standard's success-definition guidance](https://www.gov.uk/service-manual/service-standard/point-10-define-success-publish-performance-data) supports the complementary move of identifying useful performance measures together with user research. **Adapt** it when choosing how to tell whether the proposed change helps the intended beneficiary (§4, step 3). Section 5.2 shows the limits of a prediction based on stipulated cases. **Reject** treating a metric target as an achieved effect. Neither source supplies a required improvement percentage or a universal framework-effectiveness test.

At the same proposal and two-case scope, §5.2's substantive replay detects the unsafe label-only reuse that a complete traceability field would leave unanswered. It costs a small comparison; wider reader or performance claims cost separately justified inquiry. Reuse an already adequate argument when its conditions match, and justify an omitted benefit where CC-Vision.4 permits it. Reopen only when the intended task, invariant contribution, benefit evidence or cheaper alternative changes enough to affect adoption.

### E.1:7 - Relations & Precedence
E.1 supplies the charter commitments for **E.2 Eleven Pillars** and **E.5 Guard-Rails**. If a proposed FPF rule contradicts an applicable charter commitment, identify the conflicting provisions. The proposal **MUST** be revised through E.9 before admission under the current charter. For a team using the method, its own governing terms determine who may adopt a local rule.



### E.1:End
