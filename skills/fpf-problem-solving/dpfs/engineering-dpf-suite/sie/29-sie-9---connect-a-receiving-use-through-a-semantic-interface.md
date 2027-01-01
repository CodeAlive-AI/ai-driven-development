## SIE.9 - Connect a Receiving Use through a Semantic Interface

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `ReceivingSemanticInterface@Use` defining a query, view, API, message, schema, report, or other boundary that carries the required meanings and branches to the receiver with interpretation, source and provenance, currentness, accepted loss, access assumptions, errors, unresolved returns, and a path back to the owning source or decision. For a request to minimize the exchange, include the alternatives and the grounds for the minimum.

### SIE.9:1 - Problem Frame

**Use this when** you have semantic mappings or an integrated state, but a person or service still needs a way to obtain, interpret, challenge or return a result for a particular use. A working endpoint can hide source meanings, currentness, unmatched rows, conflicts or the difference between “no value” and “source unavailable”. If the recipient may not learn whether a source record exists, can they still act on the reply and ask for a review by identifying the reply itself (§4.1, steps 4–8)?

What must the recipient establish or do? Which cases must they be able to tell apart? What may each participant learn from the whole exchange, including a request for review (§4.1, steps 4–8)? Choose an interaction and response that carry the meaning of the integrated data into that work, including every branch the recipient needs. If the receiver asks for the smallest exchange, agree what to minimize and which alternatives to compare (step 4). Supply an interface contract and a candidate interface. Establish the receiver’s authorization and the service’s operating adequacy separately when the use requires them.

The recipient should be able to interpret the result, recognize a failure and obtain the grounds their work requires. Leave the application’s wider user experience, the decision itself, operation of the service and acceptance of engineering or quality results to those responsible for them. If a required branch, interpretation, provenance or freshness condition, route back to the source or test of the receiving use cannot be expressed or traced, stop and identify which use this prevents. Report the gap to an authorized party without revealing protected information (steps 5–8). Do not recommend that interface for the affected use.

### SIE.9:2 - Problem

Integrated data can remain unusable because the receiver cannot ask the relevant question or distinguish the answer's conditions. An API may omit source edition and effectivity; a report may list a fused value without conflict; a schema may use one null for unknown, not applicable, stale, and timeout; a user may have no path to challenge an identity or mapping premise.

When designers treat the interface as a means of transport alone, the rules for interpreting an answer can stay buried in internal documentation. Recipients may rely on the answer beyond its scope or reconstruct the meanings for themselves. When recipients reconstruct meanings independently, they can combine the same data under different rules without realizing it.

### SIE.9:3 - Forces

| Force | Tension |
| --- | --- |
| Minimality | A smaller reply can be easier to use and maintain. Omitting a source, a known loss or a failure that matters to the recipient can defeat a decision or a later review. |
| Receiving the result | The receiver needs to interpret the result and be able to return a disputed premise for review. A programmatic interface needs a stable schema, stable branch codes and a return path the caller can follow. A human-readable interface needs to explain the branch and show where to raise the question. |
| Abstraction | Receiver-friendly names reduce burden, while source identifiers and meanings must remain recoverable. |
| Performance | Rich provenance and alternative claims cost bandwidth and attention, while omitted trace defeats challenge and validation. |
| Security | The receiver needs enough source information to rely, while disclosure can violate provider, privacy, or protection conditions. |
| Evolution | Stable interface promises aid use, while source or mapping changes must not be hidden behind unchanged field names. |

### SIE.9:4 - Solution

*Take the finding, action or review each recipient needs. Work back to what the exchange must add to the information, permissions and means they already have. Test a shorter reply against the same uses and disclosure limits (§4.1, steps 4–8).*

Design the interface from the questions or actions the reply or notice must support and the meanings each branch must convey. For each recipient preserve the interpretation, source and version, currentness, accepted loss, identity and claim status, provenance, access assumptions, errors, unresolved returns and paths back to the source that the use requires. Check separately what the exchange may reveal. Bind every field and branch to the use contract, mapping rules, and selected realization.

#### SIE.9:4.1 - Pattern-Use Unfolding

1. **Name the receiver interaction.** Identify what the recipient needs to establish or do. Describe what starts the exchange, such as a query from a caller or a change at the source. Who or what can initiate the query or detect and report the change in time? Specify the timing and inputs for the query, message or report and how the recipient gets the result. For several recipients, specify what each may receive and act on, and when. Check that everyone entitled to the shared delivery can receive and use it as intended. A joint decision may also need them to exchange results or authorize a common action.
2. **Select the interface form.** Trace how a recipient could notice the need, obtain the reply and use it in time. If a form is prescribed, check it for that use. Otherwise try an authorized message at the source event if the recipient cannot know when to ask. For repeated calculations, a query or API whose schema the receiving program can interpret may suffice. If the form falls short or the choice calls for comparison, consider alternatives for the same work, such as an accessible view, report, file or a form both people and machines can use. Do not inherit the internal realization shape automatically.
3. **Define semantic inputs.** Specify which identifiers the interface accepts from a request or event report, how it validates their form and how it resolves them. Supply any required issuer, assignment context, configuration or effectivity, time window, units, locale or code context, and permissions.
4. **Define result claims and interpretation.** To propose the first fields, try giving the answer in the recipient’s words. Trace each claim and qualification back to the record, rule or evidence needed to use it. Carry what the recipient cannot already obtain in time, including any document they must present (§5.1). For each output, state meaning, grain, scope, interval/effectivity, units/codes, source identifier behavior, accepted loss, and permitted use. Consider the proposed response together with the rules, records and other context each recipient is entitled and able to use by the time the answer or action is due. Hold that whole body of information fixed and vary the admissible source state (SIE.3:4.1). Establish that the premises used for a positive or negative conclusion admit a possible situation. The information may determine the requested answer, justify a particular choice under the agreed criterion, or support a guaranteed action throughout the remaining possibilities. Preserve any grounds the recipient is asked to give.

   Where a necessary distinction remains unavailable, establish how it could reach the recipient in time. A qualified result computed at the source or an authorized lookup may suffice. Distinguish conflicting claims from missing or inaccessible evidence. Return the branch the contract provides, together with any answer that has sufficient independent grounds. A single response can serve different questions if it supplies what each needs and the whole exchange is permitted (step 5). If suppliers can vary their reports, [choose which combinations to allow](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose). If the proposed reply meets these needs, continue with step 5 unless you still need to choose fields, justify a minimum or test a target fraction of successes.

   **What can we omit?** Withhold one field and repeat the comparison for every recipient. What would they still know? What could they still do with the reply? A field can let them present evidence of something they already know. Keep the deletion if the shorter reply still supports each agreed use and meets the terms for the whole exchange, including any prescribed fields. Try again on what remains until no single deletion works. If every subset is admissible and adding fields never defeats a satisfactory response, no proper subset of what remains suffices. If a proper subset worked, adding fields from the remaining response back to that subset until just one field was missing would give a working single deletion. If these conditions fail, test joint removals too. To claim a minimum, specify the cost, show that the proposed reply works and exclude every cheaper admissible alternative. Compare other subsets of the original fields and other ways of encoding the response where those are open to choice ([§5](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie95---archetypal-grounding---ap242qif-review-interface)).

   **How can we find the fields to keep?** Suppose we can send a fixed subset of a finite set of fields. For a small catalogue compare the permitted subsets directly. For each proposed format, group the possible situations by everything the recipient can tell in time, including the reply received. In each situation establish which actions are available, permitted and successful with **that reply**. For a guarantee, find an action common to the whole group. Repeat for each group and each recipient. This test assumes one independent decision per recipient. Include the time to obtain and use the reply and any conditions on the reply as a whole.

   **Can one failed choice rule out others?** Suppose the possible situations are finite and stay the same across formats. In each situation establish what each field would show each recipient and what else they could tell in time. Assume that keeping or dropping a field leaves the other observations unchanged. The recipient can tell situations apart exactly when the other evidence or at least one retained field differs in a way they can observe.

   For an exact answer, keep the question and the right answer in each situation fixed as the fields change. Take each pair of situations that the other evidence leaves indistinguishable and that require different answers. Mark the fields that would distinguish that pair. We must keep at least one of those fields. Meeting this condition for every such pair suffices to determine the answer, since any two situations still indistinguishable now agree. Check separately what the recipient must be able to show or do.

   **Which fields does a guarantee require when several actions would do?** First check that in each situation [the same actions remain available, permitted and successful](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro43---which-source-must-preserve-each-distinction) whichever subset we send. The actions can differ between situations. In a group with no common action, remove a situation whenever the rest still share none. If just one remains, no subset can help in that situation. Otherwise mark the fields in which the recipient could see a difference among the remaining situations. Without at least one of those fields the recipient must still make one choice for them all, and every choice still fails somewhere. Even when every pair shares an action, a larger group may need splitting [for a choice of record](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite).

   **What if changing the reply changes the actions?** A [certificate](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie951---when-does-the-desk-need-the-certificate) can open another service. A delay can close one. Compare the subsets directly with their own actions and costs. Carry a conclusion that a group must be split over to another subset only if the group would still lack a common action and could become distinguishable only through the marked fields. When changing a choice, [restore alternatives](../syse/51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return) excluded on its account.

   **How far can the marks take us?** For each group you have proved must be split, keep at least one of its marked fields. When cost depends only on the fields, try a least-cost permitted subset meeting these restrictions. Test the proposed reply. For a new conflict under the fixed assumptions above, mark the fields that could separate the cases and add the corresponding restriction. It excludes the subset just tried and preserves every adequate one. If no field could split a group that must be split, no subset works. If a failure rules out only the tested subset, remove just that one. If the evidence leaves a cheaper subset open, the minimum remains open. With finitely many candidates and a decisive test for each, this ends with a working subset or none left. The first success has minimum cost because every cheaper alternative has been ruled out.

   **What if the target is a fraction of successes?** Check the obligations that still apply to individual requests. A field needed to guarantee timely service can be optional for a [target fraction](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie151---which-service-should-get-the-query).

   For a small finite workload and a fixed set of candidate fields, try each permitted subset with the actions it makes possible. Suppose the recipient must give the same instruction on the same information. There are finitely many options. Each request counts once. We know the outcome of each choice for each request, including any delay caused by supplying these fields. The choices for different groups are independent, and the objective concerns one total for the workload. Group the requests by everything the recipient can distinguish at the time. In each group keep only actions available and permitted for every member. For each request, identify what the applicable rules and commitments prescribe even if the request does not count as a success. Exclude any action that would breach those terms on even one request in the group. If none remains, this subset fails. Otherwise choose one remaining action with the most successes in that group. Add those counts and compare with the target. This total is attainable because the choices are independent. No rule using these fields can do better because it must make the same choice throughout each group.

   When the cost depends only on the fields chosen, compare the costs of the subsets that work. Rule out every cheaper permitted subset before claiming a minimum for these fields. If the cost also depends on the actions, compare the costs of complete plans meeting the target. The plan with the most successes may cost more than necessary. If choices share a resource limit, serving one request can change the outcome of another. For interacting decisions or a change in what the sender can learn or disclose, [compare the complete plans](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain).
5. **Expose qualified branches.** Represent matched/qualified, unmatched, incompatible, unresolved identity, source-qualified conflict, non-comparability, stale, inaccessible, timeout/source error, and partial result where applicable. For each participant, trace each reason for withholding to the answer, remedy or evidence they need. Try more than one reason at once. If one status could hide a repair still due or a check never run, keep that distinction where permitted. Use independent indications where one code would hide a required distinction. If specified cases must look alike, try one reply for them. If certain answers must [remain possible](../../../sections/10-part-d---multi-scale-ethics-and-conflict-optimization/07-d-7---design-a-service-that-protects-those-at-risk.md#d743---what-would-the-first-approach-tell-someone), keep the situations consistent with what the observer could learn. For each answer the protection rule says must remain possible, can you find a situation consistent with the observer’s information that supports it? In both tests include the [whole exchange](../../../sections/10-part-d---multi-scale-ethics-and-conflict-optimization/07-d-7---design-a-service-that-protects-those-at-risk.md#d745---can-the-service-honour-all-the-claims-together), the time of the reply, the way to challenge it and what observers could learn by comparing accounts. Repeat step 4 with what each recipient can still use. If the receiver must make the very distinction they may not learn, report which use the interface cannot support on those terms.
6. **Expose provenance and currentness.** Who needs the source and edition, observation or retrieval time, rule versions, derivation and freshness status? Provide the evidence required for each use. Where a reference suffices, give a stable reference. From the recipient’s starting information trace how it resolves to the required evidence under their access rights and within the time available.
7. **State access, protection, and authority assumptions.** Explain what the interface verifies, what the caller or event source supplies, who may send and receive it, what may be disclosed, and which actions remain unauthorized by the semantic result.
8. **Provide challenge and return paths.** Give the receiver a way to identify the disputed response and reach someone authorized and able to trace it, including when the receiver cannot tell which source, rule or operation failed. A reference to the reply can let a review service recover the grounds without telling the receiver whether a source record exists. If another participant must decide the challenge, what could the service pass on in time? Starting with the reply reference, trace the records the reviewer could use at any permitted challenge time. Would they still identify the evidence for that particular reply and leave time for a finding? Where necessary, compare tracing disputed replies on demand with preserving the evidence when each reply is issued. Check what each route would disclose (step 5) and whether the receiver could still use a correction in time. If both routes work, compare the effort of obtaining, protecting and reviewing the evidence for the same workload.
9. **Bind service behavior without claiming it.** State latency, availability, pagination/volume, ordering, idempotence or snapshot expectations only where semantic use depends on them; obtain implementation/operation evidence separately.
10. **Define conformance and reopen.** Give representative requests or triggering events and the replies or notices due for each. Include what happens after an error, which versions must still work together, how users learn of changes or withdrawal and what would prompt reconsideration of the interface.

#### SIE.9:4.2 - Record the Result

| Interface position | Required content |
| --- | --- |
| receiver interaction | recipient and receiving Work, who requests what or which source reports which event, timing, answer or notice due and any next action |
| interface form | query/view/API/message/schema/report/file and why it fits the Work |
| request or event input semantics | parameters, acceptable identifier forms and resolution context, configuration/effectivity, windows, units/codes, permissions |
| reply or notice semantics | claims, grain, scope, interval, units/codes, source IDs, accepted loss, permitted use |
| branch model | qualified, unmatched, incompatible, unresolved identity, conflict, non-comparable, stale, inaccessible, source error, partial |
| provenance/currentness | source/edition, times, rule versions, derivation/trace, freshness status |
| protection/authority | verified and assumed conditions, disclosure limits, action not authorized |
| challenge/return | stable path to source, semantic premise, mapping, implementation, or direct decision owner |
| service/conformance | service conditions needed to establish a finding, provide evidence or act, representative requests or events and the responses due, errors, compatibility/deprecation, reopen |

#### SIE.9:4.3 - What Changes in Practice

The designer can work out what to send from what each recipient must be able to establish, demonstrate or do in time and what the exchange may reveal. A field can make an action possible even when it tells the recipient nothing new. The receiver can challenge a reply before diagnosing the fault. Where the receiver needs to distinguish a missing observation from a withheld result, the designer can show how to tell them apart or why the proposed terms prevent it.

### SIE.9:5 - Archetypal Grounding - AP242/QIF Review Interface

The quality engineer uses a view or API with request parameters `productDefinitionRevision`, `configuration`, `featureIdentifier`, and `effectivity`. Suppose the engineer may see all the findings below. The candidate response preserves these positions:

| Response position | Constructed behavior |
| --- | --- |
| `feature` | AP242 source identifier, issuer/profile, configuration/effectivity, source edition, and receiver-friendly label |
| `inspectionCharacteristic` | QIF source identifier, plan and characteristic meanings, source edition, and correspondence disposition and reference if available |
| `inspectionResult` | source-qualified QIF claim, observation time/status, unit and original value, provenance, and any conversion rule |
| `identityDisposition` | referenced `SIE.5` result and its grain/interval, not a copied boolean |
| `claimStatus` | qualified, conflict, non-comparable, or unresolved with the `SIE.6` composition reference |
| `freshness` | released AP242 configuration/effectivity used, QIF observation window, retrieval time, and stale status |
| `rowDisposition` | matched only when qualified. Otherwise report applicable findings together — unmatched-feature, unmatched-characteristic, unresolved-assignment, no-assignment, incompatible, unresolved-identity, unknown-unit, unresolved-extension, missing-provenance, stale, source-error or prohibited. Mark dependent checks still open. |
| `returnPath` | response reference and review contact, with the source, rules and responsible owner where known and disclosable |

A known match returns a qualified row. A feature absent at effectivity `E` returns unmatched rather than the nearest label. An unresolved identity returns that branch without claiming no inspection exists. Two identified objects can still have an unresolved assignment when only an excerpt of the plan is available. Return no-assignment when the complete applicable plan rules out the assignment. A source timeout returns partial/incomplete only if the contract permits it. The responsible participants decide whether to accept the result or release the configuration.

Could we reduce the status fields? Suppose a repair desk needs to know independently whether the unit is unknown and whether provenance is missing. All four combinations are possible when both checks run. The rest of the response and everything else the desk can learn by the decision leave all four combinations open. A single priority code that reports only the first problem found would leave the desk unable to tell whether it must repair one problem or both. Two separate indications work. So does one code with four possible values if every combination may be reported and both parties know the interpretation.

Start with a response containing the four-way code and both indications, all consistent and permitted. Leave the rest unchanged. Dropping the code first leaves two fields, neither of which can then be dropped. Dropping both indications instead leaves one. Which design wins on transmission cost still depends on its encoding. If the second check never ran, the four values for completed checks no longer suffice to show what remains open ([§4.1, steps 4–5](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding)).

#### SIE.9:5.1 - When does the desk need the certificate?

A repair desk must get a part repaired by the deadline. It can send one request to one of three services. Either the north or the south plant made the part. Each plant’s local service can repair only its own parts. A central service can handle either, provided the desk attaches a signed certificate of coverage for the lot. The desk knows that the lot is covered. The reply is its only way to obtain the certificate in time.

The basic reply leaves the plant unknown. The engineer must choose one of four permitted formats for all requests. Compare only the extra cost of the reply. Sending no extra fields costs nothing. Adding the plant code costs two units, adding the same certificate for either plant costs one and adding both costs three. Assume the plant code is the only way for the desk to identify the plant before choosing. Each service can finish in time when its conditions are met.

With neither addition the desk could choose the wrong local service and cannot use the central one. The code lets it choose the right local service. The certificate lets it choose the central service without knowing the plant. With both it can do either. The minimum extra cost is one. With a budget of one, [requiring the reply to distinguish the plants](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding) would rule out the only workable addition.

What makes the certificate worth sending? If the central service can check coverage itself in time and accepts the request without the attachment, the minimum falls to zero. If instead the central service is unavailable, only the plant code can guarantee the right local choice. The minimum rises to two. For a separate question asking which plant made the part, the code is needed in all three arrangements.

### SIE.9:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | Interface access is mistaken for permission to act or disclose. | State verified/assumed permissions, disclosure limits, and the direct action authority. |
| Architecture | Internal graph or warehouse schema becomes the public contract. | Design for the findings or actions the reply must support and preserve realization independence where useful. |
| Ontology/Epistemology | Field name, status code, and claim meaning collapse. | Define every output and branch with scope, source, time, and permitted use. |
| Pragmatics | Full provenance can overwhelm routine use. | Give each recipient the permitted summary they need and a stable way to challenge the reply. Keep the detailed grounds available to those authorized to check them. |
| Didactics | Error branches look like exceptional implementation failures. | Keep the request fixed. Show how incomplete evidence, confirmed absence, conflict, incompatible units and an operational failure can call for different replies or remedies. A plan excerpt omitting the assignment can fit both a plan that contains it elsewhere and one that lacks it. Return unresolved unless the available evidence settles the link. A complete governing plan can rule it out (§5). To assess an actual unaided response, use work done before the complete plan or the answer was supplied. |

### SIE.9:7 - Conformance Checklist

- [ ] For each request or triggering event, the specification identifies who uses the result in the receiving Work, what each recipient may learn and what each needs to establish or do.
- [ ] The form is chosen for receiving use rather than copied from internal realization.
- [ ] For each request or event report the interface specifies acceptable inputs, how to resolve them, required configuration or effectivity, windows, units or codes, and permissions.
- [ ] For replies and notices, the claims state meaning, grain, scope, interval, source identifiers, loss, and permitted use.
- [ ] Qualified, unmatched, incompatible, unresolved identity, conflict, non-comparability, stale, inaccessible, source-error, and partial branches can be distinguished where required. For each recipient, check whether two branches they must tell apart could yield the same information by the deadline (§4.1, steps 4–5).
- [ ] Source/edition, observation/retrieval time, rule versions, derivation/trace, and freshness are recoverable where required. Follow the references with each verifier’s access (§4.1, step 6). Check the whole exchange against disclosure terms, including what observers can infer together (step 5).
- [ ] Protection, disclosure, and authority assumptions are explicit; the interface grants no unstated authorization.
- [ ] Trace a challenge from the information in the recipient’s hands to an authorized reviewer without assuming the recipient can locate the fault (§4.1, step 8).
- [ ] The specification covers latency, availability, snapshots and volume wherever a finding, presentation of evidence or action depends on them. Claims about actual performance stay within the evidence.
- [ ] Representative requests or triggering events, replies or notices, errors, behavior across versions and when an interface is retired, and grounds for reconsidering the design are specified.
- [ ] A claim that no field can be dropped is supported on the remaining reply. A claimed minimum covers the alternatives and cost the receiver asked about. Each exclusion holds for the actions, evidence and time available with the reply it excludes.

### SIE.9:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Expose the integrated table | Start from what the recipient needs to establish or do. Design the claims and branches that serve that use. |
| One null or HTTP error hides a required distinction | Check who needs to tell absence and unresolved claims apart from access restrictions, timeouts and implementation failures. Give each recipient the distinctions they need if disclosure permits. If a distinction is still missing, report which use is affected to those who can resolve the issue, observing the same disclosure limits. |
| Provenance available only in logs the responsible participant cannot use | Supply the required source and freshness evidence to those entitled to use it. Give the recipient a way to refer the reply for review without revealing a protected source. |
| Hide source IDs behind one key | Retain the source entries, the contexts or assignments used to interpret them and the disposition supporting any identity on which the interface relies. |
| Endpoint is available, therefore usable | Validate meanings, branches, currentness, service conditions, and representative Work through `SIE.10`. |
| Semantic result authorizes action | Name the application, engineering, quality, safety, legal, or other decision owner. |

### SIE.9:9 - Consequences

The semantic arrangement becomes directly usable and challengeable. A receiver can rely on a negative finding only if it can be distinguished from a failure to obtain the answer. Implementations can evolve behind a stable bounded contract while preserving source and rule trace.

The cost is a richer branch model and deliberate presentation of uncertainty and provenance. Some internal schemas or protocols must be wrapped rather than exposed directly.

### SIE.9:10 - Rationale

An integration result has practical value only when it crosses into receiving Work without losing the conditions that make it meaningful. The interface carries interpretation, qualification and return paths. The receiving participant uses the result within its authority and refers other decisions to their designated owners.

### SIE.9:11 - SoTA-Echoing

An agreed API can make a response easy to obtain and parse. For each permitted reply, derive what each recipient can establish and do with it in time, including which reasons for withholding they need to distinguish. In §4.1 use the exchange and provenance practices below to make those distinctions available. A smaller reply can cost less to send and more to interpret or verify.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/) | adapt | Use its questions about metadata, provenance, versions, access and reuse even for a private exchange. Best Practice 22 recommends explaining gaps and conditions of access. [RFC 9110 §§15.5.4–5](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4) allows a server to use 404 to avoid revealing that a resource exists. In §4.1 check both what the recipient may learn and which replies the agreed protocol allows. |
| [GS1 EPCIS 2.0.1](https://ref.gs1.org/standards/epcis/2.0.1/) | adapt | Use the event identifiers and query semantics for exchange between enterprises. In the REST binding (§12.4), the server must return 403 when an authenticated client lacks permission for the operation. If the required reply would disclose too much, reconsider the exchange. Decide identity and the receiving action on their own grounds. |
| [ISO 10303-242:2025](https://www.iso.org/standard/84300.html?browse=tc) and [ISO 23952:2020](https://www.iso.org/standard/77461.html) | adapt | Supply unlike versioned engineering source/interface cases; their model scopes and direct authorities remain intact. |
| [Birnick et al., *Hitting Set Enumeration with Partial Information for Unique Column Combination Discovery* (2020)](https://hpi.de/fileadmin/user_upload/fachgebiete/naumann/publications/PDFs/2020_birnick_hitting.pdf) | adapt | Find columns whose values differ between two rows. Try a selection that separates the pairs found so far, then look for a missed pair. For an exact answer in §4.1, we need only separate pairs that require different answers and still look alike on the other evidence. When the suitable actions in each case stay fixed, a guarantee may require splitting a larger group. A field with one constant value can change which actions are possible (§5.1). |
| internal-schema or transport-first API | reject as sufficient | Reachability and schema shape cannot establish semantic interpretation, provenance, loss, branch behavior, or receiving-use fitness. |

**When is it worth ruling out several replies at once?** Dropping fields can give a small reply quickly (§5). To justify a minimum, a difference that every adequate reply must preserve can exclude many candidates at once. Compare the remaining replies directly when establishing that necessity would cost more than testing them. In §5.1 four trials suffice, and testing only what the fields distinguish would miss the certificate. For a target fraction even an unsplit group can contribute enough successes (§4.1).

Reopen when the receiver, question or action changes, a source/mapping/realization premise changes, observed service behavior violates a semantic condition, branch handling causes unsafe interpretation, or a protocol change defeats compatibility.

### SIE.9:12 - Relations

- `SIE.1` supplies the intended use, answer claims, loss, service conditions, tests, and authority boundary.
- `SIE.2` supplies source meanings, identifiers, editions, access, provenance, and currentness.
- `SIE.4`–`SIE.7` supply correspondence, identity, composition, and executable mapping references and branches.
- `SIE.8` supplies selected realization, service assumptions, fallback, and missing implementation results.
- `SIE.10` validates the candidate interface and representative receiving workflow.
- The relevant application or professional participants decide on authorization and risk acceptance. Establish any claimed outcome from the receiving work. Data Engineering and Operations remain responsible for running the service.

### SIE.9:End
