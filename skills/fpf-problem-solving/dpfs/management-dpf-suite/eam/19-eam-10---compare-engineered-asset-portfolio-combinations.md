## EAM.10 - Compare Engineered-Asset Portfolio Combinations

> **Type:** Method
> **Status:** Stable

### EAM.10:1 - Problem frame

Use this pattern when asset choices compete for shared funding, service, people, outages or other resources. Several individually attractive projects cannot all be performed, choosing one changes the feasible alternatives for another, or performing them together changes their consequences.

Begin with what was asked about the combination and which constraints apply to it. For one feasible programme, establish a combination that delivers the required service within the available resources. To recommend a preferred programme, compare it with the relevant alternatives. If the request concerns the full set of non-dominated options or the absence of a feasible one, cover the admitted choices. An isolated single-asset comparison can remain in EAM.9.

### EAM.10:2 - Problem

Ranking assets by condition or ranking projects by a benefit ratio can miss a better feasible combination. Options can be indivisible, mutually exclusive or dependent. A low-capital alternative at one station can release funding for a valuable option elsewhere, while separate project approval hides that interaction.

Adding standalone costs can also count shared preparation twice or omit a cost caused by the combination. Calling the difference a portfolio saving without identifying its cause leaves the decision dependent on an unsupported discount.

### EAM.10:3 - Forces

Shared allocation must preserve required service and technical eligibility while comparing value. A more complete model can reveal a better combination but costs effort and relies on input quality. Deferral can preserve flexibility or create unacceptable risk, depending on its supported policy.

### EAM.10:4 - Solution



#### EAM.10:4.1 - Define complete choices and different kinds of coupling


State the portfolio scope, requested result and horizon. Recover the alternatives and their eligibility from [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md)–EAM.9. Identify which choices are mutually exclusive, mandatory, optional or dependent, and why. Include continued use or no new work when it is a qualified alternative. An omitted asset can still matter through a shared service or resource.

Distinguish three questions about a proposed combination. A prerequisite or exclusion determines which selections can coexist: a new unit may need an enabling connection, while two replacements for the same role may be mutually exclusive. A shared resource limit constrains the work or use at a particular time: two eligible jobs may need the same crew or exceed an outage allowance. A joint consequence changes what happens when the choices are taken together: common mobilization may reduce cost, while simultaneous demand can require additional provision. One arrangement can create all three, but each needs its own evidence.

For each material relation, identify the affected alternatives, its operating or engineering cause, the time and conditions under which it holds, and the resulting constraint or consequence. [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md) supplies service and dependency conditions. A promised saving cannot make a combination technically eligible.



#### EAM.10:4.2 - Construct the whole consequence account


Start from compatible policies on the same service boundary, perspective and horizon. If an omitted later duty or ending could change the result, establish its consequences through EAM.8 or obtain a sufficient bound. Then describe what work and service the combination entails. Identify shared preparation, enabling work, recurring operation, temporary service and ending consequences. Use the price and conditions for the complete package when they already settle the choice. Obtain component amounts and dates when they can change eligibility, the comparison or the recipient’s next action.

**What do we save by combining the work?** Compare two attainable plans for the same service. Subtract the cost of doing the work separately from the joint cost. Count continuing costs once in each plan. To isolate the interaction between jobs, take `ΔC = cost with the work − baseline cost` from one common baseline for each job and for the package. The joint adjustment `ΔC(package) − Σ ΔC(job)` gives the same difference when the separate plan adds exactly those increments. A negative difference gives the saving. Adding full estimates can count continuing costs several times. A job can have a price even when it cannot provide the service alone. Where only the package can be priced, use its cost and leave the separate comparison open. Establish which costs change, for whom and when. Use [FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) for dated differences, valuation and funding limits.

Count each shared consequence once. If two estimates each contain the same mobilization, the combination that uses one mobilization retains one payment. With the same mobilization charge in three estimates, deducting it once for every pair would erase all three charges. Keep one for the shared visit. If sharing requires extra supervision or temporary service, include that cost too. An allocation of common cost among departments does not by itself create a saving in the whole payment.

Keep unpriced consequences visible. Shared disruption can change a service or environmental result even when the expenditure sum is unchanged. Use [EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md)'s actual criteria to compare those consequences; a cash adjustment cannot silently settle them. When the combination changes a demand or recovery premise, return that premise to [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) or [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md) before relying on its qualification.



#### EAM.10:4.3 - Test constraints and compare the feasible combinations


Write the constraints at the whole-combination scope. Separate initial capital, initial operating expenditure and recurring operating envelopes where they are different decisions. Include later commitments when they bind: the year-three overhaul in an [EAM.8](17-eam-8---generate-maintenance-renewal-and-retirement-alternat.md) policy needs its funding, crew and service window at that time. A low initial outlay does not establish that later provision. Do not count a resource twice or assume unused funding must be spent.

For a request to find one feasible programme, return a combination that meets all applicable conditions. For the cheapest programme or the best value under a stated rule, cover the competing choices. A feasible option attaining a valid lower cost bound settles the minimum. To identify every option attaining it, also account for ties. CityWater has exactly two choices at each of four stations. Comparing the sixteen combinations is practical and covers that shortlist. In another case, identify the permitted no-work, single and combined choices from the service requirements. Exclude a class of options by a supported prerequisite or bound. Establish timing through EAM.11 when it could invalidate an otherwise eligible option.

For a larger problem, select an optimization or scenario method whose objective, choices, constraints and interactions represent the actual question. Specify what is selectable, which selections imply or exclude others, dated resource use and the joint effects. Model contingent actions with the information available when each action is chosen; the combination cannot assume different early choices for future outcomes that are not yet known. A mathematical optimum applies to the represented set and basis.

When the commission asks for a preference, compare eligible combinations using the applicable value criteria. When required service and other material consequences are equal, minimize total present cost. Otherwise preserve justified trade-offs or a non-dominated set. A cheaper programme that requires more scarce resources does not automatically dominate a dearer one.



#### EAM.10:4.4 - Explain the choice and the condition that could change it


For a commission to find a workable programme, give one and show how its commitments fit together. If the question asks whether any exists, a bound or another sufficient argument can settle it. A negative answer must exclude every permitted combination. If the available evidence leaves both outcomes possible, identify what remains to be settled. For a preference, also explain which material alternatives it displaces. Test a changed funding limit, engineering qualification, demand driver, shared-work condition or resource date when it could alter the answer. Use coherent conditions across the combination; a common disruption cannot be favorable for one component and absent for another without grounds. Price a shared visit where feasible. Keep separate visits in the comparison where they remain contenders. If sharing is uncertain, compare both outcomes. Credit a single visit to the works actually performed only when their records establish that they shared it.

Return the requested finding or recommendation, the service and resource consequences it depends on and any uncertainty that can change its use to [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) and EAM.12. [EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) later returns observations to the premise they affect. If a missing shared-work fact can change the choice, obtain it only when its attainable answer warrants the inquiry's full burden. A project that remains locally useful can be deferred for a qualified portfolio reason without being relabelled technically poor.

### EAM.10:5 - Archetypal Grounding



#### EAM.10:5.1 - A shared operation changes the comparison


Consider a separate constructed service requirement. Two interventions P and Q together and a different complete solution Z are both qualified to supply it over the same horizon. P or Q alone is insufficient. Their subsequent operating, ending and other material consequences are equal; all different costs are payable now in €million, and funding is sufficient for either whole solution. Thus their initial cost difference decides this bounded comparison.

P costs 2.0, including 0.2 mobilization, and Q also costs 2.0 including 0.2. Z costs 3.9. The operating practitioner establishes that P and Q can be performed sequentially during one qualified visit, using one 0.2 mobilization. Required service remains supported during the work; the shared visit incurs no additional consequence outside the supplied account.

| Whole choice | Separate estimate | Joint adjustment | Comparable cost |
| --- | ---: | ---: | ---: |
| P and Q with one mobilization | 4.0 | −0.2 | 3.8 |
| Complete solution Z | 3.9 | 0 | 3.9 |

The whole P+Q estimate is `1.8 + 1.8 + 0.2 = 3.8`. Sharing a mobilization removes 0.2 from the estimate for doing P and Q separately. Compared with Z at 3.9, the feasible joint plan saves an estimated 0.1 and can be chosen on that basis. To report the eventual expenditure, recover the work and charges incurred. To report a realized saving, also establish what the relevant alternative would have cost for the same service.

Suppose incompatible access windows require two visits and two mobilizations. P+Q returns to 4.0 and Z becomes cheaper at 3.9. If instead the proposed shared visit fails the service condition, remove that arrangement as ineligible and compare any qualified two-visit arrangement with Z. Reducing its price cannot repair the lost service. [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) establishes which visit arrangement is feasible; [EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md) uses its consequences.

Before applying a saving to CityWater’s station jobs, establish what work they could share, whether service would be maintained, and how their joint costs would change.



#### EAM.10:5.2 - The sixteen supplied CityWater combinations


The common CityWater application supplies four two-option choices. Initial capital must not exceed €8 million, initial operating expenditure €0.60 million, annual operation €3 million and the available team/outage time twelve days. All amounts and eligibility results are constructed.

FFMK—refurbish A and B, modify C, continue D—uses €7 million capital, €0.50 million initially for operation, €1.85 million annually and eight days. Its present cost is €14.592284 million, the lowest among the declared eligible combinations. EAM.Application:2 shows all sixteen combinations.

Adding D replacement while retaining the other choices gives FFMR: €10 million capital and lower present cost of €13.080344 million. It is infeasible at the €8 million allocation. Switching C to leased service permits D replacement within capital, but FFLR costs €15.350138 million overall.

If the funding board raises capital to €10 million, FFMR becomes preferred. If D continuation instead loses its engineering qualification, FFLR becomes preferred at the original limits.

### EAM.10:6 - Bias-Annotation

A portfolio objective can conceal which users bear losses and which costs are left outside the model. Document material omissions and the authority for trade-offs. Model size and numerical precision do not establish that the options or consequences are complete.

### EAM.10:7 - Conformance Checklist

Does the result establish the claim made about the portfolio? For a proposed programme, can its service and resource commitments be met at the required times? For a finding that there is no feasible programme, do the grounds cover all permitted combinations? For preference, can the recipient follow the comparison or the bound that covers the alternatives within the commission? What changes between the two plans? Is each shared cost counted once in the plan that incurs it? For a claim to list every best option, have all possible ties been accounted for?

### EAM.10:8 - Common Anti-Patterns and How to Avoid Them

Funding the highest-ranked items until money runs out can miss a feasible combination of different options. Evaluate the relevant combinations.

Accepting each project separately does not establish the shared condition. Determine the combined demands and consequences, then test their dependencies at portfolio scope.

A generic synergy percentage hides which work or cash changes. Reconcile the whole account with the separate accounts and retain the conditions that make the difference possible.

### EAM.10:9 - Consequences

The portfolio can deliver more useful service or value within actual constraints. Some individually preferred projects are displaced. The recommendation depends on the eligible options, the model of their consequences and evidence of feasibility. Starting work requires the applicable authorization.

### EAM.10:10 - Architectural Rationale

The combination is the subject because shared constraints and joint consequences can change which option should be selected at each asset. This differs from both single-asset value comparison and maintenance scheduling. Enumeration is selected for small cases because the assumptions and omitted alternatives remain inspectable.

### EAM.10:11 - SoTA-Echoing

NIST HB135e2025, chapters 4, 7 and 8, supplies common-period costing, comparison of alternatives and programmes, and sensitivity reasoning. Those operations support the explicit consequence comparison; its federal rates and programme rules are outside this use.

[FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) develops whole incremental cash under interactions, dated constraints and service continuations. Its B+C example shows that a negative joint cash effect can reverse the allocation even when the combined initial funding remains feasible. Use that financial construction together with the actual engineering and operating conditions; financial interaction and physical feasibility answer different questions.

Enumeration suits a small indivisible shortlist. For one capital limit and independent, divisible investments with constant returns to scale, [FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) explains ranking by value per unit of capital. Ranking can also settle a choice of independent, equally costly indivisible jobs with additive value under that sole limit. To maximise total value, take the highest positive contributions that fit. Exchanging a chosen job for an omitted one costs as much and cannot improve value. Different costs, minimum scale, interactions or later funding needs can defeat the ranking. Establish why it works before applying an asset score.

An optimizer can help when enumerating a larger set becomes burdensome, provided the actual selection rules, interactions, dates and criteria can be represented. If a consequential relation remains unqualified, retain that uncertainty or obtain the missing result.

### EAM.10:12 - Relations

[EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md)–[EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md) supply supported policies and comparison criteria. [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) supplies applicable demand; [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md) supplies service and dependency conditions. [FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) supplies compatible joint financial consequences and dated funding comparison. [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) establishes timing; [EAM.12](21-eam-12---integrate-specialist-results-for-an-asset-recommend.md) receives the recommendation for decision; [EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) returns changed premises. [FPF C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) supports multi-criterion comparison, and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) supports proportionate additional inquiry.

### EAM.10:End
