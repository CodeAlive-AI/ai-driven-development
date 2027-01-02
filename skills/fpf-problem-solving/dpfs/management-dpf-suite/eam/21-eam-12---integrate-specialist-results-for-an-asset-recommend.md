## EAM.12 - Integrate Specialist Results for an Asset Recommendation or Decision

> **Type:** Method
> **Status:** Stable

### EAM.12:1 - Problem frame

Use this pattern when an asset recommendation or decision must combine specialist answers. Finance reports affordability, maintenance recommends an intervention and operation offers an outage, but somebody must determine whether those answers concern the same option and whether the decision lies within their authority.

Begin with the result requested: advice, an asset choice or authorization. Give the recipient a supported answer at that scope. A request for advice can be answered before anyone has authorized action.

### EAM.12:2 - Problem

Specialist results can disagree without using contradictory words. A cost estimate can concern another configuration, a condition forecast another duty and an outage another period. Combining their favorable conclusions does not establish that one asset option is feasible.

Financial advice, a spending allocation, an asset decision and equipment-work permission can also be mistaken for one approval.

### EAM.12:3 - Forces

Integration must preserve specialist limits while giving the decision maker a usable answer. Waiting for every conceivable result can postpone sufficient advice; omitting one decisive condition can make implementation unjustified. Authority may be distributed even when one committee makes the portfolio choice.

### EAM.12:4 - Solution

Name the decision and recipient. Establish whether the practitioner is asked to recommend an option, select it within delegated scope or authorize a specified action. Recover the actual basis and limits of the relevant authority when the requested conclusion relies on it.

For each specialist result used, match the asset, configuration, receiving service, horizon and proposed intervention. Use the part the decision or its justification needs: a condition account, qualified capacity, intervention scope, cost estimate, funding allocation or outage arrangement. Use the specialist’s result for this case when applying the framework guidance.

Resolve conflicting assumptions before combining conclusions. If engineering supports one duty and the operating proposal requires another, obtain an applicable result or keep that option conditional. If two estimates include the same expense, count it once. Preserve material uncertainty and missing results in the recommendation.

Distinguish advice from the conditions it uses. A finance practitioner can estimate cost and assess affordability against a funding allocation; the allocation sets the spending limit. A service mandate states the required delivery; engineering evidence supports what an arrangement can deliver. Identify who has the authority to change the allocation or mandate. A revised allocation or mandate alone does not establish that the proposed arrangement can deliver the service under the conditions of use.

Give the commissioned recipient the supported option, reasons, conditions and displaced alternatives. Submit them to the decision holder when submission is part of the assignment or required by an applicable duty. A concise recommendation can be sufficient. When uncertainty affects the decision or its grounds, identify the missing result and what, if anything, warrants further inquiry.

The authorized decision maker selects an asset option within the actual spending, service and other applicable conditions. State what was selected and the conditions of its use. If asked whether a specified action is authorized, check which rule or decision applies, to whom and on what terms. If entrusted with granting or withholding permission, apply those terms within your authority and make the decision known as required. Maintenance and operating authorities separately settle the permissions for protected work and resumption when that work is to occur.

State whether you are giving advice, making or reporting a choice or permission decision, or identifying a decision still to be made. When a relied-on result, authority, configuration, duty or condition changes, identify the work it affects, what the decision still permits and what must wait. Does the decision itself provide for a stop or a change? If a further act is required, take the affected choice to whoever can amend or withdraw the decision while there is still time. Trace any changed instruction to those about to commit resources or interrupt service.

### EAM.12:5 - Archetypal Grounding

In the constructed CityWater case, the funding board allocates €8 million capital, €0.60 million initial operating expenditure and €3 million annually. The water-service authority sets the required delivery and has authority over its mandate. The infrastructure committee selects the asset programme within those conditions.

The EAM team recommends refurbishing A and B, modifying C and continuing D under its supported policy. The combination uses €7 million capital, €0.50 million initially for operation, €1.85 million annually and eight available work days. The finance practitioner checks those amounts against the allocations. The operating and engineering results qualify service and technical feasibility for the proposed work.

Sending that recommendation answers the committee's request for advice. If the committee then selects it within its authority, the team can report the authorized asset programme. Isolating D and resuming service require the permissions that apply to this intervention. If finance assessed leasing service for C and replacing D instead, check the figures for modifying C and keeping D before relying on that assessment.

### EAM.12:6 - Bias-Annotation

A powerful specialist or committee can make its preferred criterion appear universal. Preserve the source and scope of the conditions used, the interests affected and the decision rights of other participants. An estimate from a recognized expert still needs to concern this option.

### EAM.12:7 - Conformance Checklist

Do all relied-on results apply to the same option and use? Is the result advice, selection or authorization, with its actual recipient and scope? Are financial evidence, spending allocation, service obligation and technical support distinct? Using the recommendation and the terms available to the recipient, which steps could go ahead and which still need evidence or permission?

### EAM.12:8 - Common Anti-Patterns and How to Avoid Them

Collecting favorable signatures without reconciling their assumptions leaves the option unsupported. Compare the relevant content of the results.

Using a budget approval as permission to operate or isolate equipment changes the scope of authority. Obtain the decision for the actual act when it is needed.

### EAM.12:9 - Consequences

The recipient gets one usable answer with its reasons and conditions. Some decisions remain conditional while adequate advice is delivered. The comparison can identify the missing result to seek and who remains responsible for implementation.

### EAM.12:10 - Architectural Rationale

The pattern integrates results at the asset decision because no single specialty owns all of its premises. It preserves the actual distribution of authority. Separating the requested result from later actions allows adequate advice to complete the request for it.

### EAM.12:11 - SoTA-Echoing

The common professional source account connects asset value decisions to multidisciplinary contributions. This pattern favors content reconciliation over a generic approval checklist.

### EAM.12:12 - Relations

[EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md)–[EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) provide reconciled alternatives, combinations and timing. [MNT.6](../../engineering-dpf-suite/mnt/17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) and [MNT.7](../../engineering-dpf-suite/mnt/18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) supply their maintenance results; [OPS.10](../ops/40-ops-10---qualify-operating-capacity-under-variability.md) supplies the relevant service comparison; [SYSE.13](../../engineering-dpf-suite/syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) supports configuration applicability. [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) supports useful advice and proportionate evidence demands.

### EAM.12:End
