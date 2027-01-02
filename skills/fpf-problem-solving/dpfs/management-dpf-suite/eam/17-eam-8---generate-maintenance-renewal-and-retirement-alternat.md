## EAM.8 - Generate Maintenance, Renewal, and Retirement Alternatives

> **Type:** Method
> **Status:** Stable

### EAM.8:1 - Problem frame

Use this pattern when an engineered asset's future use is in question: retain it with maintenance, renew it, replace it, repurpose it or withdraw it. A feasible repair has been proposed, but the decision maker needs comparable asset policies over the relevant service horizon.

Return supported or explicitly conditional alternatives, with the consequences needed for value comparison. An adequate existing set can be reused. If the only question is which intervention maintains the already chosen function, the maintenance recommendation may answer it directly.

### EAM.8:2 - Problem

A repair estimate describes one intervention. It can omit years of energy, inspection, support and further work. A replacement estimate can omit commissioning, service interruption, exit cost or remaining value. Comparing those estimates as if they described the same service policy produces a misleading choice.

Continued use can also become a fictitious zero-cost alternative when its required maintenance and fallback are omitted. Ending a spreadsheet after two years does not establish that the asset stops working then or that its remaining contribution is worthless.

### EAM.8:3 - Forces

Early replacement can reduce continuing burden but discard useful service life. Renewal can preserve infrastructure while retaining a limiting design. Withdrawal can avoid future cost while removing a needed contribution. Long-horizon comparisons need enough detail to expose those consequences while retaining uncertainty about future duty and condition.

### EAM.8:4 - Solution



#### EAM.8:4.1 - Establish the service that each policy must support


Recover the required service, asset configuration and horizon. Use the relevant condition and diagnostic account to establish which maintained-use responses are supported. [MNT.4](../../engineering-dpf-suite/mnt/15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) supplies condition interpretation; [MNT.6](../../engineering-dpf-suite/mnt/17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) supplies the diagnosis and intervention recommendation. Their result must apply to this asset and proposed duty.

Describe each policy over its service horizon. A continued-use policy includes its initial intervention, recurring maintenance, permitted duty, contingency and exit conditions. A renewal policy states what capability or useful life it changes. Replacement includes the new asset's integration and the old asset's disposition. Repurposing names the different receiving use; withdrawal names how a still-required service will be supplied or the decision that ends that requirement.

Lay out the period covered by each technical qualification. An initial repair supported for three years cannot by itself supply a four-year policy. Obtain the further intervention, replacement or service alternative that closes the remaining interval. Where the state of the asset determines when to intervene, use the maintenance assessment to establish how long intervention can wait. Identify what to observe and which finding calls for action, using the relation to service performance or seeking a specialist’s judgement (MNT.4). Allow for inspection intervals, reporting and the time the response will take. Check that the trigger will give enough warning and that service can continue under the agreed terms while the team responds. For a forecast state the assumed duty of the equipment and the process that could impair its performance.

Keep technical eligibility separate from preference. Label an option conditional when a decisive engineering, support or permission result is missing. A proposal can be worth discussing while that result is sought, but it cannot be treated as a feasible immediate act.



#### EAM.8:4.2 - Construct the dated consequence account


Follow the work and use whose differences matter to the requested comparison. These can include initial preparation and integration, recurring operation and support, subsequent interventions, interruptions and temporary provision, and the intended ending. Attach each consequence to its cause and date. For an intervention, include the entire outage through the return to service. If you need to determine its duration, use [MNT.7](../../engineering-dpf-suite/mnt/18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md). The physical repair can take less time than the service interruption. Carry the resulting work and service conditions into EAM.11.

Determine the economic consequences at the precision the question requires. An agreed whole-service price or a bound on the difference between complete policies can settle preference without a breakdown of each cost. [FIN.6](../fin/19-fin-6---value-capital-projects.md) develops a dated incremental cash account: compare the proposed policy with its actual alternative, include changed operating and investment cash, and distinguish historical expenditure from future avoidable consequences. Identify the asset and configuration, receiving service, comparison perspective and date, price and discount-rate basis, relevant tax and financing treatment, and ending premise. Where the comparison relies on a financial contribution from another party, obtain the amounts, dates, assumptions and limits it needs. Use corporate-finance assumptions where they apply to the receiving case.

A recurring service price may already include maintenance, response or replacement. Check those inclusions before adding separate allowances. Conversely, a required future overhaul is still a consequence when it falls outside the current capital request. Preserve unpriced service loss, safety, environmental or other material consequences for [EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md) instead of silently treating them as zero. A finance result values the stated policy; it does not establish that the policy can supply the service.



#### EAM.8:4.3 - Reconcile horizon and ending


Place the alternatives on a common service and analysis horizon. Where a technical life falls short, establish how service can continue to the required horizon. Where useful life remains, account for it on the applicable ending premise. A repeating replacement chain needs supported availability, duty and cost assumptions; extending an annuity factor cannot supply them.

Distinguish the end of the study from the end of use. If the asset continues beyond the explicit account, account for the remaining value and support on the basis of that continued use. Equal remaining amounts may cancel in a comparison. If their possible difference is too small to alter the choice, a justified bound can settle it. Estimating the remaining value itself requires grounds for the amount requested. [FIN.7](../fin/20-fin-7---value-assets-and-the-corporation.md) develops valuation under a stated continued-use or disposal premise. If the asset will be withdrawn, use realizable proceeds and the dated cost of disconnection, disposal, closure or replacement service as applicable. Book value alone supplies neither answer. Do not add liquidation proceeds for resources whose continuing use is already included in the terminal value.

When only the end of the explicit table moves, value all the cash left outside it, including the original ending consequences, at the new endpoint. Use inflows less outflows for this net value. With the same constant annual rate, discounting a payment back to the endpoint and then to today discounts it for exactly the same number of years as before. With dated discount factors, divide the factor to today for each later payment by the factor to today for the endpoint. Subtract the resulting net value, discounted to today, from the present cost of the explicit part. The whole policy's present cost remains the same. If a supplied valuation disagrees, use [FIN.7](../fin/20-fin-7---value-assets-and-the-corporation.md) to identify the changed cash, dates, rights or assumptions before relying on it.

Use constant prices with a real discount rate, or a consistent current-price basis with its corresponding rate. Changing the required service horizon calls for reconsidering which interventions occur, which support still applies and what ending is being valued. If the service itself ends, reconsider withdrawal and other alternatives.



#### EAM.8:4.4 - Return comparable choices and their conditions


When a comparison is due, compare eligible policies using the applicable criterion in EAM.9. Return their service and configuration, dated work and consequences, ending premise, technical support and material conditions. [EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md) can then combine them without losing a later funding need or counting shared work twice.

Return the alternatives needed for the requested decision. Showing one feasible way requires grounds for that policy. Recommending a best policy requires a comparison or other grounds covering the permitted choices. Obtain more diagnosis or costing when its attainable answer can change eligibility, preference or another part of the commission enough to justify its burden. If EAM.13 reports a change in duty, price or support, revise the affected policies and inform those who use them.

### EAM.8:5 - Archetypal Grounding



#### EAM.8:5.1 - Constructing a four-year policy


Consider a separate constructed asset E supplying the same required service under two technically qualified policies. All amounts are constant-price €million; the comparison uses a 3% real rate, year-end cash and sufficient resources for either policy. Tax and financing differences are held equal.

Policy X retains E: initial work costs 0.40 and supports its duty through year three; a 0.90 overhaul at the end of year three supplies the further support needed for year four. Policy Y replaces E initially for 1.50 and has qualified support throughout the four years. The following account includes recurring operation and routine maintenance separately from the overhaul.

| Consequence and date | Retain and overhaul X | Replace Y |
| --- | ---: | ---: |
| Initial work at year zero | 0.40 | 1.50 |
| Recurring cost at each year end, years 1–4 | 0.30 | 0.15 |
| Further work at the end of year three | 0.90 | 0 |
| Value of continued use at the end of year four | 0.20 | 0.50 |

The teaching qualifications include permitted eight-hour work windows and temporary service sufficient to preserve the requirement during initial work and X's later overhaul. The corresponding costs are included in the initial and overhaul amounts. That makes the policies service-comparable; omitting the later window or temporary provision would leave X conditional. No other material consequence distinguishes the eligible policies in this example.

At 3%, the four-year annuity factor is 3.717098, the year-three discount factor 0.915142 and the year-four factor 0.888487. X's present cost is `0.40 + 0.30 × 3.717098 + 0.90 × 0.915142 − 0.20 × 0.888487 = 2.161060`. Y's is `1.50 + 0.15 × 3.717098 − 0.50 × 0.888487 = 1.613321`. Replacement has the lower comparable cost. Omitting the overhaul would report X as 1.337432 and reverse the recommendation while removing the work needed to support year four.

Now move the end of the explicit cash table to year two, keeping both complete policies, the required service, the rate and all later amounts unchanged. Express the remaining year-three and year-four cash, including the stated year-four continuing value, as an equivalent net value at year two:

- X: `V_X(2) = −(0.30 + 0.90)/1.03 + (0.20 − 0.30)/1.03² ≈ −1.259308`.
- Y: `V_Y(2) = −0.15/1.03 + (0.50 − 0.15)/1.03² ≈ 0.184278`.

These values represent the same remaining account on the cost-comparison basis. X's negative value means its later support payments exceed its discounted year-four continuing value. The common required service remains the same and its equal benefits are outside both cost accounts. The calculation does not estimate a sale price.

Let `a₂ = 1/1.03 + 1/1.03²` and `d₂ = 1/1.03²`. Using unrounded values, the shortened explicit accounts give X: `0.40 + 0.30 × a₂ − V_X(2) × d₂ = 2.161060`; Y: `1.50 + 0.15 × a₂ − V_Y(2) × d₂ = 1.613321`. Replacement remains cheaper. Moving the table boundary has moved later consequences into the ending value; it has removed neither their cost nor their service obligations. A different supplied appraisal needs reconciliation of its changed assumptions before it can support a different recommendation.

Actual withdrawal at year two is another case. If the authority ends the service and X incurs a net exit cost of 0.10 while Y yields net sale proceeds of 0.60, replace the continuing values with those consequences. Present costs are then 1.068300 and 1.221463. X is cheaper under the revised assumptions: service ends in year two, there is no year-three obligation, and the exit costs and sale proceeds replace the continuing values. If the service remains required, withdrawal alone is incomplete: a qualified replacement service and its consequences must join the policy.



#### EAM.8:5.2 - Comparing the complete supplied policies for D


For the constructed D case, both policies supply the same required service for five years under their stated engineering qualifications. Continued use needs €0.50 million initially as operating expenditure and €1.00 million at each year end, with zero terminal value. Replacement needs €3.00 million capital, €0.35 million each year and has €1.20 million terminal value.

At a 3% real rate, the five-year annuity factor is 4.579707 and the terminal factor is 0.862609. The comparable present costs are 0.50 + 1.00 × 4.579707 = 5.079707 and 3.00 + 0.35 × 4.579707 − 1.20 × 0.862609 = 3.567767 million. On cost alone, replacement is preferable when both options are eligible and resources are available.

The continued-use policy is supported for the stated horizon; a one-year forecast alone would not justify five-year use. If a new finding invalidates that support, the practitioner marks the policy ineligible before comparing cost. If instead the service is no longer required, withdrawal becomes a new alternative with its own exit consequences. [EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md) examines D's choice together with competing assets.

### EAM.8:6 - Bias-Annotation

Retaining an asset can be favored because its purchase cost is remembered; replacing it can be favored because a supplier reports only purchase savings. Use the same receiving service and future-cost boundary, and disclose where data come from interested parties.

### EAM.8:7 - Conformance Checklist

Trace each policy from the required service through the intervals covered, later work and ending. Are its cash dates, unpriced consequences, horizon and valuation premise compatible? Match each interval to the technical qualification, support and permissions available for it. Which option still depends on a missing result and what would settle it?

### EAM.8:8 - Common Anti-Patterns and How to Avoid Them

Treating “do nothing” as free hides maintenance and service consequences. Write the actual continued-use policy.

Treating a maintenance recommendation as the asset decision loses alternative service and lifetime-value questions. Preserve the recommendation and compare its policy with the other relevant options.

Using a valuation for a different date or continuation can create a false change in preference. Reconcile the remaining cash and ending premise before comparing.

### EAM.8:9 - Consequences

Decision makers receive alternatives they can compare, explain and recalculate. Some options are excluded, some remain conditional and some investigations stop. If an intervention is selected, establish who will carry it out, who will verify functioning and who can accept control or permit resumed use under the applicable terms.

### EAM.8:10 - Architectural Rationale

The asset decision maker uses the engineering assessment of continued operation to compare the value of the alternatives. A policy description exposes continuing consequences that a list of interventions hides. Keeping repurposing and withdrawal available lets the decision maker compare either with replacement.

### EAM.8:11 - SoTA-Echoing

NIST HB135e2025, chapter 4, develops the timing of initial, recurring, replacement and residual consequences on a common study period. That discipline supports the dated account here; its federal rates and programme rules are not adopted. A payback-only screen loses later support and the ending premise.

[FIN.6](../fin/19-fin-6---value-capital-projects.md) explains how to construct the incremental financial account, and [FIN.7](../fin/20-fin-7---value-assets-and-the-corporation.md) explains how to value continued use or disposal. Use an existing qualified answer if it suffices. When the account or appraisal still needs to be constructed, use the corresponding method to do that work. EAM connects those returns to the technically supported asset policy.

### EAM.8:12 - Relations

[EAM.3](12-eam-3---establish-the-asset-information-and-configuration-ba.md) and [EAM.5](14-eam-5---assess-asset-condition-and-performance.md) supply applicable asset and condition information. [MNT.6](../../engineering-dpf-suite/mnt/17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) supplies the maintenance recommendation and [MNT.7](../../engineering-dpf-suite/mnt/18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) the whole intervention and return. [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md) supplies alternative ways of obtaining a changed service contribution. [FIN.6](../fin/19-fin-6---value-capital-projects.md) and [FIN.7](../fin/20-fin-7---value-assets-and-the-corporation.md) supply the dated financial account and qualified ending value; their perspective and conditions must match the asset policy. [EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md) compares the policies, [EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md) tests combinations and [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) tests timing. [EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) returns changed premises. [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) governs the worth of further inquiry.

### EAM.8:End
