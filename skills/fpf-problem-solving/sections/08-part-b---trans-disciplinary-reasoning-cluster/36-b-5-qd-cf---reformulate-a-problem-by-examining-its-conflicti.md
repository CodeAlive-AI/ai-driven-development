## B.5.QD.CF - Reformulate a Problem by Examining Its Conflicting Assumptions

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### B.5.QD.CF:1 - Problem frame

**Use this when** an account makes needed outcomes appear incompatible and you need to find what could change without losing the purpose of the work. Two requirements may concern different operating conditions, yet the model gives them one setting. A familiar means of obtaining one result may obstruct another result, although that means has never been shown necessary.

**First useful move.** Identify which demands must hold together for the wanted result, and what makes you think they conflict. A shared condition may rule out the whole combination while every pair is compatible. For example, requiring one fixed setting to be at least 6 during work and at most 2 during quiet operation excludes every fixed value. Whether the device may change settings between conditions is a question about its design and use.

The result is a reformulated question or candidate construction whose retained requirements, changed premise and remaining obstacle are understood. Sometimes the useful result is an impossibility under the retained conditions, followed by a decision about which requirement can change.

The reader needs enough knowledge to interpret the requirements and the inference connecting them, or access to someone who can supply that interpretation. State the requirements in ordinary language and identify when they must hold together. Use a small case if it helps expose a conflict. Use an adequate existing solution. If the only unresolved question is choosing an accepted trade-off, compare the options; recovering premises is useful when it could reveal another option or change the grounds for that choice.

### B.5.QD.CF:2 - Problem

An incompatibility identifies a limit of the statements used together. It does not identify the repair. A requirement may have been mistaken for a means, two situations may have been collapsed into one, or the desired result may be impossible under conditions that must remain.

Two shortcuts lose the useful question. Continuing with the proposed means can make an avoidable conflict look inevitable. Relaxing a condition until the account has a solution can make a different task look like a solution of the original one.

The work is to reconstruct why the conflict follows, find a consequential premise worth examining, and develop another construction or a supported limit while keeping the original need recoverable.

### B.5.QD.CF:3 - Forces

| Force | Tension |
| --- | --- |
| Needed outcome and familiar means | A proven way is valuable, but familiarity can conceal an unsupported necessity claim. |
| Clear conflict and hidden conditions | A small conflicting set is easier to inspect; other requirements can defeat its proposed repair. |
| Exploration and commitment | A temporary relaxation can reveal a possibility before anyone has the means or authority to realize it. |
| Precision and effort | A formal construction can settle a consequential inference; ordinary reasoning may locate the question. |
| Continuity and change | A narrower question may produce useful work while leaving the original need partly unanswered. |

### B.5.QD.CF:4 - Solution

**Recover the need and the conflict → expose the premises producing it → examine an assumed necessity or shared condition → construct another question or way → return to the retained requirements.**

Enter at the unresolved step. A short explanation beside the model can carry the result.

#### B.5.QD.CF:4.1 - State what must be obtained and where the conflict arises

Say what result is needed, for whom or for what later operation, and under which conditions. Separate that result from the proposed means of obtaining it. Keep a requirement that the work cannot change visible throughout the attempt.

Recover the incompatibility in its stated scope. Two propositions may contradict each other under one interpretation. Two physical operations may compete for the same resource at the same time. Two people may disagree about a premise or about which outcome matters. A trade-off may permit both outcomes to some degree. These situations require different reasoning; use this method where examining the asserted incompatibility can change the construction question.

Identify the participants and conditions shared by the conflicting statements. Does “the setting” mean the same setting in the same operating condition? Does “available” refer to immediate access or access after a permitted delay? B.5.FM helps construct a missing distinction; B.5.TC compares different accounts when their questions or output meanings are unsettled.

#### B.5.QD.CF:4.2 - Recover the inference and the status of its premises

Work backward from the conflict to the statements that produce it. Use B.5.RA if the argument needs reconstruction. Keep their different roles understandable: what the work requests, what was observed, what the model assumes, and which proposed operation is supposed to supply a result.

Pay attention to necessity. “To obtain A, D is necessary” means A implies D. “Doing D under conditions K obtains A” is a sufficiency claim. Success with D alone supplies no argument that every way of obtaining A requires D. The question may be whether another operation E obtains A while avoiding the condition that obstructs the other requirement.

A small set of jointly conflicting statements is often sufficient. For a finite constraint account, one can hold the requirements fixed and examine what happens when one assumption is omitted. A remaining solution identifies a candidate assumption to examine; it does not establish that the assumption is false or dispensable in the intended work.

Find a minimal conflicting set only when the smaller explanation changes the task. “Subset-minimal” means that removing any member of that set removes its inconsistency. It does not mean that the set is the smallest possible, that repairing it is cheapest, or that no other conflict remains outside it.

#### B.5.QD.CF:4.3 - Turn the consequential premise into a constructive question

Choose a premise whose change could matter and whose status is open to examination. Work the corresponding question:

- **An assumed necessary means creates the conflict.** What operation could obtain the needed outcome without that means? Follow the result that the means supplied; use C.39 to find or develop a replacement operation.
- **One value is imposed across different conditions.** Do the requirements concern distinguishable participants, times or situations? If so, what construction permits the required values in those conditions? If they concern the same participant and condition, a second name supplies no new possibility.
- **A restriction belongs to the representation or construction.** What relation must a different representation or construction preserve, and how could it satisfy the retained requirements? B.5.FM constructs the relation; B.5.RR carries its change through the affected reasoning.

These are common entries. State what would answer the selected question: an alternative operation, a condition-dependent construction, a counterexample to necessity, or a derivation of impossibility.

A tentative assumption change lets you explore that question. Keep the conclusion conditional until the replacement premise or operation has the support its use needs. Reconsider a requirement explicitly when that is the selected change; a convenient answer to the changed requirement leaves the original one open.

**Which decisions must we allow to differ?** Suppose every required result must stand. List the decisions and mark where the current design requires the same answer for two of them. Call that requirement a tie. Keep the compulsory ties with the other fixed requirements. Which optional ties could you release? Releasing a tie permits different answers. Choosing the same answer remains possible.

* Find a group of ties that would make the requirements impossible even if you released all other optional ties. Every successful design must use different answers across at least one tie in that group. Keep the argument that shows why. Failure of one proposed design alone gives no such group.
* Select ties to release so that your selection includes at least one from each group found so far. One release can serve several groups. Try constructing a design under all the requirements and all remaining ties.
* If you can prove that no such design exists, the remaining ties themselves form another conflicting group. Narrow it if a shorter explanation helps. Reconsider the selection across **all** the groups. You may want to restore an earlier tie and release a different one. If even releasing every optional tie leaves the requirements impossible, examine the fixed premises or the available operations. If you simply ran out of time, the construction remains open.

When you need the fewest releases, choose a smallest selection covering the known groups each time. Its size is a lower bound because every solution must cover those groups. As soon as you construct a design with that allowance, you have attained the bound. Each new group rules out the selection just tested. With finitely many ties and a decisive feasibility test, the process ends. Finding a smallest selection can itself be costly. For one satisfactory design, stop with the first one that works.

Use this argument only while each release adds freedom under the same requirements and operations. If providing a second control consumes power, include that limit and the use of power in the construction from the outset. If you change the available controls, revisit the arguments that depended on them.

#### B.5.QD.CF:4.4 - Construct a small answer and return it to the whole need

Use a construction or argument that can answer the question. For a proposed way of working, establish what obtains the needed result under its intended conditions. A case that includes the changed condition can expose an obstruction. When one set of grounds applies throughout the proposed range, show how it covers that range. A mathematical witness supplies a possible configuration. Establish the means of realizing it when the work calls for a physical or organizational result.

Return the change to the complete need. Recover the grounds for each retained requirement and for their joint satisfaction on the same admissible arrangement. Reuse grounds that still apply to that arrangement. Repairing a conflicting subset can leave a different conflict untouched. A switch between two individually feasible settings may take too long, and an archive that reproduces a calculation may violate a retained deletion requirement.

Keep three facts distinguishable: the revised statements are compatible; an operation is proposed that would supply their values; that operation has produced or otherwise established the result required for this use. Use the strongest available fact the question needs. An inquiry about what to design next may be answered by a conditional construction; deploying it can require further work.

If the conditions remain incompatible, show which of them imply that conclusion and what it settles. A proof that no permitted arrangement works completes an inquiry about feasibility. When a working arrangement has been commissioned, the proof explains why it cannot be supplied under those conditions. A decision to change an obligation, or to accept that finding as the deliverable, belongs to whoever holds that choice.

#### B.5.QD.CF:4.5 - Continue at the missing contribution, or use the answer

Use a sufficient answer. Otherwise say which part of the original need remains and what the next attainable result would change. B.5.QD develops that question; C.40.CD connects it with development of a way to answer it. A theoretical result can be worth pursuing because it makes further constructions or explanations possible, even before an application is known.

Compare the likely contribution of further work with its burden, including obtaining a capability or resource and the work displaced. Start with available arguments, results and specialist contributions. C.11.DUA applies when the worth of another information-gathering step is unsettled. The pattern requires no experiment to acknowledge that a proposal remains conditional.

Several contributors can divide this work by the result needed next: one recovers the disputed necessity, another constructs a replacement, and another interprets its consequences for the original work. They need the retained requirements and the meaning of each returned result. If a design Method includes examining conflicting assumptions as a submethod, its result must supply what the next design decision requires. A feasible pair of settings still leaves the designer to show that the device can switch in time. A designer who uses an earlier analysis may meet that need without repeating the analysis. B.1.5 identifies the prescribed submethods. To say which actions formed part of this design job, use B.1.5.EW.

#### B.5.QD.CF:4.6 - Separate recognition from assurance

An asserted conflict and a premise worth examining can be enough to start. Recognition does not require an exhaustive diagnosis or a proof that a repair exists.

Judge each resulting claim by what it says. An implication needs valid reasoning under its premises. A replacement operation needs the mathematical, physical or professional basis appropriate to its intended use. A requirement change needs the decision that permits it. The method supplies a way to find and formulate these questions; their answers come from the corresponding subject methods.

Reopen the result when a retained requirement, affected premise, available operation or intended use changes. Preserve independently usable parts while revising the affected inference.

### B.5.QD.CF:5 - Archetypal Grounding

The following constructed cases supply the conditions needed for their reasoning. They demonstrate different reformulations and a case in which the original demand remains impossible.

#### B.5.QD.CF:5.1 - Distinguish operating conditions without inventing a machine

A proposed device has one fixed setting p. The task requires p to be at least 6 during work and at most 2 during quiet operation. In the proposed design, both requirements constrain the same fixed value; no such value exists.

Recover the extra premise: the setting is fixed across those operating conditions. Let p_work and p_quiet describe the two values. The account is:

- p_work ≥ 6;
- p_quiet ≤ 2;
- p_work = p_quiet.

Keeping the two requirements and reconsidering the equality produces a construction question: **Can the device select different settings in the two distinguishable conditions?** The values (6,2) satisfy the revised inequalities. They identify what a switching construction would have to supply.

That answer is conditional. The device must be able to recognize the condition and reach the required setting in time, using the resources permitted by the task. If a transition takes three seconds while the retained requirement allows one second, this proposed transition fails. A faster operation, another construction or an authorized requirement change is needed.

If instead both inequalities concern the same operation at the same time, separating their names would misrepresent the task. The inequality 6 ≤ p ≤ 2 remains impossible. The result then identifies the requirements that cannot both be retained.

**An example with several ties.** Suppose a designer can choose a setting for each of four successive periods A, B, C and D. A and D require at least 6, C at most 2. B allows either value. The controller initially holds one setting throughout. At which boundaries must the designer enable a change? For this calculation assume that a change at any boundary is instantaneous and that all settings between 2 and 6 are available.

Keeping the same setting across both A–B and B–C would make A and C share a value. At least one of those ties must go. Try enabling a change at B–C. Now C and D still share a value, which is impossible even with every other boundary open. This second conflict requires a change at C–D. The two conflicts concern disjoint sets of boundaries, so at least two changes are needed. Settings 6, 6, 2, 6 attain that bound. For a real controller, return to the time and means of switching in §4.4.

#### B.5.QD.CF:5.2 - Replace an assumed means while retaining two outcomes

A team must reproduce an earlier calculation and use new prices for new calculations. A file stores the quantity 3 and the price 10, so the earlier result is 30. Tomorrow the price becomes 12 and the new result must be 36.

The proposed practice keeps only one mutable price value. Reproducing the earlier result is taken to require keeping that value at 10; obtaining the new result requires changing it to 12. The conflict depends on that proposed means of recovering the earlier input.

Ask instead: **What information and operation reproduce the earlier calculation without freezing the current price?** For this case, the calculation is quantity times price. Retaining the input pair (3,10), the multiplication rule and the identity of the earlier calculation supplies its result 30. The pair (3,12) supplies 36. A versioned input or a retained calculation record can therefore replace the supposed need for one unchanged current value.

The scope matters. This construction suffices for the supplied arithmetic question. If the earlier result used a rounding rule, exchange rate or other input, that contribution must also remain recoverable. A claim about who approved the transaction asks another question and is not established by recomputing 30.

Now change the retained requirements: every copy of the earlier price must be destroyed, and no equivalent information may remain, but the system must later recover that price uniquely. The retained-input proposal violates the deletion requirement. The conflict has not been repaired under these new conditions. The next case isolates why this stronger combination can be impossible.

#### B.5.QD.CF:5.3 - Return an impossibility instead of hiding retained information

A device receives one bit x, either 0 or 1. Complete erasure in this formal task means that, afterward, its entire accessible state is the same s for both inputs; there is no external record or later input revealing x. A deterministic operation g must then recover the original bit for either input.

For the input 0, recovery requires g(s)=0. For the input 1, it requires g(s)=1. The same operation on the same state cannot satisfy both. The required erasure and universal recovery are incompatible under the supplied model.

An external copy or a different final state would allow other constructions, but each changes the complete-erasure condition. Renaming an external copy as a pointer preserves information rather than meeting that condition. Returning a default value changes the recovery requirement. Neither is a solution to the original task.

The result can end the construction search under these premises. If the work instead permits a retained distinction, develop that changed question. A later physical implementation also has a physical model and its own scope; the argument here establishes the finite information constraint stated above.

### B.5.QD.CF:6 - Bias-Annotation

The familiar means can dominate the description of a need. Recovering the result it supplies helps make a replacement thinkable. Conversely, a wish for a harmonious answer can lead the practitioner to relax the condition that mattered. Returning to all retained requirements exposes that loss.

The easiest premise to remove may be the one with the strongest physical or practical basis. Diagnose its role without treating mathematical removability as permission to discard it.

### B.5.QD.CF:7 - Conformance Checklist

- The needed result and the scope of the incompatibility are recoverable.
- The inference distinguishes requirements, observations, modeling assumptions and proposed means where their different roles change the answer.
- A claimed necessity has its direction and basis; a proposed replacement supplies the result previously attributed to that means.
- A changed participant or condition corresponds to the intended situation, rather than merely changing a name.
- A proposed repair has grounds for the joint result required of the same arrangement, including relevant conditions outside the diagnosed conflict.
- A compatible account, conditional construction, obtained result and authorized requirement change retain their different meanings.
- A sufficient answer or impossibility can complete the question it settles. Any separate result owed, or decision to revise it, remains identifiable.

### B.5.QD.CF:8 - Common Anti-Patterns and How to Avoid Them

| Failure invited by conflict repair | Better move |
| --- | --- |
| “This way has always worked, so the result requires it.” | Recover what the way supplies and ask whether another operation supplies that contribution. |
| A solver returns a solution after a hard requirement is removed. | State the changed requirement and return to the original need; the witness answers the relaxed problem. |
| Two names are introduced for one quantity in one condition. | Establish the distinction or retain the incompatibility, as in :5.1. |
| The small conflicting set is repaired while another affected requirement is ignored. | Reapply the retained requirements; inspect the transition time or lost information that the change can affect. |
| A consistent description is presented as an implemented repair. | State the operation and support needed to obtain the result. |
| Every conflict is promised a solution that preserves every demand. | Return the supported limit or requirement-change question when no warranted repair exists. |

### B.5.QD.CF:9 - Consequences

The method can turn a conflict into a more useful construction question while preserving the purpose of the work. It also makes an impossibility usable: contributors can stop an unproductive search or decide which demand is open to change.

Recovering premises and returning a proposal to the full need costs effort. Concentrating on the inference that changes the next action keeps this effort bounded. Some conflicts remain unresolved because the replacement operation, relevant knowledge or authority is unavailable.

### B.5.QD.CF:10 - Architectural Rationale

An incompatibility is relational: it depends on statements used together. That is why inspecting one requirement in isolation often misses the constructive opening. Separating a needed outcome from an assumed necessary means exposes a question about how else the outcome could be obtained.

The return to the original need prevents successful reformulation from becoming accidental goal substitution. A conditional construction, an achieved result and an impossibility make different contributions to the encompassing work. Keeping those contributions distinct allows division of work between people and AI.

Conflict-driven reformulation is a constituent of question development with its own recurring difficulty and operation. B.5.QD supplies the broader development of a question from either failure or success. This pattern unfolds the move from conflicting premises to an alternative construction or a useful limit, leaving subject construction and validation with their methods.

### B.5.QD.CF:11 - SoTA-Echoing

For the question **“How can incompatible demands reveal an alternative means?”**, **adapt** the Theory of Constraints move from a required outcome to its assumed necessary means. Against choosing a side before examining that necessity, the selected method asks for a replacement that supplies the retained outcome. Sections :4.2–:4.4 and :5.2 carry this difference. Goldratt's [Letter #5](https://www.toc-goldratt.com/index.php?cont=787) gives the original method argument; the [ProConCloud account](https://www.goldrattresearchlabs.com/proconcloud-method) includes conditional and alternative changes. They are method proposals, not independent evidence of this pattern's effectiveness.

**Reject** a guarantee of preserving every demand and a mandatory experiment for every case. The selected return to retained requirements can cost more than choosing a side, but is warranted when another construction could change that choice. Reopen this comparison if a stronger method finds such constructions with less burden or reveals a missing class of consequential assumptions.

For **“What does a diagnosed formal conflict establish?”**, **adopt** the distinction between an inconsistent subset and a correction subset from Gamba, Bogaerts and Guns, [*Efficiently Explaining CSPs with Unsatisfiable Subset Optimization*](https://arxiv.org/html/2303.11712v2), Definitions 1–3. Against treating a returned correction as the practical repair, :4.2 and :4.4 preserve its narrower meaning: removing those constraints permits consistency in that formal problem. **Adapt** the distinction to optional diagnosis here; subset minimality and optimization are required only when their extra result matters.

The source's algorithms concern constraint problems, and their performance does not transfer to arbitrary disagreements. Reopen when a different constraint semantics changes what the diagnostic result means or a cheaper explanation suffices.

For the fewest releases in §4.3, adapt [Chandrasekaran, Karp, Moreno-Centeno and Vempala, *Algorithms for Implicit Hitting Set Problems*, §2](https://arxiv.org/pdf/1102.1472#page=6). Each conflict gives a set of ties. The feasibility test either supplies a construction or identifies a set the proposed releases missed. This lets the designer start before enumerating all conflicts. A method for finding a small inconsistent explanation answers a different question. Here the size to minimize is the number of ties released across conflicts. A different cost for each change calls for a different comparison.

For **“How should attempted construction change the problem?”**, **adapt** the problem–solution co-evolution account in Parsons and Shukla, [*Beyond Problem Solving: Framing and Problem–Solution Co-Evolution in Data Visualization Design*](https://arxiv.org/html/2508.07058v1), §§4–5 and 6.4. Against fixing the problem once and testing only proposed solutions, :4.3–:4.5 return a failed construction to the consequential premise and then to the original need.

Their study of eleven selected experts supplies practice-specific observations, not a universal creative mechanism or a test of this method. The extra return is useful when the attempted construction changes the question; an adequate existing formulation needs no such work. Reopen when evidence or another practice reveals that the return loses a needed distinction or obstructs a better continuation.

### B.5.QD.CF:12 - Relations

- **B.5.QD** develops a useful question from a result or construction; this pattern specializes the conflict-to-question contribution.
- **B.5.RA** recovers the argument; **B.5.RR** revises the reasoning affected by a premise change. **B.5.TC** compares accounts whose meanings or conditions may differ.
- **B.5.FM** constructs a distinction and its relations. **C.39** develops a way to obtain the needed result; **C.40.CD** develops that way and the problem together.
- **B.1.5** supplies the Method-parthood relation when this reasoning contributes to an encompassing method while its constituent operations are enacted.
- **C.11.DUA** helps decide whether further information work can change a useful continuation enough to warrant its burden. **A.15.9** helps obtain a needed contribution from another practice.

### B.5.QD.CF:End
