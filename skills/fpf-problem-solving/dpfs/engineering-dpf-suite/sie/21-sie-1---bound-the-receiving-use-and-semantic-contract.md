## SIE.1 - Bound the Receiving Use and Semantic Contract

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `SemanticIntegrationUseContract@Use` that names the receiving use and its recipients, required answer claims, source cut, tolerated loss and uncertainty, currentness, latency, quality, authority, grounds for acceptance and any required tests, stop conditions, and reopen conditions.

### SIE.1:1 - Problem Frame

**Use this when** a request says “integrate the data”, “align the models”, “build the knowledge graph”, or “make one source of truth”, but it is unclear who needs which answer and what they must be able to establish or do with it. Recover which results or means the requester has already prescribed and which design choices remain open. A team can deliver the requested integration while the people or systems using the values still cannot interpret them, rely on them or act on them safely.

The subject is one semantic-integration use: a specified query, decision, operation or engineering workflow and the recipients who use its answer under stated conditions. Recover the use from the commission and the work to be done. Confirm any proposed use with the party entitled to settle it (§4.1). Work back from it to what the answer must establish. The first result is a bounded contract that lets later workers decide which semantic loss, source age, unresolved row, and test outcome are acceptable.

The practical gain is a testable stopping rule before source, ontology, mapping, or platform choices accumulate. Do not use this pattern to authorize the receiving decision, decide product configuration, choose master identity, operate a data pipeline, or define generic evidence law. Obtain those results from their owners. Do not reopen a current contract merely because another source exists; reopen it when the receiver, use, answer, conditions, authority, or acceptance boundary changes.

### SIE.1:2 - Problem

Without a receiving-use contract, “semantic integration” expands toward every source and every possible reuse. Similar labels are merged without a loss budget, freshness is treated as an implementation detail, and a passing schema or sample query is reported as success. The project cannot distinguish an informative unmatched row from a defect, or a harmless delay from a stale answer that changes action.

Technology then supplies the hidden contract. A graph platform encourages graph-shaped outputs, a warehouse encourages copying, and an API encourages whichever fields are easiest to expose. None says which answer claims the receiver may rely on, who owns them, or when the correct result is to stop.

### SIE.1:3 - Forces

| Force | Tension |
| --- | --- |
| Breadth | More sources may enable future reuse, while every added source creates meanings, authority, currentness, and validation obligations. |
| Speed | A quick join can demonstrate access, while early conflation makes later correction expensive and hard to trace. |
| Loss | A useful common view often coarsens detail, while silent loss can reverse a decision or erase incompatibility. |
| Freshness and latency | Query-time access can be current but slow or fragile; copied data can be fast but stale and harder to govern. |
| Authority | Source owners, integrators, and receivers contribute different decisions; having access to or custody of a source gives no additional decision rights by itself. |
| Assurance | The receiver needs grounds that cover the promised use. Observing a few successful queries can leave an allowed branch unexamined. |
| Reuse | A broad contract appears reusable, while a small contract is easier to validate and reopen. |

### SIE.1:4 - Solution

*Work from the query to the finding or action it must support. Group the situations by what the recipient can tell in time, including the reply. What finding can they justify or what action can they take across each whole group? The terms of use determine whether that is enough.*

The semantic contract states what counts as a usable answer, including any permitted partial result. Work back from that use to the source contexts, meanings, permitted losses, service conditions and authority the answer requires. Whether any available arrangement can meet those terms remains to be established.

#### SIE.1:4.1 - Pattern-Use Unfolding

1. **Establish what the integration must deliver and for whom.** If only a join or model has been ordered, use the requested result and the terms for checking it. Leave further uses open. When the order leaves you to establish what the integration must support, trace a recent or intended use from its request to the work that consumes the result. Ask the requester about missing steps or commitments that affect the contract. If no one has proposed a use yet, inspect a result each source can supply and follow it to work that might need them together. Look for a comparison, handover or check that stalls or requires manual reconciliation. Propose the question and its recipient for confirmation. For each identified use, name the System or role that will use the result, the query, decision, operation, or workflow, the horizon, and the answer due and any separately useful intermediate result. For separate receiving decisions, establish what each recipient may see and accept by its deadline. For one joint result, identify whose contributions count under which rule and whether participants must exchange them or agree. One result can serve both uses if it meets both sets of conditions and the conditions on joint delivery.
2. **Express the answer as a test of use.** Given the situation and query, what must the recipient be able to establish or do by when? Specify the acceptable replies through the claims they must support, including scope, grain, effective interval and any evidence or form owed. Keep the value, its provenance, the authority for it and the receiver’s decision distinct. For behaviour under design this is [the acceptance test](../syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Compare what the test would accept with what the receiving work requires (steps 4–7). Resolve any open terms with those entitled to decide them and obtain any required confirmation.
3. **Select the source cut.** If a source is missing, trace the claim to the event, rule or measurement that could establish it. Ask who records or defines it and where. Name the governed contexts and candidate sources required by the contract or able to affect the result or its grounds. Mark sources whose inclusion is uncertain rather than adding them silently.
4. **Choose which distinctions to preserve.** Hold the local value fixed and vary the object or work in which it occurs. Then hold the whole result fixed and vary its parts, timing or allocation. Which change would alter the requested finding, a recipient's permitted action or the grounds needed for either? Use those differences to select the entity kinds, part relations, model constraints and source claims needed at each scale. For a proposed coarser answer, check the agreed criterion over its full scope (step 7). If the recipient must retain a choice of responses, check which options they can still identify, justify and carry out. What has to be prepared before they decide? Try keeping each promised option available from that same preparation. One common response can suffice when only one is owed.
5. **Establish how current, prompt, available and accurate the answer must be.** Apply the limits in force, including any other measures of quality specified for this use. To find out whether the work calls for a time limit, try a later reply or an older observation. Could the receiver lose a warranted answer or the opportunity to act? If so, work back from when the receiver needs to finish, allowing time to interpret and use the answer. To bound the age of the information, trace what could change between the source event and that use. A fast reply can still be stale. Compare the resulting bounds with any limits already set by a rule or agreement. Where the choice is open, derive candidate limits for all the receiving systems and propose them to those entitled to set the terms. Mark what remains unsettled. Distinguish a deadline for one query, a bound for every admitted request and a percentile over a specified workload. For a target fraction of successes, define the population before any choice of which requests to serve. Specify what counts as one success for that target. Apply the agreed counting rule to refusals, retries and missing observations. If the rule is open, trace what the target is meant to secure for the recipient. Would an on-time partial reply deliver that? Whose losses would disappear if you counted only the requests served? Check separately what is owed on each request.
6. **Recover authority, permission, and protection boundaries.** Name who defines source meanings, who may grant access, who decides identities or authoritative values, who accepts semantic loss, and who owns the receiving action. Where the terms restrict inference, whose observations count together, what must remain open to them and for how long? Identify any missing authority or permission that blocks the use.
7. **Check what the test distinguishes.** Group the possible situations by what the recipient can tell in time, including the reply. When designing a deterministic rule, use one choice per group. To assess a guarantee for an existing rule, include every choice it leaves open. Check permissions and any evidence owed in each case.

   For an exact answer the cases in a group must agree. To design a guaranteed response, find one permitted choice that works throughout the group. If further decisions follow, find a plan that works from there in every case, using only what each participant can tell when choosing. To establish a guarantee for an existing rule, show that the rule provides a response in every required case and that every course it allows meets the agreed terms (SIE.3 §4.1). If each case allows a successful choice but none works throughout the group, could a reply help the recipient tell the cases apart in time or [make a common action possible](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie951---when-does-the-desk-need-the-certificate)? If even knowing the case would leave no successful choice under the proposed arrangement, trace what prevents the recipient from acting. Look for another permitted way to achieve the effect, including a handover that supplies what is missing. Take any proposed change to the agreed use to those authorized to revise it.

   For a target fraction, assess the choice rule across the agreed population. Count successes under that rule and compare the result with the target ([§5.1](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie151---which-service-should-get-the-query)). A late reply can defeat a guarantee yet leave the target within reach. If the rule falls short, [check what other choices could achieve](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding) on the same information before requiring a new distinction. Consider a [different handover](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain) or agree on a narrower use where needed.

   Check what a definition, plan, proven bound or earlier observation settles. To choose a test, start with a permitted reply. Change one condition that would invalidate it while leaving the tempting match, such as the label or value, in place. Also try combinations of errors that could hide each other. State the expected response for each challenge. [SIE.10 §4.1](30-sie-10---validate-a-semantic-integration-result-for-its-rece.md#sie1041---pattern-use-unfolding) covers the remaining evidence and any trial owed in its own right.
8. **State pass, narrow, unresolved, and stop outcomes.** Where the receiver accepts a bounded subset or a finding of incompatibility, state what can be delivered on those terms. Identify which required answer an unavailable meaning, edition, authority, permission or acceptance rule prevents. Return a common conclusion if the premises admit at least one interpretation and all admissible interpretations warrant it. Keep an unresolved required answer visible when delivering a permitted subset.
9. **State reopen conditions and next result.** Identify what would show that the proposed use or its grounds have changed and who may revise the terms. Distinguish a change already covered by those terms from one that needs a new decision. Name the smallest next result, often `SourceSemanticInventory@Use` from `SIE.2`.

#### SIE.1:4.2 - Record the Result

| Contract position | Required content |
| --- | --- |
| receiver and use | named recipients, query or operation, horizon, work each must complete, and any partial result they can use |
| answer claims | required propositions or fields, grain, scope, interval/effectivity, evidence or form, and any action served |
| source cut | governed contexts, candidate assets, inclusion reason, and known access limits |
| semantic boundary | distinctions to preserve, permitted loss, uncertainty treatment, unmatched/incompatible behavior |
| service conditions | freshness, response time, availability, recovery and quality limits needed for the use, their grounds and any limits already in force |
| authority and protection | authority over meanings, identifiers, values, access, loss and action, permissions and protections in force, including any limits on what recipients may learn together and for how long |
| validation | conditions, query, acceptable responses, their use and the evidence needed, including any new performance owed |
| disposition | pass, narrow, unresolved, or stop rules; next result and observable reopen conditions |

#### SIE.1:4.3 - What Changes in Practice

The team stops treating integration scope as the set of reachable sources. Every later correspondence, identity disposition, mapping rule, realization, interface field, and validation claim must answer to a named receiving use and loss boundary. When the receiving contract allows it, an explicit unmatched or incompatible result answers the question.

### SIE.1:5 - Archetypal Grounding - AP242/QIF Configuration Query

A quality engineer asks which QIF inspection plan and result concern feature `F` in released AP242 product-definition revision/configuration `R` at effectivity `E`. The initial request is “connect PLM and quality data in a knowledge graph.” In this case the engineer confirms that the graph is a suggested means and asks for the review answer. If a graph is itself an agreed deliverable, the contract retains it alongside any required evidence return. The resulting review contract is given below.

| Position | Constructed value |
| --- | --- |
| receiver/use | quality engineer preparing an evidence return for one configuration-bound review; query by revision/configuration, feature, and effectivity |
| answer claims | AP242 feature identifier and configuration/effectivity claim; QIF plan, characteristic, and result identifiers; relation disposition; source edition; timestamp; provenance; unmatched/incompatible status |
| preserved distinctions | product feature versus inspection characteristic; definition versus performed result; revision versus configuration; applicability/effectivity; source identifier and issuer; plan versus result |
| tolerated loss | display may coarsen source-local labels after exact identifiers and relations remain available; no unmatched feature or incompatible characteristic may become a positive relation. For this constructed evidence-return review, the receiver permits the qualified row set with unresolved local-extension and unknown-unit branches shown separately |
| currentness and latency | for this constructed review at time T, the receiver requires the released AP242 configuration applicable to the review, QIF observations from T minus 24 hours through T, and a response to this review query within two seconds. |
| authority | in this project the configuration authority identifies the applicable released configuration and effectivity, the quality authority decides inspection acceptance, and the integration team qualifies the mapping against the source definitions |
| tests | Qualify the supported match. Return unmatched or incompatible as such. Withhold a result for the wrong revision. Report stale data, missing provenance, an unknown unit and an unresolved extension even in combination. Signal an incomplete query on timeout. |
| stop/reopen | withhold each dependent result when the remaining configuration, effectivity, edition, identity, permission or acceptance uncertainty changes its use. Reopen when a relied-on AP242/QIF edition, review use or protected condition changes. |

Hold the feature label and measured value fixed. Move the result to an obsolete revision. Under the contract the revision must match R. Follow both returns through the acceptance rules. A rule that admits the obsolete result loses that distinction. To establish what the interface actually accepted, use evidence of its handling of both returns ([SIE.10 §5.1](30-sie-10---validate-a-semantic-integration-result-for-its-rece.md#sie1051---positive-ap242qif-subset-validation)). This contract specifies the test. The applicable edition and its status come from SIE.2.

#### SIE.1:5.1 - Which service should get the query?

Each reply must still concern the right configuration and give the specified evidence. Consider a separate timing decision for twenty inspection queries. The dispatcher must choose one of two permitted services for each query. Both supply the right answers with the required evidence. For this fixed workload assume we know how each service would perform on each query, independently of the other choices. East would answer nineteen within two seconds, West just the remaining one. The dispatcher sees the same routing information for every query and has no other way to distinguish them before choosing. Use a deterministic routing rule here. On identical information it must make the same choice.

If at least nineteen must arrive in time, always choosing East works. Now require every reply within two seconds. Neither constant choice works. Suppose the source knows which query needs West and can flag it before routing, with permission and within the same time budget. Forward that query to West and the others to East. [When is the extra field worth sending?](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding)

Return to the target of nineteen. If East lacks permission to receive one query, sending all twenty there is forbidden even if East would answer every one in time. If a required configuration reference is missing on a late answer, the evidence obligation still fails. The timing allowance changes neither condition.

### SIE.1:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | The integration team silently accepts loss or acts as source/value authority. | Name each decision subject and the direct authority relation; make absence a blocker. |
| Architecture | Platform boundaries define the semantic use. | Begin from the receiving result and keep realization alternatives open. |
| Ontology/Epistemology | A shared label or data field is treated as a shared meaning or true claim. | State answer claims, source contexts, preserved distinctions, and uncertainty separately. |
| Pragmatics | The contract becomes a complete requirements catalogue rather than a decision tool. | Consider a possible reply to the receiver’s question (§4.1). Could the same reply cover different recipients, times or assignments? Check the combinations the work permits. Keep the terms imposed by the commission and applicable rules. Also keep distinctions that can affect the result, its grounds, permitted use or when work must stop. |
| Didactics | Readers infer that SIE.1 must precede every other pattern. | Enter directly elsewhere when an equivalent current contract exists; verify compatibility instead of repeating it. |

### SIE.1:7 - Conformance Checklist

- [ ] The receiving Work and its recipients are explicit. What must each obtain, establish or do? If the order is for the join or model alone, what must it show and how will it be checked?
- [ ] The required answer and any useful intermediate result are expressed at the subject, grain, scope and interval the receiver needs.
- [ ] The source cut is justified by the use rather than by reachability.
- [ ] Preserved distinctions, permitted loss, uncertainty, and unmatched/incompatible behavior are explicit.
- [ ] Currentness, latency, availability, recovery, and quality are included where required for the result or its use.
- [ ] Meaning, identity/value, access, semantic-loss, and receiving-action authorities remain distinct.
- [ ] The proposed evidence covers the claimed distinction. Selected tests have expected outcomes, and any separately commissioned trial is specified. A target over a population and conditions on each reply are checked on their own terms.
- [ ] Pass, narrow, unresolved, stop, next-result, and reopen rules are stated.
- [ ] The contract claims no correspondence, implementation, validation, authorization, or outcome that has not been obtained.

### SIE.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “Integrate all enterprise data.” | Name the required result and who will use it. Include the sources needed to establish or qualify it. |
| “The knowledge graph is the deliverable.” | If the receiver requires a graph, retain it and state what they must be able to recover from it. Otherwise compare ways to supply the requested answers. |
| “No information loss.” | Specify what must be recoverable. If the exact source is owed, check what the recipient obtains against the specified edition. If the recipient must be able to reconstruct the source from a representation, give a reconstruction using only that representation and what else the recipient has. Show that it recovers every source in scope, including the connections among its parts. If two distinct permitted originals yield the same available information, exact recovery of both is impossible. For a particular use, test the distinctions it needs (§4.1). |
| “Real time.” | Bound the age of the source information when the receiver uses it. Bound the delay from request to reply separately (§4.1, step 5). |
| “Single source of truth.” | Name source, identity, and value authorities and the claims each may establish. |
| “Every test must return a row.” | Define legitimate unmatched, incompatible, unavailable, and stop branches. |

### SIE.1:9 - Consequences

The contract limits source fan-out, makes semantic loss and authority visible, and gives implementation and validation a shared target. It can stop an integration before expensive model or platform work. It also makes conflicts and narrow usable subsets publishable outcomes.

The cost is early negotiation about the receiver, evidence, loss, and stop conditions. Some attractive future reuse remains outside the first package and must earn its own contract or compatible extension.

### SIE.1:10 - Rationale

Semantic adequacy is relative to a use. The receiving action, answer claim, source context, permitted loss and authority determine what evidence will establish a successful integration. Beginning there prevents a carrier choice from becoming an implicit ontology, authority model, and acceptance rule.

### SIE.1:11 - SoTA-Echoing

Which source distinctions matter? In §4.1 steps 2, 4 and 7, **adapt** [SYSE.2 §4.3](../syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) to derive tests of the exchange from the work the answer must support. Selecting fields from the chosen platform alone lets an unavailable distinction disappear from the promise. Trace each admissible reply to what the recipient could establish or do. Involve the recipient where the intended use is unsettled or evidence of actual uptake matters. Reuse a contract that already distinguishes the cases and covers the loss and authority decisions.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| Current FPF `C.37` | adopt | Bounds representation selection and co-use to a named use; does not supply the SIE package or application authority. |
| Current `C.39.RQ` | adapt | Situational criteria help state receiving Work and fit conditions; SIE adds semantic endpoints, loss, source, authority, and layered tests. |
| [DQV](https://www.w3.org/TR/vocab-dqv/) and [ISO/IEC 25012:2008](https://www.iso.org/standard/35736.html) | adapt | Supply quality dimensions and vocabulary; the contract selects only dimensions that change this use. |
| [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/) | adapt | Contributes provenance, version, access, and reuse questions; no Web publication form is mandatory. |
| platform-first “single source of truth” | reject as default | A carrier and custody arrangement cannot establish cross-source meaning, authority, or receiving-use adequacy. |

Reopen this pattern when representative uses cannot express action-changing loss, authority, or validation obligations through the contract positions, or when a source line supplies a materially better first result.

### SIE.1:12 - Relations

- `SIE.2` consumes the source cut, answer claims, distinctions, and currentness questions to produce `SourceSemanticInventory@Use`.
- `SIE.4`–`SIE.10` consume the compatible contract positions relevant to their results; none may silently widen the receiver or accepted loss.
- `C.37` governs generic use-bounded representation selection. `A.10` and `A.10.1` govern evidence/provenance and generic affected-use questions.
- Identify the parties entrusted with the application, engineering and operating decisions, including any acceptance reserved to quality, safety or legal authorities. Use their effective decisions within their stated scope.
- A changed contract reopens the package branches that rely on the changed premise. `SIE.11` supplies affected-use discovery and integration revalidation where the affected results still need to be established.

### SIE.1:End
