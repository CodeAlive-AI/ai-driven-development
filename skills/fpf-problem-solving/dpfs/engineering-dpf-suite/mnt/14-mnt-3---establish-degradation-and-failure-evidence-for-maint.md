## MNT.3 - Establish Degradation and Failure Evidence for Maintenance

> **Type:** Method
> **Status:** Stable

### MNT.3:1 - Problem frame

Use this pattern when a fault code, alarm or repair history leaves open what failed, why, with what consequences or how often. “Bearing failure” may describe an observed damaged part without explaining whether lubrication, alignment, contamination or another condition changes the next policy or intervention.

Establish a qualified failure account for the receiving question. The result connects observed departures from required function with the causes and consequences that current evidence supports. [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) interprets a current measurement or trend; [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) uses a failure account to choose the present response. A complete root-cause inquiry is unnecessary when remaining explanations lead to the same adequate answer.

### MNT.3:2 - Problem

Observation, diagnosis and consequence are easily collapsed. A high vibration value is an observation under particular measurement conditions. A damaged bearing is a condition claim. A lubrication mechanism is a causal explanation. If the heating network depends on that unit and has no substitute, loss of service is a possible consequence for the system as a whole. Each claim needs evidence for the inference it makes.

Maintenance history adds another ambiguity: a removed component may have failed, been replaced preventively or been removed because another fault was suspected. Counting all removals as failures can change a policy for the wrong reason.

### MNT.3:3 - Forces

Detailed inquiry may discriminate mechanisms, but it consumes access, specialist time and potentially destructive examination. Early restoration may destroy useful evidence; preserving every part indefinitely may also be wasteful. Sparse failures favour physical reasoning, while confident causal stories can ignore contradictory observations. How far to investigate depends on the question. A repair choice may need less detail than an explanation of the same failure.

### MNT.3:4 - Solution

State the required function and what you need to establish about a possible failure. Separate a complete loss, degraded contribution and loss of a protective function. State what would count as that loss under the duty in question. Apply the definition to what the record establishes. If the same entry could describe preventive removal or an inspection finding without that loss, leave occurrence open pending other evidence.

Establish what the available evidence covers. For a physical component, this can include operating conditions, measurements, photographs, inspection returns, installation and removal facts, applicable configuration and the sequence of earlier work. Preserve when and how observations were obtained. An occurrence reconstructed from an operator's report has a different evidential limit from a directly inspected fracture surface.

If you need a first explanation, locate the reported symptom in the installation and trace what could have produced it. If a loss of service is established, work back from the affected delivery point through the equipment then in use. Trace the report separately, from what the observer could detect through to the entry made. Keep the reported symptom fixed and vary a link in either account. If a change would show in the report, could a second change in the equipment or the way of observing it conceal the first? Use the evidence below to test the alternatives. For an event classification the inspection and event definition can suffice. When the question concerns loss of service, follow the candidate mechanism from the affected item through its actual connection and operating state to the consequence. A standby may have kept the service available throughout the local failure. Establish a past interruption from evidence of what actually occurred. For example, consider what a change in vibration could tell us about a unit with a bearing.

| Candidate explanation | Observation it explains | Evidence that could change the maintenance choice |
| --- | --- | --- |
| Bearing damage | A supported bearing-related signal or physical finding | The specialist interpretation and applicable component inspection. |
| Alignment or installation problem | A change associated with installation or operating load | Existing alignment and installation records, or a justified discriminating check. |
| Measurement or operating-context change | A discontinuity matching sensor, speed or load change | Comparable measurement conditions and instrument information. |

Consider other mechanisms if they could change the finding or the response. A common repair can cover several causes that an investigator still needs to distinguish (§4.1).

If you need to construct a causal account for the maintenance question or work out what could distinguish explanations that imply different responses, use [FPF C.28.CM - Construct and Challenge a Causal Model](../../../sections/09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md). Its [measurement-and-device case (FPF C.28.CM:5.2)](../../../sections/09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm52---construct-the-measurement-and-device-mechanisms-separately) shows how two mechanisms can explain one reading yet imply different responses. Carry this maintenance question, competing mechanisms and observation conditions into that construction. Return with the consequences each account predicts, the observation that could distinguish them or the premise that prevents that comparison. Use an adequate existing diagnosis directly.

Distinguish what is supported, what remains plausible and what is contradicted. Do not turn a possibility into a cause by placing it in a fault-tree box. Where several explanations support the same immediate recommendation, return that recommendation's evidential basis. Leave the stronger causal claim unresolved if the evidence stops there. If someone has also undertaken to investigate the failure, find out which evidence that work will need before it can be lost.

#### MNT.3:4.1 - How far should the diagnosis go?

**Start with the choice of work.** Which responses would restore the required function in time under each explanation? Include faults that could coexist and the possibility of a misleading indication. Try a common response even if you would choose different repairs with the fault known. A standby might restore service under every account while leaving the failed unit unavailable. Check which of those results is wanted.

If the choice depends on what failed, look for the least burdensome way to tell **enough** in time. Try a possible inspection result. Which responses would work for every case that could give that result? Would there be time and access to carry one out, or to check further and then act? Try the other results as well. A useful first check can tell you where to look next. An intervention can do the job of a check if its effect is understood and you can observe the response. Allow for what the check itself might disturb. Compare the whole job with the best course available without the check (MNT.6).

**What else have we undertaken to establish?** Take each finding due from the investigation and identify accounts that would give it different answers. Clarify any open part of the assignment with the investigator. The list of defective items, the reason a service stopped and the origin of the damage can all call for different observations. Work through the proposed maintenance with the investigator before committing to it.

* If only one account is available, try adding a concurrent fault or changing the origin of the same damage. Keep only accounts compatible with the evidence. Take two that would give different answers to the investigator’s question, if any. What would survive the work in each? Consider tests, removed items and independent records. Trace reports to their observations. Which of these could the investigator use in time?
* Could the repair itself tell them what failed? Follow the crew’s rule from the indications they can see. Which jobs could they actually do in each case? Which parts of the job history would reach the investigator? If that history together with the other evidence could still fit both accounts, [try a different order or choice of repairs](../../../sections/09-part-c---kernel-extension-specifications/59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie43---which-interventions-can-we-allow) that still restores service. Include any discretion the crew retains. An item replaced as a precaution can look just like one replaced after a failed test. Find one plan that keeps all the required distinctions. Two inspections can require incompatible first actions. For a short job with finitely many choices and outcomes, try one permissible instruction wherever the crew would have the same information. Work through every possible result, keeping track of the original faults alongside the state after each change. Repeat at the next choice. At the investigator’s deadline bring together all histories giving them the same evidence, even those the crew could tell apart. If a required answer differs within a group, try changing an earlier instruction and work out anew what each party could learn. A plan succeeds for this purpose if every branch restores service as required and the investigator can derive every answer in time from what reaches them.
* If the work would erase a difference, when could you still observe it? Can you inspect an item earlier, keep the removed item with its identity and condition intact, or test between two changes? Work back to when you must arrange access. Allow time to preserve the evidence, get it to the investigator and interpret it. Make sure the proposed sequence is permissible. A test that brings a system back into operation may need separate authorization.
* If you can restore service in time but cannot also establish the requested facts, give those conclusions separately. Seek a change in the means, timing or scope from whoever can decide it. Keep any intervention already due under its applicable conditions.

#### MNT.3:4.2 - How much evidence does this use need?

For a population claim, identify what counts, the observation process and the coverage needed for that claim. One confirmed event establishes occurrence. A complete count needs coverage of the eligible events, and a rate also needs the exposure appropriate to its denominator. Count the opportunities for the specified event. For a missed start use eligible demands, including unsuccessful ones. For failures in operation use time at risk under the relevant duty. Other questions can call for cycles, calendar exposure or units under observation. A unit still operating at the end of observation has a known survival interval, not a known eventual lifetime. Check why units left observation. Removing components when failure appears imminent selects which lifetimes remain observable. Account for that selection and what an overhaul actually restored before fitting a failure model.

If the classification is disputed, keep the exposures and event counts that go together under each admissible interpretation. Compare rates within each interpretation, using positive exposures. A comparison that holds throughout can settle a choice even when neither rate is known exactly. If observation itself depends on the classification, include what may have gone unrecorded.

When considering optional investigation, compare its obtainable contribution with the whole burden. Include the effect of delay, disturbance, specimen preservation and specialist interpretation. A low-value inquiry can stop while an adequate maintenance answer remains available. If a claim has high consequence, use the applicable evidence and assurance rules for that claim; more records alone do not establish it.

Report what the evidence supports and what remains uncertain. Preserve the evidence needed for any later finding or decision in the maintenance history. State a reopen condition, such as recurrence under a supposedly corrected condition or a newly inspected part contradicting the diagnosis.

### MNT.3:5 - Archetypal Grounding

In the constructed PS17 case, the available specialist interpretation and comparable condition history support recommending bearing replacement at a suitable outage. They do not establish why the degradation arose or whether a recurring programme-level defect has been eliminated.

The planner can therefore give the recommendation now. If the selected intervention exposes material damage, the team preserves the observations needed for the relevant later cause question. It does not claim a lubrication cause merely because the bearing is replaced.

**Example of using a repair to learn about the original failure.** A data recorder has stopped recording. In this simplified case, the input module, the storage module or both have a fault. During the investigation only a reset of a module can change whether it is faulty. The recorder passes a functional test exactly when neither fault remains. A reset clears the selected fault if present, destroys its local indication and leaves the other module unchanged. The work permits resetting and testing the modules in either order. Each module has a local indication of its own fault. These indications and the functional test are the crew’s only observations of the faults.

If all we need is a working recorder, we can reset both modules and verify the result. Suppose we also need to say which modules had a fault. Suppose we reset the input module first without obtaining its indication or any other evidence of its original state. A pass would tell us that only the input module had a fault. A failure would tell us that the storage module has a fault. Was the input module also faulty? With its indication gone, both answers still fit. A successful second reset would leave that question open.

**Go back to the first reset.** Read the input indication first and remember the result. Assume it reliably reports the fault and reading it changes nothing. If the input module is clear, only the storage module can be faulty. Reset that module alone. If the input module has a fault, reset it and test the recorder. Now a failure identifies a second fault. Reset the storage module when needed and verify the recorder. One preliminary inspection suffices. If a reset can disturb the other module, derive the alternatives again.

**What if the investigator sees only the reset log?** Under this rule the crew reset each faulty module once and leave every sound module alone. If we know they followed the rule and the log names every module they reset, the investigator has the list of faults. A count of one loses the distinction between input and storage.

Now suppose the crew must reset both modules. The same two names would reach the investigator in all three cases. Can we use the order? Two possible orders cannot distinguish three cases on their own. If the log gives the order, when will the investigator need more evidence? Reset the input module first if its indication shows a fault. Otherwise reset storage first. Storage first now identifies a storage fault alone. Input first leaves two possibilities. The crew could save a reliable reading of the storage indication before resetting storage. Alternatively, run the functional test between resets just in this branch. A pass identifies an input fault alone. A failure identifies both. Whichever check you choose, allow time for it and keep its result with the order. In either case complete the second reset and verify the recorder. Even a complete list of original faults leaves their cause open.

**Example of comparing populations with different exposure.**

The 48-pump example exposes a different error. Group A has four relevant failure events in 20,000 operating hours; group B has six in 56,000. The comparable crude event rates are 0.20 and approximately 0.107 per 1,000 hours. The first group has fewer events but a higher exposure-adjusted rate. Neither comparison proves a causal policy difference: operating conditions, component histories, event coding and selection may differ.

If two of the six records are preventive removals and exposure stays at 56,000 hours, the corrected rate is 4/56,000, about 0.071 events per 1,000 hours. Even if the classification of those two records is unresolved, group B has at most six failures on that exposure. Its crude rate is lower than group A’s under either classification. Return that comparison now if requested. An exact rate for B still needs the classification or another sufficient result. The rates alone leave the lifetime distribution open.

### MNT.3:6 - Bias-Annotation

The part found damaged at dismantling can attract all causal attention even when an upstream condition produced its damage. Work-order codes can favour the easily named component over installation, operating or maintenance-induced causes. Complete any prescribed checks. For further investigation, compare the installation and operating history with the onset of the fault. Which accounts could still change the finding, its grounds or the repair (§4.1)?

### MNT.3:7 - Conformance Checklist

Can the reader distinguish the required functioning, observed departure, diagnosis and consequence? Does each decision-bearing causal claim have usable evidence? Are unknown or competing explanations retained with the support each has? For a population claim, do event definitions, exposures and observation limits support the comparison?

If the proposed work changes or destroys evidence, could the investigator still answer each question they undertook to answer? Can each observation and the work it informs be completed in time?

For an assessment of the available evidence, answer the question as far as that evidence allows and explain its limits. An additional undertaking to explain the failure stays open until answered or revised. A request for advice alone need not resolve every possible root cause.

### MNT.3:8 - Common Anti-Patterns and How to Avoid Them

A failure code becomes a mechanism when the record never established causation. Recover the observation and explain the inference. A list of removed parts becomes a failure count when preventive removals are silently included. Recover event meaning and exposure before comparing groups.

An open recurrence question can also be treated as a reason to withhold an already supported local recommendation. Separate the recommendation's claim from the stronger explanation that remains unresolved.

### MNT.3:9 - Consequences

Policy and intervention decisions can use evidence at a defensible resolution. Some inquiries become narrower; optional inquiries can stop when they would add nothing needed for the answer or its justification. The remaining cost is preserving enough provenance and uncertainty to prevent a later user from making a stronger claim than the account supports.

### MNT.3:10 - Architectural Rationale

Mechanism, observed condition and consequence are connected in one account because their separation is what makes diagnosis usable. Population evidence is included when it changes that account, rather than treated as an automatic statistics exercise. The Method supports maintenance reasoning; it does not replace specialist materials analysis or a research design.

### MNT.3:11 - SoTA-Echoing

The practice question is how much failure knowledge is sufficient for a maintenance choice. The selected line combines physical explanation with qualified observation and decision relevance. It adapts the failure-mechanism emphasis in the [2025 maintenance optimization account](https://orbilu.uni.lu/bitstream/10993/61558/1/1-s2.0-S0377221724005241-main.pdf) and uses [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) and [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) for evidential and measurement claims. Against fault-code counting or mandatory exhaustive root-cause analysis, this Method uses the separated claims, observation limits and conditional inquiry in the Solution. The trade-off is stating the limits of the causal answer so that useful action can proceed in time. Reopen when new failure or exposure evidence can distinguish a consequential alternative.

An observation, a repair followed by a test and a deliberate change of operating conditions open different ways to learn ([Breese and Heckerman](https://arxiv.org/abs/1302.3563)). Use the response to an action when its mechanism and the persistence of other conditions support that reading. Section 5 allows simultaneous faults. A successful repair can leave the earlier fault list unresolved. [Haddad, Lefaucheux and Schwoon](https://doi.org/10.4230/LIPIcs.CONCUR.2026.37) also count what happens while detection is pending. Their result concerns detecting a fault in a specified model. For maintenance, check separately what service continues and which evidence survives restoration.

### MNT.3:12 - Relations

[MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) supplies the functioning question, [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) supplies current condition observations, and [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md) supports the relevant configuration and history. [MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md), [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) and [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) consume the resulting failure account for different decisions. [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) qualifies evidence, [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) governs measurement and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) governs the contribution and burden of further inquiry.

[C.28.CM:4.6.1](../../../sections/09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past) helps tell when a later investigation could still recover the difference. [C.28.IE §4.2](../../../sections/09-part-c---kernel-extension-specifications/59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie42---when-would-we-lose-a-way-to-act-or-to-find-out) helps arrange access and observation while the repair is still possible. [Library.Reference:1.1.6](../../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference116---what-should-i-find-out-before-putting-things-right) works out which preliminary checks are unavoidable under a stated fault model.

### MNT.3:End
