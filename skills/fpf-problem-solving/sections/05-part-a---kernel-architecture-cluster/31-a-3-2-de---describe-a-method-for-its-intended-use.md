## A.3.2.DE - Describe a Method for Its Intended Use

> **Type:** Method pattern
> **Status:** Stable

### A.3.2.DE:0 - Use This When

Use this pattern when a reader or a system that uses the description needs usable claims about an identified Method or a candidate account of a proposed way of working. The receiving use may concern planning, enactment, comparison, review, revision, publication or teaching; retain the claims' status. Start from one named use: who needs to do or decide what, which Method claims that use consumes, and what can remain outside the edition.

A short use-coverage account names the Method or candidate account, the receiving use, the claims needed now, any deliberate omissions and the stop. That can answer a request to plan the description. When the description itself is due, develop the claims and connections its recipient needs to act or decide. A dispatch service can use the stated conditions to select an operation. An operator learning the same Method may also need an explanation of how to recognize those conditions.

Do not use this pattern merely to publish, diagram, approve, schedule, or record Work. A `U.MethodDescription` is an episteme whose `EntityOfConcern` is one Method already admitted under `A.3.1` and which makes at least one substantive claim about that way of doing; its representations, carriers, and dated enactments remain separate objects. Planning and approval have their own claim conditions; the same episteme may also meet A.15.2 as a `U.WorkPlan`. If the proposed whole is still a candidate account, improve that account without classifying it as a `U.MethodDescription` for the whole.

#### A.3.2.DE:0.1 - Working Distinctions

| Item | Working meaning here | Boundary |
| --- | --- | --- |
| admitted Method | One reusable way of doing whose identity has been established under `A.3.1`. | A shared title, coherent document, WorkPlan, or successful occurrence does not establish it. |
| `U.MethodDescription` | One C.2.1 episteme with at least one substantive claim about that Method as a way of doing. | Membership is not a completeness, approval, currentness, publication, or effectiveness result. |
| candidate account | Claims about a possible Method whose identity or obtaining relations remain unresolved. | It can be improved and used prospectively without being renamed a MethodDescription. |
| named use | A particular planning, enactment, comparison, audit, revision, publication, or teaching need with a receiver and stop. | A generic wish to “document the method” is not yet a use boundary. |
| use-coverage account | A C.2.1 account that states which Method claims an edition exposes for each named use and which it omits. | It does not prove that the claims are true enough for the use or that anyone used them. |
| representation and publication | A representation under `A.6.3.RT`/`A.6.3.RT.OE`, an `E.24.PUB` form or publication occurrence, and a carrier through which claims may be expressed or made available; `C.29` applies when a mathematical lens is used or remains to be chosen. | Form and availability do not decide MethodDescription membership. |

### A.3.2.DE:1 - Problem Frame

A working group often has too much material rather than too little: procedures, diagrams, code, examples, approval notes, logs, training slides, and tacit explanations. Different users need different portions. A planner needs applicability, preconditions, parameters, bounds, and stops; a performer needs the actionable claims for the current situation; a reviewer may need provenance, changed claims, and declared evidence limits.

Without a use boundary, authors either copy everything into one manual or reduce the Method to one convenient representation. Both moves hide whether the episteme describes an admitted Method and whether its claims are sufficient for the receiving use.

### A.3.2.DE:2 - Problem

A document can look complete while saying little about the way of doing. Conversely, a small claim set can be a valid MethodDescription yet be unsafe for a consequential enactment use. Teams also copy calendars, assignees, tool states, observed results, and approval decisions into the description as if adjacency turned them into Method semantics.

The result is difficult to reuse and difficult to challenge. Adjacency alone cannot tell readers which claims belong to the Method, which belong to one Work occurrence, which are evidence or policy, and which omissions require a return.

### A.3.2.DE:3 - Forces

| Force | Tension |
| --- | --- |
| Use fitness | Each receiving use needs enough claims, while one universal description becomes expensive and opaque. |
| Stable subject | Several editions and forms may describe the same Method, while a candidate or changed Method must not inherit that identity by typography. |
| Practical brevity | The edition should contain what its receiving use needs, while hidden preconditions or stops can make it misleading. |
| Representation plurality | Text, code, diagrams, tables, and formal models may all help, while none determines MethodDescription membership. |
| Evidence limits | Claims may cite evidence and source limits, while the description must not become the evidence or assurance result. |
| Revision | A use may require a new edition, while editing a description does not by itself change the Method. |

### A.3.2.DE:4 - Solution

A.3.2 distinguishes description membership from adequacy for use. C.39:4.3–4.5 supplies construction of a missing action or join. Here the author develops the explanation for the declared reader: recover the operations, reasons, conditions and changed case that the reader must be able to follow, retaining an unresolved candidate as such.

Author claims for named uses while preserving the described Method's identity or the account's candidate status. Return gaps instead of filling them with neighboring objects.

#### A.3.2.DE:4.1 - Pattern-Use Unfolding

1. **Name the receiving use.** State the reader or consuming system, the action or decision, the situation and qualification window, and the stop. Define completeness by the claims the receiving use needs, including their connections.
2. **Establish the subject branch.** Name the admitted `U.Method` and the effective reference scheme for the description, including the rules that resolve its Method designation. If admission is absent, keep the subject as a candidate account and author only improved candidate content.
3. **Select the needed Method claims.** Follow the task to what the performer acts on and what they should achieve. Try a different way to get the same final result (A.3.1 §4.1). Check whether that alternative omits a prescribed operation, does something forbidden, interrupts a service or exceeds a limit. Say when each rule or limit applies. Include what the reader needs about the participants and their roles in the work, applicability, starting conditions, limits, parameters, variation, internal composition, evaluation conditions and stops. For enactment or learning, recover the operations the performer must carry out and where their inputs come from.
4. **Separate neighboring claims.** Keep planned assignments and dates in a `U.WorkPlan`; actual performers, temporal extent, participation, and results with dated `U.Work`; operation declarations with `A.6.1`; evidence reliance with `A.10`; capability with `A.2.2`; approval, permission, and authority with the patterns that define those claims. Cite them when the use depends on them without absorbing them into Method semantics.
5. **Write the explanation or instruction.** For enactment or learning, connect each action to its inputs, operation, result and conditions for continuing or stopping. Trace each needed step back to what the performer can already do or infer and the help available in time. Teach the intervening steps. Where know-how is missing, name the gap. A heading alone gives no grounds for adding an operation. Explain why a connection or ordering matters where the reader needs that reason to apply or adapt the Method.

   To explain a formula or diagram, start with what the reader must find out or decide. Match its terms to things, observations, rules or choices in the work. Explain why their combination answers the question. Hold fixed what the representation shows and what else the reader can use. Could the required conclusion, its grounds or the available choices still differ? Trace the first difference that matters back to an observation, calculation or feature the representation must retain. Show how to recover it or state the limit. For a balance, fix the boundary and period. Identify each increase and decrease, including internal gains and losses, and count each once. The same discrepancy can have different causes (§5.3).

   For a Method that depends on professional judgment, explain which observations bear on the decision, how they change the proposed action, and which unresolved conflict needs another contribution or a stop. Retain alternatives and dependencies. If you choose one order for independent actions, show where the Method allows other orders (§4.1.1). In the admitted-Method branch, identify the episteme by its claim content, Method as `EntityOfConcern`, and effective scheme. In the candidate branch, retain the account's proposed content and unresolved Method-identification conditions. State which claims were added, retained, narrowed, or removed when another edition is being revised.
6. **Record use coverage and omissions.** For each named use, list the claims exposed, claims deliberately omitted, unresolved claims, and the return condition. Apply all omissions together. Work back from each decision to the information and operations it needs. Derive a way to decide in time from what remains accessible (§4.1.1). If one route fails, check for another before restoring omitted material.
7. **Choose expression and publication separately.** While recovering a Method, try a provisional expression when it helps reveal a missing action or dependency. A timeline can expose an ordering on which the result might depend. Establish from the Method or its intended result whether that order matters, and revise the account or the expression accordingly (A.6.3.RT.OE:4.1.1). When the Method claims and their limits are clear enough for the receiving use, settle how the description will express them, including any mathematical lens the reader needs. For release, use the specified publication form and carrier or choose them where the commission leaves that decision open. For one representation-use action, use C.37 or its direct governing pattern. When different named Method-related actions require complementary governed representations of the current MethodDescription or candidate account, C.37.MP returns a complete Method representation profile: one complete C.37 claim group per action, together with cross-use correspondences, conflicting omissions, edition relations, decisions to keep representations separate, and conditions that require reconsidering several selections. Use the FPF pattern governing any other represented entity.
8. **Check what the description teaches.** For an instruction to apply a supplied rule, work from its stated inputs to the receiving result or stop. When the reader must design the rule, choose its scope or select the evidence, start with the original commission, available material and normal assistance. Develop the explanation of how to make that choice from the recipient’s use. Set aside any heading, completed form or example that has already made it. Show how to reach and justify a choice over the range taught without assuming the skill being taught. Where two readings fit, check whether one permits an answer or rules out a choice contrary to the Method. Restore the missing grounds. For a decision about what the learner can do now, identify their own action under the assistance available for the proposed work. An earlier comparable independent choice may already warrant assigning the next task. If a new observation is due or could resolve a material question at acceptable cost, use a fresh job. Give the explanation when testing its application. For independent recognition, look before a hint supplies the choice. Ask about the grounds and what would change the choice only after the attempt. To judge a change in capability, compare earlier and later work with the choices, conditions and help in each. To attribute that change to instruction, establish what contribution the instruction made compared with what ordinary practice or other influences would have produced (A.3.1.MR:4.2).

##### A.3.2.DE:4.1.1 - From a rule to instructions and back

**What must the performer be able to choose?** A rule can say which combinations are admissible. Does the performer need to find one, offer all of them or use a selection supplied by someone else? If someone else has already made the selection, say what the performer receives and when to ask for a new selection.

**Write the instruction.** Find the choices that depend on one another. Which values must be the same throughout? Which can vary with the case? At each commitment, establish what the performer will already know. Which cases will still look alike? For a guarantee, try one response for all cases the performer cannot distinguish in time. Use that response wherever the same decision arises on the same information. Carry each possible outcome forward, including what it lets the next performer learn. Group the remaining cases afresh for that performer, even when an earlier one could tell them apart (B.1.5.RS §4.3). Test the choices together. If you change an earlier response, work out the possible outcomes and information again. To leave someone a choice later, try each option they must still have from that same preparation ([A.3.1 §4.8](21-a-3-1---u-method-reusable-way-of-doing-with-explicit-applica.md#a3148---method-relations-composition-and-work-enactment)).

**How can you find the combinations?** Try a choice. Trace its effects to see whether it could still comply with every rule of the Method and produce the intended results. Rule it out if it cannot. See where this leaves only one option. Substitute a forced choice wherever it occurs and follow its consequences. Prune a branch only where you can show no admissible completion remains. Leave unresolved alternatives for the search. Check that the performer can make the remaining tests with the means and time available.

For a tractable finite remainder, try one choice at a time. Test each completion. On failure return to the last choice with an untried option and try it, rebuilding the later choices. Stop at the first success if one will do. To recover all solutions, save each success and backtrack as after a failure. Once no choice remains to revisit, every combination has passed, failed or been ruled out. Distinguish search order from the order in which work must be done (A.3.2 §4.7).

**Read the instruction back as a rule.** Where it specifies a value, vary it. Which other choices could you adjust to make the combination work? What would still prevent it? Look for a rule that specifies the value directly. Could the rules and intended result together force it even with the other choices open? Check also whether earlier choices forced it or the author preferred it among several options. Where could two such explanations justify the same instruction today and call for different instructions after a change? Recover the deciding condition from the source while it is available. If you cannot tell which explanation applies, keep the alternatives open. For a revision, show the next developer what depends on that condition and how to recognize when it ceases to hold (A.3.1 §4.5.1).

**Check who made the selection.** Compare the cases that called for a decision with those that reached the performer. Include occasions when the instructions or the service supplying the inputs left no choice to make. To investigate who first saw a reason to revise the procedure, recover what each participant knew and did before receiving a hint. Even an earlier note to oneself can supply the choice (A.3.1.MR §4.2.1).

#### A.3.2.DE:4.2 - Record the Result

| Result position | Required content |
| --- | --- |
| subject | Admitted Method and identity basis, or candidate account and unresolved admission condition. |
| named use | Receiver, action or decision, situation, qualification window, and stop. |
| claim set | Method-side claims included in this edition and their effective scheme; the connected operations, inputs, results and conditions when the use requires an actionable instruction. |
| use coverage | Needed claims, exposed claims, deliberate omissions, gaps, and return condition for each use. |
| neighboring objects | Any WorkPlan, Work, representation, operation declaration, evidence path, capability, permission, authority, publication, or carrier relied on, each kept under its own kind. |
| edition disposition | MethodDescription edition, improved candidate-account content, or lower stop with the decisive missing condition. |

These positions can be stated in prose or in an existing description account; they do not require a separate row or form.

#### A.3.2.DE:4.3 - What Changes in Practice

Authors stop treating “the method document” as one undifferentiated object. They can issue a small edition for one use, explain why it is enough, and name the gap when it is not. Readers can distinguish a claim about a reusable way of doing from a plan, an observed occurrence, a tool presentation, or an approval fact.

### A.3.2.DE:5 - Archetypal Grounding

#### A.3.2.DE:5.1 - Stop at the Candidate Whole

`C-EC-Release-v2` is a prospective account of a possible release-coordination whole. It proposes waiting for signed supplier evidence before software integration, or integrating from a versioned provisional edition and reconciling it with signed evidence before safety closure. It also specifies recovery when signed evidence is missing at the agreed checkpoint after early integration, who may decide, what must stay confidential, how long rollback must remain possible and when to stop. The Method identity of this proposed whole remains unresolved; `B.1.5.CM:5` gives the full case.

Improve the claims required for selection or trial planning and retain the unresolved Method-identification condition. The result remains a candidate account.

#### A.3.2.DE:5.2 - A Bounded Description of an Admitted Constituent Method

For the admitted constituent `M-HW-Verify`, suppose the named use is preparing safety-verification Work for one EC-417 release. A description edition can state the applicable safety-relevant change family, the distinction between provisional and signed evidence, the comparison and affected-verification actions, the requirement for signed evidence before safety closure, confidentiality conditions, and the mismatch or stale-edition stop. The use-coverage account says that it exposes those Method claims but omits dates, assignees, actual evidence versions, actual verification results, and release authority decisions.

The planner may cite that edition when constructing a WorkPlan. Supply separate claims about the Work schedule, the assignment of `SafetyReviewer-17`, the required capability, closure authorization, and whether verification occurred whenever the plan or later Work relies on them.

#### A.3.2.DE:5.3 - Turn a reconciliation reminder into an instruction

In this constructed case, a stock-reconciliation Method has already been identified. Its working rule is available, but the draft for a new storekeeper says only: "Reconcile stock and investigate discrepancies." The reader can add and subtract counts; they still need to know which counts to compare and what the difference means.

The author recovers the rule's inputs and dependencies. For one item, unit and interval, an opening stock count plus receipts minus issues gives the expected closing count, provided the movement account includes every change once. A physical count at the closing boundary supplies a different input. Here the store records only receipts and issues. The author gives the following instructions.

1. Select the item, counting unit and interval. Obtain the opening count, receipts and issues for that same scope, and the physical count at its closing boundary. Resolve a missing movement class, unit conversion or mismatched boundary before treating the balance as complete.
2. Calculate expected closing stock as opening stock plus receipts minus issues. A receipt adds units to this stock and an issue takes them out. At a different store, first check how every gain or loss enters the records. A transfer between shelves in the same stock leaves the total unchanged. Subtract a recorded loss from breakage if it reduces the stock and has not already been counted as an issue.
3. Subtract expected stock from the physical count. Return the difference with the counts and scope used. A negative difference means fewer units were counted than the movement account predicts; it does not identify the cause.
4. If the counts disagree, report the discrepancy. Look for independent counts at the same times and for evidence of receipts, dispatches and other changes. Match entries to events and events to entries. Try correcting a suspected omission, duplicate, timing or counting error on paper. Recompute both the expected stock and the difference. Would the correction explain all or part of the difference? Check the events themselves and possible combinations of errors. Identify any checks that still need access or evidence. Report any remaining uncertainty. Do not change a source count merely to force agreement.

With opening stock 48, receipts 12, issues 17 and a closing physical count of 41, the expected count is 43 and the discrepancy is -2. If an unrecorded issue of two units would account for the difference, so would counting two units twice at opening. Check the dispatch and the opening count separately. The description now supplies an operation, its operands, their origins, the reason for their combination and a useful return. Its authoring result is the instruction, not evidence that a storekeeper performed it.

For any such interval, steps 1–3 supply the scope, operands, signs and meaning of the difference. With the stated arithmetic and comparable counts the storekeeper can therefore compute and report it. If two possible conversions from opening boxes to individual units would give different balances, the unit counts of receipts and issues alone cannot settle which balance to report. A comparison-only description could legitimately omit this enactment detail; this edition promises the storekeeper a way to perform the reconciliation. For design, start with the stock decision and available records. Find a change in what is stocked that would warrant a different decision. If the proposed comparison misses it, seek records that reveal it. In a design exercise leave that choice to the learner. Equal counts can conceal the replacement of one item by another. If the decision concerns which individual items are present, comparing their identities can settle it. If the commission specifies a movement balance, the design choices left open may concern the unit, interval and movements to include.

#### A.3.2.DE:5.4 - Explain the Basis of a Professional Judgment

A stakeholder map can keep the same boxes and labels while the way of constructing and using it changes. In this constructed case, an admitted contact-planning Method directs the facilitator to include whoever holds the approval or supply roles needed for a rollout. A proposed child account asks whether a new shift-handover routine covers the work of those who produce and use the handover information. A service producing a shift report can be a necessary source even when it has no authority to approve the rollout. Its author cannot explain that change merely by adding "be inclusive" to the old instruction.

The receiving use is a facilitator's preparation of a handover review. Available inputs are the proposed routine, the two-shift role roster, the information each role's holders supply or need, and the known limits of those accounts. The author writes the proposed instruction:

1. Take a job the next shift must start, resume or monitor. In thought follow it without the handover. At each choice or check, what could the operator still tell in time? Trace each missing fact to whoever could supply it, on the outgoing shift or elsewhere. Check the roster and operators’ accounts for other jobs and handovers, including relief cover. Use these dependencies to find what must reach the next shift and identify the roles whose holders produce or use it in their work. Include a role because of that working dependency, even when its holder has little influence over rollout approval. Use supplied facts; mark an uncertain dependency for clarification.
2. For each included role, obtain an account of the information its holders need, the action that information enables and a relevant missing-information case. Distinguish what a participant or work record supplies from the facilitator's assumption. A manager's approval does not supply another role's working account by itself.
3. Relate those needs to the proposed routine. Show which handover action supplies each needed result and which dependency remains uncovered or unknown. Influence can help arrange contact; it does not remove a required receiving role from this check.
4. Return the map with the supported coverage and the missing account or handover contribution. Stop a claim of complete coverage when a material dependency remains unresolved. The result can guide a correction or a bounded trial; it does not itself authorize rollout or show that the routine works.

For a small worked case, suppose a day lead approves the trial, an IT maintainer supplies the display, and a night operator uses unresolved-item flags to resume work. The approval-contact map may correctly contain the first two roles. The proposed method also includes the night operator because the operator consumes a result needed for the handover. Can the operator infer the next action from the flag? If the handover must supply it and the flag leaves it open, restore that contribution. If a relief operator's information need is unknown, add that unresolved dependency rather than treating a full roster of names as complete coverage.

The explanation now makes the changed judgment recoverable: inclusion follows a working dependency, and completion requires an account of its contribution. The canvas may remain unchanged, but the operation, required evidence and stop differ. This is proposed reusable content, so retain candidate status and use A.3.1.MV:5.2 for its derivation and evidence boundaries. For any job examined, step 1 selects roles by their dependencies and steps 2–4 require grounds for coverage or a stated gap. The night operator illustrates why the two selection rules can differ. Whether the routine works on the shifts remains open.

#### A.3.2.DE:5.5 - Example of a choice hidden in an instruction

Suppose a dispatcher has two machines, 1 and 2. Whenever jobs A and B arrive together, they must run simultaneously on different machines. A can run on either. B can run only on 1. The instruction “Assign A to 2 and B to 1” suffices for every such pair. Why does it specify machine 2 for A?

**From the rule to the instruction.** On paper, try assigning A to 1. That leaves no machine for B. Go back and try A on 2. Now B can run on 1. Alternatively, start from B’s sole option. Since B needs machine 1, rule out that machine for A before trying it. Both ways yield the same instruction. From that instruction alone you cannot tell which way its author reasoned. The jobs run together in either case.

**Back to the rule.** The same instruction would be correct if a plant rule also required assigning B to 1. Now suppose B can also use machine 2. With that plant rule, only the old assignment is allowed. If simultaneous operation on different eligible machines is the whole requirement, a dispatcher may now swap the assignments. The old instruction still suffices to start the jobs. A developer asked to offer every feasible assignment needs to know whether the plant rule applies.

**Change what the dispatcher knows.** Set the extra plant rule aside. For each run, B can use just one machine, sometimes 1 and sometimes 2. A can use either. A replacement service requires a firm assignment for A before revealing which machine B can use. The dispatcher has no other way to tell the two cases apart. Each run has a feasible assignment. But if the dispatcher commits A to 1, B might need 1. Committing A to 2 has the same problem when B needs 2. To guarantee a solution, change the service to disclose B’s options before commitment or to accept a provisional assignment for A until then. Reordering the two trials on paper cannot supply the missing fact.

**Back to writing instructions.** If you leave the choice to the performer, check how they will learn what they need in time to choose. For a fixed instruction, explain what made the choice necessary or allowed it as one of several options. The next developer can then see when to reconsider it.

### A.3.2.DE:6 - Bias-Annotation

| Bias | Likely drift | Repair |
| --- | --- | --- |
| document identity bias | A titled document becomes the Method or its complete description. | Establish Method admission and identify the claim-bearing episteme separately. |
| completeness bias | More sections are assumed to make the edition adequate for every use. | Name uses and expose only the claim positions they consume. |
| execution bias | Code, a checklist, or executable syntax becomes evidence that Work happened. | Keep representation, WorkPlan, Work, and result claims separate. |
| policy absorption | Approval, permission, or authority is written as Method semantics. | Cite the separate policy or relation only where the receiving use needs it. |
| candidate laundering | A useful prospective account is called a MethodDescription. | Improve the account but do not call it a `U.MethodDescription` until `A.3.1` admits the Method. |

### A.3.2.DE:7 - Conformance Checklist

- [ ] Each `U.MethodDescription` result names one `A.3.1`-admitted Method as its `EntityOfConcern`.
- [ ] A candidate whole remains a candidate account when Method admission is absent.
- [ ] Every named use has a receiver, action or decision, situation, qualification window, and stop.
- [ ] Included claims say something substantive about the Method as a way of doing. An enactment or learning description lets the prepared reader recover the needed operations and their input/result connections, or exposes the missing contribution. If the commission leaves a rule, scope or part of the method for the learner to construct, the exercise leaves that choice to them and the explanation shows how to make it.
- [ ] Use coverage distinguishes exposed claims, deliberate omissions, unresolved gaps, and return conditions.
- [ ] When turning a rule into instructions, the author distinguishes required choices from those made in preparing the instructions. The instructions show how to obtain the required options with the information available at each commitment, or identify the missing contribution.
- [ ] WorkPlan, dated Work, actual participants and results, operation declarations, evidence, capability, permission, authority, representation, publication, and carrier claims remain separate.
- [ ] Representation choice does not decide MethodDescription membership.
- [ ] When a description is commissioned, deliver the account the recipient can use. A coverage judgement states which claims the edition supplies for that use. Method fit, effectiveness, assurance and actual use each require their own grounds.

### A.3.2.DE:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “Write the complete method once.” | Try each intended use with the same account. Keep it where it suffices. Where a reader cannot carry out or justify a step, supply the missing explanation (§4.1, steps 3–5). Check what readers can still do with all the omissions together and record the limits for each use. |
| “The workflow diagram is the MethodDescription.” | Use the drawing conventions to recover what a box or arrow claims. Check whether it prescribes a step, shows a dependency or records an event (§4.1, A.3.2 §4.2). Identify the episteme that makes the claims and the claims the diagram represents. |
| “Add the project schedule so the description is actionable.” | Keep the reusable Method claims in the description and put dates and intended assignments in the WorkPlan. |
| “The procedure passed review, so the claims are adequate everywhere.” | Record the review or policy claim separately and evaluate each receiving use under its own conditions. |
| “The candidate account is detailed enough to count.” | Detail does not replace Method admission; return improved candidate content. |

### A.3.2.DE:9 - Consequences

Method descriptions become more reusable and easier to compare because their subject and receiving uses are explicit. Candidate accounts remain useful without losing their truth status, and missing claims return to the right owner.

The cost is plurality: one Method may have several editions, use-coverage accounts, and representations. Projects must also maintain links to neighboring plans, evidence, policy, and publication results instead of copying them into one manual.

### A.3.2.DE:10 - Rationale

Description adequacy is use-relative, while MethodDescription membership is not. Separating those questions lets a small episteme describe an admitted Method, with adequacy assessed for each receiving use. It also lets a rich candidate account remain prospectively useful without turning description quality into Method identity.

What the Method requires supplies the grounds for the claims in its description, including dependencies first noticed while developing a representation.

### A.3.2.DE:11 - SoTA-Echoing

| Source | Contribution | Boundary and practitioner implication |
| --- | --- | --- |
| ISO/IEC/IEEE 24774:2021, [process-description elements](https://www.iso.org/standard/78981.html) | Describe purpose, outcomes, activities, tasks, information items, roles, and views only where the receiving description use needs them. | Description-side conformance does not establish process performance or FPF kinds. Practitioners still recover the admitted Method and each neighboring claim separately. |
| Daalhuizen and Cash, [Method content theory](https://doi.org/10.1016/j.destud.2021.101018) | Focus on content that helps a user understand and use a Method. | A.3.2.DE applies this focus through named-use coverage and explicit omissions. |
| Gericke, Eckert, and Stacey, [Elements of a design method](https://doi.org/10.1017/dsj.2022.23) | Intended use, procedure, representation, tools and adaptation conditions supply authoring questions. | Conceptual elements do not prove Method identity, obtaining relations, Work, or effectiveness. The EC-417 slices preserve those stops. |
| Stacey et al., [Methods as a form of engineering knowledge](https://doi.org/10.1017/dsj.2025.9), §§2.4 and 4.4 | Use the connection between procedure, required knowledge and the generation of inputs and results: make the reasoning steps recoverable where the receiving use needs them. | This strengthens instruction construction and the small receiving-use check. Explicit content alone does not supply tacit skill, establish learning or settle FPF's Method/description distinction. |

### A.3.2.DE:12 - Relations

- `A.3.1` supplies Method admission; `A.3.2` defines `U.MethodDescription` membership and its boundary from plans, Work, representations, and publication.
- B.1.5.CM can supply an admitted whole or a prospective candidate account. A.3.2.DE preserves the branch it receives.
- RMP.10 can supply claim content and evidence limits for a candidate account; it does not admit the Method or create the description.
- C.37.MP consumes A.3.2.DE's current MethodDescription or candidate-account claims only when several unlike named Method-related actions require a Method-specific profile. It returns one complete C.37 claim group per action and a separate result showing how the selections relate: source correspondences, conflicting omissions, edition relations, decisions to keep representations separate, and conditions that require reconsidering several selections. For one action, use C.37 or the pattern that governs it; for another represented entity, use that entity’s governing FPF pattern.
- `A.15.2`, `A.15.1`, `A.10`, `A.2.2`, and `E.24.PUB` define or constrain neighboring plan, Work, evidence, capability and publication claims. `A.6.3.RT` and `A.6.3.RT.OE` govern representation correspondence; `C.29` governs a mathematical lens.

### A.3.2.DE:End
