## B.1.5.CM - Construct and Qualify a Composite Method

> **Type:** Method pattern
> **Status:** Stable

> **Primary working result:** a **prospective candidate Method account** showing how the parts would work together, a supported composition result for the stated use, or a narrower conclusion that settles the question. Include the relations, conditions and open questions that affect use.

### B.1.5.CM:0 - Use This When

Use this pattern when someone needs a reusable way to achieve a result or maintain a condition through several contributions, or when a decision depends on a proposed Method's constitution. The designer may have a working problem and no list of constituent Methods yet.

Begin with what the recipient must be able to do or rely on, the circumstances covered and the choices entrusted to the designer. If an arrangement is already proposed, recover its semantics and the relations that carry its contributions. If construction is commissioned, use §4.1 to choose those contributions and organize them into a candidate.

A design comparison can finish with a prospective account. To conclude that the parts form one Method, identify the whole and the participant Methods and establish the relations that carry their contributions. A separately commissioned realization or trial remains due on its agreed terms.

Use a proposal from C.32.MWA.PP or equivalent content directly. A coherent description, selected architecture, WorkPlan, tool implementation or successful first trial alone leaves the Method’s identity open.

#### B.1.5.CM:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| proposed Method whole | A claim that several contributions form one reusable Method for a stated use. It may be no more than a candidate account. |
| whole semantics | What the combination is to achieve or sustain and when, how the operations work together and what they have to maintain at each step, applicability, participants, permitted variation, bounds, and reidentification rule. |
| participant status | Whether each named participant is an identified Method, candidate account, other kind, or unresolved subject. |
| obtaining composition result | A result about an identified whole and identified participant Methods whose required `B.1.5` relations are independently shown to obtain for the bounded claim. |
| prospective candidate account | An episteme proposing a possible reusable whole while identity or relation conditions remain unresolved. |
| relation set | Named proposed or obtaining composition, order, result-use, allocation, support, authority, or other relations. Their truth statuses remain explicit. |
| realization/test WorkPlan | A plan for later Work that could implement the proposal and return observations. It is not performed Work and does not by itself establish that the Method exists. |

### B.1.5.CM:1 - Problem Frame

Method Engineering often produces coherent proposals before the proposed practice exists. Situational Method Engineering and design-Method research offer useful construction and adaptation moves, while FPF keeps the proposed account, world-side Method, MethodDescription, WorkPlan, performed Work, and obtaining relations distinct.

A proposal can state an invariant, guards, variants, participant contributions, stops, and a bounded trial when one is selected. The error is reporting possible-future content as already obtaining.

### B.1.5.CM:2 - Problem

One failure declares a whole whenever a document gives several steps a shared name. Another refuses to state anything useful until a mature Method has already been identified. A third treats participant co-use, Work order, or a successful tool integration as sufficient evidence for `methodPartOf`. A prospective or partial account can support comparison or later realization while keeping uncertainty explicit.

### B.1.5.CM:3 - Forces

| Force | Tension |
| --- | --- |
| Useful proposal | A project needs a coherent possible-future account, while coherence does not identify a Method. |
| Composition evidence | Participant Methods and relations may be supported unevenly, while one missing load-bearing relation can defeat the whole claim. |
| Variation | A reusable Method permits bounded variation, while unlimited adaptation destroys reidentification. |
| Trialability | A WorkPlan can make uncertainty testable, while planned or performed Work does not backdate Method existence. |
| Useful partial result | A partial result must support its receiving use while keeping unresolved identity or relation claims explicit. |

### B.1.5.CM:4 - Solution

**From the use to the parts and back.** Find what the recipient must be able to do. Work back to what that action needs. Find which available operations can supply it. Join them where their results are used. Follow the effects forward, including what one operation makes harder for another. Return the first unmet condition to the choice that can still change it. State what the combination achieves and what it requires. Use an existing arrangement directly where it already answers the question.

#### B.1.5.CM:4.1 - Find and combine the contributions, then test what the design would deliver

1. **Name the receiving use.** Start with the situations the combination should serve, who will do the work, who will use it and what each needs. Trace a possible interruption to its effects during the job and at the end (A.3.1 §4.1). Establish what the combination must deliver or keep available, when and for which decisions or other uses. Identify the configuration or edition and time window when they change the claim or its use.
2. **Find contributions.** Look for an action that could complete the job. For a change, try the next step with what the caller supplies. If someone has requested a change, imagine giving them exactly that. Trace how far they could then get. Check any separate promise to make the change. Look for a difference a participant could bring about. To establish a fact, take a possible answer. Look for a record, observation or inference that could support or rule it out. For a proof, try a rule that yields the desired conclusion and work back to its premises (A.3.1 §4.1). To keep a service running or a quantity within limits, trace a possible interruption or excursion to a cause a participant could prevent or counter. Try the resulting action. What must already be true for it to work? What must remain true while it runs? Separate what the caller can supply from what the Method must obtain or check (B.1.5 §4.1). For each unmet condition, look for operations whose effects would establish it. Trace what those operations use and what makes them possible back to the means at hand. If each proposed start requires another missing result, find an outside supply or a different start (B.1.1 §4.4). Keep alternative ways of supplying one contribution separate from contributions needed together.

   **Build the connection.** Take the result one operation can actually supply. Where, when and by whom can it be used? Compare this with what the next operation needs. If the result falls short, can you move its use, preserve it until then or do the dependent work where it is available? If no operation fits, follow an attempted solution to the last effect it still produced. With no attempt yet, take an available tool or procedure and derive from its instructions what it could supply on an input at hand. Try that effect against an unmet condition in the job or in a different attempt (C.39.INV §§4.1–4.4). For simultaneous contributions, intersect the intervals in which each condition can hold, then check whether the required overlap is attainable with the shared means (B.1.4 §2.1, B.1.6).
3. **Preserve participant statuses.** Identify each Method under `A.3.1` where supported. Keep candidate accounts and other subjects at their existing statuses.
4. **Check how the parts work together.** State which relations the design needs and which already hold. Include composition, order or overlap, use of results, allocation, access to support, authority and correspondence to descriptions where relevant. Establish each relation on its own grounds.

   Follow a proposed use forward. What could each operation consume, delay or undo that another needs? If an effect expires or is destroyed before use, try changing the order. If both orders fail, locate the inputs and outputs that force the interference between production and use. Try separating the interfering effect from the work needed there (C.39.INV §4.4).

   **When can the participants choose a branch?** If they must start before the deciding information arrives, work back from a satisfactory finish to what would have to be ready. Try a feasible preparation. What could each participant learn in time after that start? Find a satisfactory way to finish across all cases still indistinguishable at each choice. Include a missing finding if possible. If a case defeats the proposal, trace what it too would need back to the start. Seek a common preparation or one the participants can select with their earlier information (C.43 §4.3). Test their choices together (A.22.CGUS §4.1.1). For each preparation, take the cases in which the proposed rules select it. Check that it preserves every option promised to the later chooser in those cases, even when the same agent makes both decisions (B.1.5.RS §4.1). If the later chooser might not know which preparation was made, test each promised choice across all the starts they still cannot distinguish. Include the time and authority needed to reverse provisional work. When a forecast exposes a conflict, return it while the participants can still change their commitments. Carry the consequences of any earlier commitments into the revision. See the choice before integration in §5.

   To support the whole design, show why its rule covers the admitted variation in inputs, choices and responses. Trace each possible outcome to the condition it secures, the permitted recovery or a declared stop. A stop can satisfy a duty to withhold a decision while leaving a delivery promise unfulfilled. Identify the entry conditions, interfaces, bounds, variations and reidentification rule the caller can rely on.
5. **Test the positive branch.** Record an obtaining composition only when the whole and parts are identified as Methods and the required `B.1.5` relations are shown to obtain within the bounded claim.
6. **Return a prospective account where needed.** Show how the chosen contributions fit and which variations still serve the caller. Retain the conditions and open questions in §4.2 that affect that use.
7. **Settle the question.** A supported fragment can settle a question about one relation. For a failed combination, identify what the combination fails to deliver or which rule or limit it violates. Trace the failure back to the decisions that forced it. Restore freedom over one of them. Does the conflict still follow from the others alone? If so, leave that decision open and continue with the smaller set. Check which limits you held fixed. Trace each to what the caller needs, an applicable rule or a premise about the way the work will be done. If those limits and premises alone rule out success, changing the choices cannot help. Otherwise a repair that keeps them must alter at least one of the choices that together force the conflict. If only this design needs a particular input, try another way to obtain the same effect without it. Rebuild the affected connections. To rule out the task, establish an obstruction common to all permitted constructions or exclude every alternative. Otherwise report what works and where the question remains open.
8. **Decide what a trial would settle.** For a disputed assumption, trace what the design could do if it held and if it failed. Look for a feasible trial on which those predictions differ. Follow the difference to what you could observe and check which predictions each possible finding would rule out. If later steps would erase the difference, try to observe it earlier. For an optional trial, would the observation contribute enough to the finding or decision in time to justify the burden (C.11.DUA §4.2)? Perform commissioned work under its agreed conditions or identify the obstacle and who can resolve it. Identify entry, acceptance, failure, authority and immediate stops. When assessing a series, apply its rule for what counts as a trial and as a failure. Distinguish entry, completion and repeated work within a trial. Check the constituent’s duty, the trial and the overall outcome separately. Retain each reason for failure even if recovery saves the job. Which observations across trials count towards revising the design, and who may decide? Prepare a WorkPlan where coordination needs one. Section 5 follows an entry decision through recovery to the decision about the series.

**Which tests need doing again?** Distinguish the observed response, the criterion for passing, the verdict on that response and the decision that uses it. Identify who designs the test, who runs it and who uses the comparison (B.1.5.EW §4.3). Check that the successor can do or arrange each part in time. A change in what counts as a pass can call for a new comparison with the old observation (A.6.0 §4.10.1). When the procedure changes too, what could have changed the observation itself?

For a deterministic calculation, hold the starting input and the rule for calling parts fixed. Mark every part used, including those that chose what to consult next. Compare the versions of the marked parts, their initial state and every external input or reply. Include the outcome of a search that established an absence. A missing record of the search can leave that outcome open. If these agree and the account covers everything that could influence that execution, the old answer follows. At the first supposed difference the same preceding answers would have led to the same next operation with the same inputs, hence the same answer.

**What can we still use if something differs?** Find the first operation whose inputs, state or rule could now differ. Work forward from there. What could it now return and which operation would that call next? A different search can reach parts never used before. Where the new work rejoins the old, establish agreement on everything that could still affect the answer before reusing the rest of the calculation (§5.2).

**Return to the design.** If the only change is to what counts as a pass and it could not affect how the test ran, apply the revised pass criterion to the recorded response. If the record leaves that comparison open, look for further evidence about the same run or derive the verdict from what is known. A new trial can settle a question about the earlier run only if the two are linked in a way that warrants the inference. A required new run remains due even if predictable. A changed search can call for a trial outside the record (C.40 §4.8.1). To design a combination that preserves the grounds for predicting several results at once, use [C.40 §4.11.2](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c404112---which-child-can-we-test-with-the-means-we-still-have).

#### B.1.5.CM:4.2 - Record the Result

| Result position | Required content |
| --- | --- |
| use and whole semantics | State who needs what from the combination, when and for which job. Explain how the operations work together, including which properties they must maintain and when. Identify the participants, conditions of use, limits, allowed variation and grounds for treating a modified method as the same one. A prospective or partial result keeps missing identity or relation grounds explicit. |
| participant account | Each subject, kind or status, identity basis or open condition, and proposed contribution. |
| relation sets | Each load-bearing relation, its participants, truth status, grounds and any guard required for its receiving use. |
| branch verdict | Obtaining composition result, prospective candidate account, or partial result with decisive reason. |
| prospective content | The guards, adapters, alternatives, recovery, stops, burdens, variation points and unresolved conditions that change the intended contribution or receiving use. |
| continuation, when selected | Later Work and observations, any required authority, acceptance/failure and reconsideration condition; a realization/test WorkPlan where its coordination needs one. |

#### B.1.5.CM:4.3 - What Changes in Practice

A designer can now locate a condition the constituent Methods each meet in isolation but lose together. When a provisional start would save time, the designer can determine what must remain reversible and by when. A successor can locate the first check for which the earlier evidence no longer suffices and arrange it before losing access to the means of testing.

### B.1.5.CM:5 - Archetypal Grounding — `C-EC-Release-v2`

The EC-417 project proposes `C-EC-Release-v2` as a whole for safety-relevant release coordination.

A waits for signed evidence before integration. B2 integrates from a versioned provisional edition, then compares it with the signed one. Assigning most preparation to the supplier can bring the safety engineer’s work within the peak limit ([C.32.MWA.PP §5.3](../09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp53---possible-future-alternatives-a-b-and-b2)).

The proposed account states:

| Whole position | Proposed content |
| --- | --- |
| intended result | a release-authorizable evidence and integration state for one safety-relevant change |
| situation family | internal or supplier-originated hardware/software changes with versioned provisional or signed pinout evidence |
| invariant | on every route, obtain signed evidence before safety closure and authorization to release. Before closure reconcile the exact evidence edition used with the integration bundle and link the safety clauses to the applicable implementation revisions and verification results. After early integration on provisional evidence, allow for rollback, compare the two editions, repeat affected checks and perform any newly needed ones before closure |
| participants | identified `M-HW-Verify`, `M-SW-Integrate`, `M-Supplier-Approve`, and `M-Release-Authorize`; candidate reconciliation accounts remain separate |
| permitted variation | A only before integration. After early integration under B2, enter R if signed evidence is missing at the agreed `D-8` checkpoint. With the signature present but comparison or verification incomplete, withhold release and check feasibility and authority for any rescheduling. No R on that ground. |
| bounds and stops | confidentiality, human authority, at most `3.20 h` of safety-engineer work for this release per day (40% of eight hours), including verification and rework, signed evidence before closure and rollback within one hour until `D-1` |
| reidentification | compare the intended result, the invariant above, the status of each contribution as an identified method or a proposal, which evidence editions count for each use, who may decide what and when to stop, and the A/B2/R alternatives. A material change to any of these calls for a different account |

The four participant Methods are identified, but the proposed whole is not. Their co-use and the proposed order do not establish that they are Method parts. The relation sets therefore remain proposed:

- provisional-evidence integration at `D-21` and signed-evidence reconciliation at `D-8`;
- signed evidence and accepted safety result before release authorization;
- supplier preparation responsibility for `1.60 h` under B2;
- separate safety and release authority;
- PLM, rig, and provider-access conditions; and
- description correspondences from evidence version through integration bundle and verification result.

**What makes the proposal testable?** The WorkPlan covers up to three trials. Assignments, permission and authority for EC-417 cover only their stated uses and windows. Recheck coverage for each later release. At `D-21` the safety reviewer judges the entry evidence before the release decider chooses the branch. A stop before entry leaves no trial to count. Each use of an AI suggestion requires a fresh human review, even reuse in R. [The full EC-417 application, §16.9.5](../04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference1695---5-build-the-repertoire-and-criteria-without-preselecting-an-architecture) distinguishes the grant, the dated decision, the exercise and its evidence.

**What if integration has already happened?** The team cannot go back to A. Withhold release on entering R and preserve the evidence and integration history. Work back from `D0` to check whether comparison, affected verification and fresh safety and release decisions can still fit. Count actual work and what remains on each day. Check any further board and rollback under FPF.Reference §16.9.8. Record whether the team retained, reversed or repeated integration. End R and AI support by `D0`. If closure is unresolved, withhold release and seek the authorized next slot. For later non-AI work apply FPF.Reference §16.9.5, including separate occurrence grounds and a new WorkPlan where coordination needs one.

**What failed?** Stop immediately on a breach of confidentiality, assignment, permission or authority. Reject a late AI action or an unsupported claim of later Work. Apply the series rule separately. Count an entered B2 trial once for a capacity failure, a supplier-pinout/integration-bundle mismatch failure or entry into R. Keep every reason. A successful recovery can save the release and still leave a failed trial.

After two distinct failed trials the authorized response is to return B2 for revision or reject further use. Check the mandate for that decision across releases (FPF.Reference §16.9.8). It grants no authority to revise or to accept safety evidence. To revise, establish which proposed connection failed. Identifying the whole Method remains a separate question (A.3.1).

#### B.1.5.CM:5.1 - Finish a Design Comparison Before a Trial Is Available

Suppose an earlier design use asks whether a designer can compare two proposals for release coordination. For each proposal, establish when the team needs signed evidence, what it must keep confidential and when it can wait (A), integrate early (B2) or enter recovery (R). The sources support that account, but whole identity and composition relations remain unresolved, and the team has no rig access, allocated effort or trial window. Return the traceable prospective account with those identity and relation limits. The receiving designer can compare the proposals and finish that question on the available content.

If the assignment is instead to devise a release procedure, start from what the release decider must establish at closure. Early integration from provisional information leaves a possible difference from the signed edition. Work back to the need to detect that difference, determine which checks it affects and supply their results before authorization. Use §4.1 to identify the observations still usable in that comparison. Repeat every check required at closure even where its result is predictable. Waiting for signed evidence can remove the provisional-to-signed comparison while changing the time available for integration. Choose an arrangement that satisfies the applicable time, access and authority conditions. State which evidence can be supplied from outside the Method and which verification the proposed rule requires within it.

A later opportunity with useful obtainable observations can warrant implementation or a trial and its coordination plan. The already selected three-release case above retains its WorkPlan, observations and stops.

#### B.1.5.CM:5.2 - Can we reuse a result after a change to the test generator’s inputs?

The team’s test generator uses the approved specification unless it finds a local rule that takes precedence. On this run it found none and used the delay limit in the specification. Adding an override can change the generated test even though the approved text is intact. By §4.1 the earlier negative finding was one of the inputs. Run the search with the override in place. Which test inputs and expected answers would the generator now supply? If only the latter changed and the program ran independently of them, compare the recorded responses again. If the program itself changed, establish which responses carry over separately.

Suppose the override lowers the permitted delay from ten seconds to eight. It leaves the stimulus and the program’s response unchanged. A recorded nine seconds changes the decision from pass to fail. A record that says only “passed” leaves the new decision open. Both seven seconds and nine would have passed. Recover the earlier timing or derive what that run established. Otherwise leave its revised verdict open. A new trial may answer a question about the current version. Run it if required or if its expected contribution warrants the cost (§4.1).

### B.1.5.CM:6 - Bias-Annotation

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| document-whole bias | Shared title and ordered sections become one world-side Method. | Recover whole semantics, identity, and relations independently. |
| co-use bias | Several Methods used in one project become participant parts of a composite. | Require identified whole/parts and obtaining `B.1.5` relations. |
| trial-success bias | One successful Work occurrence identifies a reusable Method whole. | Use trial observations as later evidence and keep `A.3.1` separate. |
| unlimited-adaptation bias | Every changed proposal keeps the same identity. | State permitted variation, bounds, and reidentification rule. |
| architecture-decision bias | Selecting a proposed relation set makes it obtain. | Preserve proposal truth until realization and evidence support a stronger claim. |

### B.1.5.CM:7 - Conformance Checklist

- [ ] Does the result supply the whole semantics in §4.2? For commissioned construction, show how the designer selected and connected contributions across the admitted uses. A supplied list of participants supports only the choices actually made from it.
- [ ] Whole and participant identification are judged separately; candidate and unresolved statuses remain explicit.
- [ ] Method composition, Work order/overlap, result use, allocation, support, authority, and description relations are not inferred from one another.
- [ ] The positive branch requires identified whole and parts plus obtaining `B.1.5` relations.
- [ ] The prospective branch preserves proposed truth and includes the guards, adapters, alternatives, recovery, stops, burdens and unresolved conditions needed by the receiving use.
- [ ] WorkPlan, performed Work, observations, MethodDescription, and Method identity remain distinct.
- [ ] A partial account states which receiving question it settles. Any part still required for the commissioned design is supplied or identified with the condition preventing it.
- [ ] A supported account or partial result can complete its receiving use. A discretionary continuation has a worthwhile feasible contribution. Separately commissioned realization or observation is accounted for under its own performance, authority and acceptance conditions.

### B.1.5.CM:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “We wrote the method.” | Say that a candidate account or MethodDescription was written; identify the Method separately. |
| “The architecture was selected, so its relations obtain.” | Keep the decision and proposed relations separate from realization evidence. |
| “All participants passed A.3.1.QM, so they form a whole.” | Test whole identity and `B.1.5` composition independently. |
| “A failed trial falls back into the earlier history.” | Preserve performed Work and define a separate recovery branch. |
| “Wait for perfect proof before saying anything.” | Return the supported prospective account or partial claim with the limits needed for its use; select further testing when its obtainable contribution warrants it. |

### B.1.5.CM:9 - Consequences

You can devise a combination before you know all its parts. Work back from the effect needed in use, then check what each proposed operation could delay or undo for another (§4.1). The comparison can expose an open question of identity or composition. After useful trials some proposals remain candidates and some resolve into several Methods or a structure of other relations.

### B.1.5.CM:10 - Rationale

Writing a proposal can change an episteme or WorkPlan immediately. The reasons why the proposed arrangement would work can guide its realization. Establishing that the arrangement obtains requires independent grounds.

### B.1.5.CM:11 - SoTA-Echoing

| Source | Retained contribution | Use boundary |
| --- | --- | --- |
| Henderson-Sellers and Ralyté, [Situational Method Engineering review](https://opus.lib.uts.edu.au/handle/10453/13456) | Construction and adaptation of Methods for situations. | Source-local fragment, process, role, and assembly concepts do not establish FPF identity or composition. |
| Gericke, Eckert, and Stacey, [Elements of a design method](https://doi.org/10.1017/dsj.2022.23) | Intended use, procedure, representation, tool, ecosystem, and adaptation conditions for a coherent proposal. | Conceptual completeness does not prove world-side Method existence or relations. |
| [Rothermel and Harrold, §3.1.2](https://www.cs.purdue.edu/homes/xyzhang/fall07/Papers/p173-rothermel.pdf#page=13) and [Mokhov, Mitchell and Peyton Jones, §§5.2–5.4](https://simon.peytonjones.org/assets/pdfs/build-systems-jfp.pdf#page=26) | For §4.1, follow the earlier execution and check the dependencies of the result to be reused. | Controlled regression testing and reuse of build results each have their own assumptions. An incomplete record can miss what determined the next operation. |
| Current FPF `A.3.1`, `A.22`, `B.1.5`, and `C.32.MWA` | Method identification, selected structures, Method composition, and several-structure synthesis. | B.1.5.CM follows a needed contribution back to operations that could supply it, then tests how they would work together. It distinguishes a proposal from an established composition and identifies what realization or trial could settle. |

Reconsider the account when its content fits none of these supported results, when variation defeats its reidentification rule, or when the claimed composition depends only on Work order or co-use.

### B.1.5.CM:12 - Relations

- `A.3.1` governs whole and participant Method identification; `B.1.5` governs any Method-composition claim.
- C.32.MWA.PP commonly supplies proposed relation sets and architecture alternatives, but it is not a compulsory predecessor.
- A.3.1.QM supplies individual qualifications without whole identity or compatibility.
- C.39.INV §§4.1–4.4 helps devise a missing operation. C.43 §§4.1.1, 4.3 connects a proposed action to its consequences and back to the choice. Use E.4.CM §4.5 when practitioners need to recognise and select the composite Method in a framework.
- Later realization, identification, description, support, trial, and assurance patterns consume only the branch and truth status returned here.
- A prospective account, WorkPlan, selected architecture, or trial result supplies no obtaining ArchitectureRelation or `methodPartOf` fact by itself.

### B.1.5.CM:End
