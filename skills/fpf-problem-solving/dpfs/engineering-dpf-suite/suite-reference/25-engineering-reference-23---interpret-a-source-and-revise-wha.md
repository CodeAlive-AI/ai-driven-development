## Engineering.Reference:23 - Interpret a source and revise what follows

What decision depends on this source? Identify the claim you relied on and the other readings that would change the decision. Find the passage, agreement or observation that lets you tell them apart. Keep the conclusions whose grounds still hold. Revise those that relied on a mistaken reading, including any recommendation already made. If the source and its example settle the question, use that answer.

For example, a specification calls an operation “complete” yet describes a delay. What has completed? Could the delay matter for the proposed design or for an earlier acceptance test? The following examples supply the provisions and observations for these constructed cases. They assume ordinary preparation for the receiving work, access to the named material and the ability to obtain a qualified contribution when a subject question exceeds that preparation. “Hermeneutics” and “interpretation” are useful search terms. The working question determines whether you need local meaning, historical inquiry, semantic integration, explanation or another contribution.


### Engineering.Reference:23.1 - Read the provision against its exception

In this example, an engineer is choosing where a screen should read a customer's changed delivery instruction. For this use, the instruction on the screen has to be at least as recent as the latest write completed before the read begins. The current specification, edition 3, contains these passages:

| Location | Supplied text |
| --- | --- |
| Operation description | “When the update is complete, the new delivery instruction is stored.” |
| Terms used in this edition | “An update is complete when the primary store commits it and returns its completion response.” |
| Reporting interface, later in the specification | “The reporting copy is updated asynchronously. A completed update may remain absent from reporting reads until the next refresh.” |
| Worked example | “At 10:00 the update returns complete. At 10:02 a reporting read returns the previous instruction. At 10:05 a refresh makes the changed instruction available there.” |

The engineer's draft recommendation says: “Read the reporting copy after completion; its value is current.” At 10:02, the screen would show the previous instruction even though the write completed at 10:00. How can the update be complete while the reporting copy still holds the previous instruction?

[Recover source-local meaning (FPF F.0.1)](../../../sections/12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/01-f-0-1---source-local-meaning-recovery.md) by reading the operation under this edition's definition. The completion response confirms the primary write. The reporting copy can still hold the previous instruction until it refreshes. A design that reads the reporting copy needs to ensure that the value returned is at least as recent as the latest update completed before the read began. For example, the read could wait for that copy to catch up if the screen can wait.

The relevant whole here is the specification's account of this operation and its receiving use. A search hit containing the first sentence is an entry into that whole. [KCAE.SOURCE](../kcae/15-kcae-source---prepare-addressable-sources-without-losing-the.md) keeps the occurrence, edition and surrounding structure available; [KCAE.SEARCH](../kcae/17-kcae-search---continue-a-search-as-the-question-develops.md) follows the newly relevant reporting question. Read the definition, exception and example together because they determine the conclusion being used.

When a source argues for a conclusion, [FPF B.5.RA](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/29-b-5-ra---recover-an-argument-for-use.md) helps recover its reasons and the connection they are supposed to support. Here the inference belongs to the engineer's recommendation: “completion” was taken as a reason for immediate reporting freshness. Make that connection inspectable before deciding what a new passage changes.

Distinguish what the specification allows from what happened in an installation. The times in the worked example illustrate behaviour the specification permits. For an observation of the installed service, examine a record of a run or arrange a permitted check. If it contradicts the specification, use that discrepancy to investigate the implementation and whether the description applies to it.


### Engineering.Reference:23.2 - Carry the corrected reading into the design

Use [FPF B.5.RR](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/30-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md) to follow the changed premise into its dependent conclusion. Withdraw the recommendation to obtain immediate freshness from the reporting copy. Retain the separately supported conclusion that the update has committed in the primary store. A note saying “reporting can lag” is incomplete if the design recommendation still selects it for an immediate read on the screen after the update completes.

Which source would give the screen the needed read behaviour, and may the screen use it? In this example the primary store offers the following contract. A read that starts after a completed write to this record returns that value or a later committed value. The screen is authorized to use it. The engineer can now recommend a design and identify any remaining work.

- Read the primary store for this operation.
- Use the returned value. The completion and read contracts together account for its freshness.
- If a test is due or would settle a remaining question, use an authorized test record. Change its instruction once. If you can observe a delay in replication, compare immediate reads from the two stores after the update completes and while the reporting copy still holds the earlier instruction.

For the design recommendation the contracts and permission suffice. To rely on the installation, check what evidence already covers the ordering of writes and reads for the configurations and workloads in use. A single successful run covers that occurrence. Arrange further checks for any gaps that matter to the decision. Carry out a separately commissioned check even if existing evidence already settles the design choice.

Increasing the size of the reporting cache changes how much it can hold. The update could still arrive after the read. If the primary read is unavailable or the screen lacks permission, ask the service owner how the screen can obtain the latest instruction in time and with permission. Accepting a weaker freshness promise would be a separate decision by those entitled to change the service agreed for the screen.

Follow each new finding as far as it affects the decision. For example, a source that adds the display colour of the record leaves this choice of read unchanged. Two reports based on the same test log still describe one test when you count independent checks.

Sometimes you can answer the immediate question while the scope of the original task remains open. For example, consider a note about inspections. Headed “June review”, it says: “Compare the inspection results and the supplier report from June.” It attaches inspection results from April and June, and a supplier report from June. No further scope statement is supplied. One reading applies “from June” to both kinds of material: compare only June inspection results with the June supplier report. The heading supports that reading. Another applies the date only to the supplier report: compare both attached inspection sets with that report. The position of the date phrase after “supplier report”, together with the attached April results, supports this broader reading.

For the immediate question “Where do the June records disagree?”, both readings permit the same comparison. The June documents list the same twenty serial numbers. The inspection results flag two as damaged. The supplier report flags none. Return the two identifiers as differences in the June damage markings. To decide whether the reports make conflicting claims, find out whether an unmarked entry means “undamaged” and whether both refer to the same time and kind of damage. To establish the physical condition of an item, examine the evidence of inspection.

Now ask whether the comparison fulfils the original instruction. Under the first reading, April results fall outside its scope. Under the second, omitting them leaves it incomplete. Obtain a contemporaneous scope instruction that resolves which inspection period the note required. Until that contribution is available, retain the June comparison and leave fulfilment of the original instruction unresolved. If the work instead adopts a new instruction specifying the period, use it for that new task without presenting it as the recovered meaning of the earlier note.


### Engineering.Reference:23.3 - Change the question while keeping the source

Returning to the completion case, the requester asks: “What did we require for the acceptance exercise on 3 May?” The engineer can keep the recommendation for the present design. To answer the historical question, find the terms in force on 3 May.

In this example, the acceptance owner had authority to set the exercise's criteria and approved its schedule on 1 May for the 3 May exercise. That schedule says: “After the service returns complete, the changed instruction must be available through the reporting endpoint.” The supplied change history shows that this condition had not been amended before the exercise.

The approved schedule singles out the reporting endpoint. The design choice to read the primary store answers a different question. How soon after completion did the exercise call for the change to be visible? If a delay matters to the verdict, recover the agreed timing of the check. The word “after” gives the order of the events and leaves the timing of the check open.

To judge the exercise, look for the completion record and evidence of what the reporting endpoint made available at the agreed check. A proven property of the implementation used on 3 May can also settle this question if it guarantees availability at that check given the recorded completion and circumstances. To establish what applies today, check the scope and effective dates of any subsequent changes.

Report the present design recommendation and the earlier criterion separately. The schedule settles which endpoint mattered on 3 May. Whether the installation met the criterion remains open. If the schedule and equivalent evidence are missing, even the earlier criterion may be unknown. The present recommendation can still stand.

For documentary recovery, use [FPF A.3.1.DR](../../../sections/05-part-a---kernel-architecture-cluster/22-a-3-1-dr---recover-method-contributions-from-documentary-sou.md) to establish what the dated package supports. For a historical or qualitative research claim, [RMP.5](../../rmp/35-rmp-5---analyze-and-criticize-the-research-claim-under-its-m.md) explains how to apply the criticism appropriate to its method. The approved schedule can answer which acceptance criterion governed the exercise on 3 May. For a different question about why an identified Method or its relationship changed, [Explain Method History with Discriminating Evidence (RMP.11)](../../rmp/41-rmp-11---explain-method-history-with-discriminating-evidence.md) examines dated evidence and competing explanations. Use the available sources directly or give a qualified contributor the dated question, its intended use and the distinction still open. Return the supported answer and its limits.


### Engineering.Reference:23.4 - Follow changed wording into practice

When wording changes, find out which decision or practice it could change. For example, consider a reporting policy that says teams “may submit a preliminary estimate”, followed a year later by a training aid saying teams “must submit an estimate”. A participant reports that a preliminary estimate of the delivery date was then treated as a delivery commitment.

Was a team expected to report a forecast? Did it promise to deliver by the forecast date? A team may have to report its estimate while still negotiating the date. Compare the wording, the authority of each source and what the participants did.

| Question | Contribution needed |
| --- | --- |
| What changed in the documents? | The relevant editions and passages, including their conditions and dates. |
| Did the policy change to make submission of an estimate obligatory? | The act adopting or amending the policy, who had authority to make it, its scope and when it took effect. |
| What did participants do with the estimate? | Trace the submission, the manager's use of the figure and any correction. A decision record can settle how the manager classified it. Participant accounts can help explain why. |
| Did anyone undertake to deliver by that date? | Find the terms under which a promise would take effect. Who could commit the team? What would the team deliver, to whom and by when? Find out whether the authorized party made that commitment in this case. |
| Did the changed wording cause the reported behavior? | Evidence and a comparison capable of distinguishing that explanation from other consequential changes. |

For the last question, compare how estimates were used before and after the training aid appeared. Find out who consulted it and whether anything else changed in the way commitments were made or assessed. To judge how widely the practice spread, check which teams the evidence covers.

Use [FPF B.5.EA](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/24-b-5-ea---articulate-a-distinction-from-experience.md) to recover the participant's distinction. According to this account, the team submitted an early estimate, the receiving manager treated it as a promise and a later correction was recorded as a failure. The participant says that an explicitly provisional estimate would have been useful. This account gives a reason to check what led the manager to treat the estimate as a promise. What, if anything, did the team do that committed it to the date?

[PSDA.1](../../psda/18-psda-1---generate-plural-problem-formulations.md) helps compare the explanations and select a remedy. If planners received the estimate too late, find out when the team could first supply a useful forecast. If a timely forecast was mistaken for a promise, show how to mark and revise forecasts and how to recognize an agreed delivery date. If submitting a date itself commits the team under the applicable agreement, ask those who can change the agreement to consider a separate way to report tentative dates. For a date already promised, establish who can agree to a change and on what terms. The application [“They understand or agree; why does the needed work still not follow?”](23-engineering-reference-21---they-understand-or-agree-why-does.md) continues through examination of who may direct the team to act, the decision and an actual first result.

The choice of sources can change the answer. Even after reading every available policy and training document, check which relevant interpretations you have considered and whether those documents can answer the question about practice. An official archive may omit oral corrections or affected participants whose accounts could change the interpretation of what happened.

Inspect who set the inclusion rules, who could contribute and which categories were available. For example, if a feedback form offered only “the estimate was late” and “the estimate was inaccurate”, neither answer would let a team propose separating forecasts from commitments. Obtain a way for affected participants to express that third formulation when it can change the inquiry. [PSDA.2](../../psda/19-psda-2---set-and-reopen-the-problem-boundary.md) governs this boundary choice. To investigate deliberate exclusion, look for evidence of how and why those choices were made. If wider evidence is unavailable, return the documentary comparison with the wider practice or influence claim unresolved.


### Engineering.Reference:23.5 - Select the contribution that can answer the receiving question

What do you need to obtain by interpreting a source? The following examples illustrate how the answer directs you to a different method even when the request sounds the same.

**Two systems use “active”.** The CRM uses “active” for “contacted within 90 days”. Billing uses it for “has a paid subscription”. CRM records contact with C17 within 90 days. Billing records no paid subscription on account B08. Preserve both source answers as contact activity and subscription status. In this example, the team has checked that account B08 belongs to customer C17 for the period in question. That correspondence supports reporting both facts for this customer and account together. Without it, keep the two source answers separate. A claim that the customer has no other paid subscription also needs coverage of all applicable accounts. [SIE.4](../sie/24-sie-4---judge-cross-source-correspondences-and-their-permitt.md) explains how to qualify those correspondences and uses.

**The recipient corrects the question.** Advice about using an existing strength receives this reply: “I understand that advice. I am asking how to develop my weak numerical checking.” The original explanation may have been understood accurately. [EXD.4](../../exd/12-exd-4---co-construct-and-repair-an-explanation-in-dialogue.md) uses the correction to establish the new target. In this case, the person shows a calculation with correct arithmetic but cannot explain whether observations sharing a queue may be treated as independent. The corrected request is to learn that judgement. It needs the statistical conditions and a suitable way to practise applying them with feedback. Obtain the missing subject and development contributions through the [development recommendation](13-engineering-reference-11---how-do-we-recommend-a-development.md) before presenting a learning plan as justified. In another case, first recover the work, present difficulty and available practice conditions that determine those contributions. If the person understands a recommendation and declines it, return to their reasons and comparison rather than presume failed comprehension.

**New material can answer an old need.** An on-time handover nevertheless required forty minutes of manual translation between installation names. [FPF B.5.PI](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/43-b-5-pi---initiate-inquiry-from-work.md) can make that otherwise invisible difficulty an inquiry: which installation identities are needed to remove the repeated translation? The team records the missing name-to-installation correspondence and the handovers it affects. A configuration report later supplies those identities. During a permitted review, use [KCAE.MEMORY](../kcae/23-kcae-memory---reuse-connections-while-keeping-open-questions.md) to connect the new report to the retained question. Check that the identifiers apply to the relevant configuration, that the work still needs the answer and that current permissions allow this use. Then qualify the correspondence and revise the affected handover instructions. If the project ended, the configuration changed or permission lapsed, the old need does not authorize continuing it. Retain or delete the record and derived copies under the current retention conditions. This return can be manual; an automatic observer, storage service or notification requires its own provision.

**A request to interpret an expression.** Is the question about its value, its meaning in a source, or how to build something that evaluates it? For example, with the integers a = 2 and b = 3 and an explicit convention that “+” denotes addition, return 5 for a + b. If the convention in an old source is in doubt, recover how that source used the sign. When the interpretation rules themselves need constructing, [NOT.3](../../foundational-thinking-dpf-suite/not/12-not-3---give-expressions-an-operative-interpretation.md) supplies that work. When the question is how to execute expressions or preserve their meaning through translation, [CMP.12](../../foundational-thinking-dpf-suite/cmp/20-cmp-12---construct-an-interpreter-or-a-meaning-preserving-tr.md) supplies the computational construction.

**A request for a performance.** For example, reading a rhythmic representation can identify intended positions. To play them, a performer also needs the coordination to realize them. [RHY.5](../../rhy/18-rhy-5---choose-a-rhythmic-representation-for-the-intended-wo.md) keeps the representation and its performance conditions connected.

**A request for an engaging account.** [NSTD.5](../../nstd/20-nstd-5---choose-narrative-engagement-devices-for-the-intende.md) helps choose narrative devices for the intended experience while preserving the source relations or fictional premises the account is meant to retain. If the recipient wants to establish what happened, return to the evidence for the events. For a worked expressive construction and its changed conditions, use the [aesthetic-form application](20-engineering-reference-18---how-can-aesthetic-form-contribute.md).


### Engineering.Reference:23.6 - Return a usable answer and stop at its proper scope

For example, here is how the engineer can answer the design and acceptance questions together.

“Under edition 3, the update is complete when the primary store has committed it and returned its completion response. The reporting copy can still lag. For a screen that needs the latest completed write, use the permitted primary read under its stated contract. The approved schedule for 3 May called for the changed instruction to be available through the reporting endpoint after completion. To judge a delay in that exercise, we still need the agreed timing of the check and evidence of availability then.”

That return preserves the source, decisive distinction, changed recommendation, surviving grounds and unresolved question. It tells the recipient what can proceed and what contribution is missing. A brief conversation may suffice. Retain an addressable record when those grounds will be needed again by someone else, to answer a later question or to support dependent work.

Return each finding to the decision that used it. A definition can settle what the source means. A dated criterion and its authorized adoption can settle how to judge the work. Evidence of the work can establish how it went. If a contribution is missing, identify which decision still depends on it. When participants understand a rule, the questions of whether they agree with it and can act on it may still need investigation.

Use the source directly when it settles the question. For further work, distinguish a test or review already agreed from an inquiry you can choose to undertake. Carry out the agreed work on its terms. Before starting an optional inquiry, ask what you could learn that would change the decision and whether finding out warrants the effort. When a source changes, use [SYSE.19](../syse/40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md) to trace which decisions depend on the change and check what action, if any, falls due. For a developing question and changing body of material, use the [corpus-access methods (KCAE — Table of Contents)](../kcae/_index.md#table-of-contents). When the next contribution depends on understanding a collaborator's activity, the [collaborator application](21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference196---understand-a-collaborator-before-choosing-the-next-contribution) develops the inquiry and changed continuation.
