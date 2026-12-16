## SYSE.26 - Design a Supported Platform-Use Path

> **Status:** Stable

> **Normativity:** Guidance within the stated engineering use; examples are illustrative.

### SYSE.26:1 - Problem frame

Use this pattern when a practitioner knows the engineering result needed next but must repeatedly discover how to request it, which inputs are acceptable, what a delay or failure means, or how to recover. For example, a developer may need a test environment, a test engineer a bench run or a manufacturing engineer an inspection result. The available tools may work while the interaction between their users and providers remains unreliable.

Start with the use the path is to support. Who supplies what to whom? Which decisions belong to the user and what must the user know in time to make them? A representative attempt can expose a missing connection. Compare what the intended range of uses calls for with what the provider offers, what the parties have already agreed and what the provider can actually deliver. A proposed interaction can settle a design question. If provision falls short of an existing promise, identify the affected work and arrange support or seek agreement to a change.

The intended reader understands the professional task and can obtain its specialist results. The new work here is to organize their use through the platform: connect inputs and returned results, preserve the conditions needed by the whole attempt, and give users and providers a workable continuation. A catalogue of available services is insufficient when these connections remain to be designed.

Platform Engineering concerns Systems that enable their users' work. This pattern concerns one way of obtaining a result through those Systems and their providers, not every aspect of the platform. If the desired improvement is still unclear, use SYSE.25 to choose it. If complete alternative obtaining arrangements must be compared, use SYSE.24. If the interaction is already clear but the underlying professional operation is not qualified, address that operation rather than redesigning the entry form. An already sufficient one-off tool result needs no supported-path redesign. When the provider's offered result and conditions themselves are unclear, use SYSE.8 to develop that provider concept before making the promise.

### SYSE.26:2 - Problem

A user can submit a valid request yet receive only a job number, a generic error or a link to an obsolete result. A provider can report technical completion while the user still lacks the configuration, evidence or access needed for the next engineering action. Repeating the request may create a second environment or repeat a physical operation that cannot be undone.

The missing engineering work is to connect the user's undertaking to the actual accepted inputs, operations, returned result and support. The connection must work in the cases the users encounter, including variations or failures that affect their next action.

### SYSE.26:3 - Forces

| Force | Practical tension |
| --- | --- |
| Simple entry | Hiding irrelevant implementation detail helps; hiding a condition that changes the result makes use unsafe. |
| Supported variation | A common route reduces repeated effort, but one rigid template can exclude legitimate work. |
| Retry and recovery | Users need a next move after uncertainty; repetition can duplicate an already completed effect. |
| Low coordination | Self-service can reduce case-specific assistance, while maintenance and exception support still need capable providers. |

### SYSE.26:4 - Solution

#### SYSE.26:4.1 - Begin with the user's completed undertaking

Work backwards from the action each user needs to complete. A request can name a proposed means, the useful result or a deliverable already agreed. For example, a practitioner who asks for a dashboard may need to compare models or decide whether to accept a manufactured item. Find out which decision the display would support and which alternatives would lead to different decisions. If the dashboard itself is a promised deliverable, keep that undertaking in view when considering another way to help. Check the applicable professional rules and follow an actual or proposed attempt where the connection is unclear.

Identify the endpoint from the user’s task. For example, a booking can complete the task of scheduling a bench run. A decision on whether a component passed calls for the test result for that component. Trace the work beyond booking, job start and completion to the point where the user can make that decision.

Name the System or provider that supplies each indispensable operation. Recover existing configuration identities and conditions through SYSE.13. When a professional Method is missing, name its required result and supplier. A clear description of a missing operation is useful for design, but does not justify promising that operation to users.

For each result users need, ask which operation can provide it and what that operation needs in turn. Continue until the inputs are obtainable or you can name the missing operation or connection. Include preparation before the visible request. For example, to run an acceptance test a developer may need an environment with the intended package, compatible data, effective access and enough time left to run the test.

Then follow a proposed attempt forwards. At each handover ask what the next operation will actually use. Can the recipient identify the right item, configuration and state? For example, different packages can come from one source revision. Access can work for the provider’s account yet fail for the user. A specimen may have undergone further treatment under the same identifier. Use a known conversion where it preserves the meaning needed for the work. If the input lacks information, establish who can supply it.

Explain how the operations fit together. Preparation may proceed independently while waiting for a resource, but only if it does not depend on that resource's later identity or mutable state. Delay the part that needs a result until it can use it. Reserve or sequence shared resources when simultaneous demand would defeat the result. For a provisional design, show the condition that must still be established; do not replace it with the word “integrated.”

**Check the work as a whole.** When can the user first put all the contributions to use together? How much time remains before a result expires, access ends or another user needs the resource? Include setup, execution and making the result available for its next use. Check demand against shared capacity and support. If the work will not fit, try doing some of it earlier, obtaining a longer interval, reserving capacity or changing how a contribution is supplied. Compare the effect on elapsed time for the user and on the time each shared resource is occupied. A change can improve one while leaving the other unchanged. A narrower offer may serve some users. Obtain agreement to any change of existing terms.

Keep the professional suppliers intact. SYSE.30 and SYSE.32 can supply an identified and appropriately verified software artifact; SYSE.33 supplies the environment construction; SYSE.34 supplies the relevant persistent-data compatibility or recovery result. Use only the contributions the task needs. The supported path explains what it receives from them and how their outputs become usable together; it does not replace their Methods with generic “build,” “deploy” or “restore” labels.

#### SYSE.26:4.2 - Bound the supported interaction

For a proposed service, decide which attempts the provider will support. Identify what the user supplies, which variants the professional Method can handle, what the service offers, who may request it, what the provider will return and where that result can be used. A valid request can fall outside the present offer. An existing agreement may already cover work for which the provider now lacks capacity.

For each variation, compare direct provision, qualified assistance or an extension under SYSE.27. Tell the user what is missing if an input is invalid or permission is absent. For a valid variant outside the offer, explain the limit and any route to an extension. For a promised variant that is temporarily unavailable, arrange recovery under the agreement or take the gap to the parties responsible. Preserve the user’s original question throughout.

Use an interface already natural for these users when it suffices: a callable operation, a command, a workbench interaction or a short agreed request can provide the supported interaction. A new portal is justified only by an additional user result. Pass required credentials through the applicable protected authentication mechanism; keep its secret material out of task request and response payloads, displays and diagnostics. Determine which task information is necessary and permitted in the input, returned result and display, who may receive it, and how it is protected. Preserve necessary personal data within those permissions and protections; omit sensitive details that the receiving action does not need. Keep diagnostic detail to what its authorized recipient needs to understand the result or take the next action. If a necessary permission is unavailable, return that condition to the authority that can grant it before the affected operation.

Build a feasible interaction around the choices users and providers are meant to make. A qualified operator can supply an agreed result. If the user's work is to design a test, the platform can supply equipment and observations while leaving the consequential test choices to that user. A path can automate routine execution and bring a specialist in for exceptions. Compare feasible alternatives where their differences matter to the commission.

Compare these forms for the same supported task. Ask which decisions users must understand, how often assistance is needed, what happens under a legitimate variant, and what support must remain available. A documented procedure can be the thinnest sufficient path when its users can follow it and its providers can support it. An automated wrapper may be thinner in the user interface while moving considerable integration and recovery work into the provider. Include that work in the comparison.

**Which settings can the provider choose?** Leave the user the decisions their work calls for. For each choice entrusted to the provider, start with what the provider will know when the setting has to be fixed. Given the request and the available configuration records, which supported uses are still possible? To guarantee a usable result, find one setting the provider can select in time that works for all those uses. Check the remaining choices in turn with the information each participant will have then (§4.1, [C.43:4.2](../../../sections/09-part-c---kernel-extension-specifications/133-c-43---connect-observation-choice-and-action-in-control.md#c4342---build-the-account-of-the-situation-needed-for-the-choice)).

If a use has no suitable setting, more information about which use is intended cannot fix that. Change what the service can supply or revisit its limits and commitments.

If each use has a suitable setting but none works for all, try one candidate. Which uses rule it out? What could the user, a configuration record or a specialist tell the provider in time to distinguish those uses from the rest? For each possible reply, check whether one setting covers the uses still possible. If a reply leaves too many possibilities for one setting, repeat the comparison while there is time. Include the case where no reply arrives in time.

For example, a laboratory has to reserve one fixture for a test. The request identifies the instrument. The requester knows which of three operating ranges applies. The laboratory can reserve any available fixture qualified for that range. Only fixtures 1 and 2 qualify for range A, 2 and 3 for B, and 1 and 3 for C. All three are available. Each pair of ranges shares a fixture, yet any fixed choice fails for one range.

Fixture 3 works for B and C. Only A would rule it out. The laboratory can ask “Is the test in range A?” For a “yes”, reserve fixture 1. For a “no”, reserve fixture 3. If no answer arrives, the laboratory still lacks grounds for either reservation.

Use this comparison to decide what the interface needs to ask. Offer a default only for uses it covers. If users may choose another setting, show them how. When users combine capabilities, explain which checks on the whole result they will need to repeat and what support they can obtain.

Use SYSE.28 to place a check or safeguard where it can protect the action that depends on it. Find out which operation has to wait if the check is unavailable and what work can continue. To change the rule or who may grant an exception, return to the authority responsible for it.

#### SYSE.26:4.3 - Make progress, result and uncertainty distinguishable

Decide what the user can observe at the points that change their next action.

| Situation | What the user needs to know | Admissible next move |
| --- | --- | --- |
| The provider declined the request | What prevented acceptance, which effects have occurred and whether this case falls within the offer or an existing commitment. | Correct the input, seek permission, ask for an extension or invoke the applicable support arrangement. |
| Work was accepted and is waiting or running | How to find the same attempt, determine its progress and know when to seek help. | Follow that attempt. Check what cancellation can still stop. |
| The provider reports completion | What the provider delivered, for which configuration and how long it can be used. | Check that the result is usable for the intended action. Obtain any missing contribution. |
| The operation failed or its effect is uncertain | What changed, what remains unknown and who can check it. | Use a recovery that preserves the needed result across the remaining possibilities. If these call for different actions, resolve the uncertainty or pause the affected work. |

Use these distinctions where they change what the user can do. A synchronous operation may need no persistent job record. If attribution to the original attempt matters, provide the identity and evidence needed to establish its effect, or report that it remains unknown.

Recover an existing usable result when possible. Before repeating an interrupted operation, ask what would happen if the first attempt had already taken effect, in full or in part. Compare that with a failure before any effect. For example, a repeat could send a second notification, move a part again or overwrite a later change. Use the current permission, interface agreement and qualified operating procedure to establish whether repeating preserves the intended result and other participants’ work in every case still possible. When it could do harm, find out what happened or hold that action. Check what cancellation actually stopped and what effects remain. Use the qualified recovery Method for the subject, including SYSE.34 for persistent software data.

#### SYSE.26:4.4 - Keep support connected to the failed use

Make the support return available where the user encounters the failure. Carry the attempt identity, relevant input/configuration, observed result and last safe action, subject to confidentiality. The user should not have to reconstruct a hidden chain of provider job numbers.

Determine who can investigate or repair the provision and which promise is in force. If the assignment is missing, ask the relevant authority who can provide support, or identify the gap when the design must remain provisional. Keep the user's continued-work option visible, including a bounded manual route when it is usable and permitted.

Arrange support for the scope promised. Establish when diagnosis is available, which provider can observe or change each consequential effect, and how a case crosses provider boundaries without making the user rediscover them. A platform team need not operate every backing service, but a supported path needs an attainable continuation when one fails. If the named operator is available only during a shift, arrange coverage for other promised hours. For a new offer, consider limiting support to that shift.

Explain the path's technical decisions to practitioners and contributors. When the commission includes user preparation, or a demonstration can resolve an open question, give practitioners an attempt whose result they can interpret. Include a failure if it changes the next move. For example, a practitioner may need to retrieve an uncertain creation before deciding whether to create a second resource. Repair the description or preparation when the missing knowledge belongs to supported use; retain necessary specialist assistance in the arrangement. This technical leadership develops shared understanding of the selected design. Assigning Work, granting rights and authorizing exceptions remain with the holders of those rights.

#### SYSE.26:4.5 - Exercise the interaction before relying on it

When a test is needed, try the supported case with a representative user and the intended result consumer. Select further cases from the supported variants and actual failure modes: a valid variation, an invalid or unsupported request, delay where timing matters, and interruption where an operation's effect may already have occurred. Check that each selected case leaves an intelligible next move and preserves the result's identity.

A desk walkthrough tests the description. A trial against the actual provision tests more: whether the request reaches the right System, the operation works under the stated conditions and the result can be used. Keep those evidence claims separate. SYSE.12 distinguishes a readiness assessment made before relying work from a later assessment of actual use; SYSE.36 helps observe software-service user tasks. Stop at the design result or bounded trial result that the current decision needs.

Select trial conditions from the design's actual failure modes. If short-lived access is the critical join, include a delayed preparation. If two operations share the only resource, exercise the intended overlap or its enforced exclusion. Observe what the practitioner can complete and what the provider must do, including any assistance supplied during the trial. Increase reliance only within the conditions that the evidence covers. A well-explained prospective path may be a useful design result while a capability or an unavailable provider still prevents its realization.

#### SYSE.26:4.6 - Adapt the affected construction

Start with the changed condition and identify the operation or join that relied on the old value. For example, a longer data setup can require earlier preparation or a longer environment lifetime. A new user group may require a different entry or teaching arrangement while the construction remains valid. A changed provider response can require an adapter or a different recovery operation.

Compare the affected alternatives at the whole-task boundary. Extending a lifetime can solve the user's problem and exceed the shared resource budget; preparing earlier can solve the budget problem and use data that is stale at execution. Derive the supported continuation from both conditions. Reuse unaffected operations and evidence, exercise the changed join and its failure branch, and update the description used by the next practitioner. If no construction fits, return the precise missing provision or reconsider the desired result through SYSE.25. A broader change in obtaining arrangement returns to SYSE.24.

### SYSE.26:5 - Archetypal Grounding

This example illustrates two design choices. What information can the platform supply on the user’s behalf? How can a team make all the necessary results available together long enough to use them? At ParcelWorks a developer asks for an isolated preview environment for service change r17 to run the address-form acceptance test. The team already uses a continuous integration (CI) service and an artifact registry.

Different packages can be built from r17. A developer testing a proposed release and a colleague investigating an earlier build might request r17 and mean different packages. Ask which package and service variant to exercise. Suppose the agreed test for this variant fixes the runtime recipe and synthetic data set s4. The provider can derive those inputs and report what it actually used. If the developer is comparing two data sets, give them that choice. To begin the test they also need the environment identity, effective access and expiry time. The environment provider creates the environment. The platform team designs how the developer obtains and checks it.

Construct the whole attempt before choosing an interface. Working backwards, the test needs an identified artifact and matching runtime, synthetic data accepted by that runtime, effective access for the developer and an available test interval. The existing build/verification and environment Methods supply these professional operations. The platform design connects their results: the request preserves the artifact identity, the recipe fixes its compatible runtime, the data loader checks the supplied data version, and the response reports the observed environment and access state. Completing the environment operation alone is an intermediate result.

Suppose a twenty-minute lease starts when creation begins. Creation takes five minutes, data preparation fifteen, loading two and testing ten. In this example the ten minutes include saving the outcome outside the disposable environment. Access is already effective and there is no other delay. Doing everything in sequence after allocation would take 5 + 15 + 2 + 10 = 32 minutes. The environment would expire before the test could finish.

Can the data be prepared earlier? Here the team can prepare s4 without the environment because the test specifies a fixed synthetic set. Prepare it first. Creation, loading and testing then occupy 5 + 2 + 10 = 17 minutes of the lease. The user gets the result 15 + 17 = 32 minutes after preparation starts, just as with a longer lease and the original order. This change fits the lease. A user who needed the result within twenty minutes of asking would need a different design.

Three alternatives are considered: extend the lease, prepare the synthetic data first, or use an operator-assisted reserved environment. For routine tests the team prefers to stay within the existing compute allowance and avoid booking an operator. With the preparation method qualified for this fixed dataset, access in place and the fifteen minutes available before allocation, preparing data first meets both aims. The user already works through CI, so a small interaction there is chosen. At higher uncertainty or low-frequency exceptional use, the assisted alternative could be preferable. These are stipulated design premises and arithmetic, not measured service guarantees.

In the first walkthrough, the provider accepts attempt q17 and creates environment e42, but the response is lost. Submitting a new request would create a second environment. In the revised design the caller assigns the request identifier q17 and saves it before submission. The provider records q17 with the creation request and links it to e42. A lookup by q17 now returns e42 and its current state. If lookup is unavailable, the caller can give q17 to support and wait for clarification before requesting another environment.

For a trial of the remaining time, suppose the provider has created the environment and loaded s4 by minute seven, but the developer’s connection fails. Report the access failure and how to seek help. After restoring access, check the connection, package, recipe, data and remaining time together. At minute eight of the twenty-minute lease, twelve minutes remain for the ten-minute test. At minute eighteen, arrange a permitted extension or another suitable interval.

For a build language outside the offer, explain which extension or assistance the user can request. If the provider has already undertaken to support that language and the matching recipe has become unavailable, use the agreed recovery arrangement or raise the gap with the provider. Whenever the provider supplies an environment, tell the developer when access ends and how to retain the permitted test result.

Now suppose the test needs a fresh environment-specific export that takes twenty-five minutes to prepare and cannot be prepared before that environment exists. Moving preparation earlier no longer preserves the input. Five-minute creation, twenty-five-minute preparation, two-minute loading and the ten-minute test require 42 minutes in sequence, including saving the outcome. The team cannot offer this variant under the twenty-minute lease. Extending the lease to an agreed window or arranging a reserved assisted run can work only after checking shared capacity, access and the new data conditions. If neither is available, the user receives that precise limitation. The previously supported synthetic-data path remains usable.

The final description states that qualification is for obtaining and using the preview environment in this test. If the test runs, its result, including any failure, is returned with the artifact, recipe and data identity before expiry. Production deployment, exposure and release decisions retain their own authority and evidence. On actual implementation, the representative trial must also establish the assumed timings and access; the design arithmetic does not do that.

For a physical example of preserving the user’s choice after interruption, consider a destructive test. A request names component configuration C4, the intended operating range and the measurement needed for an engineering decision. The returned booking confirms a slot. To use a later measurement the engineer needs to know which specimen was tested, the setup and the applicable measurement qualification. If the test report is missing, ask the operator what happened to the specimen and whether a result can be recovered. Establish whether another specimen could answer the same question and who can authorize its use before consuming one.

In both examples, choose what to return by asking which actions the user can still take. Apply §4.2 from the user’s side. What can the user tell in time from the reply and their own records? Can they choose an action that lets them finish in every case still possible? If the answer depends on what happened, make that difference visible in time or provide assistance that can resolve it.



### SYSE.26:6 - Bias-Annotation

Evidence from frequent expert users can hide the difficulties of infrequent users and unsupported variants. Include evidence from users who abandon the route or need assistance, as well as records of abandoned or assisted attempts when available. Software examples also make replay look cheap; physical changes, consumed specimens and external commitments can make the same action irreversible.

### SYSE.26:7 - Conformance Checklist

- Who supplies the inputs and who makes each choice? Where the provider promises a suitable setting, check it against every supported use still possible at the time of choice. What could the user do with each reply?
- The design shows how long users will have the results they need together and whether the task can finish in that time.
- Users can distinguish acceptance, progress, intermediate completion and a usable returned result.
- Users can tell an invalid input from a legitimate use outside the offer or a failure to deliver an agreed service. Each has a workable response or an identified gap.
- The recovery procedure accounts for partial effects, earlier success and uncertainty before a retry or cancellation.
- The design identifies the providers, access and support needed. Before offering operational support, establish that capable providers are available. Compare actual capability with any existing commitment. Identify who can remedy a shortfall or agree to a change of terms.
- Description, desk walkthrough, actual trial and later use support only their own evidence claims.

### SYSE.26:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| A completed backend job is reported as the user's completed task. | Check the returned result with its intended consumer and expose any remaining condition. |
| A timeout offers “try again” without an attempt lookup or effect check. | Use the applicable recovery contract. Resolve any earlier effect that could make another attempt unsafe. Repeat only within its qualified conditions and authority. |
| Every request is forced into the common template. | Distinguish invalid input from a legitimate unsupported variant and provide the corresponding return. |
| The support page lists a team that cannot repair the failure. | Recover the actual provider capability and assignment, or state that support is not yet supplied. |

### SYSE.26:9 - Consequences

Users can identify the decisions they need to make and a usable next move after failure. Providers gain evidence that connects a fault to a user undertaking. Designing and maintaining variant, feedback and recovery behavior costs effort.

### SYSE.26:10 - Rationale

An enabling System matters through the work its users can complete with it. Designing only the successful technical operation leaves users to integrate configuration, interpretation and recovery themselves. Exposing the conditions that change their next action reduces that hidden integration work.

### SYSE.26:11 - SoTA-Echoing

**Adapt** the [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/), especially “What is a platform,” platform attributes and provider relations. It describes integrated capabilities, documentation, support, composability and a thin layer over real providers. A wiki or direct provider route can be sufficient in its terms.

This pattern develops a particular engineering construction within that line: work backwards from a usable result, connect the supplying operations forwards and resolve conditions that must hold across them. The preview example shows why an appropriate collection of services can still need an ordering or lifetime repair. A qualified existing provider composition can supply that construction without another platform layer.

**Adapt** the task-feedback guidance in [DORA Platform engineering](https://dora.dev/capabilities/platform-engineering/) for sections 4.3–4.5. Use feedback to show what the recipient can do next, including how to check an earlier effect or proceed when it remains uncertain.

Assisted provision and self-service are serious alternatives. The selected design exchanges recurring human coordination for explicit interface, recovery and maintenance work only where the task warrants it. Reopen on changed use, provider behavior, shared capacity, validity windows or support. These software sources inform the design; the physical-bench transfer remains conditional on its own qualified operations and effects.

### SYSE.26:12 - Relations

SYSE.25 helps decide whether to retain or change provision for the task, or what further result the choice needs; SYSE.24 compares whole obtaining arrangements. SYSE.12 develops the enabling System and separates readiness from later use. SYSE.13 supplies configuration identity. SYSE.27 develops contribution and compatibility paths; SYSE.28 places already justified controls. Software environment construction, state recovery and task measurement are supplied respectively by SYSE.33, SYSE.34 and SYSE.36. Use SYSE.14 for a required release decision; release authority remains with its applicable holder.

### SYSE.26:End
