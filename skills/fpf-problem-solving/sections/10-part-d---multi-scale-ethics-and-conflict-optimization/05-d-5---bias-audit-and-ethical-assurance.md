## D.5 - Bias Audit and Ethical Assurance

> **Type:** D-family bias-audit and ethical-assurance boundary pattern
> **Status:** Stable


**Use this when.** You need to examine bias or fairness in a current or intended use, assess its effects on the parties covered by the claim, or establish what an ethical-assurance claim supports.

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

Ask which bias, fairness or impact claim is being made, what that use requires of it, and whether the available evidence supports it. Use C.28 for a causal-fairness claim and B.3 for an assurance claim.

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

Identify the object, the bias or fairness concern, and the use the answer must support. Give the result warranted by the available basis, with the affected groups and limitations that change that use. A metric comparison can finish at its qualified measurement result; recognizing a value conflict returns to `D.3` or `D.4`.

For a claim about a group, state what the conclusion attributes to whom. An eligibility rule can establish who is entitled to a service under its stated conditions. Whether the eligible recipients actually received the service depends on what happened. For a measured rate, identify the unit counted, the numerator and denominator, the period and which eligible units entered the evidence. An overall rate can meet its target while a subgroup misses it. Rates for two overlapping groups can each meet the target while their intersection falls short. When the group and its complement partition the same records, subtract the group’s counts from the totals to recover the counts outside it. For weighted totals the weights must carry over. If the estimates are refitted for each group, return to the records and the estimation method. Use the complement for another group only if it covers exactly those remaining records. If the evidence already establishes the required outcome for every member of the covered population, the same member-by-member finding holds within each subgroup. A verified violation can refute such an all-member claim without establishing how frequent the violation is. Use §2.1 when the number of discrepancies in a group or some of the outcomes are unknown. For a different population or period, establish which conditions of the rule or of the empirical comparison still apply.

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

**Start before selection.** Identify the people, decisions or occasions the claim covers independently of who could submit a request, get a decision or report a loss. Follow them to the outcome at issue. At which step could they disappear from the records? If the procedure changes, ask this again for each alternative. The same recorded total can describe different populations. A complaint establishes that someone complained. To count losses, find out what connects a loss to its discovery and report. An established failure to provide access can itself count against a promise of access even when the later outcome is unknown.

**How many of the known discrepancies could fall in this group?** Among `N` decisions counted once each, `d` disagree with the reference. We know that `n` decisions concern the group but not how many of those `n` disagree. Put as many discrepancies as possible outside the group. Only `N − n` fit there, so at least `max(0, d − (N − n))` must be inside. At most `min(d, n)` fit inside. For any integer `k` between those limits, place `k` discrepancies inside and `d − k` outside. Both fit. This proves attainability when those totals and binary outcomes are the only restrictions. Divide by `n` for the group rate only when `n > 0`.

**What if some outcomes are missing?** The claim concerns a group of `M` units. Binary outcomes are recorded for `n` of them. If we know that `h` of those outcomes disagree with the reference, the full group can have from `h` to `h + (M − n)` discrepancies. Each additional discrepancy requires one missing outcome. With no other restrictions we can assign any number of the missing outcomes to disagree and the rest to agree. If `h` itself is known only through the totals above, take its lowest possible value for the lower limit and add `M − n` to its highest possible value for the upper limit. Both limits are attainable if the missing outcomes can vary freely with either allocation. Divide by `M` for a rate only when `M > 0`.

**Is there an outcome to count?** When someone never received a decision, a discrepancy between two actual decisions may be undefined. Ask about access or justify a hypothetical comparison separately. If membership or size is uncertain, vary it with the counts under the available evidence.

**Do we need another observation?** Check that at least one allocation fits all the evidence. Subtotals, overlapping groups or a common unknown outcome under two comparisons may rule out a placement. Keep shared facts together. To compare designs, derive the difference under each consistent account. Combining convenient endpoints from separate ranges can describe an impossible difference.

If every value in a valid bound gives the same verdict against the threshold, the exact count is unnecessary for that verdict. A wider bound crossing the threshold leaves work to do. Show two feasible allocations that give different verdicts, or narrow the bound. In the first case, ask what observation would distinguish the allocations and whether it could settle the choice across the remaining cases. A reliable subtotal may suffice without identifying individuals. If obtaining it would itself expose someone to harm, [reconsider the means of protection](04-d-4---ethical-mediation-and-decision-use.md#d4211---design-the-protection-with-the-service).

### D.5:3 - Bias and Fairness Recognition

| Claim | What to establish for this use | Neighboring owner |
| --- | --- | --- |
| "This metric shows the system is fair." | Distinguish metric disparity, proxy choice, subgroup impact, and intended use. | `C.16` for metric construction |
| "This intervention makes outcomes fair." | Declare the causal fairness use, C.28 support components and causal-use support result. | `C.28` |
| "The model is unbiased." | From the decision that uses the model, trace who encounters its consequences in access, treatment or the outcome at issue, and who can be screened out before a record exists. Select the comparisons that bear on the claimed protection and establish whose outcomes their records actually cover. Records of applications can suffice for a claim about those applications. | `C.16`, `D.5`, and `A.10` when a source-to-use account is needed |
| "The release is ethically assured." | Separate audit findings, mitigations, accepted residuals, and the assurance or evidence relation. | `B.3`, `D.5` |
| "The policy is acceptable because it helps the whole." | Who bears the costs, and which ethical claims might conflict? | `D.2`, `D.3`, `D.4` |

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

A concrete indication of harm, a missing basis for an intended claim, or an applicable assurance rule or agreement can make further investigation necessary before that use. Name what its result could change, who can obtain it, and whether its contribution warrants its full cost and delay; use `C.11.DUA` when this appraisal is unresolved. If the needed basis remains unavailable, state which intended claim remains unsupported and give any feasible narrower use, mitigation, or stop with its conditions.

When exposure, repetition, automation, publication or a change of population affects the consequences, check whether the available examination still supports this use. Choose further work by what it could change. For a disputed safeguard or record, use `C.11.DUA` to identify the hazard, the grounds for the threshold, how much protection the measure offers, whether it is feasible and who bears the burden. Identify any rule or agreement in force and who can amend it.

#### D.5:3.2 - Bias Concern Taxonomy

| Code | Concern | Typical question |
| --- | --- | --- |
| REP | Representation, coverage, sampling, proxy choice, missing group, or shifted population. | Who or what is missing, over-weighted, proxied, or moved out of scope? |
| ALG | Algorithmic, modeling, objective, ranking, optimization, or threshold behavior. | Which model or optimization choice changes outcomes for whom? |
| VIS | What the presentation makes visible or authoritative. | What becomes easy to see, hard to see, or too authoritative by display? |
| MET | Measurement and comparison. | What does the metric count, hide, compare, or turn into a pass or fail claim? |
| LNG | Language, naming, category, definition, group label, or claim wording. | Which words change what can be asserted, counted, blamed, or done? |

The codes are only concern locators. They do not replace the governed object, affected parties, intended use, evidence, mitigation, or accepted residual.

### D.5:4 - Causal Fairness Boundary

A fairness claim may be associative, interventional, or counterfactual. C.28 supplies the causal-use question, rung, estimand, separate support components, common-threat result, and `CausalUseSupportResultRef`. D.5 keeps the bias/fairness audit and its conclusion.

When counterfactual fairness is consequential, reusable, published, or used for assurance, the cited C.28 components expose the additional counterfactual-identifiability assumptions required for that question. If the audit relies on an estimated fairness result, they also expose the estimate and its estimation-consistency result. Missing identification or consistency lowers the C.28 result to `bounded` or `unsupported`; more of the same data does not repair either gap.

Cite the C.28 result from the existing `BiasAuditReport@Context`. When only metric disparity is claimed, record the metric or evaluation result and stop. An interventional proxy may support a bounded interventional fairness statement, but it does not establish counterfactual fairness without the required estimand and support components.

The C.28 result is one evidence basis for the audit conclusion. Interpret it within the declared audit scope. A release decision or ethical-assurance claim requires a judgement and supporting basis.

### D.5:5 - Ethical Assurance Boundary

State the protection on which the recipient will rely and the use for which it is claimed. A record can establish the examination that occurred. Use observations or records that support the particular claim about access or participation. For a claim based on people’s accounts, identify whose experience or view they report. A representative can speak within a mandate. To attribute a response, endorsement or assent to a particular person, establish that person’s contribution. To rely on the protection, connect its criterion to the relevant findings, the parties and decisions they cover, the effects of mitigation and the remaining exposure.

**Has anyone accepted the remaining risk?** When the answer affects the audit, identify who can authorize proceeding with that exposure. Check what that party decided. An earlier standing decision may apply. Which risk does it cover, for which parties, for how long and under which safeguards? Compare those terms with the proposed use. If the decision is pending, report the exposure and who still has to decide. Use D.4 when that choice involves an ethical conflict.

Use `B.3` for the assurance relation. Establish the needed evidence and its currentness through the applicable subject and source rules; use `A.10` when the source-to-use relation is implicit or must be made replayable. Use `D.3` to describe an ethical conflict and `D.4` to mediate or use it in a decision. Use `C.30.ILC` when the issue is an architecture residual rather than a bias or fairness audit.

### D.5:6 - Archetypal Grounding (Worked Slice)

**Which applications are missing from the comparison?**

**Example of auditing a claim about a subgroup.** A model for screening job applications agreed with a reviewed reference decision on 90 of 100 applications. Each applicant in the comparison submitted one application, and ten of the applicants belong to the group under review. The ten discrepancies would fit among the ten applications in the group. They would also fit among the other ninety. Agreement in the group could range from zero to ten. A reliable subtotal of agreements for those ten applications, or a count from the corresponding decisions, can establish the observed group rate.

If an auditor signed a supplied total, establish what the auditor checked before treating the signature as evidence of an independent examination. If applicants can submit repeatedly, a rate per person also needs a rule for counting their decisions. An estimate for a wider population needs grounds for extending the comparison and an account of its uncertainty. A judgement about fair treatment also needs a criterion for what counts as fair in that use. People unable to submit an application are outside this calculation. A claim about access must account for them.

Now suppose that a separate register identifies twelve people in the group who were entitled to apply, ten of whom applied. All ten received decisions. The model disagrees with the reference on one of those ten. Two people could not submit because the office closed early. There is no screening decision to compare for either person. For the promise of access the office has already failed both of them.

Suppose instead that the other two also applied and received decisions, but reviewers have yet to examine them. The one discrepancy in the first ten leaves one to three possible discrepancies in all twelve. If the group triggers an inquiry at four discrepancies, the threshold cannot be reached. At two, the missing comparisons can make the difference. A count of discrepancies in the last two cases would settle the question without naming either applicant.

**Example of checking what a decision covers.** Suppose the project board can authorize trials and allocate review time. It approved a parallel comparison with the model’s suggestions hidden from the screeners. It accepted a possible increase in the review team’s workload to investigate discrepancies. If the model’s output were used to reject applications, a classification error could now cost an applicant the chance to be considered. The auditor can cite the trial decision for the parallel comparison. For use in rejection decisions, the auditor reports the changed exposure and checks what authorization, if any, covers it.

The audit conclusion depends on how the model is used, who is affected and which claim the evidence supports. If the team claims counterfactual fairness, C.28 must expose the causal estimand, additional counterfactual-identifiability assumptions, and an estimate with its consistency result when that estimate is relied on. Missing conditions lower the C.28 support result before D.5 decides its audit use. If the audit exposes a conflict between company efficiency and applicant harm across declared scopes, D.3 describes that conflict and D.4 guides its decision use.

### D.5:6.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Audit as document ritual | The report never establishes what the findings mean for the intended use. | Identify which decision the audit supports, which protection works and which exposure remains open (§5). |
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

For deciding what a fairness result supports, **adapt** C.16’s measurement interpretation and C.28:4.6’s claim-specific identification and estimation conditions. Against the aggregate-accuracy inference in :6, :2–4 retain the qualified metric result and obtain the additional causal basis only for a conclusion that needs it. Section :3.1 reuses an adequate audit account and selects further work from the reliance, while a missing required basis leaves the stronger conclusion unsupported. B.3 supplies any assurance relation and D.4 its ethical decision use. Reopen the affected basis when the population, intended use, claimed effect, evidence conditions or binding requirement changes.

Kearns, Neel, Roth and Wu show how a classifier can meet a parity condition for each of several predefined groups while violating it for a subgroup defined by a combination of attributes. Section 2 uses that distinction to select the group a claim concerns. Which criterion matters and which population it covers still come from the receiving use. [Preventing Fairness Gerrymandering (2018)](https://proceedings.mlr.press/v80/kearns18a.html)

For **outcomes visible only after selection**, **adapt** the distinction in [Zliobaite, *Fairness interventions and case shift* (2026)](https://proceedings.mlr.press/v350/zliobaite26a.html). Parity on a selected population can coexist with a reversed disparity in use. In §2.1 follow the selection into the denominator and bound the group result where a point estimate lacks support. Reopen when access, selection or the intended population changes.

For **comparing proposed replacements**, [Liu, Molinari and Velez, *Identification and Inference for Algorithmic Frontiers with Selective Labels*, §3.1.1 (2026 preprint)](https://arxiv.org/abs/2606.14977v2) show when one replacement works across all admissible completions of the missing outcomes. Under the conditions of their Theorem 3.1, if the original binary rule lies off the fairness and accuracy frontier for every completion, their Proposition 3.1 gives one rule that reduces both groups’ losses without increasing the absolute disparity for any completion. D.5:2.1 and D.4:2.1.1 **adapt** the question: can the same change be justified throughout? Outside those assumptions, establish that claim for the actual choices and shared unknowns. The group bounds alone supply neither a replacement nor an ethical priority.

### D.5:11 - Relations

- Builds on `D.1` and coordinates with `D.2`, `D.3`, and `D.4` for value frame, identification of affected parties, conflict description, and mediation or decision use.
- Coordinates with `A.10` when the source-to-use relation behind relied-on evidence is implicit or needs a replayable account.
- Coordinates with `C.11.DUA` for the contribution and feasibility of further inquiry and the merits and current force of disputed audit or protective requirements.
- Coordinates with `B.3` for assurance relation and reliance.
- Coordinates with `C.16` for metric and measurement construction.
- Coordinates with `C.28` for causal fairness, including counterfactual-identification assumptions, estimation consistency when an estimate is used, and the bounded causal-use support result.
- Use `E.17` to present an accepted account to different readers and `E.24.PUB` to establish what was made available, in which form and to whom.

### D.5:End
