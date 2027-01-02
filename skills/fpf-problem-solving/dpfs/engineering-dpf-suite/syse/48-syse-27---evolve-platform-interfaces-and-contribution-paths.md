## SYSE.27 - Evolve Platform Interfaces and Contribution Paths

> **Status:** Stable

> **Normativity:** Guidance within the stated engineering use; examples are illustrative.

### SYSE.27:1 - Problem frame

Use this pattern when independent changes by platform users, contributors or providers can break a supported interaction, or when every useful variation waits for one central team to implement it. Start with one proposed change. If there is none yet, take a variation waiting for the central team and trace what the contributor would have to change to make it work. Include the consumers whose results could be affected. Recover the interface they use, the behavior they rely on and the contribution they need to make.

An interface can be an API, configuration format, template, physical connection or agreed exchange between operators. Can users still obtain the result they rely on after the proposed change? If a change is needed, decide which form to support and what to do for affected consumers. When others will contribute, give them a way to test their proposals against those uses.

Do not create an extension mechanism for one private implementation with no independent consumer. Use SYSE.29 when an already selected change requires migration, and SYSE.18 when another governing Agent's decision is indispensable. This pattern changes the supported technical interaction; organizational contribution design and actual assignments remain separate questions.

### SYSE.27:2 - Problem

An interface can keep the same spelling while its units, defaults or failure behavior change. A new template can work for its author and break a consumer's unexercised variant. Conversely, requiring the central provider to implement every variation can suppress useful specialist contributions and encourage unmanaged forks.

Identify what the change would let users do and which existing uses it might disrupt. A provider can revise its implementation. When the proposal also changes what the parties have agreed, find out who can approve the new terms and what to provide until then.

### SYSE.27:3 - Forces

| Force | Practical tension |
| --- | --- |
| Independent change | Contributors need room to improve their work; consumers need stable enough behavior to rely on. |
| Compatibility | Retaining every old behavior can become costly; silent breakage transfers that cost without agreement. |
| Shared extension | A reusable contribution can reduce duplication while creating new maintenance and support work. |
| Technical acceptance | Tests can establish a bounded behavior; they cannot grant permission to change another party's provision. |

### SYSE.27:4 - Solution

Start with the decision about the receiving use. A compatibility assessment can finish when an applicable interface contract and evidence about the two behaviors settle that decision. Design and compare changes when a change is requested or a remedy is needed. Prepare the contribution arrangements in :4.3 when other contributors are to develop or maintain the change.

#### SYSE.27:4.1 - Recover the consumed behavior

Trace calls and deliveries to actual users and versions. Compare these with commitments, installed copies, recovery plans and retained templates. Some consumers may have made no recent call. Read the requests and results they rely on: meaning, units, defaults, supported limits, error behavior, configuration and relevant timing conditions. Names and type signatures alone may hide the consequential contract.

Start with a choice the consumer can make today. Would the same input still select the intended operation, on the intended subject and within the available time? Can the consumer still distinguish success from a failure that calls for a different response? For each affected use, compare what the consumer can request, observe and do before and after the change. Keep internal choices open where they leave those results intact. If information about some users is missing, say which uses remain in doubt.

Clarify who owns the interface, who may contribute, who can accept the technical change and who can authorize its actual use. Use existing assignments when they suffice. If the contribution relation or assignment is missing, use the applicable OCE.4 or OCE.6 result; do not appoint an owner by adding a name to a template.

Recover the direction of reliance. An old consumer using a new provider is a different case from a new consumer falling back to an old provider. A template copied into a repository can outlive its published replacement; identify which parts remain maintained centrally and which now belong to that consumer. Tests based only on the newest template miss that live dependency.

Where the agreement leaves room for interpretation, examine how people and automated clients already use the interface. Which decisions depend on behaviour the agreement leaves unspecified? Check what the provider has undertaken to preserve. If the change would still honour the agreement but disrupt a known use, compare retaining the behaviour with helping that consumer adapt. If it would break an undertaking, maintain the agreed service or obtain a change from the parties entitled to decide. If neither is possible, report the threatened loss and address the obligation that remains.

#### SYSE.27:4.2 - Compare the change forms

| Possible form | When it can supply the needed result | Burden or limit to examine |
| --- | --- | --- |
| Internal implementation change | The consumed behavior remains within its existing promise. | Check that the relevant effects are preserved, including any result whose units, timing or meaning the consumer relies on. |
| Compatible extension | New use can be added without changing supported old use. | Check old defaults, limits, failure behavior and the cost of the extension. |
| Adapter | A bounded translation can preserve the old use while a different interface operates behind it. | State losses, unsupported values, extra failure points and maintenance. |
| Explicit versioned break | The new result cannot preserve the old promise. | Name affected consumers, coexistence and the migration/recovery question. |
| Refusal or outside route | The contribution is not justified or cannot be supported under the current conditions. | Give an actionable reason and a permitted alternative that serves this use or a statement of what remains missing. |

**Can a translation preserve the user’s choices?** Work back from two different effects the user needs. Vary the input that selects between them. Conversely, try varying a result across a limit that changes what the user should do. Trace each difference through the exchange. For two requests that require different handling, compare what reaches the provider. Could the proposed interface express both? If the provider receives identical inputs, check whether it has other information that tells them apart. Where a necessary distinction would be lost, preserve it in the interface, obtain it elsewhere or exclude that use from the proposed translation. Check the reverse journey too. Can the consumer tell from the returned result which action to take? Even a lossless translation of the request can leave a change in the physical effect, timing or behaviour on failure. Choose the version label after establishing what the change preserves.

**Will the interface work across all the promised uses?** A pair of requests can disprove compatibility. To establish it, consider every request the offer permits. One argument can cover a whole range. Given the request and the other facts available when the provider has to act, which uses are still possible? Find a response the provider can give that serves the whole group (SYSE.26 §4.2). Repeat from the consumer’s side with each possible return and the information the consumer already has. Include silence where a reply can arrive too late. If both participants have to adapt, try writing instructions for each using only what that participant can know. Check them together across the permitted choices ([SYSE.53:4.5](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return)).

To find what contributors may vary independently, trace the requested variation to the parameter or procedure that controls it. Follow its other effects into the uses from §4.1. Try it together with other changes contributors may make independently. Keep a choice open only to the extent that the promised results and the results those users rely on remain available. Negotiate any change of meaning with the parties to the agreement.

Compare the shared core with a maintained adapter, a separate supported profile and a private outside route. Frequent variation with stable common behavior can justify a shared extension; a rare specialist use may cost less to support separately. Include who will understand, test, repair and retire the extension. Reuse of code is not enough if every use still requires a central expert to establish its applicability.

#### SYSE.27:4.3 - Make contribution possible at the supported boundary

For an assessment alone, return the evidence that settles the stated use. When contributors are to make changes at this boundary, state what they may change and what the provider controls. Supply a reproducible way to exercise the interaction, acceptance checks covering supported old and new uses, and enough failure information for a contributor to repair a rejected proposal.

Make dependencies explicit: a contribution may require a toolchain, resource, permission or domain Method not yet supplied. Preserve the distinction between a technically valid proposal, an accepted contribution and a deployed provision. A contribution test should not expose release credentials or unrestricted provider access.

Choose a maintained extension point only where independently changing use justifies it. A small parameter or documented composition may be enough; an open-ended plugin system can cost more to secure, qualify and support than the variants it enables.

When preparing a boundary for independent contributions, explain to contributors which user result the boundary protects, why the fixed conditions matter and which alternatives remain acceptable. Give contributors a way to check whether consumers can use their result. To devise a change, trace the wanted difference back to a value, operation or connection the contributor can vary. Try producing the difference there. Follow the effect into other uses. Where it would defeat one of them, find what could distinguish the uses before that choice or move the change to a point where they can be served separately. If none of the available distinctions or variations suffices, take that limit back to the provider. Where it helps, show a small change contributors can adapt and trace its effect on old and new uses. When a proposal fails, return the failed condition and the observation or argument showing where the proposal violates it so that the contributor can revise the technical idea.

Agree the continuing work before offering a new supported extension. The contributor may supply domain implementation and examples while the platform provider supplies integration, distribution and first-line diagnosis. Establish who handles an incompatible update, an absent maintainer or an urgent failure. An experimental contribution can remain available under an explicit experimental scope until those conditions are supplied. Acceptance into a repository and a promise of continued support are different decisions.

For copied templates, explain how future change reaches existing instances: a maintained dependency, an update tool with preserved local edits, a consumer-maintained copy, or an explicit migration. A generator only controls what it creates. Do not promise continued updating merely because newly generated instances contain the repair.

#### SYSE.27:4.4 - Exercise effects on consumers

Which uses must survive the change? For source compatibility, establish that the old client source still builds without edits against the new library and that the rebuilt client runs. For wire compatibility, take each permitted pairing of consumer and provider versions. Can each sender encode and each recipient interpret every required message, including the replies? An exchange of well-formed messages alone settles neither the build question nor the question of meaning.

For semantic compatibility, compare the decisions and effects in the receiving work. Use existing evidence where adequate. Where a consequential difference remains possible, try inputs that expose it. Include normal use and any defaults, limits, failures or unsupported requests that can change the outcome. Choose a case in which a different unit, deadline or configuration would change the decision despite a successful response.

For a physical interface, establish which measurements and qualifications remain applicable under the new loads and alignment. Test the application where the result depends on more than the interaction covered by an interface test.

Establish compatibility for the version combinations the transition permits. Derive it from applicable interface contracts and implementation evidence, use prior qualification, or exercise the combinations whose behavior remains uncertain. Include old consumers with new providers and the reverse direction where coexistence permits them. If a new consumer can emit a value the old provider cannot represent, that value defeats a promise of unrestricted fallback.

Choose an order that preserves the supported combinations. Allow a new representation on a path only once all receivers that can encounter it can interpret it. If compatibility depends on persistent state or an irreversible effect, obtain that domain result before claiming a return path. SYSE.34 supplies the software data question; SYSE.29 organizes the affected users' transition.

If a test leaves a use in doubt, obtain the missing evidence, limit the supported claim or change the proposed design.

#### SYSE.27:4.5 - Decide support and the next change increment

Return the selected form, affected use, relevant test result or gap, and the actual maintenance/support arrangement. Make rejection useful: distinguish an implementation defect, a use outside the offer, an unmet promise and a decision that needs further authority.

When users must move, carry the defined old/new behavior and affected consumers to SYSE.29. When an independent provider controls a needed change or commitment, use SYSE.18; a common schema cannot substitute for that decision. Revisit the interface from actual failures and contribution burden rather than from the number of extensions accepted.

Revisit the boundary when the next change no longer fits its reasons. A succession of adapters can indicate that the common result has split into materially different profiles. Conversely, repeated compatible contributions may justify moving a stable operation into shared provision. Compare those choices through the supported user result and continuing burden, retaining existing useful contributions whose conditions still hold.

### SYSE.27:5 - Archetypal Grounding

This software example illustrates why compatibility depends on which participant changes first and on the choice a user needs to express. In workflow interface v1, an optional integer gives the elapsed time allowed from acceptance through completion, including queueing. The range is 1–30 minutes. Omitting the value has the same effect as sending `timeout: 5`. Several repositories pin v1, including a rarely used recovery workflow.

A contributor proposes interpreting the same integer as seconds. The request still parses and the contributor’s example passes because its job finishes in three seconds. With a value of 5, a user who had three hundred seconds would get five. A test that finishes before either deadline misses this change.

Suppose instead that the provider moves the message definition to another file. The installed client can still exchange the old bytes and get the right verdict. A client whose source imports the former generated file may no longer build. If the offer covers rebuilding, preserve that import or agree on a migration.

A new consumer asks to stop waiting after 90 seconds. Does it want to stop waiting for a reply, to know whether the job finished in time or to cancel unfinished work? The parties settle on the second use. The consumer receives only the provider’s verdict against the requested limit and has no independent timing record. A job that finishes within 90 seconds qualifies. A job that takes 100 seconds is too late. Any cancellation of work has its own rules.

Try two jobs that finish in 80 and 100 seconds. The consumer wants the first to count and the second to miss the deadline. A v1 limit of one minute excludes both. Two minutes or more admits both. A separate interface can express the new limit while leaving v1 available. Replacing v1 outright would make existing consumers migrate. The provider wants them to be able to stay on v1.

The new interface accepts an integer `timeout_seconds` from 60 to 1800. The v1 adapter validates the old input, converts each accepted value of *n* minutes to 60 × *n* seconds and sends the limit in `timeout_seconds` alone. Omission on v1 gives 300 seconds. Values 0 and 31 remain invalid there. The receiver rejects a request that mixes `timeout: 5` and `timeout_seconds: 90` because the two limits disagree.

The adapter passes on the original acceptance time. The provider includes translation and queueing time. Four minutes in the queue followed by two in execution exceed the five-minute limit, although the execution alone fits. A completion after 240 seconds qualifies under v1 and its 300-second translation. It fails under the proposed silent change to five seconds. Include the infrequent recovery workflow in these checks.

**Can the provider enforce the distinction?** An implementation that rounds the requested limit up to whole minutes would admit the 100-second completion. Either implement the finer timing, restrict the offer or decline the new use. Here the provider compares elapsed time with the whole-second limit before rounding. The contributor tests the limits, omitted v1 input, conflicting inputs and the cases on both sides of 90 seconds.

**Can the new consumer fall back to the old provider?** Every v1 duration can be expressed in whole seconds within the new range. The reverse translation fails for 90 seconds. Keep the v1 adapter for old consumers. For the 90-second use, provide a fallback with adequate timing or identify the gap before offering recovery. If another client requests 30 seconds, that falls below the minimum on both interfaces. Defer that use until both normal provision and the promised recovery can support it.

The team can now decide which version combinations to support. Establish who will maintain the adapter and which version each repository will actually use. Accepting the contribution and authorizing updates to those repositories are separate decisions.

For an example of an independent contribution, another team proposes a build extension for a new language. It can specify the input, output and maintenance work. The provider still needs a qualified build Method and a way to recover from failure before offering support.

For a physical example of preserving the consumer’s result, suppose a replacement fixture fits the mounting holes but changes the locating datum. The inspector could now measure a dimension from the wrong reference. Establish whether the fixture and measurement procedure together give the dimension the inspector needs.

For each direction of change, check what the consumer can still select and obtain, which uses need another provision and who can undertake the continuing work.

### SYSE.27:6 - Bias-Annotation

Active consumers and easy demonstrations are easier to see than dormant recovery use or difficult variants. Contributor enthusiasm can also hide ongoing support cost. Seek evidence from users whose work could be affected and from the provider who would maintain the change.

### SYSE.27:7 - Conformance Checklist

- Actual consumers and their relied-on behavior are identified at the grain that can change the decision.
- When choosing a change, the relevant alternatives are compared by their effects on the receiving use. For an assessment of a given change, the evidence supports the compatibility decision for the versions and behaviors in question.
- Where the decision supports independent contributions, trace how contributors could exercise the interaction with the means provided and derive the grounds for rejection from the returned evidence or argument and the acceptance rules.
- For each direction of use covered by the offer, the consumer can express the necessary choices, obtain the intended effects and distinguish outcomes that call for different responses. Where participants adapt separately, give a rule for each using only the information that participant can get in time. Show that these rules work together for every combination of choices left open to them (§4.2). Evidence covers the relevant versions and adverse conditions.
- The team distinguishes what users rely on from what parties have undertaken. Technical acceptance, assignment, authority to change the terms or deploy a version, and the configuration in use can be established separately.
- Each migration need, outside-provider decision or missing specialist Method is returned to the practice or holder that can address it.

### SYSE.27:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| A matching signature is called compatible. | For each supported direction of change, check what the consumer must still be able to build, exchange, select and obtain (§4.4). Compare units, defaults, timing, failure behaviour and effects in use. |
| Every variation becomes a central-team ticket. | Compare a requested variation with the work as it stands. Which parameter or procedure could a contributor change without losing a result other users rely on (§4.2)? Support changes at a defined boundary if the benefit warrants maintaining it (§4.3). |
| Every variation becomes a plugin. | Compare a small parameter, composition or outside route before adding an open-ended mechanism. |
| A passing contribution test licenses rollout. | Identify who can accept the technical change and who can authorize rollout, the support conditions, and which configuration will reach the consumer. |

### SYSE.27:9 - Consequences

Contributors gain a usable route for change and consumers can distinguish preserved behavior from a deliberate break. Adapters and coexistence cost maintenance and can prolong obsolete interfaces. Refusal can be the correct bounded result when support, qualification or a justified use is absent.

### SYSE.27:10 - Rationale

An interface connects independently changing work through expectations. Making those expectations executable or otherwise inspectable reduces accidental coupling, while explicit change forms prevent a version name from hiding losses. The same reasoning preserves the difference between technical interoperability and another party's decision to participate.

### SYSE.27:11 - SoTA-Echoing

**Adopt and adapt** [Google AIP-180, Backwards compatibility](https://google.aip.dev/180), especially its separation of source, wire and semantic compatibility, its rule for static default values within a major version and its judgement about consumer scope. The guide explains how a request can parse under both versions while its meaning changes. Sections 4.1 and 4.4 carry that developed reasoning into the supported platform task and its allowed version combinations. Its protobuf/JSON rules are not a mechanical-connection standard.

**Adapt** the contribution and evolving-operation treatment in the [CNCF Platform Engineering Maturity Model](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/). It supplies a serious participatory alternative to central implementation, with operational support as part of the offering.

Compared with direct use of an API compatibility guide, this pattern also constructs the boundary at which a contributor can supply a qualified domain result and explains how maintenance reaches existing users. Where an existing framework already supplies that boundary and support, reuse it. A private fork can be adequate for a bounded private use; shared consumers make its future-change burden consequential.

The accepted trade-off is additional contract and support work for independent change. Reopen when a new consumer changes the supported combinations, an adapter cannot preserve meaning, a copied template misses required evolution, or support costs outweigh the useful variation.

### SYSE.27:12 - Relations

SYSE.26 supplies the supported user interaction and SYSE.13 identifies versions and configurations. SYSE.29 handles migration or retirement. SYSE.18 supplies integration decisions across independent authority; SYSE.24 compares ways of obtaining an engineering contribution. Use OCE.4 to design how the participants’ work will fit together. Where the plan depends on a particular holder, establish who is assigned from the effective arrangement. If an appointment is still needed, use OCE.6 to work out and obtain it with those empowered to make it.

### SYSE.27:End
