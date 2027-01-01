## MNT.14 - Compare Maintenance Methods for Retention or Change

> **Type:** Method
> **Status:** Stable

### MNT.14:1 - Problem frame

Use this pattern when an established way of doing maintenance may no longer be the best answer for the current failure, equipment or operating setting. A new predictive tool is proposed, or a once-useful inspection produces little actionable information.

Decide whether to keep, revise, replace or retire the current Method, or to use different Methods in different conditions. Explain what warrants that choice. A Method is the reusable way of obtaining a maintenance result. Software and manuals can support or describe it. For a discretionary trial, establish what it could settle and whether that is worth its cost. A separately commissioned trial carries its own obligation.

### MNT.14:2 - Problem

A Method can appear superior because it was evaluated on easier equipment, a different consequence or a narrower burden. Changing the tool can be advertised as changing the Method even when the practitioner does the same work. Conversely, a small change in interpretation or response can materially change the Method while leaving the software unchanged.

A useful comparison needs the same receiving maintenance question, supported alternatives and a truthful account of what changes in practice.

### MNT.14:3 - Forces

New Methods can improve detection or response while adding training, integration, false alarms and dependence on a supplier. Keeping a familiar Method reduces transition cost but can retain an ineffective task. A controlled trial can reduce uncertainty, but a small fleet or restricted access may make its promised answer unattainable.

### MNT.14:4 - Solution

State the maintenance result and conditions for the comparison. Recover the failure mechanism, consequence, condition information, support, access and operating needs that can change the answer. Where, if anywhere, does the current practice fall short? Follow the affected function through the failure, its discovery, the action taken and the resulting condition. Would the failure remain undetected, the response arrive too late or the repair leave the mechanism in place? A support shortage can defeat an otherwise effective task.

Use [MNT.2 §4](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt24---solution) to find alternatives that fit the failure behaviour. These can include looking for a hidden failure, acting at an age or condition threshold, or accepting failure with a supported recovery. Include keeping the current Method with different support when that could suffice. Compare the consequences of dropping a task where that is an option. If no permissible task controls the consequence, identify the change to the equipment or its use that calls for an engineering or operating decision.

Describe what would change in practice. Is the candidate a different task, a changed trigger, another diagnostic interpretation, a revised response rule or only a different description or software implementation? Keep those objects distinct when continuity, training or evaluation depends on them. Follow how observations are obtained and interpreted, by people or equipment, and how they lead to action. A new diagnostic rule can change the Method even if the technician still sees the same alarm and follows the same instructions. A change of support alone can still be worth making.

To design a variant, follow the maintenance decision back to the observation, interpretation or handoff it needs. Compare what each step supplies in time with what the next requires. Try closing a shortfall at its source or changing the response to use what can be supplied. Retain the other contributions the task needs. Validate the proposed substitution against the whole task under its actual support conditions. A specialist can supply a diagnosis for this design. To credit the engineer with devising the diagnostic method itself, establish which diagnostic choices the engineer made. When only a comparison of two supplied methods was commissioned, their assessment can be the finished work.

When a useful predictive alternative still has to be constructed, use [MNT.2:4.1.1](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt2411---build-and-improve-a-predictive-maintenance-option) to connect the estimate, intervention rule and obtainable support. Bring back an executable option and its consequence comparison. This can include changing preparation or access, or comparing forecast improvements by the consequences of the responses chosen under the associated decision rule. Use existing alternatives directly when they suffice.

**How soon can the warning change the response?** For each option, find when a reliable indication could reach each participant needed for the response. Could it arrive too late or fail to arrive at all? If an automatic response needs authorization, who can give it, on what information and by when? If personal approval is required, when could that person decide?

Work back from the threatened loss of function. When must the intervention take effect? Use the access and staffing calendars to find when the parts and specialists must be available. Find out what makes a booking effective under the provider’s terms. Must that event occur strictly before the deadline, or does the deadline itself count? Allow time for interpretation, communication, any required approval and confirmation, preparation and the work itself. Count each delay once and allow for overlap only where the work can actually proceed together ([MNT.7 §4](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md#mnt74---solution)). Find feasible times to place the orders and request the bookings. If the deadline is strict, there may be no last possible instant. To show that the plan can fit, it can suffice to find an available start that leaves enough time for the whole sequence to meet its deadlines. Even a timely booking can leave too little time to prevent the loss.

For each option, compare the response time and the time available on the same possible course of events ([MNT.2 §4](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt24---solution)). Start from comparable conditions of degradation, duty and support. An earlier booking, advance preparation or a permitted change of load can change the outcome even with the same people and parts. Follow the consequences of each action. If the load changes, reassess deterioration under that load, the time to loss of function and the service the other equipment must provide.

If the warning comes too late for prevention, could it still shorten recovery or reduce another loss? When the choice depends on the frequency of those gains, use evidence for how often the response changes and with what consequences ([MNT.2 §4.1.1](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt2411---build-and-improve-a-predictive-maintenance-option)). An earlier estimate can leave the response unchanged yet change the burden of obtaining it.

Compare the options over the same relevant horizon. For each one, establish which failures the work prevents, which it reveals and which losses it can only shorten. Include missed warnings, failures on demand and faults the work itself can introduce. Check binding service and protection requirements before trading cost against benefit. Count the burdens that differ, including preparation, acquisition, configuration, training, interpretation, false responses, maintenance of the tool, supplier dependence and exit. Check the competence and availability of those taking on new work and what it would displace. Use [FPF C.11.MV](../../../sections/09-part-c---kernel-extension-specifications/25-c-11-mv---compare-the-worth-of-a-method-option.md) for the practical-worth comparison and [FPF A.3.1.MV](../../../sections/05-part-a---kernel-architecture-cluster/28-a-3-1-mv---construct-and-maintain-a-method-variant.md) when variant identity or maintenance of the repertoire needs that more general Method.

**Where does this choice hold?** Identify the installations, duties and failure modes covered. Before adopting one Method throughout, check where differences in detection, access or response would justify different choices. A comparison for one installation may suffice there. For a guarantee, justify the result for every combination of installation, duty and failure mode the promise covers. A common bound or argument can cover many combinations at once. To extend a trial result, explain how the task affected the failure or its consequences and why that effect carries over. Try a case where detection, access or the available response differs. A single covered case in which the required result fails rules out the guarantee. Read the service commitment to determine what has to hold on each occasion. For an average, a probability or a fraction of calls served, justify the population, observations and inference for that measure ([MNT.13 §4](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md#mnt134---solution)).

**How will the maintainer choose in time?** Start with the first commitment on which the result depends. Even preparation common to two Methods can require a choice before the fault is known. At each decision, group the cases by what each participant making it can distinguish in time. For a shared decision, how will their contributions combine before the work must start? Use the available indications, records and knowledge of the installation. Include missed signals where possible.

When designing a coordinated response, choose one action per group. It must be authorized and feasible in time in every case in that group. For an existing rule, use the choices it permits. To establish a guarantee, follow the actions from every permitted starting condition. At each later decision consider together all cases the decision maker cannot then distinguish, allowing for what earlier work reveals or obscures. Check that the decisions work together through to the required result in every case. If a rule leaves several actions open, the guarantee must hold whichever permitted action is taken.

Where several parties can make independent commitments, include every combination of permitted decisions that could arise together. Can the teams secure access, protection and shared support for all the resulting work when each job needs them ([MNT.15 §4](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md#mnt154---solution))? If a choice defeats the guarantee, can those responsible agree on an effective restriction in time? If no available action works for the whole group, reconsider earlier choices, try an earlier check or change the preparation.

When one installation can suffer both visible degradation and a hidden protection failure, it may need both condition monitoring and a separate failure-finding task.

**Would a trial settle the choice?** Use existing evidence first. It may already justify keeping the present Method or ruling out a candidate for this use. Where the choice or its grounds are still in doubt, vary a disputed premise and compare the resulting choices and their support. Look for an observation that could settle the difference. Check whether existing histories already supply it. For each option, reconstruct what the practitioner could have known at the time of the decision. Where an intervention changed the subsequent history, obtain grounds for what would have happened under the alternative ([MNT.2 §4.1](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt241---turn-a-task-family-into-a-usable-policy)).

For a proposed trial, establish which conditions and failures could be observed within its duration. A comparison of warnings can establish a difference in lead time while leaving the effect of acting on them open. Choose a discretionary trial only if the attainable answer warrants the effort, delay and exposure it creates. A separately required trial remains due on its agreed terms.

Choose a feasible change when current observations, an applicable model or a reasoned expert estimate make its expected improvement worth the transition and continuing burden. For a recommendation, return the proposed move and the support on which it depends. When implementation belongs to your assignment or standing remit, obtain that support and carry out the change within your authority. A sufficient comparison can justify beginning the change before its eventual benefit has been observed; retain the distinction between that expected benefit and the outcome subsequently obtained.

If a task has no remaining purpose that warrants its burden, check what still depends on it and who can retire it. Until an applicable requirement changes, keep meeting it. Where feasible options leave a trade-off outside your authority, take the remaining choices to the decision holder.

State the changed or retained Method and its applicability, the description or tool that will carry it, any support the transition needs and the condition for reopening the choice. Establish when an authorized decision makes a changed rule effective. Adoption can settle which rule governs the next job before anyone has performed that job. For actual use, establish what the performer did. To assess an improvement in service or failure outcomes, compare the observed results of that use with a supported account of the outcomes under the alternative. Check for changes in the equipment, duty, reporting and support that might explain the difference ([MNT.13 §4](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md#mnt134---solution)).

Reassess the affected choice when the required work or result changes, or when changes in failure behaviour, operating conditions, support or evidence could alter the decision. An annual reminder can prompt the comparison. Check the premises on which the choice still depends.

### MNT.14:5 - Archetypal Grounding

A fleet engineer is considering a more frequent online estimate of remaining life in place of periodic assessment. Will it help prevent loss of service? For this family the specialist and part must be reserved before a fixed booking deadline. The first reliable indication under either Method comes after that deadline. The provider cannot accept later requests for the needed outage. Bookings require that indication. No other permitted response can prevent the loss in time. Both arrangements have the same recovery and false-alarm consequences.

Even after crediting the periodic assessment work it would replace, the online service adds interpretation and integration work with no compensating gain in this case. The current assessment supplies the information needed to plan recovery. The engineer retains it for that purpose and refers the unmet prevention need to those who can change the support arrangement. Neither option warrants a promise of prevention. The booking conditions and net burden settle this comparison without a trial.

Now suppose the same provider moves the deadline. The online warning comes first. The engineer can interpret it, obtain approval and receive the provider’s required booking confirmation before the new deadline. The periodic assessment still comes too late. Only the online service makes that booking possible. Can the team then prepare, carry out the intervention and prevent the loss in time? Compare the losses it could avoid with the full cost of changing, including unnecessary reservations.

A different family deteriorates rapidly. A specialist can respond within the warning available online but periodic checks can miss the change. If the equipment register reliably identifies that family before monitoring has to start, the engineer can compare providing online monitoring there with changing the inspection interval. If the distinguishing feature emerges only after failure, it cannot guide that earlier choice.

In PS17, the repair and its immediate verification leave the longer-term risk of recurrence open. Keep the findings for the duty they cover. Reconsider the maintenance Method if new evidence calls its effectiveness or cost into question, even if the crew would still make the same repair.

### MNT.14:6 - Bias-Annotation

Technology labels and benchmark accuracy favour visible novelty. Familiarity favours the incumbent. Compare both for the same maintenance result, including burdens and effects outside the team purchasing the tool.

### MNT.14:7 - Conformance Checklist

Do the alternatives address the same maintenance need under comparable conditions? Which operation, information, result or cost changes, including in automated diagnosis? Could a change in support suffice? Who can use the information, when, and with what authority to respond? Which decision, deadline or consequence could change? Work back from when the response must take effect. Which preparations and commitments have to be in place by then or earlier? If a booking is required, when does it take effect under the provider’s terms, and does the deadline itself count? Can the team still complete the response in time? Compare the transition and continuing burdens. If a task ends, what covers the remaining need?

Would different uses justify keeping different Methods? Could one installation need several? What supports the result across the installations, duties and failure modes claimed? For a guarantee, start with the first commitment, including preparation. At each decision, can the participant take one authorized action in time that works for all cases still indistinguishable to them? Can the teams follow these choices through to the required result with the support available? If participants retain a choice, test every combination of permitted decisions that could arise together.

What could a trial establish about the choice or its grounds, and would that warrant the full burden of a discretionary trial? A supported comparison can close while a separately required trial or adoption decision remains due.

A research finding about a laboratory result can establish which assumption to withdraw. For example, if the mechanism is established on the bench but its transfer to service is open, that result alone cannot justify lengthening the service interval. Sufficient field evidence and the applicable maintenance criterion may still support a recommendation. Who has authority to set the interval? If that decision is yours, use those grounds to make it. Return to [RMP.Application:1.6](../../rmp/43-rmp-application-1---app-rmp-01-pump-p4-accelerated-seal-evid.md#rmpapplication16---from-a-corpus-answer-to-the-exact-model-return) when the commissioning question concerns the reach of the research finding.

### MNT.14:8 - Common Anti-Patterns and How to Avoid Them

A higher model score is treated as a better maintenance Method. Follow the prediction through interpretation, support and actual response. To judge a software upgrade, compare the diagnostic and response rules before and after it. A more efficient implementation of the same rules can reduce running costs while preserving the Method.

A template asks for a trial after the available evidence has settled the choice. Return the comparison and explain what a discretionary trial could still contribute. If the commission separately requires a trial, carry it out on its agreed terms.

### MNT.14:9 - Consequences

The maintenance repertoire changes where practical evidence warrants it and remains stable where it already works. Some new approaches are retained as bounded variants rather than universal replacements. Transition and continuing support costs become part of the choice.

### MNT.14:10 - Architectural Rationale

Method refresh concerns the reusable way of obtaining results and its continued usefulness. Adjusting a policy parameter within that way's declared range, or executing one repair, need not change the Method. A changed trigger, response rule or applicability can require the comparison above even when it is expressed by changing one parameter.

### MNT.14:11 - SoTA-Echoing

How can the engineer judge a proposed change in maintenance? The [2025 NIST review](https://www.nist.gov/publications/comprehensive-evaluations-condition-monitoring-based-technologies-industrial) examines how studies evaluate monitoring, deployment, performance and cost. [Ma and colleagues](https://doi.org/10.1016/j.ress.2024.110420) model separate decisions on ordering a spare and replacing a component. [Kasuya and Jin](https://doi.org/10.1016/j.ress.2026.112528) allow speed adjustments between scheduled maintenance decisions. These options require different information at different times. Compare them where the corresponding choices are available, including the cost of changing over ([FPF C.11.MV](../../../sections/09-part-c---kernel-extension-specifications/25-c-11-mv---compare-the-worth-of-a-method-option.md)). Neither the review nor a model establishes an improvement at a particular installation. Reopen the choice when the required work or service, capabilities, failure conditions or relevant evidence change.

### MNT.14:12 - Relations

[MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md) supplies policy questions; [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) supplies failure knowledge and MNT.4 supplies condition knowledge; [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and MNT.7 supply response feasibility; [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) supplies programme consequences. [FPF C.11.MV](../../../sections/09-part-c---kernel-extension-specifications/25-c-11-mv---compare-the-worth-of-a-method-option.md) supplies practical-worth comparison and [FPF A.3.1.MV](../../../sections/05-part-a---kernel-architecture-cluster/28-a-3-1-mv---construct-and-maintain-a-method-variant.md) Method-variant maintenance. [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) governs a demanded trial's contribution and burden, while [FPF G.11](../../../sections/13-part-g---discipline-sota-patterns-kit/13-g-11---decide-whether-and-how-to-refresh-sota-packs-and-rela.md) supports selective refresh.

### MNT.14:End
