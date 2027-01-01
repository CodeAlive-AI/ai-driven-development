## D.5 - Bias Audit and Ethical Assurance

> **Type:** D-family bias-audit and ethical-assurance boundary pattern
> **Status:** Stable


**Use this when.** The overall rate looks good. Does it also cover the people who could not apply? You need to examine bias or fairness in a current or intended use, assess its effects on the parties covered by the claim, or establish what an ethical-assurance claim supports.

**Not this pattern when.**

- If the ethical value frame is missing, use `D.1`.
- To identify who may be affected, use `D.2`.
- To describe the sides and tension of an ethical conflict, use `D.3`.
- For mediation or decision use of that conflict, use `D.4`.
- If the question is only evidence, causality, assurance, measurement, or architecture residual without a question about bias, fairness, effects on affected parties, or ethical assurance, use the corresponding subject pattern.

**What goes wrong if missed.** Ordinary technical verification is accepted as sufficient while bias or harm to an affected party remains unexamined.

**What this buys.** A bounded audit conclusion states what was examined, which affected groups and uses it covers, and the limits of its support.

### D.5:1 - Problem Frame

Bias and fairness failures often survive ordinary verification. A metric may be accurate while hiding subgroup harm. A model may be predictive while reproducing past exclusion. A policy may look neutral while moving cost to people or groups who were not represented in the evidence. A publication may look technically clear while licensing a harmful use.

Start with the claim about bias, fairness or impact, a complaint or a proposal. For a proposal alone, identify who would be affected and how (D.2). For a service, work through a possible request from the first attempt to use it. Look for a difference in what those affected have to supply, the service they can get or the loss they might bear. Include those who cannot even apply. Use an applicable promise or a stated value premise (D.1) to explain which difference matters. Then check what the intended use requires the evidence to show. Use C.28 for a causal-fairness claim and B.3 for an assurance claim.

### D.5:1.0 - Problem

The failure is to treat technical verification as sufficient for a fairness or ethical-assurance conclusion without identifying the audited object, the parties whose treatment is at issue and the intended use. Examine the evidence and any mitigation or residual on which that conclusion relies.

### D.5:1.1 - Forces

| Force | Tension |
| --- | --- |
| Ordinary verification vs. subgroup harm | Ordinary verification can leave bias or harm to particular groups unexamined. |
| Bounded answer vs. stronger reliance | A concern may need only a qualified answer; a release or assurance claim can need a fuller account of the basis, mitigations, and residuals it relies on. |
| Fairness wording vs. causal claim | Metric disparity, associative fairness, interventional fairness, and counterfactual fairness are different claims. |
| Assurance relation vs. ethical permission | Assurance can record examined evidence and residuals, but cannot turn unresolved bias or harm into moral authorization. |
| Connected audit vs. distinct supporting claims | Use the methods needed for measurement, causal support, assurance or ethical conflict; connect their results through the audit question and intended use. |

### D.5:2 - Solution

What is being audited, whose treatment or protection is at issue, and what must the answer support? Give the result warranted by the available basis, with the affected groups and limitations that change that use. A metric comparison can finish at its qualified measurement result; recognizing a value conflict returns to `D.3` or `D.4`.

For a claim about a group, state what the conclusion attributes to whom. An eligibility rule can establish who is entitled to a service under its stated conditions. If you count departures from a reference decision as errors, follow the reference back to the rule and the information used to make it. Could both decisions agree because both omit a claim that the terms protect? Apply those terms to such a case. Where they allow either decision, establish separately why a difference would count against the service. Keep the count of disagreements for the question it answers (§2.1). Whether the eligible recipients actually received the service depends on what happened. For a measured rate, identify the unit counted, the numerator and denominator, the period and which eligible units entered the evidence. An overall rate can meet its target while a subgroup misses it. Rates for two overlapping groups can each meet the target while their intersection falls short. Which combinations of circumstances must the claim cover? Check them under the same criterion (§2.1). When the group and its complement partition the same records, subtract the group’s counts from the totals to recover the counts outside it. For weighted totals the weights must carry over. If the estimates are refitted for each group, return to the records and the estimation method. Use the complement for another group only if it covers exactly those remaining records. If the evidence already establishes the required outcome for every member of the covered population, the same member-by-member finding holds within each subgroup. A verified violation can refute such an all-member claim without establishing how frequent the violation is. Use §2.1 when the number of discrepancies in a group or some of the outcomes are unknown. For a different population or period, establish which conditions of the rule or of the empirical comparison still apply.

An intended audit, fairness, or assurance conclusion must satisfy its evidence conditions. A missing basis leaves that conclusion unsupported. Select further investigation and the record it needs for that claim or decision, using §3.1.

A sound audit can establish grounds for retaining a decision, expose a need for revision or identify a risk still awaiting a decision (§5). Use `BiasAuditAssuranceFrame@Context` to organize an audit whose recipient needs to inspect the connection among claims, evidence, constraints, and residuals. The applicable content may already be present in the result being used:

```text
BiasAuditAssuranceFrame@Context:
  auditedEntityOfConcernRef
  intendedUseRef
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?
  affectedPopulationRefs?
  affectedSystemRefs?
  affectedHolonRefs?
  metricOrModelRefs?
  policyOrPublicationRefs?
  biasConcernRefs
  ethicalClaimRefs?
  fairnessClaimRef?
  impactClaimRef?
  causalFairnessUseRef?
  causalUseSupportResultRef?: CausalUseSupportResultRef
  evidenceRefs?
  assuranceClaimRefs?
  assuranceUseRef?
  mitigationOrConstraintRefs?
  acceptedResidualRefs?: remaining risks with the basis and scope of their acceptance (§5)
  admissibleUse
  inadmissibleOverread?
  strongerSourceReturnCondition?
```

The frame organizes the audit account. Include relied-on evidence and any stronger-source return needed by the conclusion.

#### D.5:2.1 - Who could be missing from the count?

**Start before selection.** Identify the affected parties, decisions or occasions the claim covers independently of who could apply, get a decision or report a loss. For a promise of service, start with the terms of eligibility and look for an independent source covering those entitled. Compare who could reach each step with who would leave a record there. If that source also needs an application, it too may miss those whose entitlement you need to check. Follow each party or case as far as the evidence allows and identify where their outcomes could first go unrecorded. Repeat for each proposed procedure. The same recorded total can describe different populations. For a claim about people, trace both their own dealings with the service and [what others did that affected them](02-d-2---identify-who-may-benefit-or-bear-harm.md#d22---solution). One event can affect several people. For each person, which of the events affecting them, alone or together, count as a loss? Before seeking identifying details, check whether [different matches between records and people](../../dpfs/engineering-dpf-suite/sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie541---pattern-use-unfolding) would change the verdict. A complaint establishes that someone complained. To count losses, find out what connects a loss to its discovery and report. An established failure to provide access can itself count against a promise of access even when the later outcome is unknown.

**How many of the known discrepancies could fall in this group?** Among `N` decisions counted once each, `d` disagree with the reference. We know that `n` decisions concern the group but not how many of those `n` disagree. Put as many discrepancies as possible outside the group. Only `N − n` fit there, so at least `max(0, d − (N − n))` must be inside. At most `min(d, n)` fit inside. For any integer `k` between those limits, place `k` discrepancies inside and `d − k` outside. Both fit. This proves attainability when those totals and binary outcomes are the only restrictions. Divide by `n` for the group rate only when `n > 0`.

**Do the subtotals settle the result for people in both groups?** Count the units in both groups, in A alone, in B alone and in neither. Let `a` and `b` count the discrepancies in A and B respectively, including the overlap. If `x` discrepancies lie in both, the four counts in that order must be

`x, a − x, b − x, d − a − b + x`.

Require each count to lie between zero and the number of units in its part. Intersect these bounds on the integer `x`. No common value means the records or assumptions conflict. Otherwise every remaining value works if there are no further restrictions. Place the required number in each part separately. The same argument works for any binary event counted on the same units. With more groups, divide the units by all the memberships that matter and keep the allocations satisfying all the totals together. [Try the two extremes with the same group rates](05-d-5---bias-audit-and-ethical-assurance.md#d56---archetypal-grounding-worked-slice).

**What if some outcomes are missing?** The claim concerns a group of `M` units. Binary outcomes are recorded for `n` of them. If we know that `h` of those outcomes disagree with the reference, the full group can have from `h` to `h + (M − n)` discrepancies. Each additional discrepancy requires one missing outcome. With no other restrictions we can assign any number of the missing outcomes to disagree and the rest to agree. If `h` itself is known only through the totals above, take its lowest possible value for the lower limit and add `M − n` to its highest possible value for the upper limit. Both limits are attainable if the missing outcomes can vary freely with either allocation. Divide by `M` for a rate only when `M > 0`.

**Is there an outcome to count?** When someone never received a decision, a discrepancy between two actual decisions may be undefined. Ask about access or justify a hypothetical comparison separately. If membership or size is uncertain, vary it with the counts under the available evidence.

**Do we need another observation?** Check that at least one allocation fits all the evidence. Subtotals, overlapping groups or a common unknown outcome under two comparisons may rule out a placement. Keep shared facts together. To compare designs, derive the difference under each consistent account. Combining convenient endpoints from separate ranges can describe an impossible difference.

If every value in a valid bound gives the same verdict against the threshold, the exact count is unnecessary for that verdict. A wider bound crossing the threshold leaves work to do. Show two feasible allocations that give different verdicts, or narrow the bound. When two allocations lead to different verdicts, find a case or subtotal on which they differ. Try to establish that fact from a permitted source. To judge whether the observation would suffice, take each reply the source could give, including no reply by the deadline, and check the verdicts still possible then. A test that separates one pair can leave others unresolved.

**How much should the auditor ask for?** Suppose an inquiry is due at `T` discrepancies or more. We have found `c` so far. For that verdict it suffices to establish whether the unexamined cases add at least `T − c`. If the bounds already settle that question, this verdict alone calls for no further count. Obtain a separate count if the audit requires one. Otherwise, where the verdict is still open, look for a reviewer with access to those cases. Check that they can establish the answer, may disclose it and can deliver it in time. See [§6](05-d-5---bias-audit-and-ethical-assurance.md#d56---archetypal-grounding-worked-slice) for how a decision about access changes what we count.

What if [an earlier finding could change](../../dpfs/engineering-dpf-suite/sie/33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1347---reopen-changed-reliance-and-reconnect-the-result)? Suppose the number of discrepancies in the remaining cases stays fixed. We must obtain one report now, based only on that count. Choose a rule that gives the same reply whenever the count is the same. We will learn the revised `c` but have only that report to go on for the rest. List the possible counts for the remaining cases in increasing order. For each possible `c`, mark where the verdict changes along the list. Cut the list at all these marks. Within each part, every possible `c` gives a constant verdict across the counts. Reporting which part contains the count therefore suffices. If every remaining count can occur with every `c`, counts on opposite sides of any cut must give different reports. Otherwise, at the `c` that required the cut, we could receive the same report and need opposite decisions.

**Can we ask for less if the counts depend on one another?** Keep the other sources and what they can tell the auditor fixed while choosing the report. Keep only combinations of findings that can occur together. Could the auditor still need opposite verdicts even with the exact count and the accompanying evidence? If so, no report of the count alone can supply the missing distinction. Otherwise compare two possible counts for the remaining cases. Could the same evidence accompany either count, yet require different verdicts? If so, the report must distinguish them. Repeat for every pair. Divide the counts into groups with no such pair inside a group. Report which group contains the count. This suffices. Two different verdicts on the same evidence would require a pair we kept apart. Check every pair in a group. Even if either count could share a reply with a third, the two may need different replies from each other.

If several verdicts or findings are due, separate a pair whenever **any** of them requires different answers on otherwise identical evidence. Include any answer due before a correction. Use only the evidence available at each deadline. If a required finding depends on more than the count and the accompanying evidence, identify what else is needed.

To find the fewest possible replies that establish the required answers for a finite list of counts, put the first count in a group of its own. Put each successive count in any group it can join or start a new one. Try every such choice, then keep a grouping with the fewest groups. This covers every possible division because each group can start when we reach its first count. Several divisions can use equally few replies and reveal different facts. If the report must also protect information, compare all the divisions that establish those answers against those terms before choosing among them.

Could we ask again in time? Check [what the request itself would reveal](07-d-7---design-a-service-that-protects-those-at-risk.md#d743---what-would-the-first-approach-tell-someone). Who could see both the earlier verdict and a later correction? [What could they learn from the two together](07-d-7---design-a-service-that-protects-those-at-risk.md#d745---can-the-service-honour-all-the-claims-together)? For each observer start with the possibilities their prior knowledge allows. After each visible step keep only those that could give the whole sequence so far. Has a protected fact become certain? Apply the agreed protection even if several answers remain possible. Could someone authorised to examine the cases [provide the verdict without disclosing the count](07-d-7---design-a-service-that-protects-those-at-risk.md#d744---who-could-act-without-disclosing-the-reason)? Check who can use that answer in time and what each observer could still infer from it ([§6](05-d-5---bias-audit-and-ethical-assurance.md#d56---archetypal-grounding-worked-slice)). If duties conflict, [compare the ways of protecting those affected](04-d-4---ethical-mediation-and-decision-use.md#d4211---design-the-protection-with-the-service).

**Could the order reverse in use?** If we know all the decisions in each group, we can count the positive ones without reference labels. To ask how the rate might change, split each group into cases with and without the reference condition. If the rule gives a positive decision at rates `u` and `v` respectively, and the condition holds for a fraction `p`, the positive decision rate is `p u + (1 − p) v`. Each term counts its part of the positives per unit of the whole group. To transfer the comparison, establish which conditional rates still apply and what shares are possible in use. A missing reference outcome can leave even the original split unknown. An empty part contributes zero now and supplies no rate for a later population.

If the prevalence `p` is the same for both groups in each comparison and the conditional rates are fixed, subtract the two expressions. The gap varies linearly with `p`. Check the ends of its allowed interval for the extreme gaps. Opposite signs at attainable ends mean the ordering can reverse. At an excluded endpoint the value is a limit. If the endpoint values or limits have opposite signs, find where the gap vanishes by equating the two rates. For a full interval take the midpoint between that share and each end. The two attainable shares give opposite orders. If only some shares are possible, check that an attainable one lies on each side. If the shares or rates can vary together in other ways, compare the groups under each jointly possible combination. Test a claim about the effect of changing a rule against the previous rule on that same population ([§6](05-d-5---bias-audit-and-ethical-assurance.md#d56---archetypal-grounding-worked-slice)).

**Could one replacement improve both groups despite missing reference decisions?** Take two nonempty groups. Fix the cases and their memberships. Count each case once in each group it belongs to. Compare the current binary rule with each proposed binary rule on the same cases against a common binary reference. Use only rules that can act on the evidence available when the decision falls due. To devise candidates, look for an observable feature shared by mistaken decisions. Find the other decisions, including correct ones, that a proposed change based on that feature would also affect. For a finite comparison of deterministic rules, group cases that look alike on all the information the rule may use. Within each set of indistinguishable cases try one decision for all, even when they belong to different groups under audit. A deterministic rule has to give the same answer on the same information. To cover all the possibilities on these records, test every combination the design permits, including any restrictions connecting the choices. A pattern of corrected mistakes picked out by reading the later findings may be impossible to implement. Suppose the audit requires fewer errors in each group and no increase in the absolute difference between the groups’ positive decision rates. Check the latter directly from the decisions. It uses no reference labels.

For each group subtract newly introduced errors from corrected errors on the cases with known reference decisions. From this gain subtract one for each case with a missing reference decision in that group on which the two rules differ. Where the rules agree, their errors cancel. Where they differ, the replacement can lose at most one. And all these losses occur together if every missing reference decision agrees with the current rule. If this assignment is possible, the resulting lower bounds are exact for every candidate at once. Keep candidates passing the rate test with a positive lower bound in each group. To maximise the guaranteed reduction in error **rate** over a finite list, first check that the bounds are exact and that some candidate passes both tests. Divide each bound by its group size and take the smaller of the two rates of improvement. Both groups gain at least that much. No larger gain is guaranteed for both, since an allowed completion attains the smaller bound. Choose the surviving candidate with the largest such guarantee. [Which changes cost us the guarantee?](05-d-5---bias-audit-and-ethical-assurance.md#d56---archetypal-grounding-worked-slice)

If that assignment is excluded, a positive bound still suffices but a failed test can miss an improvement. What if we know only the number `e` of errors the current rule made on the `n` cases in this group with missing reference decisions? Suppose the replacement reverses `m` of those decisions. At most `n − m` errors can be on cases left unchanged. At least `x = max(0, e − (n − m))` errors must therefore be among the reversals. Correcting `x` and spoiling the other `m − x` gives a lower bound of `2x − m` on the gain from these cases. Add this to the gain on reviewed cases (§6).

The bound is attained if we can place as many errors as possible among the unchanged cases and the rest among the reversals. With only that total to respect, this works for each candidate, possibly with different placements. Where other totals or overlapping groups restrict the placements, compare each candidate over the joint completions that remain possible. If the decision itself can change the outcome being judged, establish what outcomes the two rules would produce (§4). For a change of service, [what else must the recommendation protect?](04-d-4---ethical-mediation-and-decision-use.md#d4211---design-the-protection-with-the-service)

### D.5:3 - Bias and Fairness Recognition

| Claim | What to establish for this use | Neighboring owner |
| --- | --- | --- |
| "This metric shows the system is fair." | Compare the outcomes the claim concerns with what the indicator actually counts. Identify any proxy and why it was chosen. Establish the difference the metric actually shows for this use. Check who could lose in a subgroup despite a good overall comparison (§2.1). | `C.16` for metric construction |
| "This intervention makes outcomes fair." | Compare what would happen under this intervention and its alternative for the population at issue. Specify the fairness criterion. Use §4 and C.28 to identify the causal claim, its supporting evidence and assumptions. Report which conclusion, if any, they warrant for this use and the limits of that support. | `C.28` |
| "The model is unbiased." | From the decision that uses the model, trace who encounters its consequences in access, treatment or the outcome at issue, and who can be screened out before a record exists. Select the comparisons that bear on the claimed protection and establish whose outcomes their records actually cover. Records of applications can suffice for a claim about those applications. | `C.16`, `D.5`, and `A.10` when a source-to-use account is needed |
| "The release is ethically assured." | Separate audit findings, mitigations, accepted residuals, and the assurance or evidence relation. | `B.3`, `D.5` |
| "The policy is acceptable because it helps the whole." | Trace who would need to do, pay for or forgo what to produce that gain. Look for a competing claim even if those bearing the loss have not objected. | `D.2`, `D.3`, `D.4` |

#### D.5:3.1 - Optional Audit Records And Depth

A `BiasRegister@Context` can keep concerns recoverable during ongoing work:

```text
BiasRegister@Context:
  auditedEntityOfConcernRef
  intendedUseRef
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?
  affectedPopulationRefs?
  affectedSystemRefs?
  biasConcernCode
  evidenceRefs
  mitigationOrConstraintRef?
  acceptedResidualRef?: risk accepted for this use and the decision or rule that covers it (§5)
  nextReviewTrigger?
```

Choose depth from the claim and consequence that the recipient needs to judge. A bounded finding, corrected metric statement, or identified conflict can complete the present use, including when it concerns an affected group or appears in a publication. Retain the limitation that prevents that result from being read as a wider fairness or assurance claim.

Use a fuller `BiasAuditReport@Context` when the receiving decision needs to inspect the combined evidence, mitigations, and residuals behind an audit or assurance conclusion. A consequential or reusable causal-fairness audit retains this report and the C.28 support it consumes. A release that relies on a protective claim needs the evidence and audit account required to support that claim. Reuse a matching existing account for the findings it supports. Where the commission orders an independent audit or a named auditor's own examination, establish what that auditor examined, which sources and prior conclusions were supplied and what judgement the auditor reached. After a material change, reopen the claims whose basis or use changed. The report is a Description episteme or publication-use object, with scope and depth set by that reliance.

A concrete indication of harm, a missing basis for an intended claim, or an applicable assurance rule or agreement can make further investigation necessary before that use. Identify the finding needed and who can obtain it. Carry out required checks. For optional inquiry, compare its attainable contribution with its full cost and delay, using `C.11.DUA` if the comparison is unresolved. If the needed basis remains unavailable, state which intended claim remains unsupported and give any feasible narrower use, mitigation, or stop with its conditions.

When exposure, repetition, automation, publication or a change of population affects the consequences, check whether the available examination still supports this use. Trace each change to the first decision it could affect. Who can spot that change while there is time to correct the decision? Arrange for the grounds in question to reach them then. Follow a proposed correction through the affected work again, including the decisions taken before the correction (§5, D.4 §2.1.1). Choose optional work by what it could add to the finding, decision or its grounds. For a disputed safeguard or record, use `C.11.DUA` to identify the hazard, the grounds for the threshold, how much protection the measure offers, whether it is feasible and who bears the burden. Identify any rule or agreement in force and who can amend it.

#### D.5:3.2 - Bias Concern Taxonomy

| Code | Concern | Typical question |
| --- | --- | --- |
| REP | Representation, coverage, sampling, proxy choice, missing group, or shifted population. | Who or what is missing, over-weighted, proxied, or moved out of scope? |
| ALG | Algorithmic, modeling, objective, ranking, optimization, or threshold behavior. | Which model or optimization choice changes outcomes for whom? |
| VIS | What the presentation makes visible or authoritative. | What becomes easy to see, hard to see, or too authoritative by display? |
| MET | Measurement and comparison. | What does the metric count, hide, compare, or turn into a pass or fail claim? |
| LNG | Language, naming, category, definition, group label, or claim wording. | Which words change what can be asserted, counted, blamed, or done? |

One incident can suggest several inquiries. For a change of wording (LNG), trace a case through each definition. If someone disappears from a count, check whose treatment the comparison still covers (REP, MET). Even if the count stays the same, trace what a reader could conclude or do under each name. For a service, would the reader recognise the same entitlement? A name suggesting that an application was refused can hide the fact that the person could never submit it. Check what the reader is shown (VIS) and what the rule actually does (ALG). The codes help locate a concern. Identify the audited object, affected parties, intended use, evidence and any mitigation or accepted risk separately.

### D.5:4 - Causal Fairness Boundary

Compare outcomes recorded for different groups to describe an association. For an interventional claim, compare how outcomes would be distributed under the proposed action and the alternative in question, such as changing a rule or leaving it in force. For a counterfactual claim about the same people or cases, explain how the evidence and assumptions connect what actually happened to what would have happened to them under the alternative. Two accounts can agree on the rates under both rules while disagreeing on who would gain. Spell out which comparison the fairness claim requires. C.28 supplies the causal-use question, rung, estimand, separate support components, common-threat result, and `CausalUseSupportResultRef`. D.5 keeps the bias/fairness audit and its conclusion.

When counterfactual fairness is consequential, reusable, published, or used for assurance, the cited C.28 components expose the additional counterfactual-identifiability assumptions required for that question. If the audit relies on an estimated fairness result, they also expose the estimate and its estimation-consistency result. Missing identification or consistency lowers the C.28 result to `bounded` or `unsupported`; more of the same data does not repair either gap.

When only metric disparity is claimed, give the qualified metric result and stop. When the audit relies on a C.28 result, identify it in the account, using `BiasAuditReport@Context` where §3.1 calls for it. An interventional proxy may support a bounded interventional fairness statement, but it does not establish counterfactual fairness without the required estimand and support components.

The C.28 result is one evidence basis for the audit conclusion. Interpret it within the declared audit scope. A release decision or ethical-assurance claim requires a judgement and supporting basis.

### D.5:5 - Ethical Assurance Boundary

State the protection on which the recipient will rely and the use for which it is claimed. A record can establish the examination that occurred. Use observations or records that support the particular claim about access or participation. For a claim based on people’s accounts, identify whose experience or view they report. A representative can speak within a mandate. To attribute a response, endorsement or assent to a particular person, establish that person’s contribution. To rely on the protection, connect its criterion to the relevant findings, the parties and decisions they cover, the effects of mitigation and the remaining exposure.

**Has anyone accepted the remaining risk?** When the answer affects the audit, identify who can authorize proceeding with that exposure. Check what that party decided. An earlier standing decision may apply. Which risk does it cover, for which parties, for how long and under which safeguards? Compare those terms with the proposed use. If the decision is pending, report the exposure and who still has to decide. Use D.4 when that choice involves an ethical conflict.

Use `B.3` for the assurance relation. Establish the needed evidence and its currentness through the applicable subject and source rules; use `A.10` when the source-to-use relation is implicit or must be made replayable. Use `D.3` to describe an ethical conflict and `D.4` to mediate or use it in a decision. Use `C.30.ILC` when the issue is an architecture residual rather than a bias or fairness audit.

### D.5:6 - Archetypal Grounding (Worked Slice)

**Which applications are missing from the comparison?**

**Example of auditing a claim about a subgroup.** A model for screening job applications agreed with a reviewed reference decision on 90 of 100 applications. Each applicant in the comparison submitted one application, and ten of the applicants belong to the group under review. Apply [§2.1](05-d-5---bias-audit-and-ethical-assurance.md#d521---who-could-be-missing-from-the-count). The ten discrepancies would fit among the ten applications in the group. They would also fit among the other ninety. Agreement in the group could range from zero to ten. A reliable subtotal of agreements for those ten applications, or a count from the corresponding decisions, can establish the observed group rate.

If an auditor signed a supplied total, establish what the auditor checked before treating the signature as evidence of an independent examination. Now allow repeat applications. Suppose exactly two refusals were mistaken. If each refusal calls for a separate review, we can order both without knowing whether the same person applied twice. If a wider inquiry begins exactly when at least two people were wrongly refused, we need that distinction to decide whether to open it (§2.1). An estimate for a wider population needs grounds for extending the comparison and an account of its uncertainty. A judgement about fair treatment also needs a criterion for what counts as fair in that use. People unable to submit an application are outside this calculation. A claim about access must account for them.

Return to one application per applicant. Suppose a separate register identifies twelve people in the group who were entitled to apply, ten of whom applied. All ten received decisions. The model disagrees with the reference on one of those ten. Two people could not submit because the office closed early. There is no screening decision to compare for either person. For the promise of access the office has already failed both of them.

Suppose instead that the other two also applied and received decisions, but reviewers have yet to examine them. The one discrepancy in the first ten leaves one to three possible discrepancies in all twelve. If the group triggers an inquiry at four discrepancies, the threshold cannot be reached. At two, the missing comparisons can make the difference. Did at least one of the last two decisions disagree? For that threshold a reliable yes or no suffices.

Now suppose the finding on the first ten might be corrected from one discrepancy to none. The auditor will learn whether the first finding stands. For the last two, any of the three counts can go with either finding. Only the report will tell the auditor about those two decisions. If the first finding stands, we must distinguish zero further discrepancies from either one or two. If it falls, we must distinguish two from either zero or one. One report on the last two cases, made before we know which verdict to calculate, must therefore distinguish all three counts. It need not name either applicant. Yet a count of two would tell anyone who knew the pair that both decisions differed from the reference. Who should receive the report?

**What if the two counts are linked?** Suppose instead that a separate check guarantees one or two discrepancies in all twelve once the first ten are settled. With no discrepancy in the first ten, the last two contribute one or two. With one in the first ten, they contribute zero or one. Suppose all four combinations are possible and only the final verdict is due. Ask whether exactly **one** of the last two decisions disagrees. If the answer is yes, add one to the confirmed count for the first ten. If the answer is no, the confirmed count tells us whether to add two or zero. The same reply serves for zero and two. We still need to distinguish one from two when the first ten add nothing and zero from one when they add one.

What if the board also needs a provisional decision using the original count of one? For the provisional decision alone, asking whether there was **at least one** more discrepancy would suffice. But if we ask whether there was **exactly one**, the answer “no” still allows zero or two more before we learn whether the original finding stands. Assume we have no other information about the last two decisions. The provisional totals would be one and three, on opposite sides of the threshold. For both decisions together the report must again distinguish all three counts.

**Who could learn the count from the two verdicts alone?** A colleague knows the rule for each decision and considers all four combinations of the two counts possible. The provisional verdict calls for an inquiry. That leaves one or two discrepancies in the last pair. The final verdict says no inquiry is due. On its own it would leave zero or one. Together the verdicts establish exactly one discrepancy in the pair. The colleague can also tell that the finding on the first ten was corrected. Before promising to keep either fact private, check what the colleague can see at both stages ([§2.1](05-d-5---bias-audit-and-ethical-assurance.md#d521---who-could-be-missing-from-the-count), [D.7 §4.5](07-d-7---design-a-service-that-protects-those-at-risk.md#d745---can-the-service-honour-all-the-claims-together)).

**Can two groups each pass while their intersection fails?** In a second audit the four parts in [§2.1](05-d-5---bias-audit-and-ethical-assurance.md#d521---who-could-be-missing-from-the-count) have ten decisions each. There are four errors in total and two in each of A and B. Both meet a ceiling of 10%. The four error counts are `x, 2 − x, 2 − x, x`. For the ten in both groups the rate could be zero, 10% or 20%. For that ceiling it suffices to ask whether both errors in A also occurred in B.

**Could a change of population matter even with known rates?** Two screening teams each check a different group. Among cases meeting the reference condition they flag 90% and 70% respectively. Among the rest they flag 10% and 30%. With half the cases in each group meeting the condition, both flag half. With a quarter in each, the rates are 30% and 40%. With three quarters, they are 70% and 60%. The difference is `0.4p − 0.2` if the conditional rates hold. If reviewers examined only the flagged cases, they could still count the flags. They could miss every case that met the condition and went unflagged. Look for the original intake list before flagging. An independent review including unflagged cases could reveal such omissions. To estimate rates, account for selection into that review and any cases the intake list itself misses (§2.1).

**Which replacement could the auditor support now?** In a separate comparison two disjoint groups have eight cases each, four approved in each. The auditor compares rules specified before the reference review. They use only information available at screening. Six in each group have been reviewed against a fixed binary reference. In each group a proposed rule corrects one mistaken approval and one mistaken refusal, leaving other decisions unchanged. Each approval rate stays at one half. Each group gains two correct decisions whatever the missing labels. Even if the old and new error counts separately admit the same value, the errors on the unreviewed cases cancel in the comparison.

Suppose all combinations of the four missing labels remain possible. A second proposal makes the same corrections but also reverses the two unreviewed decisions in the first group, one approval and one refusal. The approval rates still match. Both old decisions could be correct. The two new errors would then use up the entire gain for that group. The first proposal alone guarantees fewer errors for both groups on these records (§2.1).

Now a reliable audit gives just one more fact. Exactly one of the two old decisions on the unreviewed pair in the first group was wrong. Reversing both corrects one error and introduces one, whichever was wrong. The second proposal now also guarantees a gain of two correct decisions in each group. Knowing which case was wrong would add nothing to that verdict (§2.1).

Now suppose a deterministic replacement can see only the initial decision on each case. For cases initially approved, choose one answer. Do the same for cases initially refused. These two choices give four rules. Keep every decision, reverse every decision, approve everyone or refuse everyone. We cannot change one approval and leave another standing. Neither proposal above is then available. The audit established what the proposed changes would achieve on these cases. It took a separate check to establish whether anyone could make them.

**Example of checking what a decision covers.** Suppose the project board can authorize trials and allocate review time. It approved a parallel comparison with the model’s suggestions hidden from the screeners. It accepted a possible increase in the review team’s workload to investigate discrepancies. If the model’s output were used to reject applications, a classification error could now cost an applicant the chance to be considered. The auditor can cite the trial decision for the parallel comparison. For use in rejection decisions, the auditor reports the changed exposure and checks what authorization, if any, covers it.

The audit conclusion depends on how the model is used, who is affected and which claim the evidence supports. If the team claims counterfactual fairness, C.28 must expose the causal estimand, additional counterfactual-identifiability assumptions, and an estimate with its consistency result when that estimate is relied on. Missing conditions lower the C.28 support result before D.5 decides its audit use. If the audit exposes a conflict between company efficiency and applicant harm across declared scopes, D.3 describes that conflict and D.4 guides its decision use.

### D.5:6.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Audit as document ritual | The report never establishes what the findings mean for the intended use. | State the finding or decision the audit supports and the limits of that use. For an assurance claim, show which protection the evidence supports and what exposure remains (§5). |
| Metric fairness overclaim | A metric comparison is published as causal or counterfactual fairness. | Recover the fairness claim kind. For counterfactual fairness, require C.28 identification assumptions and estimation consistency when an estimate is used before D.5 consumes the support result. |
| Assurance as authorization | Ethical assurance is treated as permission to proceed. | Record assurance as assurance or evidence relation and keep `D.4` and `D.5` use separate. |
| Bias category replaces object | REP, ALG, VIS, MET, or LNG code is treated as the governed object. | Use codes only as concern locators; keep audited EntityOfConcern and intended use explicit. |
| Loss before registration | A service improves its reported rate by turning people away before counting them. | Establish whom the claim covers before selection. Separate an observed denial of access from an unobserved outcome (§2.1). |

### D.5:7 - Conformance Checklist

| ID | What to check | Purpose |
| --- | --- | --- |
| CC-D5-1 | The result names the audited EntityOfConcern, intended use, affected populations or Systems, and the bias, fairness, impact, or ethical concern being answered. Relied-on evidence and material limitations qualify its warranted use. Assurance use, repair return, ClaimScope, and qualification window are explicit when they delimit the audit; record and investigation depth follow the reliance in §3.1. | Keeps audit scope inspectable. |
| CC-D5-2 | Metric, causal fairness, evidence, assurance, publication, and architecture-residual claims use their subject patterns. | Prevents D.5 from swallowing neighboring patterns. |
| CC-D5-3 | State the protection supported by the assurance result. If the account reports acceptance of a remaining risk, which decision covers that risk, the proposed use and those affected? | Distinguishes the finding from authority to proceed and its exercise. |
| CC-D5-4 | If the audit exposes conflicting ethical claims, use D.3 for the conflict description and D.4 for mediation or decision use. | Keeps D.5 connected to the D cluster without replacing it. |

### D.5:3.3 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Ethics ghetto | The findings remain in a separate note. Users cannot tell which decisions they support. | Follow the finding to the affected use. Explain what can continue, what must change and who can accept any remaining exposure. |
| Checklist charade | A checklist is completed without answering the concern about the affected parties, evidence, use, or residuals. | Return the bounded finding or judgement; use a register or report when its content is needed for tracking or reliance. |
| Bias whack-a-mole | One disparity is patched while proxy, representation, metric, visibility, or language concerns move elsewhere. | Follow the change through the decisions, their recipients and any others who bear the consequences. Reopen the concerns whose grounds or consequences it changes and state the use and residual that this supports. |

### D.5:8 - Consequences

A reader can distinguish a supported metric finding from a causal-fairness or ethical-assurance conclusion and identify what additional basis a proposed use would require.

### D.5:9 - Rationale

Technical accuracy alone does not establish fairness for affected groups. Connect the audit question with its object and intended use, then use the evidence appropriate to that claim. Measurement, causal support and ethical assurance answer different questions; interpret their results accordingly.

Match the depth of the audit to the claim or decision. A compact account can carry a useful finding. For a stronger assurance conclusion, preserve the evidence and record on which reliance depends. After a material change, recheck the affected grounds. If a safeguard is disputed, distinguish the recommendation about its value from the rule that governs the decision today (C.11.DUA §4.3).

### D.5:10 - SoTA-Echoing

For deciding what a fairness result supports, **adapt** C.16’s measurement interpretation and C.28:4.6’s claim-specific identification and estimation conditions. An overall accuracy figure can leave outcomes in a group open (§§2.1, 6). Establish what the comparison supports for the people concerned. For a claim that changing a rule would alter their outcomes, also establish the causal basis (§4). Section :3.1 reuses an adequate audit account and selects further work from the reliance, while a missing required basis leaves the stronger conclusion unsupported. B.3 supplies any assurance relation and D.4 its ethical decision use. Reopen the affected basis when the population, intended use, claimed effect, evidence conditions or binding requirement changes.

For **deciding whose outcomes to compare**, **adapt** Kearns, Neel, Roth and Wu, [*Preventing Fairness Gerrymandering* (2018)](https://proceedings.mlr.press/v80/kearns18a.html), Example 1.1. Passing separate tests on each attribute can conceal a failure on their combination. In §§2–2.1 recover the possible intersection counts before accepting the claim. The criterion and the groups to cover come from the intended use. Reopen when a newly relevant combination was outside the audit. Exhaustive allocation can be expensive. The paper also considers searching for violations over a structured class of groups.

For **outcomes visible only after selection**, **adapt** the two failures distinguished in [Žliobaitė, *Fairness interventions and case shift* (2026)](https://proceedings.mlr.press/v350/zliobaite26a.html). Missing reference outcomes can prevent estimation. Even if a comparison is settled on the selected cases, a change in prevalence can overturn a conclusion about parity in use. In §2.1 bound the missing counts and test sensitivity to the mix of cases separately. The calculation in §6 assumes stable conditional rates. Reopen when access, selection or the intended population changes.

For **comparing proposed replacements**, **adapt** the least favourable completion in [Liu, Molinari and Velez, *Identification and Inference for Algorithmic Frontiers with Selective Labels*, §3.1, equation (19)](https://arxiv.org/abs/2606.14977v2) (2026 preprint). §§2.1 and 6 compare errors on the same finite records. Choosing a different winner for each completion could leave the auditor without a recommendation. Under the assumptions of their Theorem 3.1, including the endpoint margin condition, if the current binary rule is off the fairness and accuracy frontier for every completion, Proposition 3.1 gives one rule that strictly reduces both groups’ expected classification errors without increasing the absolute gap in positive decision rates for any completion. The finite comparison tests the actual candidates. It establishes neither that population result nor an ethical priority. Reopen when the permitted rules, evidence about the missing labels or criterion changes.

### D.5:11 - Relations

- Builds on `D.1` and coordinates with `D.2`, `D.3`, and `D.4` for value frame, identification of affected parties, conflict description, and mediation or decision use.
- Coordinates with `A.10` when the source-to-use relation behind relied-on evidence is implicit or needs a replayable account.
- Coordinates with `C.11.DUA` for the contribution and feasibility of further inquiry and the merits and current force of disputed audit or protective requirements.
- Coordinates with `B.3` for assurance relation and reliance.
- Coordinates with `C.16` for metric and measurement construction.
- Coordinates with `C.28` for causal fairness, including counterfactual-identification assumptions, estimation consistency when an estimate is used, and the bounded causal-use support result.
- Use `E.17` to present an accepted account to different readers and `E.24.PUB` to establish what was made available, in which form and to whom.

### D.5:End
