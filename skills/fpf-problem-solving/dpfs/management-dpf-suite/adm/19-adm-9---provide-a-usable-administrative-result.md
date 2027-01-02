## ADM.9 - Provide a Usable Administrative Result

**Type:** Architectural

**Status:** Stable

### ADM.9:0 - Use this when

Use this pattern when a participant needs an authorized administrative condition to become usable, or when an approval or completion message does not establish that the promised result is available. Typical cases are access that still fails, accommodation that cannot be occupied or a payment instruction whose effect is unknown.

Start with what the recipient must be able to do and the provider action expected to make that possible. The first useful result is the promised usable condition with adequate evidence, or the part supplied, any unresolved condition or effect, and the next action that is warranted.

Use an adequate existing provision and recovery instruction directly. A request only for a permission answer can finish under ADM.8; a service whose promised result is a booking can finish with a usable booking. Judge completion against what the service promised.

### ADM.9:1 - Problem frame

A beneficiary, relevant permission and intended administrative condition are known sufficiently to act, or the outstanding prerequisite is explicit. Identify the provider’s assignment and its ability to perform the needed action, or the gap that prevents provision. The handler connects that provider's work to the condition the participant will use.

Several results may occur on the way: a request is accepted, a decision is issued, work is scheduled, a provider acts and an effect becomes usable. Each may be valuable for its own purpose. The handler must determine which one satisfies the particular service promise.

Provision can be synchronous and simple. A participant may immediately receive the required document through an authorized channel. Delayed or externally effected provision may instead require enough attempt identity and observation to recover a failure without duplicating work.

### ADM.9:2 - Problem

A service reports completion when its internal task ends. The recipient then discovers that access still fails, the reservation is unusable or funds have not been confirmed. The unresolved work moves to the recipient, while the service's record appears successful.

A blind retry can make matters worse. An unobserved payment may already have occurred; an interrupted account change may be partly applied. Repeating the instruction without knowing its effect can produce duplication or contradictory conditions.

### ADM.9:3 - Forces

| Force | Tension |
| --- | --- |
| Recipient use | The beneficiary needs a practical condition, while provider systems expose intermediate activity more readily. |
| Permission | The authorized action may be clear even when provision fails; a workaround may change its scope. |
| Recovery | Fast retries can help reversible operations but can duplicate uncertain external effects. |
| Evidence | Adequate confirmation should support the promised use without unnecessary work for the recipient. |
| Continuity | A partial or unknown result needs enough information to decide whether the work can continue, must wait or should stop. |

### ADM.9:4 - Solution

*Who needs to be able to do what, when and under whose authority? → Who can provide it? → What would show that this recipient can use it? → What has the first attempt done, and what could it still do? → Which recovery is permitted? → What can the recipient use now?*

#### ADM.9:4.1 - Recover the promised usable condition

Name the recipient, condition, relevant time and intended use. From the service terms, authorizations and assignments, establish what each provider is allowed to do and what they have undertaken or are bound to supply. Identify anything still missing. If the intended use exceeds that provision, report the gap and seek any further arrangement needed (§4.2). Use ADM.1 or ADM.8 only for an actual unresolved framing or permission question.

What would the recipient be able to do once the provider had kept the promise? Work back to the condition that makes that possible. The promise may end with a right the recipient can exercise later. Establish when and how they can exercise it. Where the provider owes the use itself, follow the work through to that use (§5.1).

State any prerequisite whose absence still prevents provision. An approved service plan does not establish that a provider has been assigned or can deliver it.

#### ADM.9:4.2 - Give the capable provider an executable request

Use a supported channel and instruction if one is available. If the handoff is missing, identify the provider or arrangement needed to make the request executable. Supply the authorized action, actual recipient, relevant resource or destination, effective conditions and information needed to perform it. Preserve sensitive information through the applicable protected mechanism.

For a simple immediate action, the ordinary request and result may suffice. When delay, cancellation or uncertain external effects matter, preserve an identifier and evidence that allow the provider and handler to recover the same attempt.

Find who can establish or repair the effect. A support link is useful here when it reaches a capable provider. If the responsible provider cannot settle the question with the available evidence or authority, use ADM.6 to obtain the missing contribution or identify the gap.

#### ADM.9:4.3 - Establish the effect needed for this use

If provision remains due, the provider performs it under the applicable authorization. To establish the promised effect, the handler uses evidence such as a recipient's successful use, a qualified provider confirmation or another observation accepted by the applicable arrangement.

If provision went to the wrong destination, recover the intended recipient, subject and authority independently of the disputed address. Confirm the corrected effect for that recipient. Separately, trace the original delivery or assignment to the other destination. Check what became available there, for how long and, when relevant, whether there is evidence of actual use. Route any remaining consequence to the party able to contain or reverse it. Correcting the address can leave the earlier effect in force.

Match the evidence to this beneficiary, resource, amount, configuration and time. Could the observation be the same while the promised use failed? Trace what the recipient would still have to do after the observed step. Check where that could fail for this recipient. From the service rules and the evidence for this delivery, work out whether any of those failures is still possible. Where it matters, seek evidence that distinguishes the possibilities, varying the relevant circumstance in a permitted check if needed. To establish an actual use, look for evidence of that use. If you tested only part of the promise, establish what warrants extending the conclusion to the rest (§5.1).

Keep the result proportionate. An ordinary confirmed delivery need not provoke a new independent test unless the promise or actual uncertainty requires it. Could the provider have issued “instruction accepted” without producing the effect? If so, that response alone cannot establish the effect.

#### ADM.9:4.4 - Distinguish failure, partial effect and unknown effect

Locate what actually happened before choosing recovery.

| Observed situation | Next provision question |
| --- | --- |
| The attempt ended without effect and can no longer take effect | If the cause is known, can the provider correct it and retry under the existing authorization and recovery instruction? |
| The instruction is still being executed | Which part can it still supply? Keep that part clear of competing instructions. |
| Part of the effect occurred | What remains needed, what must be preserved, and would another action duplicate or contradict an effect already obtained or still possible? |
| The effect may have occurred or still occur but cannot yet be established | How can the provider recover the earlier attempt's actual state before a potentially duplicate action? |
| The promised condition is usable | Does the available evidence support the requested completion statement within its scope? |

A failed response channel does not prove that the provider action failed. Look up or investigate the same attempt when possible. If the provider cannot establish its present and possible later effects, preserve that uncertainty and restrict the dependent repeat action according to the applicable recovery rule. Compare what the first attempt could have supplied or could still supply with what was promised. For each proposed follow-up, check the combined effect under every remaining possibility. Keep only steps that respect the terms throughout, or report what prevents completion (§5.2).

For a payment, ADM.10 connects the recovered effect to the obligation and records. If data or software must be restored, use the appropriate engineering recovery procedure.

#### ADM.9:4.5 - Recover a permitted path and return the actual result

Apply an adequate existing recovery instruction or permitted alternative. Check separately whether it supplies the promised use and whether the grant covers what the alternative would enable (§5.1).

If the action, amount, recipient, resource or effective time changes materially, check whether the existing grant covers the proposed use. Use ADM.8 for any permission question that remains open. An expired grant cannot be extended by treating the later use as completion of an earlier support ticket.

Return the usable result and relevant limitations, or the remaining condition, competent next action and applicable time or stop condition. Distinguish successful provision, a partial usable result and an unresolved effect. Ending an investigation with a reasoned refusal is a possible case disposition, but it does not mean the requested condition was supplied.

Use [SYSE.26][SYSE] when the supported interaction or failure recovery itself needs design. For a single failed request, use an adequate existing recovery path if one is available. Otherwise identify the missing recovery capability.

### ADM.9:5 - Archetypal Grounding

#### ADM.9:5.1 - The read grant is valid and the service still fails

A researcher has an effective appointment, an accepted identity result and a valid grant to read document D from archive R on 2 October. The provider has been assigned to supply that access. These prerequisites are stipulated as adequate for the example.

By §4.1 the promise is that the researcher can retrieve D on 2 October. An administrator installs the expected access rule and marks the request complete. Even a successful test under the administrator’s own account would not establish that the researcher could retrieve D. The researcher attempts to open D under their actual account and receives an access error. The installation succeeded and the promised use failed. Compare a service that promises a usable reservation for later accommodation. There the handler can establish completion before the guest occupies the room.

The existing support instruction lets the archive provider inspect the account/resource mapping for that attempt. The provider finds that the rule was associated with a different account identifier. It corrects the mapping under its authority. By §4.3 the provider still has to check whether the first mapping exposed D to another account and refer any incident to the responsible party. The researcher then opens D through the permitted channel, and the evidence supports completion for the named document and time.

If the service promise instead covered a larger collection, this single opening would need the applicable additional evidence of that scope.

By §4.5, if the ordinary channel remains unavailable, a supplied authorized attended-reading route may provide the same permitted use. A downloadable copy is not a substitute when the grant excludes downloading. If the usable access cannot be supplied until 4 October, the grant for 2 October does not cover that later use. The permission question reopens.

#### ADM.9:5.2 - A payment response disappeared

Treasury is authorized to transfer 400 units to a specified recipient. The payment provider receives an instruction, but the response connection fails. The available observation is “the response was lost”; it does not establish whether funds were credited.

The handler preserves the original attempt reference and requests its effect through the provider's authorized inquiry channel. The provider confirms credit to the intended account. Under the supplied payment terms, that evidence establishes the promised effect; no second payment is needed.

If the provider instead confirms that the attempt ended without credit and can no longer take effect, treasury can use its applicable authorized retry instruction. If the effect remains unknown, the handler reports that uncertainty and who can investigate it. Suppose credit in full and no credit are both possible. By [ADM.10 §4.4](20-adm-10---reconcile-administrative-obligations-performance-an.md#adm1044---select-the-correction-that-matches-the-discrepancy), even a partial repeat could overpay in the first case, while withholding all 400 could leave the whole obligation unpaid in the second. The failed connection alone cannot tell treasury which course to take.

### ADM.9:6 - Bias-Annotation

Provider dashboards favor events inside the provider's control. Recipients may experience a failure after every internal task has succeeded. Observe the condition relevant to the recipient's use without assuming that one person's feedback represents every user or future attempt.

### ADM.9:7 - Conformance Checklist

**Recognition.** The result names the beneficiary's promised usable condition, what is known about provider action, and the evidence of its effect. For a partial or unknown result, identify what remains and who can act, or the capability still missing.

**Assurance for reliance.** Compare the evidence with the actual recipient, resource and effective conditions. Where repetition could cause harm, use an applicable recovery result. If it leaves a gap, consider each possible course of the first attempt, including effects still pending. Work out the combined result with the proposed next action in each case (§4.4). Keep only authorised actions that respect the terms in every remaining case, including protection against duplicate provision. If the choice still needs a fact, use a qualified recovery procedure to establish it or report what remains uncertain and which action that blocks.

### ADM.9:8 - Common Anti-Patterns and How to Avoid Them

**Closed means supplied** equates an internal record with the beneficiary's condition. Recover the actual promised effect and its evidence.

**Retry to discover what happened** uses another consequential action as a diagnostic for the first. Recover the earlier effect through a suitable observation or qualified recovery.

**Any workaround is equivalent** ignores scope or permission changes. Compare the alternative's actual use with the promise and grant.

### ADM.9:9 - Consequences

Completion becomes meaningful to the participant who needs to work. Failed provision can retain its valid authorization and receive focused provider recovery, while unknown effects are less likely to trigger duplicate actions.

The cost is access to evidence beyond the provider's immediate task status and, sometimes, cooperation across providers. A bounded successful use establishes that result under its conditions; service-wide reliability requires broader observations.

### ADM.9:10 - Architectural Rationale

Authorization, provider action and beneficiary effect are connected but distinct. The first allows an action, the second occurs through performance, and the third determines whether the promised condition was supplied. This separation makes recovery local: repair the failed contribution without inventing another permission or erasing an already completed effect.

### ADM.9:11 - SoTA-Echoing

The working question is how administrative handling reaches the participant's usable condition, including recovery after ambiguous provider effects. The May and July laboratories supply the access and enabling-service failures. Include the participant's effort in obtaining the service when judging whether provision is usable.

For a supported interaction, [SYSE.26][SYSE], §§4.1–4.5, gives the following operations: begin with the user's undertaking, distinguish progress from result and uncertainty, account for what the original attempt may already have done or could still do before a consequential replay, and keep support connected to failed use. ADM adds the explicit institutional grant, promised condition and beneficiary correspondence.

One alternative is to rely on a provider completion response. It is sufficient when its actual semantics and evidence establish the promised effect; it is insufficient when it only acknowledges receipt of an instruction. In §§4.3–4.4, match the provider response to the effect it actually establishes for this promise.

Reopen the affected provision or recovery instruction when the promised use, authorization, provider capability or effect evidence changes, or an actual failure reveals an unsupported transition. For service reliability, examine actual provision under the conditions promised.

### ADM.9:12 - Relations

ADM.1 supplies the enabled condition and ADM.8 the relevant permission when either is unresolved. ADM.7 checks a needed effect claim; ADM.6 helps the handler seek a missing competent contribution or identify what remains unavailable. ADM.10 connects the actual effect to an obligation and participant records.

The handler applies an existing service instruction from ADM.5 where one is needed. [SYSE.26][SYSE] supplies supported-interaction and recovery design for an engineering question; engineering realization itself remains with its qualified provider and method.

### ADM.9:End
