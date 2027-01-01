## SIE.8 - Choose Virtual, Materialized, or Hybrid Semantic Realization

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `SemanticRealizationDecision@Use`: a supported choice, sufficient rejection, worthwhile probe, or missing-input result for a named semantic-integration use. A positive choice identifies the implementation results it still requires.

### SIE.8:1 - Problem Frame

**Use this when** accepted semantic mappings exist and the current question is whether to evaluate them at query time, persist integrated results, or combine both. Enter also when a graph database, warehouse, federation, cache, search index, API composition, or “virtual knowledge graph” has already been proposed and its semantic consequences need comparison.

For the named integration use, derive the criteria for choosing a realization from the use contract and mapping specification. The result may be a bounded choice, probe, rejection or missing-input return. The responsible providers retain physical implementation and operation.

The payoff is a realization selected because it preserves the required meanings and service conditions, not because one carrier is fashionable or already available. Do not use SIE.8 to build, deploy, or operate a data service, select a whole enterprise platform, authorize access, or prove that the interface works. Data Engineering, platform, security, provider, finance, and other direct owners supply those results.

### SIE.8:2 - Problem

Materialization can improve latency and independence from source availability but creates copied state, invalidation, custody, storage, and refresh obligations. Virtual access can preserve source currency and authority but inherits source latency, availability, access, and query-capability limits. A hybrid can isolate hot or stable subsets but adds coherence and branch complexity.

When the choice is made from technology labels, these consequences remain hidden until operation. A copied graph is described as semantic truth, a federation as automatically current, or a cache as harmless optimization. The same mapping semantics can yield different provenance, currentness, error, and recovery behavior in each realization.

### SIE.8:3 - Forces

| Force | Tension |
| --- | --- |
| Freshness | Virtual reads can observe current source state, while network and source delays can still make answers stale or inconsistent. |
| Latency | Materialization and caching can respond quickly, while refresh and invalidation may violate the use's time boundary. |
| Availability | Copies can survive source outages, while they can conceal that authority or access conditions changed. |
| Source authority | Querying the source keeps custody visible, while a receiver may need stable snapshots and reproducible answers. |
| Security and permission | Fewer copies reduce exposure, while live federation can broaden runtime credentials and cross-source disclosure. |
| Provenance and reproducibility | Materialized snapshots aid replay, while virtual results need captured queries, source versions, and occurrence metadata. |
| Operability and recovery | A simpler runtime can reduce failure modes, while hybrid arrangements add invalidation and coherence responsibilities. |
| Cost | Storage, compute, licenses, egress, support, and provider dependency trade differently across cases. |

### SIE.8:4 - Solution

*What must reach the receiver, in which state and by when? Which inputs can we obtain then? Which could we prepare earlier? What could change in between? When would we have to stop or switch, and how would we know?*

Use a decisive restriction when it settles whether a proposed arrangement can serve the contract. For an order asking for one workable design, establish that the chosen arrangement satisfies the relevant conditions for source access, rule execution, copied state, provenance, currentness, failure, protection, operation, recovery, exit and joint resource demand. For a claim of preference, compare the serious alternatives for the same use. Trace differences in the answers, delay, risk and burden to those affected. Use the agreed basis for weighing them or, if it is open, establish whose priorities would favour each option. Return a supported choice, sufficient rejection, worthwhile probe, or missing-input result for the named use.

#### SIE.8:4.1 - Pattern-Use Unfolding

1. **Fix the receiving result.** Reference the `SIE.1` answer, `SIE.7` rules, required source/identity/claim branches, and validation conditions that a successful candidate must preserve.
2. **Apply decisive exclusions.** A known source prohibition or other sufficient condition can defeat an arrangement. Record the condition and evidence needed for that conclusion and stop developing the excluded alternative. If no serious candidate remains, return the bounded rejection or identify the missing result.
3. **Develop the relevant realization.** For an order for one workable design, follow the virtual, materialized or hybrid branch below that supplies it, then check the complete design. For a comparative order, develop the alternatives needed to establish the claimed preference. To try a virtual option, take one question from the agreed use. Trace what the reply must establish back through the mapping to the inputs still needed at query time. Use the source’s permitted operations to decide what it can select or calculate there and what a mediator must obtain and combine. Trace access, credentials, execution and delivery times, availability, provenance capture and the response to failure.
4. **Describe a serious materialized alternative.** When copying remains a candidate, state copied or derived state, snapshot identity, refresh/invalidation, storage and custody, source deletion/correction behavior, provenance, recovery, and exit. If an input will arrive too late, work back to a permitted earlier snapshot and the dependencies it needs. What changes could invalidate it before use? Establish continued validity, provide a timely way to detect and handle those changes, or restrict what the recipient may conclude. To rely on a warning, [work back from when a safe alternative could still take effect](../../../sections/09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report). Include the time to recognize the change and respond. Would a correction at the boundary still count? Who has to respond? For a guarantee, would the warning reach that person or service in time whenever a different action is required? For a [timeliness target over many requests](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie141---pattern-use-unfolding), count the effects of late warnings under the agreed rule. If a change can escape detection, group the histories that look alike to that participant at the decision. For a guarantee, find one permitted response that works throughout each group, including histories with different undetected changes ([§5](28-sie-8---choose-virtual-materialized-or-hybrid-semantic-reali.md#sie85---archetypal-grounding---provider-availability-without-replication)). Include results already delivered or queued when the source changes. [Which evidence would still reach the desk?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite)
5. **Describe a hybrid where warranted.** Try separating what must be read live from what can be prepared lawfully in advance and kept valid until use. Follow each mixed result back to its versions and effective dates. For example, a current quantity can still concern the wrong product if a stored correspondence expired. State coherence, invalidation, and fallback behavior. Confirm permission for each subset selected for copying.
6. **Check the chosen arrangement and explain any preference.** Use the conditions that can change the receiving result: freshness, latency, availability, access, protection, source authority, reproducibility, provenance, operability, recovery, cost, and semantic loss. Include concurrent source calls, shared credentials, trace, retries, support, and other demands within each applicable resource envelope. Every pair of contributions may fit a shared limit even when the demands of all the contributions together exceed it. [Which requests count against the limit before the order is known?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1345---compare-the-complete-arrangement-and-its-permitted-branches)
7. **Examine relevant failure and change cases.** Use the source outages, corrections, access changes, mapping changes, stale or partial refresh, provenance loss, and recovery cases needed for the proposed conclusion. Existing evidence can suffice to exclude a proposal. For a positive choice, try the receiving task through those changes and failures. Check how the arrangement would meet any agreed terms in the cases they cover, including any duty to stop or report an incomplete result.
8. **Choose or identify worthwhile further work.** Select a supported arrangement, reject it, or return the missing result. Account for any check due in its own right. Commission an optional probe only when what it could establish for the choice or its justification warrants the full burden, including displaced work. Keep an unresolved comparison explicit when further inquiry is unavailable or not worthwhile. State the reasons for the disposition that its receiver needs.
9. **Name implementation returns for a selected choice.** Identify the Data Engineering, platform, provider, security, legal, finance, or operating results required to realize that choice.
10. **Return the conditions needed by this result.** For a selected realization or supplied receiving result, give `SIE.9` its service, error, currentness, and fallback meanings. Retain observations that can reopen the conclusion where they change continued reliance.

#### SIE.8:4.2 - Record the Result

A sufficient rejection of one proposed arrangement is complete with the receiving use, named proposal, decisive grounds and evidence, scope, and material limits. It does not require a comparison with unrequested alternatives or an implementation and interface design.

| Decision content | When it is needed | Content supplied |
| --- | --- | --- |
| Receiving use and disposition | Every result | The question and proposed arrangement or comparison scope, supported choice/rejection/probe/missing-input result, grounds, and material limits. |
| Decisive exclusion | A proposed arrangement is rejected on sufficient grounds | The condition that defeats it, the evidence and applicability needed for that condition, and the scope of the rejection. |
| Candidate arrangements and comparison | The engineer must justify a workable realization or a preference | The relevant conditions for the chosen realization, including required semantic branches, access, state, provenance, timing, protection, operation, failure, recovery, exit and joint demand. A claim of preference also needs a deciding difference from the alternatives. |
| Failure/change evidence | The supplied conclusion depends on it | Evidence for its load-bearing conditions. One qualified prohibition can suffice for rejection; positive selection needs the relevant failure and change cases for the claimed arrangement. |
| Further inquiry | A probe is proposed | What can be established in time, which checks are required and, for a further proposal, how its contribution to the choice or its grounds warrants the effort, delay and displaced work. |
| Implementation returns | A realization has been selected | Required results from the responsible providers, what is supplied or still missing, and the acceptance evidence needed to realize that choice. |
| Interface semantics | A selected realization or receiving result needs them | Currentness, source/error, incomplete-result and fallback meanings supplied to SIE.9. |
| Continued reliance | A condition can materially change the result's use | The observation, source change, or receiving change that reopens the affected decision. |

A positive choice cannot use the rejection boundary to omit a condition on which that choice relies. The selected arrangement and its implementation returns remain qualified by all the semantic, service, access and resource conditions they depend on.

#### SIE.8:4.3 - What Changes in Practice

The team can compare different ways to deliver the same semantic result. It can tell which evidence supports a design choice and what remains to be implemented and operated before relying on the service.

### SIE.8:5 - Archetypal Grounding - Provider Availability without Replication

Two providers expose current availability through governed APIs. Provider A means “on hand”; Provider B means “available to promise”. `SIE.4` preserves the semantic difference and `SIE.6` permits a qualified side-by-side answer but forbids arithmetic fusion. Neither provider permits replication of its availability state.

If the question is only whether a proposed copied availability store may serve that contract, the completed answer is: “Reject the proposed copied availability store for this purchasing use: the qualified provider conditions prohibit copying the required availability state.” The contract, proposal, and provider conditions identify its scope and grounds. This concludes that question without a latency study, credential design, recovery plan, or alternative selection.

When the receiving question also asks which remaining arrangement to use, continue with the following comparison:

| Candidate | Constructed comparison |
| --- | --- |
| materialized common graph | excluded by the providers' prohibition on copying availability state; that condition is sufficient without developing its implementation, recovery, and exit |
| query-time virtual mapping | obtains metadata and values at query time and preserves source custody and timestamps. This route depends on timely access to both, the credentials and query limits, and the agreed timeout or incomplete-result branches |
| hybrid metadata plus virtual values | retain an authorized current copy of stable product-family correspondences, mapping rules and source metadata. Retrieve availability values live and invalidate the copy when an applicable definition or product relation changes |

Suppose the only live source for the required correspondences is unavailable throughout this buyer’s decision window. A permitted local copy is already in place. Its maintainer confirms that it covers the requested products and remains valid through that window. Maintaining it fits the allowance. Suppose the hybrid can consult the copy and retrieve the live values with their trace together in time. Choose it for this order if the complete arrangement also meets the remaining terms (§4.1, steps 6–7). The fully live route lacks the correspondences at the deadline. If both routes meet the contract under other conditions, an engineer commissioned to provide one workable design may choose either.

Now let one correspondence be revocable while the live source is unavailable. A warning can arrive after the buyer acts. If the same stored mapping would yield an incorrect claim after revocation, the two situations can call for different answers before any warning arrives. To retain the earlier guarantee, secure validity through use or a way to detect the change and correct the answer in time. Otherwise, check whether the buyer accepts a branch that withholds the dependent claim either way ([§4.1, step 4](28-sie-8---choose-virtual-materialized-or-hybrid-semantic-reali.md#sie841---pattern-use-unfolding)).

For the hybrid, obtain credential handling, concurrent calls, timeout behaviour, observability and recovery from the implementation providers. Supply SIE.9 with the separately attributed quantities, timestamps, provider errors and permitted incomplete responses. An operating-service claim needs evidence from the implementation.

### SIE.8:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | Materialization silently transfers custody, authority, or permission. | Record source rights, retention, correction, and use authority for every copied state. |
| Architecture | The incumbent platform determines the answer, or every conceivable alternative requires full design. | Use a decisive exclusion when it settles the question. For a feasible design, qualify its complete arrangement. For a preference, also compare the serious alternatives on the receiving basis. |
| Ontology/Epistemology | A graph or warehouse is treated as the semantic arrangement itself. | Keep mapping premises, claims, provenance, and validation independent of carrier. |
| Pragmatics | Every unresolved comparison commissions a probe. | Keep required checks. For an optional probe, vary a condition of use, such as concurrent demand or source availability (§4.1, steps 6–8). What could you observe in time that would affect the choice or its grounds? Weigh that gain against the full burden, including displaced work. |
| Didactics | “Virtual is fresh; materialized is fast” becomes a universal rule. | Show source latency, snapshot reproducibility, invalidation, and failure conditions that reverse the slogan. |

### SIE.8:7 - Conformance Checklist

Apply the checks below to the conclusion you are returning.

**For every result**

- [ ] The receiving question, named proposal or comparison scope, disposition, grounds, and material limits are recoverable.
- [ ] The evidence supports that disposition at its stated scope; it creates no broader feasibility, running-service, or achieved-performance claim.

**For a sufficient rejection**

- [ ] The decisive condition and its qualified evidence defeat the named proposal for this use.

That rejection completes the Method when it answers the requested question. The following comparison and implementation checks do not become prerequisites for it.

**For a live comparison or positive selection**

- [ ] A successful candidate preserves the receiving result, mapping rules, and required semantic branches.
- [ ] The chosen arrangement covers its required access, state, execution, provenance, failure, operation, recovery, exit and joint resource demand. A claimed preference has grounds that distinguish the alternatives.
- [ ] Freshness and latency are defined for the receiving use.
- [ ] Source authority, custody, permissions, correction/deletion, and retention consequences are explicit.
- [ ] Security/privacy and runtime credential differences are compared where they can change the result.
- [ ] Reproducibility and provenance behavior are specified for the candidate's virtual occurrences and copied state.
- [ ] Relevant outage, access, mapping, correction, refresh, provenance-loss, and recovery cases support the proposed conclusion.
- [ ] For a selected realization, the required implementation and operating results remain with their direct owners, and SIE.9 receives the required currentness, error, incomplete-result, and fallback meanings.

**For a proposed optional inquiry**

- [ ] Its attainable contribution to the choice or its grounds justifies the full burden, including displaced work.

### SIE.8:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Assuming a graph is required | Establish the answers and any required form. Compare realizations that can supply both. |
| Virtual means no state | Record the state the virtual arrangement needs. Depending on the use, this can include mappings, caches, credentials, query occurrences, source snapshots and provenance. |
| Materialized means reliable | Test refresh, invalidation, correction/deletion, recovery, and source-authority changes. |
| Hybrid means best of both | Expose coherence, invalidation, fallback, and doubled operating responsibilities. |
| Product feature checklist | Compare serious arrangements on use-sensitive criteria, joint resource demand, and relevant failure cases. |
| Decision equals implementation | Name the build, provider, security, and operating results still missing. |

### SIE.8:9 - Consequences

The bounded realization decision exposes source, semantic, and operating trade-offs and the conditions for reconsidering it. Interface designers learn when a result may be treated as current and how to handle failure. Implementers can check that the chosen arrangement still returns each claim with its agreed meaning, source, applicable time and any limit on its use.

Establishing that one design works can require coordination with operational owners. Justifying a preference also costs the work of comparing serious alternatives. A decisive restriction can settle a rejection on its own (§4.2). A selected candidate may still stop because access, security, service, provider, or cost evidence is missing.

### SIE.8:10 - Rationale

Choosing virtual or materialized access changes when and where mappings execute, which state is copied, how provenance and currentness are established, and which failures reach the receiver. Those changes can alter semantic adequacy, so SIE owns the bounded comparison while direct practices own implementation and operation.

### SIE.8:11 - SoTA-Echoing

The best-known line combines declarative mappings, virtual knowledge-graph systems, data federation, materialized integration, and operational data-product practice. The serious default alternatives are “materialize one canonical graph” and “federate everything live”. Each can be correct under conditions; each is defective as a universal answer because it hides a different set of currentness, access, provenance, and recovery obligations. SIE.8 uses these contributions to compare whole arrangements that supply the same semantic result.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| [Ontop virtual-KG line](https://ontop-vkg.org/research/publications.html) | adapt | Demonstrates query-time virtual realization over mappings; it does not make virtual RDF mandatory or supply source access and receiving acceptance. |
| [R2RML](https://www.w3.org/TR/r2rml/) | adapt | Supplies one declarative mapping form usable in virtual or materialized arrangements; relational/RDF technology is optional. |
| [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/) | adapt | Contributes access, version, provenance, reuse, and persistence questions; Web publication is not required. |
| universal canonical graph | reject as default | Materialization is one candidate and cannot transfer source authority or erase incompatibility. |
| universal live federation | reject as default | Query-time access does not guarantee freshness, availability, permitted disclosure, or reproducibility. |

**Can the copy outlast a change?** In HTTP a change can invalidate cached responses along the path taken by the request ([RFC 9111 §4.4](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.4)). Other caches may miss it. Apply that question to the copies in §5. Compare the cost of checking with the source before use against the cost of securing validity through the decision. When neither is available, compare the permitted responses for every history still possible on the buyer’s information. A response common to all can still serve the buyer if it meets the contract (§4.1, step 4). HTTP cache rules alone cannot settle the validity of a correspondence.

Reopen when source access or replication rights change, measured latency/availability defeats the use, refresh/invalidation fails, mapping or source semantics change, security/provenance conditions change, or a new candidate materially improves the comparison.

### SIE.8:12 - Relations

- `SIE.1` specifies what the reply must establish, what evidence each recipient needs or is owed, which alternatives are permitted and what service and protection conditions apply.
- `SIE.7` supplies executable semantic behavior and loss/error branches every candidate must preserve.
- `SIE.2`, `SIE.5`, and `SIE.6` supply source authority, identity, claim, provenance, and currentness conditions.
- `SIE.9` consumes the selected realization's currentness, latency, availability, provenance, error, access, and fallback semantics.
- `SIE.10` tests the realized candidate and receiving workflow; it can narrow or fail the decision's assumed conditions.
- Data Engineering, platform, provider, security, legal, finance, and Operations owners supply implementation and operating results.

### SIE.8:End
