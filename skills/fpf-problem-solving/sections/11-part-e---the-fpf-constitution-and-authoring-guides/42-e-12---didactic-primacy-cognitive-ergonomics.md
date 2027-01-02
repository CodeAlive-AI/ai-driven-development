## E.12 - Didactic Primacy & Cognitive Ergonomics

> **Status:** Stable

### E.12:1 - **Problem Frame**

Use this pattern in either of two working situations:

- **An assurance claim has no clear practical benefit.** An author or reviewer can see the proof or assurance level but cannot say what it helps the intended user understand or decide. Apply the Rationale Mandate in §4.2: explain that benefit in ordinary language, or leave the claimed benefit unexplained pending a substantive answer. The assurance-level judgement retains its own B.3.3 profile.
- **A reader gets stuck, completes a different task fluently, or encounters a costly demand.** Compare the work the intended recipient brought with the task and help available in the passage. Use §4.3 to locate the lost choice, missing support or unnecessary demand and test a repair against the original use.

The first route asks why formal assurance helps. The second investigates the work a passage actually elicits, including a different choice made smoothly. A missing subject prerequisite or unsuitable assignment may call for a different intervention from a repair to the explanation.

### E.12:2 - **Problem**

Giving theoretical purity or formal completeness priority over cognitive ergonomics exposes the framework to two serious failures:

1.  **Goodhart's Law:** When a measure, such as an `AssuranceLevel` within a declared `B.3.3` profile, becomes the primary target, it can cease to indicate the understanding sought. Teams may optimize for the metric and produce assurance-bearing epistemes or publications that satisfy the visible criteria but remain conceptually shallow or pragmatically useless.
2.  **Cognitive Overload & Rejection:** The framework becomes so dense, jargon-laden, and procedurally complex that its users burn out or switch to simpler, less rigorous methods. Certification procedures can consume effort without helping users understand or decide the matter at hand.

### E.12:3 - **Forces**

| Force | Tension |
| :--- | :--- |
| **Formal Rigor vs. Human Usability** | How can a system remain formally sound and cognitively accessible? |
| **Intrinsic Complexity vs. Incidental Complexity**| How to distinguish the necessary cognitive load inherent in solving a difficult problem from the unnecessary friction imposed by a poorly designed framework. |
| **Means vs. Ends** | How can producing high-quality epistemes or publications always serve the goal of enhancing an agent's cognitive capabilities? |

### E.12:4 - **Solution**

FPF makes **Didactic Primacy (Pillar P-2)** an architectural principle. The Rationale Mandate connects formal assurance to its cognitive benefit; the Human-Factor Loop investigates a concrete obstruction or doubtful demand.

#### E.12:4.1 - The Principle of Didactic Primacy

The primary purpose of the FPF is to enhance the cognitive capabilities (qualified holder ability under A.2.2) of a reasoning system, team, organization, or other acting holon in service of its objectives.

**What should become easier?** Consulting a rule, learning to choose it and using it later without help can call for different explanations. Compare the assistance each requires (§4.3). Any architectural decision that increases formal rigour at the cost of clarity or usability must explicitly justify the gain in reasoning that warrants this cost. A checked bound can let an experienced engineer rule out an infeasible operating mode today. That decision with the proof available can be the entire benefit of the work. To claim that the engineer has acquired a lasting ability, compare relevant performances over time with the aids available on the intended job.

#### E.12:4.2 - Mechanism 1: The Rationale Mandate

Every key assurance episteme or publication, such as an assurance case or proof publication, **MUST** contain a human-readable **`rationale`** component. Use B.3:4.2 to develop and inspect the assurance case's argument for the stated use; the rationale explains its practical and cognitive benefit.

*   **Nature:** The `rationale` is a narrative explanation of the cognitive benefit.
*   **Content:** It **MUST** answer: *"How does this level of formal assurance help the agent understand the problem better or make a more reliable decision?"*
*   **Purpose:** The author explains what the formal assurance helps the user understand or decide. An empty or perfunctory rationale indicates that the assurance work may be an exercise in formalism for its own sake.

Name the question or decision the assurance helps with. Trace the argument back to assumptions the user can check or state as conditions for this job. Set aside the support whose value is in question. What can the user still justify by other means? Show what becomes possible or more reliable with this support, even when the eventual choice stays the same. To claim that the work now takes less effort, compare the work required at comparable correctness, including preparation or help that the job calls for.

> **The "So What?" Test for Managers**
>
> When your team presents a complex, formally checked episteme or publication, ask them to explain its benefit in the `rationale`. Ask what you could justify without that support and what the argument now lets you establish under the conditions of your work (§4.2). That may change a product, investment or risk decision, or give firmer grounds for the same decision. If the answer is not clear in the `rationale`, the formal work's claimed practical benefit remains unexplained.
>
> Use this question to keep the team's formal work focused on the value it is meant to create. Any assurance-level claim needs its own applicable `B.3.3` profile and result.

#### E.12:4.3 - Mechanism 2: The Human-Factor Loop (HF-Loop)

Use this inquiry when the working result gives reason to examine what a passage or workflow asks of its intended reader. Difficulty can be visible as delay, an unsuccessful attempt, excessive work or a fluent answer to a different question. A workload report or a smooth performance can justify looking closer. Establish what the reader was actually doing before attributing a cause.

1. **Recover the working question.** Read the recipient's commission beside the task they actually received. Identify who had to decide or explain what, which objects and conditions mattered, and which choices the instructions or ordinary help already supplied. Follow the difference to its consequence for the intended work. If the author used a model, work back from a claim or choice the reader must justify. What distinction in the work could change it or its grounds? Follow that feature through the modelling assumptions and the author’s explanation. Check related features together where the conclusion depends on their combination. Read that explanation back, using only what readers can identify, measure or do in their own situation. Compare each step with the intended method. Where the original derivation is unknown, distinguish a possible interpretation from what the source establishes.

   Preserve the relevant assurance and control conditions. If the suspected demand cannot change a worthwhile result, C.11.DUA can justify stopping the inquiry at that limit.
2. **Separate what the passage provides from what someone did.** Derive the step from the passage, the task inputs and the assumed preparation and help. Trace each premise to one of these sources. If two readings still fit, follow both to the first difference that matters. For an actual difficulty, inspect the initial attempt before explaining. Retain evidence of what the reader understood and did with the support then available. Include a successful answer to a different task when it helps locate the change of question.

   Distinguish an implicit condition, a missing stated prerequisite and an unavoidable subject question.

   Choose the inquirer for this question; profession, competence, assignment and amendment authority remain distinct.
3. **Compare an alternative for the original use.** Look for an operation the reader already uses on this material. What does it let the reader establish or change? Try to reach the required inference through that operation (EXD.3 §4.1.1). For a mathematical explanation try expressing the same model in the reader’s words. With those words and that model, can the reader work backwards from the conditions for a solution to a way of devising one (C.47 §4.3)? If the model omits a distinction the procedure requires, find out how the practitioner can establish it. For an unfamiliar operation, compare teaching it with reaching the same result by familiar means. Teach how and when to use any new operation the reader needs. Make a hidden condition explicit, remove an unnecessary demand or restore a choice the reader was commissioned to make. What could the recipient conclude or do on the earlier grounds? Which of those choices can the new grounds rule out, and which new choices do they justify? Distinguish a change to the wording or help from a change to the work assigned.

   Keep the commissioned task, ordinary prerequisites and assurance requirements constant when comparing expressions. If the previous assignment asked for a different result, record that difference and judge the repaired assignment against the original commission. Use F.19 on the connected passage. For a shorter entry, show how to find, justify and adapt the result from the same starting material and preparation. Try a choice the original precluded. Could the shorter entry now justify it? Count the work of retrieving a missing explanation. To establish independent use after instruction, look first for evidence of a later attempt with the aids the work permits. Leave the choice of method open when selecting it is part of the claim.

   Evaluate the attainable inquiry's burden under C.11.DUA.
4. **Qualify the evidence.** An expert can check the derivation against the public text. Identify any step supplied by the expert. An account of what the reader actually recovered requires evidence from that reading. Before declaring an ability essential, rule out other permitted ways to do the work without it.

   Preserve the first attempt and the support available to the reader at the time. Unaided recognition requires an unaided first attempt. For use with ordinary help, examine evidence of what the reader did with that help. Seek a new observation when required or when existing evidence leaves a consequential question about performance that the observation could settle. A repeat after the reviewer's explanation shows performance under the changed conditions.

   Psychometric or causal conclusions require their own selected domain methods and data.
5. **Stop with the supported result.** Return a justified wording/content repair, no change, or the exact evidence limit and any worthwhile next question.

   The inquiry proposes; the applicable content/amendment authority decides. Use E.9 for a substantive FPF decision and its lighter wording route for ordinary editorial repair. Neither a role title nor a DRR implements or authorizes an amendment by itself.

#### E.12:4.4 - A result-reuse passage examined at equal conditions

Here the commission is to answer the same question from the available grounds. E.11.PUR §4.2.1 asks whether the earlier result still answers it, using the direct result pattern to compare its EntityOfConcern/edition, question/use, source/dependency conditions and qualification/currentness boundary.

E.11.PUR says “Where they still match, cite and use that contribution.” It preserves the required A.10 reliance and G.11 currentness checks, and reopens the affected question when a condition changes.

Compare that wording with “Where its subject and edition, question and use, source and dependency conditions, qualification and currentness still match, cite and use that contribution.” Keep the same preceding list and subsequent rules. Both instructions require reuse on the stated condition. Read “Reuse is permitted only where they match” as a restriction. It excludes reuse on a mismatch. It leaves open whether to reuse on a match. The original instruction requires reuse on a match.

An expert can recover all four comparison duties from the preceding list. A separately commissioned independent performance would still be due even if the earlier answer sufficed for this question. No reader observation or workload measurement is asserted by this example.

If an actual initial attempt instead misses the reuse condition, retain that response and examine whether the explicit alternative repairs that miss.

If the reader lacks an expressly required subject prerequisite, or the difficult step is deciding whether the source remains applicable, making the sentence shorter does not justify deleting that condition.

A second attempt after explaining the list can support only a qualified assisted-reading result. Stop at the demonstrated repair, no-change result or exact limit of that comparison.

### E.12:5 - **Conformance Checklist**

*   **CC-E12.1 (Rationale Mandate):** Every key assurance episteme or publication, including an assurance case or proof publication, **MUST** contain a non-empty, human-readable `rationale` that satisfies the "So What?" test. Any `AssuranceLevel` claim separately cites its applicable `B.3.3` profile and shows that the target meets that profile's criteria.
*   **CC-E12.2 (Bounded inquiry trigger):** Examine a consequential mismatch between the commissioned work and the work the passage elicits, an obstruction or a doubtful work demand. Recover the task, passage, prerequisites and assurance the use requires.
*   **CC-E12.3 (Inquiry and stop):** Apply §4.3 at a burden warranted by C.11.DUA. Give the grounds for the comparison under the assumed preparation and ordinary help. For claims about the reader’s work, preserve evidence from before the reviewer’s explanation and identify the help available then. Compare the candidate with the commissioned task and its intended conditions. State the repair, the grounds for retaining the passage or what the evidence leaves open. A reader's success supports conclusions about the work that reader actually did.
*   **CC-E12.4 (Didactic Primacy in DRRs).** A DRR proposing a normative pattern change **MUST** explain the effect on comprehension and use in the decision. Cite supporting detail precisely under E.9.

### E.12:6 - **Common Anti-Patterns and How to Avoid Them**

| Anti-Pattern | What a Manager May Observe | How to Respond |
| :--- | :--- | :--- |
| **The "Ivory Tower" Framework** | The FPF specification becomes an elegant account of abstract logic that practicing engineers cannot use. | Ask where the engineer first needs an unfamiliar way of reasoning. Can they justify the required conclusion with an operation they know ([EXD.3 §4.1.1](../../dpfs/exd/11-exd-3---coordinate-the-expression-of-an-explanation.md#exd3411---choose-how-the-reader-can-reason-before-writing))? Check which assumptions and choices that operation preserves. Teach any missing step. Investigate a reported obstacle under §4.3. Authority to review leaves any amendment subject to the applicable editorial or content decision. |
| **The "Meaningless Rationale"** | The `rationale` field is filled with boilerplate text like "To increase assurance," without a connection to the problem. | The "So What?" test asks the author to explain the cognitive or practical benefit claimed for the formal work. A perfunctory `rationale` fails this pattern's rationale requirement; assess any assurance-level claim separately against its applicable `B.3.3` profile. |
| **Glorifying Complexity** | Teams prize the most complex, hard-to-understand models regardless of their usefulness. | The core principle of **Cognitive Elegance (P-1)** and the mechanisms in this pattern give teams a standing reason to favor simplicity and clarity. Inspect the specific obstruction and compare a meaning-preserving alternative; retain necessary subject complexity and independently justified controls. |

### E.12:7 - **Consequences**

| Benefits | Trade-offs / Mitigations |
| :--- | :--- |
| **Supports FPF's Core Mission:** The Rationale Mandate and HF-Loop give authors and reviewers ways to challenge formalism that does not help users reason. | **Introduces "Softer" Concepts:** Cognitive load and rationale quality are less quantifiable than formal proofs. *Mitigation:* choose a method appropriate to the actual inquiry and report only what its observations/comparison support; the HF-Loop label supplies no psychometric or causal result. |
| **Makes inquiry responsibility explicit:** Name the reader's question, a competent reviewer and the applicable amendment authority separately. Naming a profession as an example grants no formal decision-making authority. | - |
| **Supports Early Correction:** An HF-Loop review can identify excessive complexity and propose corrections before users become frustrated and abandon the framework. | - |
| **Supports bounded correction:** Inquiry can yield a repair, no change or a precise evidence limit. | A reading comparison costs reader time; allow for it when a reading comparison is required. For an optional comparison, ask what it could improve in the receiving work. |

### E.12:8 - **Rationale**

The `Rationale Mandate` connects formal assurance to its cognitive purpose. The Human-Factor inquiry examines a consequential difference in the reader's work, including apparent success on an easier assignment. Its result may justify a repair, retention or further inquiry.

A purely conceptual workload warning would leave the reader without a next action; a stronger psychometric or causal method would require separately justified observations and design.

The bounded inquiry supplies an attainable examination and honest stop. It complements formal rigor with the Rationale Mandate and preserves independently justified controls. Together they connect formal assurance with what practitioners need to understand or decide for their work.

#### E.12:8.1 - SoTA-Echoing — investigate the obstruction before prescribing simplification

**Practice question.** Does a reader's missed condition justify rewriting the passage, supplying a stated prerequisite, or retaining a necessary difficulty? The selected line examines one task and the initial attempt, compares a meaning-preserving alternative at the same prerequisites and control conditions, and stops with the supported result.

An expert can trace what the passage and the stated preparation allow. A missing premise can be decisive if every available way to reach the answer depends on it. A heuristic review can also suggest where to look for a difficulty. To establish what someone actually recovered, examine evidence from their work.

The [GOV.UK Service Manual's moderated usability-testing guidance](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) supplies the task-observation line: use believable tasks and neutral instructions that do not reveal the route to completion. **Adapt** that discipline to §4.3 steps 1–2 and 4: preserve the public passage, task inputs and initial attempt before explaining.

Its domain is service/interface research; it supplies neither a psychometric workload scale nor evidence that HF-Loop improves reasoning in every framework domain.

[Moran and Gordon's heuristic-evaluation method, 2023](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/) supplies the expert-review alternative and its stated limit. It scopes review to tasks and acknowledges that a heuristic violation need not be a defect in context.

**Adopt** that economical inquiry where expert recovery settles the wording question, including a justified no-change result. **Reject** promoting that judgment to observed reader success.

Resolve competing readings first from the words, the governing rule and the permitted inputs. If both readings remain possible and only one serves, restore the missing distinction. Use F.19 to examine actual reading when what readers did remains at issue and could change the repair or when a response is required in its own right.

In §4.4 the preceding list already supplies the conditions for reuse. With the list in view both versions supply the same grounds. For an excerpt, check whether the comparison duties remain available before the choice. To claim the repetition helps readers notice them, compare evidence of what they noticed under comparable conditions.

If a reader misses one duty, first check whether the passage identifies what must match. Where it does, use evidence about the reader’s preparation and attempt before attributing the miss to missing knowledge or to the wording.

At the same passage and task scope, expert review saves participant time; actual reading costs more but adds evidence the expert cannot supply.

Holding assurance fixed prevents an apparent improvement obtained merely by deleting the reuse condition. After an explanation, a successful second attempt remains assisted and familiar.

This comparison governs §4.3's initial-attempt, equal-condition, evidence-qualification and stopping steps, and §4.4's no-change/observed-miss branches. It selects evidence appropriate to the claim instead of a universal reader-test requirement.

Reopen the affected finding if an unassisted attempt exposes a premise the expert supplied or challenges a prediction about readers, the task or prerequisites change, or a proposed method can answer the same consequential question at lower justified cost.

Broader causal, psychometric or population-wide effectiveness claims require separately selected methods and data.

### E.12:9 - **Relations**

*   **Implements:** Pillar `P-2 Didactic Primacy`.
*   **Uses:** F.19 for connected meaning-preserving reading and evidence qualification; C.11.DUA for the value and full burden of demanded work or further inquiry.
*   **Complements:** `E.13 Pragmatic Utility and Proxy-to-Value Alignment` keeps visible measures, scores, review results, and release cues tied to intended value; this pattern focuses on the cognitive and working-reader usability of the framework.
*   **Coordinates with:** `E.9` for the bounded content decisions that proposed HF-Loop improvements require. The DRR records the selected answer and rationale; the resulting pattern change carries the implementation. Ordinary editorial repair follows the lighter method identified by `E.9`.

### E.12:End
