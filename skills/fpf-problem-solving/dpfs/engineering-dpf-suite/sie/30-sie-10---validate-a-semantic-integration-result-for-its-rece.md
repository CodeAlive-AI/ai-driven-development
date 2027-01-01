## SIE.10 - Validate a Semantic Integration Result for Its Receiving Use

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `SemanticIntegrationValidationAccount@Use` that supports a bounded pass, narrow, unresolved, or stop conclusion with appropriate evidence and reopen conditions. A positive receiving-use claim covers all of its load-bearing obligations.

### SIE.10:1 - Problem Frame

**Use this when** you need to judge whether a candidate semantic interface or mapping package is fit for a receiving use. Enter especially when one test family already passes and is being used as evidence for the whole: valid JSON, conforming RDF shapes, successful ETL, high matcher score, complete provenance, good data-quality metrics, or one successful demonstration.

Judge one semantic-integration result against one receiving-use contract for an identifiable package revision that you can inspect. The first move is to identify the receiving claim being judged and whether known evidence already settles a bounded failure or unresolved result. For a positive claim, identify its load-bearing obligations and the evidence that can test them. The first result can be a supported local failure, scoped uncertainty, or qualified positive use.

The receiver can see which result it may rely on, under which source editions and conditions, and which gaps remain. Do not use SIE.10 to authorize product release, accept a quality result, approve a recall, certify a service, or prove business effectiveness. Those with the relevant authority can use the validation account when making those decisions.

### SIE.10:2 - Problem

Semantic integrations fail across several independent layers. A carrier can be well formed while meanings are wrong; correspondences can be defensible while transformation code violates them; identity rows can pass while claim conflicts are flattened; provenance can be complete while source claims are stale or false; quality dimensions can look good while the representative workflow receives the wrong answer.

One aggregate “quality” or “confidence” score hides which premise failed and what must reopen. It also encourages compensating a hard stop, such as unresolved identity or unauthorized source use, with strong results elsewhere.

### SIE.10:3 - Forces

| Force | Tension |
| --- | --- |
| Layering | Separate tests localize defects, while the receiver needs a whole-use conclusion. |
| Positive evidence | Expected matches demonstrate a path, while negative and unlike cases reveal hidden compression and defaults. |
| Coverage | A positive use claim needs its load-bearing premises supported, while a bounded failure can be settled by sufficient defect evidence. |
| Automation | Schemas, shapes, queries, and metrics scale checks, while semantic and authority judgments often require input from participants with relevant domain knowledge or authority. |
| Change | Stable evidence is reusable, while source editions, rules, interfaces, and receiving conditions can invalidate only some results. |
| Decision pressure | Stakeholders want a pass or fail. The evidence may support only a narrower use or leave the result unresolved. |

### SIE.10:4 - Solution

*Work from the agreed use to the evidence each step needs. Put the separate results together under the same conditions. If they still permit a late or wrong answer, find what would exclude it or narrow the conclusion (§4.1).*

A decisive defect can settle a claim at once. A positive result for the whole use or a permitted subset needs matching evidence for every premise it depends on, including how the reply supports the intended interpretation. A claim about how someone actually interpreted it needs evidence from their work. Keep hard stops and unexamined premises visible.

#### SIE.10:4.1 - Pattern-Use Unfolding

Use the [receiving test](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie141---pattern-use-unfolding) at both ends of the check. A demonstrated failure can settle the claim at step 2. A missing premise can settle which claim to withhold. For each remaining obligation in steps 3–10, use a rule, an earlier result covering these conditions or a new observation. For a trial, reproduce its conditions, observe the answer and compare the resulting use with what was expected. To rely on separate checks, establish that their conditions hold together. What do they imply for the recipient acting on the information available in time? For a guarantee, check every combination the separate results allow. For a target fraction, establish what they imply for the count across the workload (step 8). Look for a combination that could defeat the claim. Is that combination possible in operation? Establish what rules it out, try the interaction under those conditions or limit the conclusion. A prescription alone leaves actual performance open. Carry out a trial ordered in its own right.

**Could the evidence change while the response stays the same?** Keep the displayed answer fixed. Vary the source assignment, the time a correction arrives or the edition that produced a stored value. Work out independently what the recipient could justify in each case. Follow the input through the deployed selection and conversion to what that recipient can retrieve and interpret. An unchanged display can be adequate for the number and wrong for a citation. [Try the two histories of a receipt](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite).

1. **Identify the validation subject.** Name the mapping, interface, or package result and receiving use being judged. Record the revisions and conditions on which the conclusion depends.
2. **Choose the conclusion and inspect known evidence.** Take the relevant answer claim and stop condition from `SIE.1`. If a demonstrated defect already defeats it, return that bounded failure with sufficient evidence. If a necessary technical premise is unresolved, identify the affected claim. Apply the receiving authority’s separate acceptance rule. When a required record is absent at the contractual deadline, the authority can refuse that release while the technical property remains unknown. Keep the grounds for that decision distinct from evidence of a technical failure. For a positive claim, derive all load-bearing distinctions, loss, currentness/service/quality, authority, protection, branch, and representative-use obligations.
3. **Validate carrier and schema.** Test parseability, declared schemas/shapes, required fields, datatypes, cardinalities, identifiers, and branch encodings. Treat a pass as structural only.
4. **Validate semantic-model and endpoint adequacy.** Test whether source and target concepts, types, relations, constraints, units/codes, and any supplied model express the required distinctions throughout the scope claimed. Use discriminating cases where these distinctions remain in doubt.
5. **Validate correspondences and mappings.** Challenge the accepted `SIE.4` relations under the conditions of use. Establish whether the `SIE.7` rule preserves selection, cardinality, conversion, defaults, errors, loss and trace where the claim relies on them. For implementation behaviour, use suitable execution evidence or a conformance argument that covers the actual implementation.
6. **Validate identity and authority.** For each identity disposition used in the conclusion, establish what the source entries designate at the grain the claim requires. Check the issuer, version, effective interval, part–whole relation, reuse or split/merge where differences there could change the attribution. Preserve any unresolved branch that affects the finding or decision. Verify required authority and permission inputs from their governing basis.
7. **Validate claim composition.** Test `SIE.6` comparability, conflict, non-comparability, supersession, incomplete-source, and uncertainty branches. Confirm that source claims and derivation remain recoverable.
8. **Validate realization and interface behavior.** Test currentness, latency, availability, snapshot/caching, invalidation, source failure, partial results, access/protection, provenance, error semantics, and challenge paths required by `SIE.8` and `SIE.9`. If disclosure is restricted, check what each finding or combination of findings could reveal to those able to compare them. A timed response establishes this execution’s elapsed time. For a guarantee across loads, establish a bound under the admitted joint request and resource conditions. A percentile requires evidence for the specified request population and measure.

   For a target fraction, take the agreed population before selection and apply its counting rule to successes, refusals and retries. Track which cases went unobserved. Start with the confirmed successes. For an upper bound add every unresolved request that could count as a success. Tighten these bounds using restrictions on which outcomes can occur together. Compare the resulting range with the target. Suppose at least nineteen of twenty requests must succeed. With eighteen successes and one miss, the outcome of a single unobserved request can decide the result. Two known misses defeat it. Check separately the evidence and permissions required for each reply. To infer performance beyond this workload, establish [which requests and conditions the observations represent](../syse/58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3641---define-the-subject-and-the-good-task-result).
9. **Validate provenance, currentness, and quality.** From each output used, follow the references available to its verifiers to the sources and rules that support that result (SIE.9 §4.1, steps 6–8). Match the source and edition to the question and the time it concerns. Compare the age of the information at use, the delay before the reply and the measured quality with the limits established for this use in SIE.1. Do not treat provenance or process conformance as truth.
10. **Establish the receiving result.** Follow the qualified output to the action or judgement the recipient needs. Apply the agreed meanings and rules to what the recipient has in time. Across situations consistent with that information, derive the answer or show how to choose an action that meets the terms (SIE.9 §4.1). A different exact answer required on identical information establishes a gap. If the question is whether the instructions guarantee the result, follow every choice they permit, including a choice to stop. A working choice for each group settles only what the recipient could do. For a target fraction apply step 8. To judge actual behaviour, use matching earlier work first. Where a further observation could settle a material question at justified cost, choose circumstances that distinguish the responses. For unaided recognition, use evidence from before the changed condition was pointed out. A replay tests the response in that trial. To explain a past choice, establish what reached the recipient then and how it entered the work. For an order to run the query or observe the workflow, obtain evidence of that performance. If the order also calls for a particular reviewer’s independent judgement, establish what that reviewer examined and decided with the assistance permitted by the order.
11. **Assign dispositions at the supported scope.** Use pass, narrow, unresolved, or stop for tested claims, and preserve any material unexamined reach. A positive narrow result states the contract-permitted subset and covers all of that subset's load-bearing premises; excluded branches remain explicit. A hard stop cannot be offset by scores elsewhere.
12. **Record repairs, returns, and reopen.** Send source, semantic, mapping, implementation, authority, or receiver defects to their direct owners; state which layer and consumers require retest after change.

#### SIE.10:4.2 - Record the Result

| Validation position | Required content |
| --- | --- |
| subject and use | package/interface revision, source/rule versions, realization/test state, receiver and use |
| obligations | premises relevant to the claimed conclusion; all load-bearing contract obligations for a positive use claim |
| layer result | layer, tested claim, method/case, evidence, expected/observed result, pass/narrow/unresolved/stop, defect owner |
| dependency | source, correspondence, identity, composition, mapping, realization or interface premise consumed |
| coverage | examined cases and matching earlier results; material unexamined or unresolved premises, distinguished from passing ones |
| use disposition | supported local failure or gap, or positive result with its conditions and full load-bearing coverage; excluded subset and hard stops |
| continuation | what needs repair, who can supply a missing decision or source finding, which uses are affected and what to retest when a condition changes |

#### SIE.10:4.3 - What Changes in Practice

The team stops asking whether “the integration” passed one test. Each claim has an appropriate layer, evidence, and owner. A bounded subset can be used without hiding excluded rows, and a source or rule repair triggers focused revalidation instead of an automatic full rebuild or a silent continuation.

### SIE.10:5 - Archetypal Grounding

#### SIE.10:5.1 - Positive AP242/QIF Subset Validation

The constructed AP242/QIF package is frozen with named AP242/QIF source occurrences, correspondence set, identity dispositions, claim-composition rules, mapping specification, hybrid realization, and review interface. It uses SIE.1:5's stipulated receiving contract: the preceding 24-hour observation window, two-second response limit, and permission to return qualified evidence while showing unresolved local-extension and unknown-unit branches separately.

| Layer | Constructed probe and result |
| --- | --- |
| carrier/schema | Requests and responses conform. Findings can coexist and an unperformed check is distinguishable from a negative result. |
| semantic-model/endpoints | AP242 feature/configuration/effectivity and QIF plan/characteristic/result senses are recoverable. One local extension remains undefined; rows that consume it are unresolved. |
| correspondence | The assigned pair joins. A shared label with no assignment in the accessible excerpt leaves the link unresolved. A complete governing plan with no assignment establishes a non-match at that revision and effectivity. Both objects can be identified in either case. A non-dimensional characteristic rules out treating every characteristic as a diameter. Return partial coverage when the receiving contract permits it. A contract for the complete set still needs the unresolved assignment settled. |
| identity/authority | Known feature identifier relation passes at revision/configuration/effectivity grain; obsolete revision and unresolved local ID stop their dependent branches. Engineering and quality authority remain external. |
| claim composition | Compatible AP242 definition/effectivity and QIF plan/result claims retain sources; contradictory result status returns conflict; incompatible intervals remain non-comparable. Passes for qualified branches. |
| transformation | Known match, split and conversion give the specified results. An unmatched feature stays unmatched. Here inspection confirms that the implementation collects each available finding independently before filtering rows and marks blocked checks. In a separate check a row with an unknown unit and missing provenance reports both and remains outside the qualified results. |
| realization/interface | Stable semantic metadata is available; volatile source data is queried under captured occurrence times. The one-second response meets the two-second deadline for this review query. Timeout returns an incomplete answer only where the contract permits it. Challenge paths resolve to the relevant premises. |
| provenance/currentness/quality | Every accepted output row recovers sources, rules, and times. The configuration matches the released review basis; QIF observations six hours before T meet the 24-hour window, while a 25-hour control returns stale. Undefined-extension rows remain visibly unresolved outside the qualified set. |
| receiving workflow | The quality engineer retrieves a known result, recognizes unmatched/incompatible/conflict states, and stops on unresolved configuration or identity. For the test in SIE.1 §5, suppose the engineer submits the matching evidence for R and the interface records it for review. The engineer also tries to submit a result with the same label and value from an obsolete revision. The interface blocks that submission for R and identifies the revision mismatch. Passes for the bounded subset. |

The quality engineer can use the qualified rows under the **narrow** permission in SIE.1:5. Report unresolved extensions and unknown units separately as agreed. A further failure such as missing provenance still needs its own disposition before a partial return is authorized. If an assignment needed for the requested feature is also unresolved, the contract gives no permission to omit it. Obtain the governing plan, report that the requested relation is still open, or agree with the recipient on a further partial return. A complete governing plan can establish the absence of an assignment for that revision even while other rows remain open. If the release authority requires a signed inspection record by its deadline and that record is missing, it can refuse release on those grounds. The unrecorded technical property can remain unresolved. A definition or unit-table repair reopens only the affected rows and receiving tests.

#### SIE.10:5.2 - A Decisive Defect and a Changed Receiving Meaning

In a constructed mapping probe, an input of 1 metre produces an output labelled 1 millimetre; the receiving contract requires 1000 millimetres. The known input and required conversion settle the verdict on this output. To assign the repair, inspect the applicable rule and what actually ran. A specification that prescribes the wrong factor returns to its author through SIE.7. If it specifies the correct conversion, trace the selected rule version, execution and output labelling to locate the failure. An order confined to judging this output can finish before its cause is known. If the source unit is unavailable instead, the conversion premise remains unresolved at that scope.

A supply interface still displays a quantity as available now. The provider now reports how much it can promise for a later date. Try a product with nothing free now and a firm receipt of five tomorrow, all five available to promise for tomorrow. A check for a numeric response passes. Even a correct reply of five to the new question fails the present-use test if the interface offers those five for immediate dispatch. Testing only a product with the same quantity at both dates could miss the change. [SIE.11 §5.2](31-sie-11---trace-semantic-change-and-revalidate-affected-uses.md#sie1152---changed-promise-horizon) follows it to the other uses.

After repair, a positive conclusion for that receiving use needs the corrected interpretation and every other load-bearing condition. Reuse earlier evidence for premises it still supports. For example, a verified product identity may survive the repair, while the claim about immediate dispatch needs evidence about stock available now. Fixing the known error alone cannot establish the whole result.


### SIE.10:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | The validation team is treated as the authority for release, quality, safety or a business decision. | Give the semantic conclusion and its conditions to whoever is authorized to make the remaining decision. |
| Architecture | Available automated tests define all validation layers. | Add qualified semantic, identity, authority, and receiving-work evidence where automation cannot decide. |
| Ontology/Epistemology | Well-formed representation, true relation, supported claim, and usable decision collapse. | Test each claim against the evidence it calls for, then establish which claims the receiving decision needs together. |
| Pragmatics | A decisive failure still triggers every layer test. | Finish the bounded failure with sufficient evidence; require full load-bearing coverage for a positive whole-use or permitted subset claim. |
| Didactics | A score invites compensation across hard stops. | Use categorical layer dispositions with evidence and state that stops are non-compensatory. |

### SIE.10:7 - Conformance Checklist

Apply the checks to the conclusion claimed. For a positive result, cover each load-bearing obligation with the appropriate grounds. Use the cases below where they distinguish live outcomes. Existing evidence can do that work. A bounded failure or unresolved result needs grounds for that conclusion and its effect on the original question.

- [ ] The subject, receiving use, and conditions required by the conclusion are identified.
- [ ] Known decisive evidence can finish a bounded failure or scoped gap; material unexamined premises remain distinct from passing ones.
- [ ] Carrier/schema pass is not reported as semantic or receiving-use pass.
- [ ] The endpoint or model can express the distinctions the question requires. Any example or counterexample used supports the stated scope.
- [ ] The grounds for the correspondence and those for the mapping's actual behaviour support their respective conclusions.
- [ ] Each identity disposition, authority condition and unresolved branch on which the answer relies is qualified for its use.
- [ ] Claim composition preserves required distinctions such as conflict, non-comparability, incomplete source and recoverable source claims.
- [ ] Realization/interface tests cover currentness, failure, partial results, access/protection, provenance, and challenge paths as applicable.
- [ ] The evidence covers the features of receiving Work that determine the claim. A claim about an actual performance has evidence of its occurrence, and any newly commissioned trial was performed.
- [ ] The positive, boundary, negative, unlike or changed-source cases selected address failure modes left open by the other evidence.
- [ ] Whole-use disposition is pass, narrow, unresolved, or stop with no score-based compensation of hard stops.
- [ ] Trace the defect or open premise to the party able to correct it or supply the decision or finding. Follow its dependencies to the uses and checks affected by a change (§4.1, step 12).
- [ ] No external release, acceptance, authorization, effect, or universal correctness claim is implied.

### SIE.10:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Valid schema, therefore valid integration | Identify which claims about meaning, relations, identity, composition, mapping, provenance, quality and receiving Work the result depends on. Check what the grounds for those claims establish together for the same use (§4.1). |
| One quality/confidence score | Record layer-specific evidence and categorical dispositions; preserve hard stops. |
| Happy-path demonstration | Could the same reply hide a different source, edition or time of correction? Check what the recipient could justify in each permitted case. Look for combinations of conditions that could defeat the promised service (§4.1). Obtain the distinguishing evidence or a sufficient argument that already covers it. |
| Provenance completeness means truth | Test the source claim and receiving adequacy; provenance only makes derivation inspectable. |
| High alignment benchmark score | Validate local endpoint relations and use loss against representative cases. |
| All-or-nothing readiness | A known defect can finish a bounded failure. A positive subset result requires the contract's permission and all premises on which that subset relies. |
| Semantic validation authorizes release | Return the account to the engineering, quality, safety, legal, or application authority. |

### SIE.10:9 - Consequences

A wrong answer can be established before its cause is known. To locate the fault, trace the failed claim to the relevant source, semantic, identity, composition, mapping, realization, interface, quality, or receiving-use layers. A bounded useful result can proceed without hiding excluded branches, and later changes can trigger focused replay through explicit dependencies.

A positive conclusion can require several kinds of evidence and collaboration with domain and receiving practitioners. One decisive finding can settle a bounded failure. Some integrations that appear technically complete remain unresolved or stop because their identity, authority, or representative-use premises are missing.

### SIE.10:10 - Rationale

Semantic integration can bring several claims together. In this validation programme, a layer groups checks by the question they answer, such as which item a record identifies or what a reported value means. Some checks depend on the result of another. Others can supply independent grounds for the same receiving decision. A positive conclusion requires support for every load-bearing premise of the claimed whole use or contract-permitted subset.

An analyst can explain the difference in a handover. “Sensor 4” on one worksheet identifies the probe at the return line. On another it identifies the probe at the inlet. Knowing that both readings use degrees Celsius settles the **unit correspondence**. To use their difference as the change over time at one site, the analyst also needs **referent correspondence**. Both readings would have to concern that site at the respective times under comparable measurement conditions. If the site is uncertain, use the installation history at each reading to check for moves or replacements. For a change over time, subtract the earlier reading from the later one at that site. For a difference across the circuit at an instant, establish that the inlet and return readings refer to that instant under comparable conditions. Then subtract the return reading from the inlet reading. To follow a particular parcel of fluid we would also need to account for its travel.

### SIE.10:11 - SoTA-Echoing

What can local checks establish together? **Adapt** [Pact’s provider states](https://docs.pact.io/getting_started/provider_states) in §4.1 to choose a state that exposes a difference at the boundary. Keep [the contract test](https://docs.pact.io/consumer/contract_tests_not_functional_tests) as small as the consumer’s reliance permits. Its reach ends at the interaction. **Adopt** [SYSE.2 §4.3](../syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) to derive what the receiver could do with the answer. In §5.2 the promise for tomorrow cannot establish availability now. For an open question about actual use, compare existing evidence with the responses that would settle it before deciding whether a joint trial is worthwhile. Keep any trial due in its own right.

**What would one failure establish?** For a service objective, [*The Site Reliability Workbook*, “Implementing SLOs”](https://sre.google/workbook/implementing-slos/) uses the ratio of good events to total events. In §4.1 step 8 choose the events from the receiving task. Counting only completed calls can hide an unanswered request. Where each request needs a timely answer, an aggregate target that permits misses can conceal a violation ([SIE.1 §5.1](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie151---which-service-should-get-the-query)).

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| [SHACL](https://www.w3.org/TR/shacl/) | adapt | Supplies declared RDF graph constraint validation; passing shapes do not establish all semantics, identity, truth, or use fitness. |
| [DQV](https://www.w3.org/TR/vocab-dqv/) and [ISO/IEC 25012:2008](https://www.iso.org/standard/35736.html) | adapt | Supply quality vocabulary and a data-quality model; choose what to measure from what the recipient must establish, demonstrate or do. |
| [ISO 8000-61:2016](https://www.iso.org/standard/63086.html) | adapt | Contributes data-quality management process questions; process conformance does not prove fitness of the answer for its receiving use. |
| [OAEI 2025 results](https://oaei.ontologymatching.org/2025/results/) | adapt | Provide alignment-evaluation tasks and evidence; a local correspondence set still needs evidence for its intended use. |
| one conformance gate or aggregate score | reject as sufficient | Unlike layers and hard stops must remain separately visible before a whole-use conclusion. |

Reopen when a relied-on source, model, identifier, correspondence, composition, mapping, realization, interface, quality threshold, or receiving workflow changes; when new evidence defeats a claim used in one of those checks; or when a representative case exposes an untested load-bearing obligation.

### SIE.10:12 - Relations

- `SIE.1` supplies the receiving obligations, accepted loss, authority, representative cases, and stop rules.
- `SIE.2` supplies source meanings, editions, authority, provenance, access, currentness, and gaps.
- `SIE.4`–`SIE.9` supply the correspondence, identity, claim-composition, mapping, realization, and interface subjects and their branch contracts.
- Current FPF `A.10` and `A.10.1` govern evidence/provenance reliance and generic affected-use discovery.
- `SIE.11` traces changed source, model, mapping, or interface premises to the receiving uses that rely on them. Matching earlier validation remains usable for unaffected results; material changes reopen the relevant premises and receiving interpretation.
- Applications, Systems Engineering, quality, safety, legal, MDM, Data Engineering, and Operations owners consume the bounded account and retain their own acceptance, authorization, operation, and outcome decisions.

### SIE.10:End
