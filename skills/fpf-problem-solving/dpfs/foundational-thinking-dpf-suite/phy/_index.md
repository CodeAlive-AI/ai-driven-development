# Physical Thinking DPF

**DocID:** `PHY` within **FPF Library**.

> A pattern language for forming physical accounts, deriving usable consequences, constructing observations and revising the physical assumptions.

- **Author:** Anatoly Levenchuk, with AI-assisted development and review
- **Version:** 22 November 2026
- **Status:** Eternal alpha: a usable repertoire that remains open to correction and extension.
- **License:** © 2026 Anatoly Levenchuk. Original framework text: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Cited sources retain their own terms.
- **Publication:** [FPF Library repository](https://github.com/ailev/FPF)

Find your physical question in the Table of Contents. Check the Problem frame for fit and use the Solution to construct or examine the physical account. Consult a worked case for a difficult inference or the checklist to test your result. The Readme shows methods in use together. The Architectural Reference explains their connections, prerequisites and grounds for revision.

The reference code **PHY** names this DPF. Its numbers are stable pattern addresses; § shows position within a Part. The methods can be used separately or in longer routes with mathematical and computational contributions.

This publication belongs to the [Foundational Thinking DPF Suite](../_index.md). Its [Reference (Foundational)](../suite-reference/_index.md) explains those connections and the available publications. References such as B.5.MPC and C.29 name patterns in [FPF Core](../../../sections/03-first-principles-framework-readme/_index.md). Open the cited body when its contribution is needed; revisit a receiving conclusion when that contribution changes.

To cite this edition: Anatoly Levenchuk, *Physical Thinking DPF*, [FPF Library repository](https://github.com/ailev/FPF). Include the version date shown above.

# Table of Contents

## Public units

| Unit | Title | Use |
| --- | --- | --- |
| Readme | [Physical Thinking - Readme](_index.md#physical-thinking---readme) | Choose the physical distinctions a prediction, measurement or explanation needs. Follow how results pass between methods. |
| Architectural Reference | [Physical Thinking DPF Architectural Reference](_index.md#physical-thinking-dpf-architectural-reference) | Understand the connected methods, their rationale, sources and limits. |
| PHY.Reference:1 | [Problem frame - Construct a physical account you can use and change](01-phy-reference-1---problem-frame---construct-a-physical-accou.md) |  |
| PHY.Reference:2 | [Problem and forces - Keep the physical question through the calculation](02-phy-reference-2---problem-and-forces---keep-the-physical-que.md) |  |
| PHY.Reference:3 | [Solution - Connect physical methods through their results](03-phy-reference-3---solution---connect-physical-methods-throug.md) |  |
| PHY.Reference:3.1 | [Construct and constrain the account](03-phy-reference-3---solution---connect-physical-methods-throug.md#phyreference31---construct-and-constrain-the-account) |  |
| PHY.Reference:3.2 | [Compare, observe and construct another use](03-phy-reference-3---solution---connect-physical-methods-throug.md#phyreference32---compare-observe-and-construct-another-use) |  |
| PHY.Reference:3.3 | [Constituent actions in ongoing work](03-phy-reference-3---solution---connect-physical-methods-throug.md#phyreference33---constituent-actions-in-ongoing-work) |  |
| PHY.Reference:4 | [Worked connection - From an unknown resistance to a useful comparison](04-phy-reference-4---worked-connection---from-an-unknown-resist.md) |  |
| PHY.Reference:5 | [Bias, use checks and recurring failures](05-phy-reference-5---bias-use-checks-and-recurring-failures.md) |  |
| PHY.Reference:6 | [Consequences and Architectural Rationale](06-phy-reference-6---consequences-and-architectural-rationale.md) |  |
| PHY.Reference:7 | [Shared sources, alternatives and relations](07-phy-reference-7---shared-sources-alternatives-and-relations.md) |  |

## Part A - Construct and constrain a physical account

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [PHY.4 - Constrain an Unknown Physical Law by Transforming the Situation](09-phy-4---constrain-an-unknown-physical-law-by-transforming-th.md) | Stable | unknown law; symmetry; physical transformation; dimensions; balance; dissipation. What can be concluded before a full response law is known? | MATH.13 for a symmetry consequence; MMP.11 for an unknown response family. |
| 2 | [PHY.5 - Choose an Effective Physical Description by Scales and Couplings](10-phy-5---choose-an-effective-physical-description-by-scales-a.md) | Stable | scale separation; coupling; memory; fluctuation; transient; effective description. Which physical effects can be omitted for the consequence and duration of interest? | MMP.9 for mathematical elimination; PHY.6/.8 when evolution or collective preparation matters. |
| 3 | [PHY.6 - Construct Physical Evolution from Balances and Response Laws](11-phy-6---construct-physical-evolution-from-balances-and-respo.md) | Stable | participants; exchange; balance; constitutive response; preparation; boundary condition. Which physical laws and conditions close the proposed evolution? | C.29.BB for balances; MMP.10 for coupled equations; C.29.2 for computational formulation. |
| 4 | [PHY.7 - Obtain Motion from a Physical Variational Principle](12-phy-7---obtain-motion-from-a-physical-variational-principle.md) | Stable | physical action; admissible history; constraints; boundary freedom; variation. What physical grounds permit a variational construction, and what motion follows? | MATH.10 for mathematical variation; PHY.6 for the direct balance alternative. |
| 5 | [PHY.8 - Infer Macroscopic Physical Behavior from Microscopic Alternatives](13-phy-8---infer-macroscopic-physical-behavior-from-microscopic.md) | Stable | microstates; preparation; ensemble; correlation; fluctuation; relaxation. Which physical distribution and dynamics support a collective prediction? | MMP.7 for probability composition; MMP.9 for reduction; PHY.6 for the required physical evolution. |

## Part B - Compare, observe and act

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [PHY.1 - Construct Physical Similarity Across Changed Conditions](14-phy-1---construct-physical-similarity-across-changed-conditi.md) | Stable | scaling; similarity; dimensionless groups; prototype; changed regime. When does a physical result transfer to a different size, material or condition? | PHY.5 for consequential omitted effects; mathematical methods for the resulting comparison. |
| 2 | [PHY.2 - Construct a Physical Analogue from Interactions](15-phy-2---construct-a-physical-analogue-from-interactions.md) | Stable | physical analogue; mechanism; interaction; preparation; readout. How can another physical arrangement supply a wanted consequence? | PHY.5/.6 for physical description and evolution; PHY.9/.10 for observation and comparison; C.29.3 for computing realization. |
| 3 | [PHY.9 - Construct a Measuring Interaction for a Physical Distinction](16-phy-9---construct-a-measuring-interaction-for-a-physical-dis.md) | Stable | measuring interaction; transduction; reference; calibration; disturbance; ambiguity. How can the needed property be made to affect an observable indication? | C.16.MR for the measurement relation; C.16.IR for inference from indications; PHY.10 for competing physical accounts. |
| 4 | [PHY.10 - Construct a Physical Test That Separates Rival Accounts](17-phy-10---construct-a-physical-test-that-separates-rival-acco.md) | Stable | rival accounts; physical contrast; preparation; apparatus; parameter freedom; noise. Which feasible comparison separates the consequences that matter? | PHY.9 for a needed readout; PHY.6 for evolution; B.5.TC for theoretical comparison. |
| 5 | [PHY.3 - Derive a Physical Limit from Permitted Transformations](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md) | Stable | physical limit; impossibility; repeated operation; reversible reference; complete exchanges; changed premise. What can a proposed transformation achieve under the physical laws and resources supplied? Can we repeat it after using up part of the preparation? | C.29.BB for balances; MATH.11/.20 for invariants or bounds; PHY.2 for another physical construction. |

# Physical Thinking - Readme

## Practical entries

Bring the physical question from your work. A useful answer may need a physical account, a consequence derived from it, and an observation that distinguishes what remains unresolved. The worked connections below show how one method's result becomes another's input, where an existing result lets you enter, and which changed condition sends you back.

When you are to build the physical account, start with the prediction, measurement, explanation or decision the recipient needs. Trace each needed quantity to the body, region or exchange it describes and to the time it concerns. Try holding a proposed summary fixed while changing the arrangement or preparation. If the answer can change, keep the distinction responsible or bound its influence. For uses promised together, determine which observations must concern the same body or preparation and which require deliberately different preparations. Keep the shared history or the controlled difference on which their combined interpretation depends. Check that obtaining one observation still permits the others the work requires. A known law, record or bound may already settle the commissioned question.

Use the Table of Contents and each pattern's title and Problem frame for other questions or direct help. The bodies explain their methods, prerequisites, examples and return conditions. Each case states the physical theory and mathematics it uses.

You can ask an assisting agent, “Explain this and give me your comments in the language of my work, without framework jargon.” For an assigned calculation, use or obtain the calculation itself and establish its physical meaning. A capable assistant may derive how long a sensor takes to respond under a given heat-transfer law. To choose a law or measurement, trace the interaction that could affect the prediction or the indication (§1 of the Architectural Reference). Where the physical grounds or access are missing, obtain them or enlist a contributor who has them. To practise constructing the physical account, start from the actual question, available facts and permitted operations before looking at a completed model. Choose the boundaries, quantities and couplings yourself. Vary an omitted interaction or the preparation within the admitted range and follow its effect on the prediction (PHY.5 §§4.1–4.2).

### PH-PREDICT-AND-DISTINGUISH - Develop a physical prediction and the test it needs

- **Situation:** Several physical accounts fit what is known but imply different consequences for the work.
- **Question:** How can we construct the consequences and resolve only the difference that matters?
- **First useful result or blocker:** A conditional prediction that answers the working question, or a consequential difference and a feasible comparison that could resolve it.
- **Start with:** [PHY.4](09-phy-4---constrain-an-unknown-physical-law-by-transforming-th.md) when the law is unknown; [PHY.6](11-phy-6---construct-physical-evolution-from-balances-and-respo.md) consumes a supplied response to construct evolution; [PHY.10](17-phy-10---construct-a-physical-test-that-separates-rival-acco.md) is needed when rival consequences remain worth distinguishing.
- **Stop or return:** Stop at a sufficient consequence. Return to the affected law, preparation or observation when its premise changes.

#### From an unknown resistance to a useful comparison

**Which law would change your decision?** A body coasting in a medium must slow from 1 to 0.5 m/s before it reaches an obstacle. One force measurement allows several resistance laws. Use their predictions for the available clearance to decide which laws you need to distinguish.

A distance bound may settle the question. With 0.8 m available both the linear and quadratic accounts below predict success. An equally admissible cubic law needs 1 m. Agreement between the first two cannot establish clearance over the wider family.

A second force reading can separate two candidate laws. Use [PHY.9](16-phy-9---construct-a-measuring-interaction-for-a-physical-dis.md) to design the measurement. For clearance on one run, measuring the distance directly may suffice. To extend that conclusion, establish what carries over between runs.

Before applying a steady force reading to a decelerating body, check the material state and whether the force depends on the recent motion ([PHY.5](10-phy-5---choose-an-effective-physical-description-by-scales-a.md)).

Follow [PHY.Reference:4](04-phy-reference-4---worked-connection---from-an-unknown-resist.md) for the physical assumptions, distance calculation and design of the comparison.

### PH-COLLECTIVE - Choose a collective description for the time that matters

- **Situation:** A simpler collective law may answer a late-time question while losing a response needed soon after preparation.
- **Question:** Which microscopic behavior survives into the requested observable, and does the proposed reduction retain it accurately enough?
- **First useful result or blocker:** A collective prediction with an adequate error for the requested time, or the state or preparation that must remain.
- **Start with:** [PHY.8](13-phy-8---infer-macroscopic-physical-behavior-from-microscopic.md) for the microscopic alternatives and preparation; PHY.6 connects their transport and transitions into evolution; PHY.5 chooses which physical response a reduced account may omit.
- **Stop or return:** Use a sufficient conditional prediction. A changed time, observable or preparation returns to the part of the account that supplied it.

#### From persistent motion to a justified diffusion calculation

**1. Keep the preparation with the microscopic law.** In [PHY.8:5.3](13-phy-8---infer-macroscopic-physical-behavior-from-microscopic.md#phy853---derive-transport-from-persistent-microscopic-motion), particles start at the origin on an unbounded line, with either direction equally likely. Each moves at speed v>0 and reverses direction at the events of a Poisson process of rate alpha>0. These are supplied physical premises; a fitted position histogram would not establish the reversal mechanism or its time scale.

**2. Turn those premises into the collective evolution.** PHY.6 balances transport and transitions between the two directions. With n the total position-probability density and j its current, the resulting relations are

`partial_t n = -partial_x j`,

`partial_t j = -v²*partial_x n - 2*alpha*j`.

The ideal point preparation leaves probability atoms at x=±v\*t for particles that have not yet reversed; these density equations are understood in the distributional sense. PHY.8 connects their solution to the observable needed here: mean-square displacement at a specified time. The current carries directional persistence even though the mean position stays zero.

**3. Decide whether the faster response can be omitted.** PHY.5 compares the observation time with the current's relaxation time `1/(2*alpha)` and checks the spatial variation. When the reduction is justified, [MMP.9](../mmp/23-mmp-9---derive-a-reduced-mathematical-model-of-state-evoluti.md) supplies the mathematical reduction: replace the relaxed current by `j approximately -D*partial_x n`, with `D=v²/(2*alpha)`, to obtain a diffusion equation. Compare the resulting error with the allowance for the requested observable and time.

For v=2 cm/s and alpha=1/s, PHY.8's full account gives

`E[x(t)²] = (v²/alpha)*(t-(1-exp(-2*alpha*t))/(2*alpha))`,

while diffusion gives `2*D*t`. At 20 s these are about 78 and 80 cm². The relative overestimate is about 2.56%, so a 3% allowance for this observable permits the reduced result under the supplied premises. This is a comparison with the microscopic model, not an experimental validation of it.

**4. Return through the consequence that changed.** Ask instead for the spread at 0.1 s. The full result is about 0.03746 cm²; diffusion gives 0.4 cm². Restore the current response for this early question. A finer computation of the same diffusion equation cannot recover what its reduction removed. A question about arrival at a boundary would need the corresponding boundary conditions and its own comparison; agreement on mean-square displacement does not supply that answer.

For a trajectory, simulate the Poisson reversals and motion between them. For a single time, sampling its derived position law can suffice. Check the physical mechanism or preparation if either could change the prediction.

### PH-LIMIT - Use a physical bound before designing a mechanism

- **Situation:** You need to rule out or bound a proposed performance across possible mechanisms. For example, a proposed cyclic device promises 60 J of work from 100 J of heat taken from a 600 K reservoir, rejecting heat only to a 300 K reservoir.
- **Question:** Can a different mechanism achieve this with the same resources and restoration conditions?
- **First useful result or blocker:** A limit common to the admitted mechanisms, or a premise still needed to derive it. In the cyclic example the second law bounds net work by 50 J under the assumptions below, excluding the 60 J proposal.
- **Start with:** PHY.3 §§4.1–4.3. Trace the output back to its possible supplies. Include what the surroundings and auxiliaries give up and what must be restored. Apply a restriction that covers every mechanism in question. [PHY.3:5.1](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy351---bound-a-proposed-engine-without-designing-its-mechanism) works through the comparison for a cyclic device.
- **Stop or return:** Use a sufficient bound or exclusion without designing each mechanism. Reopen the exchange account if an extra resource or a different end condition is allowed.

The reservoirs have fixed absolute thermodynamic temperatures, the device returns to its initial state, and no other resource is consumed. Under the supplied classical second-law account, `W <= (1-300/600)*100 J = 50 J`. Energy balance alone would allow the proposed 60 J and therefore would not settle the question. The bound restricts net work; it neither supplies an attaining design nor its power or cost. External work, a nonthermal resource or an unrestored auxiliary changes the account to be compared, not the arithmetic of the original bound.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Physical Thinking DPF Architectural Reference

- [PHY.Reference:1 - Problem frame - Construct a physical account you can use and change](01-phy-reference-1---problem-frame---construct-a-physical-accou.md) (12 lines)
- [PHY.Reference:2 - Problem and forces - Keep the physical question through the calculation](02-phy-reference-2---problem-and-forces---keep-the-physical-que.md) (17 lines)
- [PHY.Reference:3 - Solution - Connect physical methods through their results](03-phy-reference-3---solution---connect-physical-methods-throug.md) (34 lines)
- [PHY.Reference:4 - Worked connection - From an unknown resistance to a useful comparison](04-phy-reference-4---worked-connection---from-an-unknown-resist.md) (22 lines)
- [PHY.Reference:5 - Bias, use checks and recurring failures](05-phy-reference-5---bias-use-checks-and-recurring-failures.md) (18 lines)
- [PHY.Reference:6 - Consequences and Architectural Rationale](06-phy-reference-6---consequences-and-architectural-rationale.md) (12 lines)
- [PHY.Reference:7 - Shared sources, alternatives and relations](07-phy-reference-7---shared-sources-alternatives-and-relations.md) (16 lines)
- [PHY.Reference:End](08-phy-reference-end.md) (2 lines)

### Part A - Construct and constrain a physical account

- [PHY.4 - Constrain an Unknown Physical Law by Transforming the Situation](09-phy-4---constrain-an-unknown-physical-law-by-transforming-th.md) (220 lines)
- [PHY.5 - Choose an Effective Physical Description by Scales and Couplings](10-phy-5---choose-an-effective-physical-description-by-scales-a.md) (246 lines)
- [PHY.6 - Construct Physical Evolution from Balances and Response Laws](11-phy-6---construct-physical-evolution-from-balances-and-respo.md) (254 lines)
- [PHY.7 - Obtain Motion from a Physical Variational Principle](12-phy-7---obtain-motion-from-a-physical-variational-principle.md) (242 lines)
- [PHY.8 - Infer Macroscopic Physical Behavior from Microscopic Alternatives](13-phy-8---infer-macroscopic-physical-behavior-from-microscopic.md) (267 lines)

### Part B - Compare, observe and act

- [PHY.1 - Construct Physical Similarity Across Changed Conditions](14-phy-1---construct-physical-similarity-across-changed-conditi.md) (239 lines)
- [PHY.2 - Construct a Physical Analogue from Interactions](15-phy-2---construct-a-physical-analogue-from-interactions.md) (222 lines)
- [PHY.9 - Construct a Measuring Interaction for a Physical Distinction](16-phy-9---construct-a-measuring-interaction-for-a-physical-dis.md) (234 lines)
- [PHY.10 - Construct a Physical Test That Separates Rival Accounts](17-phy-10---construct-a-physical-test-that-separates-rival-acco.md) (233 lines)
- [PHY.3 - Derive a Physical Limit from Permitted Transformations](18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md) (212 lines)
