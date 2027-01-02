## B.5.1 - Coordinate Development States: Explore → Shape → Evidence → Operate

> **Status:** Stable

### B.5.1:1 - **Problem Frame**

Use this state model when a development project needs a shared account of whether a `U.Episteme` or `U.System` is being explored, shaped, evaluated or operated. The gain is to make the development focus and the conditions for an intended transition visible. Without that distinction, a team may refine a design indefinitely or claim operational readiness before the required validation.

A development state describes the project's treatment of its subject, not the assurance of every claim about it. A qualified explanation, proof or empirical result may answer its receiving question while development remains in an earlier state. Ordinary use of that result needs no new development-state assignment.

### B.5.1:2 - **Problem**

How can a project coordinate concept development and operational readiness without confusing completion of its present task, the subject's development state and the support for a claim?

### B.5.1:3 - **Solution**

Identify the episteme or system and configuration in question. Which activity in the table describes the project’s present focus for it? Where a register calls it operational, find out what action sets that entry. Could approval set it before anyone used the system? Look for evidence from the actual operation in the period at issue. A service can be in operation while the team shapes its replacement. For an intended transition, identify the design, evidence and operational conditions that need to hold. The Canonical Reasoning Cycle (B.5) can supply the reasoning contributions; the state names do not prescribe an assurance ladder.

Start with the question about the project. To establish its present focus, compare what the team is doing on this configuration with the activities below. For a pending decision, identify what the decision requires. For a report on actual use, obtain evidence of operation during the period. A current state record can suffice when its meaning establishes that use. For a system, trace the operation to the configuration that performed it. For an episteme, trace the use in question to the content and version the practitioner consulted or relied on. To establish reliance, find where that content contributed to the work. For a proposed transition, take the proposed configuration through the work planned for the next state. Locate what each step needs from it. Compare those conditions with the entry rules and evidence for this configuration. Reuse a qualification that covers this arrangement.

Where the available results concern the parts, follow each part to the others it relies on. Which demands can coincide? Compare what they require together with what the shared means can supply under those same conditions ([C.43 §4.1.1](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). One permitted combination beyond capacity defeats a promise to serve every such combination. For a promised service rate, check that rate over the specified cases and any individual guarantees. Adding separate peaks can overstate the need if they cannot coincide. Return a predicted shortfall while the configuration or commitments can still change. See §3.1 for the difference between a possible diversion and a general guarantee.

**The Four Development States:**

| State | Core Activity | Manager's View: What It Means | Possible reasoning contributions | What the state leaves to the receiving claim and use |
| :--- | :--- | :--- | :--- | :--- |
| **1. Exploration** | **Generating possibilities.** Frame the problem and compare candidate explanations or designs. | "We are looking for a plausible direction and keeping the serious alternatives visible." | **Candidate construction; abduction for explanatory conjectures** (B.5.2) | A qualified conjecture may be sufficient for the present question. |
| **2. Shaping** | **Defining a coherent form.** Develop the selected direction and derive its relevant consequences. | "We are making the design and its implications clear enough for the next intended use." | **Construction and deduction** | Logical support concerns the consequence under its premises. A coherent design alone does not establish actual performance. |
| **3. Evidence** | **Evaluating the relevant claims.** Use applicable empirical or formal results and obtain missing evidence when it is required and feasible. | "We are deciding whether the needed claims are supported in the intended conditions." | **Empirical evaluation and formal reasoning** | Existing support can be sufficient. |
| **4. Operation** | **Using in a live environment.** Check the conditions and authority to start or continue, including required protection. Monitor actual use. | "This configuration is in use. Which operating conditions hold?" | **Reasoning about operating observations and needed changes** | Report actual use and any breach separately. Establish permission and readiness under the applicable conditions. |

B.3.3 governs any assurance conclusion about the claim and receiving use. From the intended use identify what still needs support. Check the project’s entry rules and commitments for any prescribed domain profile, proof or validation. Reuse results that cover the claim about this configuration and use. If a specific test is due before the transition, establish that it was done as prescribed or obtain it in time to proceed. A proposal to change the rule leaves it in force.

> **For Managers: Aligning States with Your Project Plan**
>
> Work back from the intended start of operation. Which decisions and checks require the evidence? When must each recipient be able to use it? Which design choices would prevent obtaining, retaining or delivering it in time? Report those consequences during planning. A supported answer can settle another decision even while the project is still exploring designs.

#### B.5.1:3.1 - Archetypal Grounding

**Worked case.** A service team completes B.5.2's latency-spike inquiry with a qualified backup-interaction conjecture and live rivals. The possible causal probe is unavailable, so the explanatory result remains limited. An existing operational qualification supports a permitted diversion to a spare instance for this traffic and interval. The team can use that basis for the diversion without declaring the explanation validated or advancing a new design through Evidence.

If the team instead proposes a new deployment whose required load test is missing, that deployment remains blocked; the useful conjecture does not supply the missing qualification.

Two live services may each qualify to divert to the same spare. If traffic rates add, a qualification for every permitted mix up to the sum of their peaks covers their joint load. If the sum exceeds capacity, find whether a permitted simultaneous mix actually exceeds the capacity for that mix. A particular diversion can remain feasible even when the general guarantee fails.

### B.5.1:4 - **Conformance Checklist**

* **CC-B5.1.1 (State Explicitness):** A state-bearing `U.Episteme` or `U.System` coordinated through this development model **MUST** be tagged with its current state from {Exploration, Shaping, Evidence, Operation}. Identify the subject and configuration. A separate bounded result need not be given that subject's state.
* **CC-B5.1.2 (Sequential Progression):** When advancing the development subject through this cycle, the project **SHALL** follow the state sequence. A departure **MUST** be justified against the intended transition's prerequisites; it cannot waive binding proof, validation or operational conditions. Completing or using a sufficient bounded result without advancing the development subject is not a skipped state and needs no skip justification.
* **CC-B5.1.3 (Reasoning Cycle Alignment):** A transition **MUST** have the reasoning contributions and results needed by its project and domain conditions. Before a hypothesis-led test, derive the consequences needed to interpret it. Reuse prior reasoning or evidence where it meets those conditions. Carry out any required repeat. Otherwise repeat a phase only for an unresolved need. Phase completion alone **SHALL NOT** confer an assurance level or operational permission.

### B.5.1:5 - **Consequences**

| Benefits | Trade-offs / Mitigations |
| :--- | :--- |
| **Project Visibility:** The states give a shared language for the development focus and intended transition. | **Risk of Bureaucracy:** Treating states as a universal evidence recipe can create unnecessary work. Use the transition conditions and reuse covering results. |
| **Improved Focus:** Exploration, design, evaluation and live operation have distinguishable immediate questions. | A result can serve another use without changing the development subject's state; keep those two judgements separate. |
| **Reduces "It's Done" Ambiguity:** The team can say whether it completed the present answer, the design or the conditions for operation. | A state label cannot replace the readiness criteria. |

### B.5.1:6 - **Rationale**

This pattern operationalizes the **Principle of State Explicitness (P-9)** for development coordination. The four states make the project's focus and transition obligations inspectable. B.5 supplies reasoning contributions and B.3.3 qualifies assurance for a claim and use. Keeping those questions distinct lets a project use a sufficient result while continuing development of its subject.

### B.5.1:7 - **Relations**

* **Uses reasoning contributions from:** `B.5 Choose the Next Reasoning Contribution (Canonical Reasoning Cycle)`; `B.5.2 Generate and Compare Candidate Explanations (Abductive Loop)` commonly supplies Exploration with qualified conjectures.
* **Uses for claim-specific assurance:** `B.3.3 Assurance Subtypes & Levels`. Development states neither organize its levels nor establish the adequacy of a claim.
* **Coordinates with:** `B.4 Coordinate Repeated Adaptation (Canonical Evolution Loop)`. Its evolution phases and these development states are not a one-to-one mapping.

### B.5.1:End
