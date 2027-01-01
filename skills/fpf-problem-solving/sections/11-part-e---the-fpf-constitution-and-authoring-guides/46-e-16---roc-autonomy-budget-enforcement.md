## E.16 - RoC‑Autonomy Budget & Enforcement

> **Status:** Stable

**Use this when.** A claim about a local system-role kind, Method or Service gives a System discretion to decide or act within a delegated remit. For a proposed remit, determine which kind of System may receive it, which choices it covers, its limits and who can independently override it. Publish the claim and its limits in an `AutonomyBudgetDecl` as prospective, action-bound or enactment-bound. To answer what an existing declaration allows, use its applicable edition. For permission to perform a particular action, identify the actual holders and test their assignments and authority under that declaration. The rules below govern permission, override, actual Work accounting and publication.

A tool can propose a time while a person or a separate authorized scheduling service decides whether to allocate it. In a design, allocate the budget to the kind of holder entrusted with the choice. In an application, establish which System holds that discretion. Preserve personal confirmation at every point where the governing terms require it.

**Builds on:** A.2 / A.2.1 / A.2.5 / A.2.7 / A.15 / A.21; B.3; C.16; E.8; E.10; E.18; F.4; F.6; F.8; F.15; F.17.
**Coordinates with:** A.13 (Agential Role, §4.3 for the agency profile) and A.17/A.18/A.19/C.16/A.10 for current agency characterization, measurement, and evidence. Use C.24 for call planning. For method authoring, selection and publication see G.4, G.5, G.8, G.9 and G.10.

### E.16:1 - Problem Frame

A System exercising delegated autonomy must stay within declared safety, risk, resource, and remit limits and yield through the stated override path. The same need can be declared prospectively for a Method or Service before a performer or Work item exists. Without a uniform rule, an autonomy claim drifts into tacit norms, cannot be benchmarked or audited, and undermines selection (Part G) and publication (Part F).

### E.16:2 - Problem

* **Opaque autonomy.** Patterns assert “autonomous” behavior with no **budget** or **enforcement**.
* **Un‑gated execution.** Systems can perform Work beyond authority or risk limits.
* **Ad‑hoc overrides.** No standard **SpeechAct** for pausing/de‑scoping; SoD is unclear.
* **Non‑portable publication.** **UTS (Unified Term Sheet)** rows cannot surface autonomy‑critical data for parity or selection.

### E.16:3 - Forces

| Force                          | Tension                                                                  |
| ------------------------------ | ------------------------------------------------------------------------ |
| **Creativity vs Safety**       | Exploration autonomy vs hard constraints and override duties             |
| **Locality vs Comparability**  | A budget stays bound to its claim, working situation, scope, window, policy, and override rule. A scheduled action check uses the actual holders, assignments and authority. A Work reference appears only when performance independently qualifies under A.15.1. |
| **Simplicity vs Auditability** | Lightweight authoring vs ledger‑grade evidence                           |
| **Autonomy vs SoD**            | Useful delegated action, separation of duties and the points where a particular decision must return to its authorized holder |

#### E.16:3.1 - Bias-Annotation

* **Gov.** Bias toward enforceable oversight (hard gates, SoD, canonical override SpeechActs). Autonomous exploration is allowed only within a stated budget and time window.
* **Arch.** Bias toward gate‑and‑ledger structure (Green‑Gate + Work‑anchored `AutonomyLedger`). Mitigation: `telemetrySpecRef` can scope what is emitted when full deltas are unnecessary.
* **Onto/Epist.** A low-risk use may omit optional fields. Keep enforceable limits on the autonomy actually granted.
* **Prag.** Bias toward measurable quotas may under‑express “soft” autonomy goals. Mitigation: pair `decision_tokens` with `risk_bands` to capture non‑counting limits.
* **Did.** Bias toward explicit mechanics increases authoring surface area. Mitigation: use the `AutonomyBudgetDecl` in S1 and test an override and depletion against S4 and S5.

### E.16:4 - Solution — **Rule‑of‑Constraints (RoC) for Autonomy**

This RoC **applies whenever** wording about a local system-role kind, Method, or Service claims that a System may perform Work involving unsupervised decision or actuation.

**How much can be left to the performer?** Start with the decisions the performer needs to make. If you are still choosing them, try giving the performer fixed instructions for the proposed task. Vary what could happen before the work is due. Where would the instructions fail? Could another fixed direction work throughout? If action has to vary, who could recognise the difference in time? Try prescribing a response for each distinction they can make. Check that these responses work together through all the permitted outcomes (E.11.FIND §4.5). The budget still covers unsupervised actuation under a fixed rule. For a choice left open, compare entrusting it to an eligible performer with reserving it for prior approval. [Check who can authorise, limit or withdraw that freedom and when the change could take effect](../07-cluster-a-v---constitutional-principles-of-the-kernel/50-a-21-au---put-authority-checks-where-they-can-still-govern-a.md#a21au41---when-can-a-check-still-govern-the-action). Before granting that freedom, [follow a proposed choice into its consequences and back](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality). What could the performer commit before anyone else notices? Include the delay until an authorised intervention would take effect and any work it could no longer stop. Combine the consequences of choices that different performers can make together.

For a shared spending limit, deduct expenditure from the limit. Reserve enough of the balance for what earlier commitments could still cost together under the policy (§4, S2). Include charges another party could still trigger even after you stop. Count each charge once. How much more could all holders commit between the last reliable observation and an effective stop? For each holder look at what the system will actually allow per unit of time. Add the upper bounds on continuous rates in common units, or use a tighter bound on the combined rate where a shared limit is enforced. Multiply that rate by an upper bound on the interval, including the wait for the next observation. Start from the time the figures cover, allowing for delayed reporting. If the next report might never arrive, establish what independently limits further commitments before relying on a finite interval. Add an upper bound on the sum of separate one-time commitments over that interval. Set the intervention point early enough to leave that much room. A conservative bound that exceeds the room available calls for a tighter analysis or a different arrangement. An attainable overrun rules out that guarantee.

Where even one permitted action could have an unacceptable effect before intervention, identify the last choice that could prevent it. Reserve that choice for prior approval, limit the action itself or provide an independent stop that can take effect in time. Check that the performer can still deliver what was entrusted to them under the proposed [oversight profile](04-e-3---principle-taxonomy-precedence-and-agent-autonomy-profi.md#e36---governing-policies-and-conflict-resolution).

**E.16-S1 (Autonomy Budget - mandatory).**
Any autonomy claim **MUST** publish a named, versioned **AutonomyBudgetDecl**. A prospective declaration fixes what is being claimed and how later Work will be bounded. It makes no claim that a performer, assignment, Work item, or authority occurrence already exists. An action-bound declaration supplies the proposed-action and actual allocation references for A.21 permission to start. An enactment-bound declaration additionally refers to already admitted Work.

```
AutonomyBudgetDecl {
  id, version
  bindingState: prospective | action-bound | enactment-bound
  autonomyClaimRef: U.EpistemeRef
  budgetConsumerSystemRoleKindRef: U.KindRef        // local kind required for the Work
  workingSituation: plain statement of the intended Work and its admission condition
  applicablePolicyRef: PolicyIdRef
  scope: ClaimScope
  qualificationWindow: Γ_time
  budget: {                                          // all typed via MM-CHR (C.16)
    action_tokens?     : Unitful quota / rate
    decision_tokens?   : Unitful quota / rate
    risk_bands?        : CHR vector with acceptance bands
    resource_caps?     : set of unitful caps (Γ_work categories)
    time_window?       : Γ_time accounting window & cadence
  }
  AdmissibilityConditionsId: PolicyIdRef             // Aut-Guard policy naming gates & penalties
  overrideProtocolRef: U.EpistemeRef                  // SpeechActs for pause/resume/narrow/escalate
  overrideAuthority: {
    authorizedOverrideSystemRoleKindRef: U.KindRef
    authorityPolicyRef: PolicyIdRef
    authorityRelationOccurrenceRef?: U.EntityRef      // independently obtaining direct relation
    separationOfDutiesRelationRef: U.RelationRef      // A.2.7 incompatibility relation
  }
  actionBinding?: {
    // For each function, use the single holder/assignment pair below or a list of paired
    // records, each with the required contribution and applicable window under the joint rule.
    workEntryClaimRef: U.EpistemeRef                  // prospective A.21 decision subject
    boundedProposedActionRef: governed action or WorkPlan/action locator
    proposedActionIdentityRuleRef: exact local rule, including rescheduling/continuation
    intendedWindow: bounded intended execution/allocation window
    budgetConsumerHolderSystemRef: U.EntityRef constrained to U.System
    budgetConsumerSystemRoleAssignmentRef: U.RelationRef constrained to U.SystemRoleAssignment
    overrideAuthorityHolderSystemRef: U.EntityRef constrained to U.System
    overrideAuthoritySystemRoleAssignmentRef: U.RelationRef constrained to U.SystemRoleAssignment
  }
  enactmentBinding?: {
    // Preserve the same paired-record form for the holders who actually performed the work.
    budgetConsumerHolderSystemRef: U.EntityRef constrained to U.System
    budgetConsumerSystemRoleAssignmentRef: U.RelationRef constrained to U.SystemRoleAssignment
    budgetedWorkRef: U.EntityRef constrained to U.Work
    overrideAuthorityHolderSystemRef: U.EntityRef constrained to U.System
    overrideAuthoritySystemRoleAssignmentRef: U.RelationRef constrained to U.SystemRoleAssignment
  }
  telemetrySpecRef?: U.EpistemeRef                     // what to emit into AutonomyLedger
  editionPins: { systemRoleKindRefs, MethodDescRef?, CHR refs, policy refs, ... }
}
```

An unscheduled `prospective` budget may omit actionBinding, enactmentBinding, nonexistent assignments and authority occurrences. Permission to start a scheduled action uses `action-bound` with its proposed action, work-entry claim, actual allocations and current independent authority. The binding shows a single holder and assignment for each function. Where the policy requires several holders, record each holder, corresponding assignment, contribution and window together with the rule for their joint action. Where authority belongs to one body, identify that body at the scale of the authorized act. Apply the same interpretation to the enactment binding.

Use A.2.7's separately declared prospective incompatibility species for that allocation check. `enactment-bound` adds Work only after A.15.1 admission, retaining the applicable action/permission match. A request, schedule or pass result creates no Work. If authority rotates or a permission-relevant action/window changes, recheck before relying on the permission.

The holder Systems, local kinds, any separate System-classification judgments, assignment occurrences, Work, budget declaration, later override Work, authority relation, and separation-of-duties relation are different objects. A kind reference neither classifies a System nor creates an assignment; an assignment alone grants no authority.

**E.16‑S1.A (Scout / probe / commit partition for bounded specialization).**
When an autonomy-bearing method uses bounded specialization scouting, the budget declaration **MUST** keep the scout budget, probe budget and commit checkpoint separate. A successful probe does not by itself authorize a committed route, wider burn, or scope widening. Leaving probe state requires one explicit checkpoint decision through the declared guard or override path, with budget burn and residual budget recorded in the `AutonomyLedger`. `E.16` governs this budget partition plus guard and ledger enforcement; it does not replace the dyadic move of `A.15` or the `CheckpointReturn` plan semantics of `C.24`.

**E.16-S2 (Guarded enactment - Green-Gate).**
A Method step requiring autonomy **MUST** name the required local kind and `requiresAutonomyBudget: AutonomyBudgetDecl.id`. Green-Gate decides permission for the A.21 prospective work-entry claim and bounded action. It resolves:

* the action's artifact/subject, operation, target and intended window under its identity/continuation rule;
* the prospective performer or performers at the scale the action requires, their obtaining A.2.1 assignments, matching kinds, required A.2.5 states and any separately needed classification judgement;
* the authority for entry and the independent authority for each applicable override. A standing rule can permit a qualifying entry. Where a new assent is required, establish it from the authorized holder or combination of holders. Resolve the distinct assignments and every relevant prospective incompatibility under the governing terms;
* applicable ClaimScope, qualification/accounting windows, remaining budget and every required guard.

For a shared limit, count consumption and outstanding commitments that can draw on the allowance together, using the policy’s window, units and overlap rule. Enforceably exclusive alternatives may share a reservation. Count the actual consumption of each resource once, even when one performance meets two obligations. Secure the action’s share against competing uses as part of granting unconditional permission. Otherwise require an enforceable final check that secures it before use.

A known prohibited allocation blocks the action before performance. Keep every required check present with its source outcome, including missing information, `unknown` or `notRun`, then apply the mapping in the applicable A.21 profile. A required missing or unrun result may map only to `degrade` or `block` under an explicit rule; an unknown result retains its uncertainty and the policy-qualified consequence. Any accepted uncertainty must name its subject, tolerance, permitted bounded action, consequence and recheck/expiry condition.

Reserve `abstain` for a gate that makes no decision and identify any remaining route. A mapped `block` from a participating check settles the aggregate value. Keep the other required checks, their status and restrictions. A pass covers only the checked conditions.

With one token left and two actions each needing it, two separate checks can both see a free token. Serialize commitments or grant conditional permissions under the rule above. A later check cannot discharge conflicting promises. Keep the hard cap and seek another authorized way to meet them or renegotiate. For a risk allowance establish that the risk meets the policy ceiling. An upper bound within it suffices.

Resubmitting the same action changes no action identity. Rescheduling reopens window-sensitive permission even when the action-continuation rule preserves a continuing action. Work is admitted separately from actual performance history under A.15.1.

**E.16-S3 (Autonomy Ledger).**
Every Work item admitted under this budget **MUST** have an **AutonomyLedgerEntry**:

```
AutonomyLedgerEntry {
  entryKind: budgetedWork | overrideWork
  workRef: U.EntityRef constrained to U.Work
  performerSystemRef: U.EntityRef constrained to U.System   // repeat the performer/assignment pair for joint Work
  performedUnderSystemRoleAssignmentRef: U.RelationRef constrained to U.SystemRoleAssignment
  budgetId, version, time
  deltas: { action_tokensΔ?, decision_tokensΔ?, riskΔ?, resourceΔ? }
  guardVerdicts: { checkApplicationId -> GateCheckApplicationResult ref } // A.21; refs may be supplied by the cited GateDecisionResult
  overrideAuthorityRelationOccurrenceRef?             // required for overrideWork
  separationOfDutiesCheckResultRef?                    // required for overrideWork
  pathIds?: { PathId[], PathSliceId? }                 // when the receiving parity, audit or refresh use needs these references
}
```

Existing budget and performance records may supply this declaration and ledger when they retain the required meanings, identities and references. A second accounting store is unnecessary in that case. The ledger is evidence about actual Work. When prior permission is relied on, cite its exact result and the policy-supported match from this performance to the previously bounded action; a shared request label is insufficient. For each claimed performance, retain its Work, the attributed System, its A.2.1 assignment and the `performedUnderAssignment` grounds. For one joint action, charge its actual resource use once under the applicable budget rule. Distinct contributions that consume additional resources retain their charges.

When prior permission reserved an amount, match actual consumption to that reservation and account for any unused balance under the policy. A reservation can affect the next permission before any Work has taken place.

For reporting, use **Γ_work** (B.1.6) for the recorded resource values under the applicable accounting and overlap policy, and **Γ_time** (B.1.4) for the recovered temporal relations among the Work occurrences.

**E.16-S4 (Overrides - SpeechActs, authority, and separation of duties).**
Every budget **MUST** reference an `overrideProtocolRef` that defines the available SpeechActs:

* **PauseAutonomy(budgetId)** - stop autonomy-gated steps immediately;
* **ResumeAutonomy(budgetId)** - resume after the required checks;
* **NarrowAutonomy(budgetId, Δscope)** - apply stricter limits;
* **Escalate(budgetId)** - hand over through the declared override-authority path.

Narrowing this authorization can change who may do part of a service while the commission for the service still stands. For a request about the budget, the new limit can complete the answer. If a recipient also needs the service, establish which authorized performer or arrangement can supply the rest, or take the unresolved commitment to the holder or joint body empowered to revise it.

The declaration names the A.2.7 incompatibility species and its predicate. Before a proposed pause, resume, narrowing or escalation, identify that bounded override action, its independent authority and every holder and assignment required to exercise it. The target Work may already exist; the proposed override is not yet override Work.

Apply the actual-Work species when its condition concerns the existing target Work, or the separately declared prospective species when the policy concerns allocation to the proposed override action. Resolve the actual assignments, holders, subject identity, windows and applicability for every pair the rule covers. Reject a prohibited allocation. Different labels or assignment IDs alone do not establish separation.

Check authority for the proposed override independently. Once the override is performed and admitted under A.15.1, record its `overrideWork` ledger entry and policy-specified zero, negative or other budget delta. Match that performance to prior permission by the policy's action rule. Establish when the override takes effect and which permissions and ongoing steps it covers. Check the effect by the required time. Trace the order to the affected performer and examine the work or a reliable record of it across that boundary. A reply acknowledging the order may arrive while an earlier action can still complete. Check what the controls now allow as well. A quiet interval alone can mean there was nothing to do. Did the affected steps stop on Pause, did Resume enable only permitted steps, did Narrow enforce the new limit or did Escalate transfer the decision? The order alone leaves its effect open.

**E.16-S5 (Depletion behavior).**
When a budget depletes — no tokens remain, an envelope is exceeded, or a cap is breached:

* block ordinary autonomy-gated continuation in the same accounting window;
* emit a **DepletionNotice** SpeechAct and either **Escalate** or **Park** as the policy says; and
* resume ordinary continuation only after the authorized holder or required combination of holders performs **ResumeAutonomy** under the applicable assignments, every required A.2.7 separation check passes, the independent authority relation is current, and the ordinary guards pass.

If the applicable policy permits an exception, recover the condition for that exception, the bounded action it permits, the current authority and every remaining guard. Apply S2 to that action and retain the policy’s accounting and recheck conditions.

A fully reserved allowance can block a new unconditional permission while the ledger still shows unconsumed tokens. Use the policy's release or expiry rule for the reservation and check the resulting availability. Apply the depletion procedure when its defined trigger occurs.

For example, a service policy may permit a qualified security fix while its exhausted error budget still blocks ordinary feature releases. Missing exception authority or a failed remaining safety condition leaves that action blocked. Permission for the exception does not resume ordinary continuation.

**E.16‑S6 (Publication in UTS).**
A UTS row that carries an autonomy claim about Work described through a local system-role kind, **Method**, **Service**, or **Selector** **MUST** include:

* `AutonomyBudgetDeclRef` (id and version) and `bindingState`;
* `Aut-Guard policy-id (PolicyIdRef)`;
* `OverrideProtocolRef`;
* declared **Scope (G)** and **Γ_time** window;
* edition pins for the referenced local system-role kind, Method, CHR, and policies. When action-bound, include the proposed-action and real allocation refs. When enactment-bound, add the actual Work refs needed by the receiving use.
* *(optional, if a scale preference is declared)* `ScaleLensPolicyRef` and `ScaleLensOptIn ∈ {OptedIn, Neutral, OptedOut}`.

**E.16‑S7 (Scale & selection — optional lens).**
When autonomy interacts with open‑ended search (C.18 and C.19), **budget consumption** and **guard violations** are **selection lenses** in Part G (G.5/G.9). Applying a **Scale‑Lens / Bitter‑Lesson** preference is **OPTIONAL**. Authors **MAY** declare a **ScaleLensPolicy** for the autonomy claim; when declared, it **MUST** state:
* **Trigger criteria** — evidence of continued expected gain over a stated range on held-out tasks under comparable conditions and cost limits. Identify where scaling beats the structured alternatives within that range.
* **Budget fit** — compute/latency/cost targets **within** the declared `AutonomyBudgetDecl` (Γ_time, resource_caps).
* **Safety invariants** — scaling must not weaken guards or SoD. No policy may bypass E.16 gates.
* **Fallback** — a degrade‑gracefully plan if scaling fails to clear the trigger criteria within budget.

If no **ScaleLensPolicy** is declared, selection remains **neutral** with respect to Bitter‑Lesson; RoC does **not** authorize ignoring scale‑safety guards under any policy.

### E.16:5 - Archetypal grounding (human-centric)

**Show-A (enactment-bound mobile robot).** Which warehouse navigation run must stop when its action budget runs out, and who may override it? Follow the budget on this robot’s current work and the separate authority to pause or resume that work.
The autonomy claim names navigation Method `Navigate_v3`. Its enactment-bound budget names `NavigatorSystemRole` as the consumer kind, robot `Robot_R7` as holder, assignment `R7-NavigatorAssignment-2026`, and the current warehouse-navigation Work item. It also names the warehouse policy, ClaimScope and shift window, `FloorSupervisorSystemRole` as the override-authority kind, supervisor System `Mina`, her exact assignment, and the independently obtaining authority relation for pause and resume Work.

The declared A.2.7 relation is `NavigatorSupervisorIncompatibility`; its predicate prohibits the same System from holding both assignments for the same navigation Work during overlapping windows. The gate resolves both A.2.1 assignments and their holders and admits the override path because the actual pair does not match that prohibited case and the independent authority relation is current. The budget then supplies `action_tokens=10 k steps/day`, `risk_bands={maxSpeed <= 1.2 m/s, minDist >= 0.5 m}`, and `resource_caps={battery >= 20%}`. Ledger entries decrement the action budget and record distance checks. The policy requires autonomous movement to stop on depletion. To check that it did, compare when the budget ran out with evidence of the robot’s movement and any outstanding commands (S4–S5).

For a proposed pause/resume of that current navigation Work, name the override action and check its permission before it occurs. The navigation Work and its existing ledger remain unchanged by the proposal. Only the performed, independently admitted override adds override Work and its actual budget delta.

**Show-B (unscheduled, action-bound, then performed release).**
An unscheduled budget names the deployment/authorizer local kinds, policy, limits and prospective incompatibility species without inventing assignments or release Work. When release promotion is proposed, its local action rule fixes artifact `Release-E7`, target `Production-East`, operation `promote`, and intended window 14:00–14:15. Use its existing WorkPlan action locator if available; the rule otherwise identifies those values directly. Duplicate request IDs for these same values name the same proposed action.

`ReleaseDutyProspectiveIncompatibility` has the unordered kind pair {DeployerSystemRole, ReleaseAuthorizerSystemRole}. Under its adopted policy it prohibits the same actual holder's obtaining assignments to those kinds for the same proposed release action during overlapping allocation windows. Its applicability and meaning-changing policy edition are explicit. The kind relation obtains independently of whether anyone attempts a prohibited allocation.

The illustrative `ReleaseEntryProfile-E1` requires allocation, authority, budget and the action’s other declared guards. It maps known prohibition, unknown allocation, and missing/unrun required allocation checks to `block`; satisfactory current results map to `pass`. Its hold consequence is to establish the allocation facts and recheck within the proposed action window. This profile belongs to the release example. A.21 sets no such default.

| Case | Receiving result |
| --- | --- |
| No release scheduled | The budget remains prospective; no action or nonexistent assignments are filled. |
| Two distinct assignment IDs have the same System holder for this action and overlapping windows | The prospective predicate finds the prohibited allocation; the profile maps it to `block` before any release performance. Passing authority or budget cannot override it. |
| The overlap result is `unknown`, while authority and budget pass | `ReleaseEntryProfile-E1` maps unknown allocation to `block`; the aggregate of block, pass and pass is block. Hold promotion and establish the missing overlap facts. |
| The required allocation check has no result or was not run | Keep the missing/`notRun` check in the required set. This profile maps it to `block`; run or recover the check before reevaluating. |
| Different permitted holders, current independent authority, budget and all other required guards pass | The applicable rule authorizes bounded promotion on this A.21 outcome with the other conditions met. No release Work is yet claimed. |
| The rejected release is resubmitted under a new request ID | The same-action rule preserves the subject, so the allocation check is not bypassed. |
| The window changes to 15:00–15:15 | The explicit continuation rule may retain the continuing release action when artifact, target and operation are unchanged and rescheduling is linked. Permission for 14:00–14:15 does not extend; evaluate the new window and allocation. |
| The permitted promotion is performed | A.15.1 identifies actual Work from its performance grounds. The ledger records that Work and policy-defined budget delta; a separate match under the action identity rule connects it to the applicable prior permission. |

The declaration's `decision_tokens=3/day` and `error-budget burn <= 2%/day` remain typed limits checked under their policy. This branch neither weakens the actual-Work incompatibility species nor treats a gate as Work admission.

### E.16:6 - Conformance Checklist (SCR - E.16-CC)

| ID            | Requirement |
| ------------- | ----------- |
| **E.16-CC-1** | Each autonomy claim cites a named/versioned budget with claim, consumer kind, situation, policy, scope/window, limits, override rule and exact A.2.7 species. Prospective budgets may omit actions/assignments; action-bound permission establishes who can admit the action and who can exercise each independent override under the governing terms. It resolves every required holder and allocation; enactment-bound adds independently admitted Work. |
| **E.16-CC-2** | Green-Gate resolves the prospective action and its continuation, actual holders, assignments, required state, entry and override authority, scope, window, all applicable separation checks and guards. For a shared limit, secure the action’s share against competing commitments at grant or make permission conditional on an enforceable final check under S2. Recheck permission-relevant window changes. A new request identifier can still name the same action. |
| **E.16-CC-3** | Work admitted under autonomy **MUST** have an `AutonomyLedgerEntry` identifying the Work, the actual performer and assignment or required contributions to joint Work, budget edition, actual deltas and guard check-application results. Reconcile any reservation with the charge for that Work so the same consumption is counted once. |
| **E.16-CC-4** | A proposed override must meet its own authority rule, including any required joint exercise, and pass all applicable A.2.7 separation checks before performance. An existing target Work is distinct from that proposal. Only a performed, A.15.1-admitted override is recorded as overrideWork with the applicable delta and policy-supported match to prior permission. Check its effect on outstanding permissions and affected steps. |
| **E.16-CC-5** | Depletion **MUST** block ordinary autonomy-gated continuation until `ResumeAutonomy` passes the actual-assignment separation-of-duties check, independent authority check, and ordinary guards. A policy-permitted exception requires its exact bounded-action condition, current authority and remaining guards under S2; it does not resume other actions. |
| **E.16-CC-6** | Include the UTS references required by S6 for the binding state, including the applicable edition pins. |
| **E.16-CC-7** | When bounded specialization scouting is in scope, scout budget, probe budget, and commit checkpoint **MUST** stay explicit, and a successful probe **SHALL NOT** count as automatic committed rollout. |

### E.16:7 - Consequences

* **Testability.** Budget use is checkable against declared tokens and envelopes. Work-anchored ledger entries support audit. Check that **PauseAutonomy** actually stops the steps it governs.
* **Comparability.** UTS publishes the autonomy metadata used for fair selection and parity.
* **Safety.** Required guards remain binding; on depletion the policy requires a stop to ordinary continuation, with only independently permitted, action-specific exceptions. Verify enforcement under S4–S5.

#### E.16:7.1 - SoTA-Echoing — bind a budget decision to the proposed action

**Practice question.** Is an existing release policy and error-budget ledger enough to permit an autonomous promotion or override? The selected line reuses those controls while checking the proposed action, current allocation and authority, available budget and applicable guards before performance. It then records the actual Work and consumption.

A lighter alternative gates releases solely by the existing service-level error-budget policy and records their effects afterward. That is sufficient when the release policy already supplies every action/authority condition needed by the use.

The [Google SRE Workbook's Example Error Budget Policy, 2018](https://sre.google/workbook/error-budget-policy/) provides a comparison. Its four-week budget can freeze changes, explicitly excepts P0/security fixes and supplies an escalation route. **Adopt** policy-bound depletion and explicit exception handling in S2, S4 and S5. **Adapt** the budget to the exact autonomous action and current authority in S1–S2, rather than inferring those facts from the remaining service budget. The example supplies a bounded release policy. It neither sets a general autonomy standard nor establishes that a given gate is complete.

Check the proposed allocation even when the budget suffices. In Show-B a release can be within its error budget while the overlap between assignments remains unknown. Budget-only permission would miss that unresolved premise; ReleaseEntryProfile-E1 blocks until it is established. A changed window reopens the affected permission, while S3 records consumption only after actual performance. S4 and S5 also apply to releases. Show-A illustrates how to identify who may pause and resume autonomous work and to check whether the affected steps actually stopped on depletion.

The same existing policy, ledger and allocation records can supply these inputs; a second accounting system adds no value when their meanings and exact references are already present. The extra work is resolving a current action/allocation question, not copying the budget into another form.

**Reject** treating a declared pause interface as proof that a learning agent has no incentive to resist interruption. [Orseau and Armstrong's Safely Interruptible Agents, revised October 2016](https://intelligence.org/files/Interruptibility.pdf) supplies the distinct learning-theoretic question and results under stated agent and learning assumptions. It does not establish E.16's runtime enforcement or override authority. S4 requires an effective override path; any stronger incentive or learning claim needs its own applicable analysis. S1.A supplies a local budget-control rule for scout, probe and commit. This pattern cites no agentic-search study as evidence that the rule works.

At comparable operational effort, the selected line wins only when an action-sensitive premise could change permission: it uses the same budget evidence and adds that check before harm can follow the proposed action. For a policy already covering it, reuse the existing decision and accounting basis while respecting their currentness. Reopen when the action rule, authority/allocation policy, budget window or override mechanism changes, or when evidence shows a bypass or a cheaper control retaining the same required distinctions. No error-budget policy, interface declaration or interruption theorem alone establishes general autonomous-system safety.

#### E.16:7.2 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Why it fails | Repair |
| --- | --- | --- | --- |
| **Autonomy-by-label** | “Autonomous” is claimed but there is no `AutonomyBudgetDecl` or ledger | Autonomy becomes opaque; cannot be audited or compared | Require **E.16‑S1/S3**; reject publication without `AutonomyBudgetDeclRef` + version |
| **Soft gates** | Budget/guards only warn; enactment proceeds anyway | Violates Safety and SoD; makes budgets non-enforceable | Enforce the applicable A.21 profile and stop any continuation that its result forbids (**E.16-S2**). |
| **Self-override** | The actual consumer and override assignments are missing, or their holder, actual-Work or proposed-action identity under the selected species, and window facts match the prohibited joint-allocation case in the declared A.2.7 predicate. | A label pair or two different assignment IDs does not establish separation of duties. | Resolve the A.2.1 assignments for every relevant pair, apply the declared incompatibility predicate, reject a prohibited pair, and check the independent authority relation (**E.16-S4**). |
| **Budget bypass via “scale”** | Scaling preference relaxes guards or ignores caps | Undermines declared limits; breaks comparability | In ScaleLensPolicy, **scaling must not weaken guards or SoD** (**E.16‑S7**) |
| **Untyped quotas** | Tokens/caps are recorded without units, or units are mixed | Ledger becomes non-comparable; audits become meaningless | Type budgets and deltas via **MM‑CHR (C.16)**; keep unitful rates/quotas |
| **Ledger-as-logging** | Logs exist but are not Work‑anchored (no workRef/budgetId/version or recoverable edition pins) | Evidence is non-portable; cannot support parity/refresh | Require `AutonomyLedgerEntry` attached to `U.Work` with workRef, budgetId, version, and the referenced declaration's edition pins |

### E.16:8 - Rationale & E‑/F‑/G‑links

* **E.10** — uses LEX‑BUNDLE: Scope via **ClaimScope (G)**, time via **Γ_time**, and **L‑AUTO** for autonomy wording.
* **Mint/reuse authority (policy-ids).** Mint/reuse authority is expressed via **F.8:8.1** (`PolicyIdRef`: `PolicySpecRef` + `MintDecisionRef?`) and explicit **GateCrossing** checks (**E.18**) evaluated by the active **GateProfile/GateFit** (**A.21**); no tier ladder is required.
* **Part F** — use **F.4** for a description of a local system-role kind and **F.6** for S3’s attribution to each required assignment after independent A.15.1 admission. Use **F.15** for the applicable naming and relation checks. Apply S4 and S5 here to overrides and depletion. For a **F.17** term row carrying an autonomy claim, apply S6 here, including its condition for optional scale fields.
* **Part G.** For an autonomy claim, apply E.16-S1 and S2 to the budgets and guards that G.4 clauses or G.5 selection rely on. When autonomy interacts with open-ended search, carry consumption and violations into selection and parity (G.5, G.9) under S7. In a G.10 shipment, apply S6 to UTS rows that carry the claim.

### E.16:9 - Mini conformance checklist (cross-E-F; author's quick use)

Use the steps for the result commissioned. A prospective declaration can be completed before the first action. Permission, accounting for Work performed and exercising an override each depend on their own grounds.

1. **Declare or recover the boundary:** when designing a remit, try fixed instructions first. Where one direction fails, try an alternative or a prescribed response to what the performer can observe. Identify the choices left open and bound what the performers together could commit before an intervention takes effect (§4, before S1). Name the autonomy claim, consumer local kind, working situation, policy, ClaimScope, window, budget, override-authority kind, and A.2.7 incompatibility relation.
2. **Identify the proposed action:** keep an unscheduled budget prospective; use action-bound for a scheduled action, its work-entry claim, real assignments/holders and independent authority. Apply the declared action identity and continuation rule.
3. **Gate permission.** Check the proposed allocation for incompatible roles, authority for the action, guards and available budget. Secure its share against competing claims at grant or make permission conditional on securing it before use. Recheck material changes.
4. **Record actual Work:** after independent A.15.1 admission, emit the Work-anchored ledger entry, attribution and actual delta; relate it to prior permission through the policy-supported action match.
5. **Check overrides and depletion.** Establish authority and separation under the applicable species before acting. Check what changes for outstanding permissions and ongoing steps (S4). On depletion, block ordinary continuation and apply S5 to notification, any authorized exception and resumption.
6. **Publish for the binding state.** Include the required S6 references, scope and window in the UTS row.

Telemetry is optional. S3 accounting still applies. In S7 selection use consumption and guard violations. The Scale-Lens preference is optional.

### E.16:End
