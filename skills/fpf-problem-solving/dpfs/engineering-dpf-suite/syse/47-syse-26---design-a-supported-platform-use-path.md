## SYSE.26 - Design a Supported Platform-Use Path

> **Status:** Stable

> **Normativity:** Guidance within the stated engineering use; examples are illustrative.

### SYSE.26:1 - Problem frame

What do I have to provide to set up a test environment, run a test on a shared bench or obtain an inspection result? Even on a successful trial, what did someone decide before the request? Could the platform leave that choice open for longer? What would make self-service possible? Where will the work still need help?

**First move.** Take one occasion for the work. What do you need to do or establish with the result? Follow the work back to what should set it in motion. Then try to complete it. Where would someone have to find a missing input, infer what happened or obtain help? Compare what the platform offers, what the provider owes and what it can supply.

The platform is itself a [product for the agents doing this work](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions). Design one supported way of working through it. Identify who designs the service and who operates it. Establish separately who is responsible for the product made with it and what that product must do in use.

For a one-off task an existing tool can suffice. For [a new use of several tools together](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse1241---perform-the-move), start from what each already makes possible. If the improvement is unclear, [look for one in the work](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2541---bound-the-users-and-work-affected-by-the-choice). If you still have to decide how to obtain the result, [compare whole arrangements](../../../sections/09-part-c---kernel-extension-specifications/104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence). Use [SYSE.24](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2442---construct-alternatives-by-changing-what-is-supplied) when that choice depends on how to obtain an engineering contribution. For an unclear offer use SYSE.8. Where a qualified procedure is required, can you apply it yourself or obtain the result from someone qualified to do so?

### SYSE.26:2 - Problem

A request can succeed while the next operation still lacks access, the right configuration or evidence. A lost reply can leave another agent about to repeat an irreversible operation. What must the platform let each participant know, choose and do for the work to succeed, even after an interruption?

### SYSE.26:3 - Forces

| Force | Practical tension |
| --- | --- |
| Simple entry | Hiding irrelevant implementation detail helps; hiding a condition that changes the result makes use unsafe. |
| Supported variation | A common route reduces repeated effort, but one rigid template can exclude legitimate work. |
| Retry and recovery | Those affected need a next move after uncertainty; repetition can duplicate an already completed effect. |
| Low coordination | Self-service can reduce case-specific assistance, while maintenance and exception support still need capable providers. |

### SYSE.26:4 - Solution

#### SYSE.26:4.1 - Begin with the work the platform must support

**What would count as success?** Use [SYSE.2 §4.0](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Give the conditions and expected behaviour at the boundary of the platform and in the work that uses its result. What would finish a narrower task? Does the request name a means, a result or a deliverable already promised? Another means may serve the same purpose while leaving a specific deliverable due ([§5](47-syse-26---design-a-supported-platform-use-path.md#syse265---archetypal-grounding)).

Follow a real or proposed attempt. Who sets the task? What did someone decide in advance or interpret for another? Even if the work succeeded, what could you try by leaving that choice to someone else or making it later? What would they need and when? Who or what recognises the occasion, initiates the operation and can still cancel it? What may the platform decide, what does it execute and who must act on the result? A request is one possible trigger. Which actions does a standing instruction require and which does it merely permit? Which event should cause an action, for which object, how often and until when?

Work back from the next action to each result it needs, the operation and provider that can supply it, then the inputs to that operation. Stop at obtainable inputs or identify the missing provision. Follow the professional rules. Can the same early preparation cover every choice still open when it starts? Establish provision before promising it.

Then follow a proposed attempt forwards. At each handover ask what the next operation will actually use. Can the recipient identify the right item, configuration and state? Establish what could differ under one identifier. Check configuration and effectivity (SYSE.13). Test access as the receiving agent, not just as the supplier. Use a known conversion where it preserves the meaning needed for the work. If the input lacks information, establish who can supply it.

When can the next operation first use all it needs together? When will access end, a result expire or a shared resource fall due elsewhere? Include setup, execution and returning the result. For [early preparation](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20412---separate-early-useful-work-from-the-use-that-needs-a-final-result), establish that it will apply to the actual resource and state. Delay what needs a later input. For competing uses include support, then try reserving or sequencing the work, obtaining a longer interval or changing a contribution. Compare elapsed time to completion with the time each resource is occupied. Either can fall without the other. State any condition still to be established. A narrower offer may suffice for some work. Obtain agreement to changes of terms.

**When should the provider start the clock?** Suppose one input will be ready at time `r` and stay usable. Allocating the service at `t` starts a lease of length `L` and setup of duration `s`. After both preparations, the work through delivery takes `p`. The deadline is `D`. Completion at either limit counts. If preparations can overlap freely, the earliest finish is `max(r, t + s) + p`. Both contributions must be ready. Starting as soon as both are ready attains it.

It must fit both the deadline and the lease. Thus `r + p ≤ D`, `s + p ≤ L` and `r + p − L ≤ t ≤ D − s − p`. Conversely these comparisons put that earliest finish within both limits. Choose an available start in that interval. Allocate too soon and the lease can expire before delivery. For a chosen start, subtract the earliest finish from `min(D, t + L)` to find how much later delivery could be. With competing resources, dependencies or a changing input, [check the actual schedule](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20414---follow-every-option-through-the-whole-resource-and-evidence-arrangement) ([§5](47-syse-26---design-a-supported-platform-use-path.md#syse265---archetypal-grounding)).

Use the methods for each contribution. SYSE.30 and SYSE.32 can supply an identified and appropriately verified software artifact, SYSE.33 the environment, SYSE.34 compatibility or recovery of persistent data. Here establish how the results needed for this task become usable together.

#### SYSE.26:4.2 - Bound the supported interaction

For a proposed service, decide which attempts the provider will support. Identify who supplies which inputs, which variants the professional Method can handle, what the service offers, who or what may initiate it, what the provider will return and where that result can be used. A valid request can fall outside the present offer. An existing agreement may already cover work for which the provider now lacks capacity.

For each variation, compare direct provision, qualified assistance or an extension under SYSE.27. Tell the requester what is missing if an input is invalid or permission is absent. For a valid variant outside the offer, explain the limit and any route to an extension. For a promised variant that is temporarily unavailable, arrange recovery under the agreement or take the gap to the parties responsible. Keep the original task in view when proposing another way to finish it.

Work through the existing interface first. Add another only for work it will make possible or easier. For each input, result and diagnostic, who needs which details to act, who may receive them and how are they protected? Preserve necessary personal data under those permissions. Omit other sensitive details. Use the applicable protected authentication mechanism. Keep secrets out of task inputs, results, displays and diagnostics. Obtain missing permission from the responsible authority before acting.

Compare independent use, automation and help on the same task. What skills and decisions does each demand? Who decides what? Would delegating a choice take away part of the practitioner’s work? Supply the controls and observations they need to keep it. Can they follow a documented procedure unaided, including a legitimate variation and recovery? How often would exceptions need a specialist? Weigh automating routine work against integration, support and upkeep.

**Which settings can the provider choose?** For a series of tests, settings suitable separately can spoil the comparison. Which conditions should vary, which must stay fixed and what must [respond to the equipment](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression)? Can the practitioner specify this or request a [suitable environment](55-syse-33---provide-reconstructible-software-development-and-t.md#syse3346---choose-a-fidelity-boundary-and-make-reconstruction-converge)? How will they verify what ran?

Respect the choices the practitioner retains. For each delegated choice, which supported uses still fit what the provider can learn in time from the request, configuration records and other available observations? For a guarantee, find a setting the provider can select in time that works for all those uses. [Check later choices](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice) on what each participant will then know. If no available setting works for a particular use, recognising that use can tell the provider when to seek help or arrange recovery. It cannot make any of those settings suitable. Change the provision or revisit the limits and commitments.

Otherwise, if no setting serves all, which uses exclude a candidate? Who could tell the provider in time? Could a partial description suffice? With each possible reply, including silence by the deadline, try the choice again. Ask again only if a common setting is still missing and clarification could help in time ([§5.1](47-syse-26---design-a-supported-platform-use-path.md#syse2651---how-much-must-a-laboratory-ask-before-reserving-equipment)).

**Would the question suffice?** For one choice with fixed preparation, take each setting in turn and find a use that rules it out. Different uses can defeat different settings. A question fails if even one possible reply, given the other facts known in time, leaves such a group possible. For a finite list of settings and independent choices after replies this test is conclusive: a reply leaving no common setting would itself supply such a group. Can the provider act in time? For [linked choices](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions), try the same earlier commitment across all replies and check the options left to the practitioner.

**Could the sender give that reply?** For each situation the sender can distinguish, including which question arrived, try one reply permitted in every case it could be facing. Regroup the cases by the reply and whatever else the provider will know in time. Check for a common setting in each group. If none works, change the assignment of replies, the question or the source. A distinction in a configuration record helps only if the right participant can consult it in time.

**Who keeps the choice?** Who has to establish the exact list of permitted settings? That participant must be able to distinguish uses whenever their lists differ. Using the same list for both would withhold an option or add an inadmissible one. If the recipient may make this determination, can the provider supply the rule and let the recipient apply it to information already available there? Check separately who must verify the selection. [C.32.LCA §4.4](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) develops this distinction. For several independently changing sources use [A.6.RO §4.5](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose).

Offer a default only for uses it covers. Who may override it? Show how. Can they find and apply the alternative in time and verify the setting before any irreversible step that depends on it?

**How much of the platform do we need?** Can the project take only part of the service and supply the rest elsewhere? Who can run the substitute, take responsibility for the connection and recover if it fails? [Establish that the combination supports the whole task](47-syse-26---design-a-supported-platform-use-path.md#syse2645---exercise-the-interaction-before-relying-on-it). Tell the participants what support and prior evidence still apply and which tests they must perform or repeat. Taking a service should not oblige its recipient to operate it. Buying less of it does not waive a required control.

Use SYSE.28 to place a check or safeguard where it can protect the action that depends on it. Find out which operation has to wait if the check is unavailable and what work can continue. To change the rule or who may grant an exception, return to the authority responsible for it.

#### SYSE.26:4.3 - Make progress, result and uncertainty distinguishable

For each recipient, work back from what they must do or establish. Apply [§4.2](47-syse-26---design-a-supported-platform-use-path.md#syse2642---bound-the-supported-interaction) in reverse: what can the provider tell and report? What could the recipient do with that reply and its own records? If no available action would let it finish across the cases still possible, make the consequential difference visible in time or arrange for someone who can resolve it.

| Situation | What the recipient must be able to establish | Admissible next move |
| --- | --- | --- |
| The provider declined the request | What prevented acceptance, which effects have occurred and whether this case falls within the offer or an existing commitment. | Correct the input, seek permission, ask for an extension or invoke the applicable support arrangement. |
| Work was accepted and is waiting or running | How to find the same attempt, determine its progress and know when to seek help. | Follow that attempt. Check what cancellation can still stop. |
| The provider reports completion | What the provider delivered, for which configuration and how long it can be used. | Check that the result is usable for the intended action. Obtain any missing contribution. |
| The operation failed or its effect is uncertain | What changed, what remains unknown and who can check it. | Use a recovery that preserves the needed result across the remaining possibilities. If these call for different actions, resolve the uncertainty or pause the affected work. |

Distinguish the states that affect the next action or the required evidence. A synchronous operation may need no persistent job record. If attribution to the original attempt matters, provide the identity and evidence needed to establish its effect, or report that it remains unknown.

**Even the first reply can be lost.** Before sending, arrange any lookup or record needed to recover the work or establish what that attempt did. What reference does the caller already hold? A failed search rules out an effect only if it would have found it ([§5](47-syse-26---design-a-supported-platform-use-path.md#syse265---archetypal-grounding)).

**What counts as the same order?** Before automating retries agree what another call means: renew an instruction, ask about progress, retry or start afresh? Identical inputs can express different intentions. If a reference identifies an order, for which caller, operation and parameters? What if they change? Would a request from an authorised successor still count as a repeat? How are expired or superseded orders excluded?

[Compare repeating with refraining](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6443---follow-state-compatibility-and-change-across-the-boundaries) at the point of effect. What if the first attempt had no effect, a partial or a full effect? What could still happen? Could a retry consume resources needed later or undo someone’s subsequent work? Can the provider finish just what remains? If no course works throughout, who can settle the outcome in time? An identifier cannot by itself bridge a gap between producing and recording an effect. Agree how long replay protection must last, including late arrivals and handover. After that, what else justifies proceeding?

A reply can establish that the original order succeeded without establishing that the result is still available. Check present state, permission and time for use. Recover a usable result where possible. Repeat only under the applicable terms and qualified procedure, preserving the intended effect and others’ work. Check what cancellation stopped, what has already happened and what can still take effect. Use [SYSE.42 §4.2](64-syse-42---use-a-selected-tool-and-apply-its-result.md#syse4242---execute-within-the-interfaces-effect-boundary) for execution, [SYSE.47 §4.3](69-syse-47---construct-and-revise-an-agent-s-execution-procedur.md#syse4743---implement-observable-continuations) for implementation and SYSE.34 for recovery of persistent data.

#### SYSE.26:4.4 - Keep support connected to the failed use

Make help reachable where the work can stall. What will a specialist need to recover the attempt? If a reset or loss of access would destroy needed evidence, have it inspected or preserved in time, within the permissions granted. Can each recipient identify the attempt and consult the relevant inputs, configuration, observations and last safe action within their permissions? Who can establish or correct the effect? Carry the case across providers without requiring the requester to reconstruct their internal jobs. If an assignment is missing, identify who can make it or leave provision open.

**When would help still work?** From the last opportunity to finish, allow for the remaining work, restoration, diagnosis and reaching the right provider. Use the [actual dependencies](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20414---follow-every-option-through-the-whole-resource-and-evidence-arrangement) if these can overlap. Could the affected agent recognise the need and obtain help in time throughout the promised hours? Preserve work that can continue, including an authorised manual route. For a new offer compare extending provision with narrowing the offer. For an existing one establish what remedy is due.

Explain the design to the participants. Which action has to wait and why? When preparation is due or a demonstration could settle a doubt, let participants try the work and interpret what happens. Include recovery if it matters to the use. Improve the guidance or preparation, or keep the necessary specialist support. Explaining a technical decision does not assign work or grant an exception.

#### SYSE.26:4.5 - Exercise the interaction before relying on it

Start with the [tests from §4.1](47-syse-26---design-a-supported-platform-use-path.md#syse2641---begin-with-the-work-the-platform-must-support). A walkthrough can expose a design gap. For [readiness or actual use](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse124---solution), check existing evidence. A later trial alone cannot tell who did what earlier. Stop if the evidence suffices and no trial is due. For [a trial](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2544---select-a-justified-next-action), use the actual service with those who initiate the work, perform it and use its result or justify permitted substitutes.

For that trial, select the variations and failures that matter to the task or the claim under test. Can the recipient finish with a legitimate variant? What about invalid or unsupported input? Interrupt the attempt before and after an effect. Delay access and help up to the last useful moment. Try competing demands together or demonstrate how their overlap is prevented. For an automatic start, miss, repeat and delay the trigger. If the action is due even without the signal, how can the agent recognise the occasion in time? Change the object or permission between the signal and the action. Does the operation still occur only when warranted, and as often as intended?

Observe the help given, including preparation. To test [independent use](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2544---select-a-justified-next-action), use a fresh task with only the means and help permitted and available in service. Leave the promised choices to the practitioner, including during preparation. Can another agent take over, find the result and finish? What happens to other work during recovery? Compare observed successes and failures ([software services](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3641---define-the-subject-and-the-good-task-result)) with accounts from participants, including those who gave up. Limit conclusions to the cases the evidence covers.

#### SYSE.26:4.6 - Adapt the affected construction

Find where each affected operation first relied on the changed condition. Did the task change, or the way to obtain its result? For a [different performer](47-syse-26---design-a-supported-platform-use-path.md#syse2641---begin-with-the-work-the-platform-must-support), check what they will know, be allowed to decide and be able to do from start to finish. If the decision comes later, can the service preserve the evidence or answer a later inquiry? Would changing the choice [alter the run itself](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support)? Can the recipient still interpret the reply and recover after interruption ([§§4.3–4](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable))?

Would translating the reply or changing recovery suffice? Compare repairs on the whole task. What can the recipient complete and what capacity must each provider supply? Could changed timing invalidate an input? Reuse unaffected operations and evidence. [Check the changed connection and its failure case](47-syse-26---design-a-supported-platform-use-path.md#syse2645---exercise-the-interaction-before-relying-on-it). Revise any affected instructions or trigger. Return failed attempts and missing provision to [SYSE.25](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse2542---locate-the-burden-without-inventing-its-cause) to reconsider the improvement. For a change in what the parties supply, return to [§1](47-syse-26---design-a-supported-platform-use-path.md#syse261---problem-frame).

### SYSE.26:5 - Archetypal Grounding

**How long does a developer have to test?** Apply [§4.1](47-syse-26---design-a-supported-platform-use-path.md#syse2641---begin-with-the-work-the-platform-must-support). What information can the platform supply on the developer’s behalf? How can a team make all the necessary results available together long enough to use them? At ParcelWorks a developer asks for an isolated preview environment for service change r17 to run the address-form acceptance test. The team already uses a continuous integration (CI) service and an artifact registry.

Two packages were built from r17. Is the developer testing the proposed release or investigating the earlier build? Ask for the package and service variant. The agreed test fixes the runtime recipe and synthetic data set s4. The provider can supply both and report which it used. If the developer is comparing data sets, leave that choice open.

Work back from testing to design the interaction. The build and verification tools identify the package. The request must preserve that identity, the recipe supply a compatible runtime and the loader check the data version. The environment provider creates the environment. How will the developer find it, check access and tell how long it will last? The reply can identify the environment, give its expiry and report the access check. Access under the provider’s account alone does not establish access for the developer.

Suppose a twenty-minute lease starts when creation begins. Creation takes five minutes, data preparation fifteen, loading two and testing ten. In this example the ten minutes include saving the outcome outside the disposable environment. Access is already effective and there is no other delay. Doing everything in sequence after allocation would take 5 + 15 + 2 + 10 = 32 minutes. The environment would expire before the test could finish.

Here the team can prepare s4 without the environment. Prepare it first. Creation, loading and testing then occupy 5 + 2 + 10 = 17 minutes of the lease. The developer gets the result 15 + 17 = 32 minutes from the start of preparation, as with a longer lease in the original sequence.

Could the team finish sooner? Let data preparation start on receipt of the request and run independently of creation. The data alone followed by loading and testing takes 15 + 12 = 27 minutes. A result by minute 20 would require some earlier preparation or another change. Would data prepared before the request still be valid?

To finish by minute 27 with a twenty-minute lease, use [§4.1](47-syse-26---design-a-supported-platform-use-path.md#syse2641---begin-with-the-work-the-platform-must-support). Start creation no earlier than minute 7 so the lease lasts through minute 27. Start no later than minute 10 to finish creation by minute 15. Either endpoint works if completion at expiry counts. Starting at minute 10 also minimises occupied time if the team can release the environment as soon as it saves the result.

The team can also extend the lease or reserve an environment with an operator’s help. For routine tests, it wants to stay within its compute allowance and avoid booking the operator. Given the stated access, qualified preparation of s4 and available times, it chooses the existing lease and the developer’s usual CI interface. For rare exceptions it might prefer help. The timings are design assumptions to test.

**After an interruption ([§4.3](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable)).** The provider accepts request q17 and creates environment e42. The reply is lost. A fresh request could create another environment. For lookup by q17 alone the caller needs that reference before the reply can be lost. Suppose the provider records the caller, q17 and the selected inputs together with the creation of e42. A lookup can now return the original result and the current state. A request for a different package under q17 needs clarification.

If creation could succeed before the provider recorded the link, an empty lookup would also fit an existing environment. Can support reconcile the allocation or rule out even a late creation? A day shift alone cannot provide overnight recovery ([§4.4](47-syse-26---design-a-supported-platform-use-path.md#syse2644---keep-support-connected-to-the-failed-use)).

Take the start at minute 10. Access fails just after loading, seven minutes into the lease. Restoring it immediately and testing for ten minutes would finish at minute 27. The lease runs to minute 30, but there is no time to spare against the promised deadline. If only the lease limits another run, diagnosis and restoration at the same point can take up to three minutes. Recheck access, package, recipe and data together. With only two minutes left on the lease even instant recovery is too late. Obtain an authorised extension or another suitable interval and check the delivery deadline again.

For a build language outside the offer, explain which extension or assistance the developer can request. If the provider has already undertaken to support that language and the matching recipe has become unavailable, use the agreed recovery arrangement or raise the gap with the provider. Whenever the provider supplies an environment, tell the developer when access ends and how to retain the permitted test result.

**A changed use ([§4.6](47-syse-26---design-a-supported-platform-use-path.md#syse2646---adapt-the-affected-construction)).** A fresh export for this environment now takes 25 minutes after creation. Preparing it earlier would invalidate it. Creation, preparation, loading, testing and saving take 5 + 25 + 2 + 10 = 42 minutes. No 20-minute lease can cover them. Starting creation on request, can any extension meet the original 27-minute deadline? What must change before a longer lease or assisted reservation can work? Check capacity, access and the new data conditions. Report the remaining limit. The s4 route still works.

**Can CI take over?** Return to the test that fixes s4. For a comparison, how would CI learn which data sets to use and what to keep fixed? The engineer instructs and authorises CI to start one trial per package approval, only while it holds. With all else ready, deliver two notices of that approval and keep it in force. Expect one trial and its result, even on test failure. In a separate run, withdraw approval before CI can start. Neither notice permits a start. Next, delay both notices until after withdrawal without holding CI back. Might CI have started earlier? Finally, omit the notice while approval holds. How could CI still act in time? Compare an independent record of approvals with pending and past trials. [At trial start](64-syse-42---use-a-selected-tool-and-apply-its-result.md#syse4242---execute-within-the-interfaces-effect-boundary), check approval and exclude a second start under it, concurrent or late.

Let CI use its own access. Suppose only support can recover a lost creation result. Can CI hold the affected run, pass the attempt reference to support and resume in the same, still usable environment without a developer interpreting a screen for it? [Try both interruptions](47-syse-26---design-a-supported-platform-use-path.md#syse2645---exercise-the-interaction-before-relying-on-it). Losing the approval notice calls for a different remedy.

The platform team checks whether the project can obtain the result with package, recipe and data identity before expiry. The project team judges the address form. A failed address test can demonstrate successful provision. The release authority still has to [decide on release](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse144---solution).

**What if the project lead asked for a dashboard?** Ask whether the lead wants to compare models, decide whether to accept a component or obtain the display itself. If the team has promised the display, supplying a test report alone cannot meet the promise. An agreed display does not establish that the component passed.

**Can a destructive test be repeated?** The engineer chooses the conditions. A qualified operator runs the test. A request names component configuration C4, the intended operating range and the measurement needed for an engineering decision. The returned booking confirms a slot. That can complete a scheduling task, not a decision on the component. The same specimen number may survive further treatment. To use the measurement, [identify the specimen as it was when tested](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim), the setup and the applicable measurement qualification. If the test report is missing, ask the operator what happened to the specimen and whether a result can be recovered. Establish whether another specimen could answer the same question and who can authorize its use before consuming one.

A new specimen alone cannot tell how the first behaved. Compare [§4.3](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable). The developer may still locate e42. A second notice may be harmless; another creation consumes capacity. A repeat could move a part twice or overwrite a later change.

#### SYSE.26:5.1 - How much must a laboratory ask before reserving equipment?

Apply [§4.2](47-syse-26---design-a-supported-platform-use-path.md#syse2642---bound-the-supported-interaction). A laboratory has to reserve one fixture for a test. The request identifies the instrument. The test designer knows which of three operating ranges applies. The laboratory can reserve any available fixture qualified for that range. Only fixtures 1 and 2 qualify for range A, 2 and 3 for B, and 1 and 3 for C. All three are available. Each pair of ranges shares a fixture, yet any fixed choice fails for one range.

Fixture 3 works for B and C. Only A would rule it out. The laboratory can ask “Is the test in range A?” For a “yes”, reserve fixture 1. For a “no”, reserve fixture 3. If no answer arrives by the booking deadline and silence is possible for every range, the laboratory still lacks grounds for either reservation. Which other range could the lab ask about instead? It needs to split the triple, not identify the range in every case.

The booking service sees only the instrument. It cannot answer on the designer’s behalf. Get the reply from the designer or an authorised test plan in time. Now let the designer keep the full choice. If the laboratory must display exactly the applicable list and knows only the instrument, it needs three distinguishable replies for three different lists. But suppose it may publish the qualification table and rely on the designer to check the choice. The designer can read off both options and send just the fixture number to reserve. That number alone need not tell the laboratory the range ([§4.2](47-syse-26---design-a-supported-platform-use-path.md#syse2642---bound-the-supported-interaction)).

### SYSE.26:6 - Bias-Annotation

Check first and infrequent use, unfamiliar variants, missed triggers and abandoned or assisted attempts. What did others do for the practitioners, even before the request? Compare the participants’ accounts with available records. Replaying a message may be cheap. Repeating a physical operation, consuming a specimen or renewing a commitment may be irreversible.

### SYSE.26:7 - Conformance Checklist

- Who supplies the inputs and who makes each choice? Where the provider promises a suitable setting, check it against every supported use still possible at the time of choice. Can those entitled to change a default find out how and do it in time? What can each recipient do or establish with each reply, or without one?
- The design shows how long those doing the work will have the results they need together and whether the task can finish in that time.
- Can recipients [distinguish the stages](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable) from acceptance to a usable result wherever that affects the work or the evidence required?
- Those who must respond can tell an invalid input from a legitimate use outside the offer or a failure to deliver an agreed service. Each has a workable response or an identified gap.
- The recovery procedure accounts for partial effects, earlier success, delayed effects, current authority and uncertainty before a retry or cancellation.
- The design identifies the providers, access and support needed. Before offering operational support, establish that capable providers are available. Compare actual capability with any existing commitment. Identify who can remedy a shortfall or agree to a change of terms.
- What does the description establish? What have participants demonstrated in a walkthrough, a trial or actual use? Which checks are still due?

### SYSE.26:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| A completed backend job is reported as completion of the receiving task. | Check the returned result with its intended consumer and expose any remaining condition. |
| A timeout offers “try again” without an attempt lookup or effect check. | Use the applicable recovery contract. Resolve any earlier effect that could make another attempt unsafe. Repeat only within its qualified conditions and authority. |
| Every request is forced into the common template. | Distinguish invalid input from a legitimate unsupported variant and provide the corresponding return. |
| The support page lists a team that cannot repair the failure. | Recover the actual provider capability and assignment, or state that support is not yet supplied. |

### SYSE.26:9 - Consequences

Recipients know which choices remain theirs and what they can do after a failure. Providers can connect it to the work at risk. Designing and maintaining variant, feedback and recovery behavior costs effort.

### SYSE.26:10 - Rationale

Each handover can succeed on its own terms and still leave nobody able to finish. Working back from what the practitioner must do or establish exposes which results must be usable together. Trying the work forward shows whether each participant can obtain and act on them, including when a different agent must take over.

### SYSE.26:11 - SoTA-Echoing

**How much should the platform take over?** Adopt R8, ch. 7, “DevOps and platform engineering”: the platform serves those making the product. Adapt the [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/), “What is a platform” and attributes 4–6. Connect services but let teams use a part and supply another part themselves (§4.2). Keep the controls and observations the product team needs. For a series of tests this can mean specifying a relation between runs, not operating the equipment. The paper’s wiki example illustrates a thin interface. If existing services and instructions already give practitioners the choices and results they need together (§§4.1–2), no new interface is necessary. Self-service trades recurring coordination for integration and upkeep. Reconsider assistance when the mix of tasks or capacity changes.

**Whose next action does the reply support?** Adapt [DORA, “Prioritize clear feedback” and “Measuring impact”](https://dora.dev/capabilities/platform-engineering/). A developer’s reported experience and actual delivery can change differently. [Spotify’s Backstage](https://engineering.atspotify.com/2026/06/code-with-claude-coding-is-no-longer-the-constraint) serves developers and agents through different interfaces. [Honk, part 3](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3) reports how selected findings guide further changes and why passing automated checks can still leave a functional error. In §§4.3–5 establish what each recipient can do with the interpretation and help available in use. Reassess that conclusion when the recipient changes. Neither account of software practice qualifies a physical test.

**Can the caller safely repeat the request?** Adapt [Amazon, “Retries and semantic equivalence”, “Late arriving requests” and “Same client request ID, different intent”](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/): recognise a retry by intent, keep the effect and its record together and return an equivalent answer. [Stripe’s API versions](https://docs.stripe.com/api/idempotent_requests) differ on what a retry does after a failure. In §4.3 check the actual terms, including when the provider forgets the attempt. Returning a former result cannot restore an expired resource. Renewing a time-limited instruction can itself be the intended action, as distinct from checking a longer operation’s progress ([Boston Dynamics, Robot Services](https://dev.bostondynamics.com/docs/concepts/robot_services.html)). Check the effect of repetition again when the command, timing or provider changes.

### SYSE.26:12 - Relations

SYSE.25 helps decide whether to retain or change provision for the task, or what further result the choice needs; SYSE.24 compares ways of obtaining an engineering contribution. SYSE.12 develops the enabling System and separates readiness from later use. SYSE.13 supplies configuration identity. SYSE.27 develops contribution and compatibility paths; SYSE.28 places already justified controls. Software environment construction, state recovery and task measurement are supplied respectively by SYSE.33, SYSE.34 and SYSE.36. Use SYSE.14 for a required release decision; release authority remains with its applicable holder.

### SYSE.26:End
