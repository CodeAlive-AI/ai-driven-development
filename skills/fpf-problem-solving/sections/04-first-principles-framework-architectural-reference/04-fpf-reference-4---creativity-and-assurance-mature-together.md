## FPF.Reference:4 - Creativity And Assurance Mature Together

Creative inquiry produces and examines possibilities. Assurance establishes what reliance a claim can support. FPF connects these contributions while keeping their conditions distinct.

You may generate attractive possibilities that remain untested, or repeatedly reject candidates without developing alternatives worth comparing.

**Which part of the work calls for search?** Compare alternatives you already have with C.38. If you can derive a method from the requirement, use C.39 to construct it and check the derivation. If you need a new operation, [work back from the next use](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need). What input would let you continue? Work forward from a failed attempt. Which useful effect did it produce, even briefly? Could you use the effect then, keep it until needed or produce it again by another means?

**Can an explanation suggest a method?** [Abduction](../08-part-b---trans-disciplinary-reasoning-cluster/39-b-5-2---generate-and-compare-candidate-explanations.md#b524---solution---abductive-micro-cycle) asks what could have produced a finding. For each plausible explanation, identify a condition on which the effect depends. Which available action could supply that condition here? Follow the proposed action through to the effect, including what else it would change. If two explanations suggest different actions, [try to distinguish them or secure what both require](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv44---what-if-i-have-an-explanation-a-conflict-or-two-partial-successes). An explanation can account for a past success even when the condition it requires is beyond your control.

**What would warrant using it?** A conjecture can suggest a trial. To decide whether to run it, compare what its possible results would let you do with the burden of finding out ([C.11.DUA §4](../09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua4---solution)). Establish what evidence would change the choice. Check whether the sources, the way they apply here and the permission to act still hold. A mathematical result needs grounds for applying it to this work. For continuing exploration, [choose what to vary, test and develop next](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4041---make-one-small-development-pass).

**Which alternatives should stay open?** Use supplied explanations or designs where they suffice. If selecting one now could lose an option needed later, keep the grounds for comparison with the candidates. Which differences in novelty, usefulness or constraint fit could matter then? Explain the conditions under which each option earns its place. A recipient may need a set of undominated choices or a portfolio, together with remaining uncertainties. Revisit the affected decisions when evidence, sources, context or the best available alternatives change.

**What if an existing procedure keeps out the proposal?** Trace it backwards from use. Would it pass if submitted? Can anyone produce and submit it? A refusal can hide a second obstruction earlier in the work. [Examine what each operation can change](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c40421---which-part-of-the-search-must-we-be-able-to-change), who can change it and what the next participant would still know. To design a check, hold the submission fixed and vary the requirement. If the verdict must change, the checker needs a way to recover the difference independently of that submission.

**How can a test guide further development?** Suppose the decision must be justified in every case. Start with what you could know by the time you must decide. Which cases could give you the same observations? Would one decision work for that entire group? If not, could you justify a decision in each case if you knew which it was? Where none is available, change the means, preparation or goal. Otherwise seek an observation that separates conflicting cases in time. Check the whole group left by each outcome, including silence. Even when every pair shares a possible action, the group as a whole may have none (C.16.IR §§4.4–4.5, C.39 §4.3.4).

**How would we find a need nobody reported?** Start with the commitments or needs the reporting process is supposed to cover. If the first request never came, [where could we still notice the need](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4349---use-the-control-mantra-to-hold-the-reasoning-together)? Match an independent source of obligations to the work actually started, including obligations with no match. Establish when a response was due, what had already been done by then and what would have justified silence. Someone else may have secured the result before the deadline or repaired an omission afterwards. To assess the procedure, [return to the choice that was open before the intervention](../09-part-c---kernel-extension-specifications/149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4446---build-try-and-maintain-the-arrangement).

**Example of choosing what to measure.** In C.36.RP §5.1 a group uses two reference readings and a linear model to calculate a position from a sensor reading. Consider a new assignment. The group needs to tell whether the current position is at or beyond a specified mark. Suppose readings are exact and stable and increase strictly with position. The group can no longer assume a straight line.

For each new sensor the group knows two reference readings, 4 at position 0 and 10 at position 2. The sensor reads 14 at an unknown position. The group can take one more reference reading, at mark 3 or mark 4. Which should it choose?

If the question is whether the current position is at least 3, use 3 as the reference. The reading increases strictly with position, so the two comparisons give the same answer. The position is at least 3 exactly when 14 is at least the reading at 3. For a decision about 4, the same argument selects mark 4.

Could the group always use the same reference mark? Consider three possible sensors. Each fits the two given readings. Join successive points by straight segments and extend the last segment in the same direction beyond mark 4.

| Sensor | Reading at 3 | Reading at 4 | At a reading of 14, is the position at least 3? | At least 4? |
| --- | ---: | ---: | --- | --- |
| A | 12 | 13 | Yes | Yes |
| B | 12 | 16 | Yes | No |
| C | 15 | 16 | No | No |

A and B agree at 3 and require opposite answers about 4. B and C agree at 4 and require opposite answers about 3. So neither fixed choice works in every case. The increasing response justifies comparison at the requested mark for every sensor under the stated assumptions.

Can one more reading also give the exact position? Sometimes. If it is 14, the unknown position is the reference mark itself. But one more reading cannot guarantee an exact position. For example, A and B both read 12 at mark 3, yet a reading of 14 puts A beyond 4 and B below 4. B and C agree at 4 but put the position on opposite sides of 3.

**What did the supplier leave the group?** Suppose the laboratory can measure at either mark. The supplier programmed the system to request a reading at 3. A separate approval rule accepts only requests for 3. The group can keep answering the question about 3 after the supplier leaves.

For a decision about 4, submit a request for 4 directly for approval. The refusal reveals one obstacle. Inspecting what the program can request reveals another. Establish who has access and authority to change each. Have the program request the mark named in the order. Give the checker the original order independently of the generated request. The request for 3 alone cannot tell the checker whether the order called for 3 or 4.

For each order, check both the matching request and a substitution of the other mark. The first must pass and the second must fail. A checker that approves everything passes every trial with a matching request. Follow each approved request through measurement to the final answer.

**Who chose the original test?** The supplier could have selected mark 3 or implemented the group’s instruction to use it. To tell which, recover the assignment and supporting material as the supplier received them. What choice was still open? Find the first proposal to measure at 3 and trace its use in the program. If the program is all that survives, the origin of the choice remains open. Ask the same questions of your earlier notes when you resume your own work (A.2.9 §4, C.39 §4.3.4).

**What if the order changes after the measurement?** Keep the same stable sensor and the observation of 14. The group has already measured at mark 3 for the first order. Now the customer asks whether the observed position was at least 4. The group must answer. It may book one further test at 4 only if the existing readings leave the answer open. Booking commits the group to paying the fee. The group has just the readings at 0, 2 and 3 and the observation of 14. The readings can take any real values consistent with strict increase.

Before measuring at 3, the group could show that this test might leave the question about 4 open. Now consider the actual reading.

* If the reading at 3 was 15, the observed position was below 3. If it was 14, the position was exactly 3. Either result settles the question. The position was below 4.
* If the reading at 3 was 12, sensors A and B still give opposite answers. Book the test at 4. The same need arises for any reading below 14 at mark 3. The response at 4 could lie between that reading and 14, or above 14. In either case straight segments through the reference points give a possible response curve.

**What should the next developer arrange to keep?** The group must recover the first answer, answer the new question and avoid every booking the full readings could save. What would be lost by recording just “yes” or “no” to the original question?

| Position inferred from the reading at 3 | At least 3? | Book a test at 4? |
| --- | --- | --- |
| Below 3 | No | No |
| Exactly 3 | Yes | No |
| Above 3 | Yes | Yes |

The old “yes” merges the last two rows, which require different booking decisions. To recover the original answer and the booking decision from the record alone, three distinguishable outcomes are necessary and sufficient. Each row requires a different pair of answers. Recording below, at or above 3 preserves them all.

**What has to travel?** For a known order and observation, the person or system deciding whether to book needs only the answer to “Was the position strictly above 3?” If that participant already knows the old answer was “no”, the booking decision is settled. With an old “yes”, someone must be able to distinguish equality from a position above 3 and get that distinction to the participant before the booking becomes binding. If all that survives is the old “yes”, even the sender has lost this distinction. An old reading recovered later might settle the customer's question and still come too late to save the fee (C.27.RTA §4.4).

**What must change in the supplied system?** The program would request mark 4 even when the old measurement settles the question. The checker would approve the cost because the request matches the order. Have the program first compare the old reading at 3 with 14. When that settles the new question, return the answer without booking a test. Otherwise request mark 4. If the checker must also prevent unnecessary spending, it needs to know whether the position was strictly above 3, independently of which mark the program requests. Try the same request for 4 with the same new order. Approve the booking when the old reading at 3 was 12 and refuse it when it was 14. Check that the group actually answers the customer in both cases.

**How would you catch an order the program missed?** Inspect the orders, including those with no bookings. An earlier 14 at mark 3 already settles the question about 4. With a 12, trace the answer to the further measurement.

**Did the program miss its deadline?** Suppose it received an order and a 12 in time. It must request a test by noon unless someone has already booked one. A technician’s booking at 11:55 can justify silence. A booking after noon can rescue the answer while leaving a missed deadline. Inspect what the program received and sent (§§6, 12). To see if it could act unaided, replay from before the intervention with the information available then and no technician.

**Back to development.** A test can fail to guarantee an answer in advance and still yield a result that settles a later question. Take the cases consistent with the result you have. Do they give the same answer? When designing the record, repeat the inquiry for every result that can occur. Which results can you group together without changing what the next developer needs to decide or do (C.29.1 §4.4)? When arranging delivery, take account of what each recipient will already know in time.

A test rejected for one decision may also be just what a different decision requires. Recover the reason for rejection. Before dropping a candidate, ask what you or a successor could still build from it and whether that opportunity warrants the cost of keeping the material, access and means to try a change (C.40 §§4.2, 4.12).

To judge what a team can do for itself, find out which choices were already made in its equipment or instructions. Can it run an approved test? Can it work out whether a new test is needed, choose one and revise the approval rule? If its software already requests the right test, find out who put the choice there. Look for work in which the team faced the choice in question with the help it will actually have (A.2.2 §2.1). If you have a record of the trials but no account of how the team chose them, see §16.7.2.
