## B.3 - Is This Claim Supported for This Use? — Trust and Assurance Calculus

> **Type:** Foundational (B)
> **Status:** Stable
> **Normativity:** Normative when an FPF use makes an assurance claim about one target claim.

> **Plain-English headline.**
> B.3 helps a practitioner state what an assurance claim is about, which argument and results support it, what use they support, what remains unsupported, and what would reopen the conclusion. A visible label or artifact contributes only through the claim and basis the argument uses.

**Use this when.** Use B.3 when a named assurance claim is current: for example, a claim that a model claim is credible for one decision, or that a safety claim is adequately supported for one release use.

**First useful move.** Identify the conclusion its recipient must assess, how it will be used and the work entrusted to the assessor. A sufficient existing argument can settle a question about one claim. To design an assessment, work back from the recipient’s decision to the distinctions the assessment must make (§4.1). To establish how someone actually used a result, identify the decision and the evidence about its use (§4.6). The domain rule governs the resulting action.

**What goes wrong if missed.** A badge passes for an argument, or a modest question calls forth a score and a dossier that cannot affect the decision.

**What this buys.** A result the recipient can inspect and reopen. Each characteristic keeps its own scale.

**Not this pattern when.** Stay with `A.2.4` for the classification of an episteme as evidence, `A.10` and `G.6` for source recovery and bounded reliance, `G.11` for currentness, `F.10` for a status value and its use, `A.21` for a gate decision, and the domain pattern for safety, permission, access, responsibility, release, compliance, or controlled action. Apply B.3 when there is a claim to assess (§4.7).

**First output.** Return the bounded `AssuranceResult` for each question and the joint conclusion where needed (§4.2). For future cases supply the way to reach it under the permitted conditions.

### B.3:1 - Problem frame

Assurance concerns a claim, not the world-side subject in isolation. Begin with one target claim, identified by its C.2.1 episteme or `ClaimAddress` as specified in §4.2, and one named use of an assurance conclusion. The claim's EntityOfConcern remains the system, episteme, method, work occurrence, relation occurrence, or other subject identified by its pattern.

For example:

- a battery-pack safety fact and its test result remain under their safety, measurement, and test patterns;
- the episteme that states the safety claim remains under C.2.1;
- an assurance result states whether a named argument carries that claim for a named release use;
- a later gate, permission, or release decision remains a separate result.

The word **calculus** here means a disciplined way to select, combine, and interpret the inputs that the assurance argument consumes. B.3 defines no universal arithmetic across systems and epistemes.

### B.3:2 - Problem

Five failures recur:

1. **Assurance by appearance.** A badge, dashboard, attestation, card, status, or publication is treated as the assurance conclusion.
2. **One scale for unlike properties.** Formality, reliability, coverage, congruence, and evidence quality are placed in one tuple even though they have different bearers and scales.
3. **Unsupported aggregation.** `min`, an average, a penalty, or another fold is called conservative without a dependency model and calibrated quantities.
4. **Process burden by default.** Every result is required to name dated Work, Method, assignment, bindings, and a reusable record even when the claim's basis closes the use.
5. **Domain obligations absorbed into assurance.** Safety, rights, access, responsibility, contest, redress, status, or controlled-action rules are replaced by a generic assurance record.

### B.3:3 - Forces

| Force | Tension |
| --- | --- |
| Small result vs inspectability | A practitioner needs a quick result, while a consequential or reusable claim may need a replayable argument. |
| Shared discipline vs domain meaning | Assurance needs common boundaries, while each characteristic and aggregation rule gets its meaning from its subject and domain. |
| Conservatism vs useful synthesis | The result must avoid overstatement without discarding justified combination or independent lines of support. |
| Formal clarity vs warranted belief | Formalization can improve inspectability and checking while leaving truth or empirical adequacy unchanged. |
| Current use vs change over time | An assurance conclusion must be usable now and reopen when its basis, scope, or conditions change. |

### B.3:4 - Solution

#### B.3:4.1 - Start from one assurance question

State these three things before choosing measures or a record:

1. the target claim;
2. the named assurance use;
3. the conclusion that must be supported, narrowed, or refused for that use.

When a recipient relies on the assessor’s independence, establish who may frame the assessment, who supplies its material and who may decide on the result. Recover the target from the governing commission and subject evidence. A producer can suggest an excellent test. It answers for the whole claim when the assessor can establish that connection independently. An interested party may control the question, the alternatives considered, access to evidence or who sees the finding. Identify the duty and the interest that could pull in different directions on this matter. Give the assessor access to the original terms and the evidence needed to challenge the selection, and a way to report a consequential omission to the entitled recipient. Where the requisite independence cannot be obtained, give the finding its supported scope and identify the unsettled reliance. The interest establishes a reason to examine that influence. A finding of interference needs evidence of what occurred.

When you must choose the argument, start from a difference that could matter to the recipient. Hold a test result fixed and vary the assembly in which the tested part is used. Hold the reported performance of the assembly fixed and vary which part supplied it. If the assurance judgement changes, trace the relevant part, its connection or its enclosing system until the evidence reaches the subject of the claim. Choose the extent of each other inquiry by the same test. The operations required by an assessment Method can differ from the work performed on one occasion. A report may identify the work that supplied a premise. Establish the relation on which the inference depends.

At each relevant scale, ask whether situations your model describes alike could require different assurance conclusions or explanations. Recover a missing distinction when it matters, or show that the available grounds suffice throughout the admitted range. For an assessment of future cases, use those differences to choose what to examine, how the assessor can obtain it in time and what follows from each relevant finding. An assessment designed under stated assumptions can be delivered before it is performed.

Keep the following objects separate:

1. world-side facts and domain results;
2. the target-claim episteme;
3. evidence-use relations and source-provenance paths;
4. any assessment Work and the System that performed it;
5. formal, empirical, causal, measurement, conformance, or comparison input results;
6. the assurance-result episteme;
7. calculation traces, witnesses, and an optional note or publication that cites the result;
8. later reliance, status use, gate, permission, release, or action.

Evidence can support or challenge a claim. It does not make the target fact true. A favorable assurance result does not pass a gate, grant permission, or prove that later work relied on it.

#### B.3:4.2 - Use the smallest sufficient result

The compact result contains only facts every B.3 use needs:

```text
AssuranceResult:
  targetClaimRef:
  assuranceUse:
  basisRefs:
  disposition: supported-for-use | narrowed | abstain | evidence-needed | reopen | blocked
  limitationsAndNotCarried:
  reopenCondition:
```

`targetClaimRef` identifies the C.2.1 episteme or one C.2.1 `ClaimAddress` when the use concerns one addressed claim inside a larger episteme. `basisRefs` cite the results, evidence-use relations, provenance paths, argument claims, or domain rules used. A compact result is complete when these fields decide the named use and its basis and limits are recoverable.

Make the **assurance case** readable beside the result or through its references. Explain why the cited basis supports this claim for this use, including assumptions, limitations and contrary results. Revise the argument as you uncover faulty premises or inferences. A paragraph may suffice. Add detail as needed for review, transfer or reconsideration.

Use C.2.1 to identify the epistemes whose claims make up the case. A claim about a system retains that system as its subject. For an assurance-result episteme, the EntityOfConcern is the target claim content or episteme whose support is being judged; `targetClaimRef` locates that subject.

A case can bring several such epistemes together, preserving their identities and argument relations. The text or diagram expresses their claims; E.24.PUB governs the expression and its carrier. When the receiving decision depends on several judgements, establish how they fit together. Two results can each apply to a different configuration with no configuration in which both required conditions have been established. For a decision about one configuration, establish the required compatibility there. For a claim about every allowed configuration, cover that range and its shared conditions. A single argument can do so. Where the uses concern different configurations, explain how their separate results enter the decision. Evidence that a necessary condition for the decision fails can settle a refusal. When only one supporting argument fails, assess any other sufficient argument on its own grounds.

An unfinished argument remains useful working material: identify the missing support and return the appropriate unresolved disposition. A positive assurance result requires an argument sufficient for the named use under the applicable domain rules.

Give the scope, conditions, interpretation, audience and time window where they affect the conclusion. Keep design and run conclusions separate when their inputs or conditions differ (§4.8). An optional note may cite the result and its basis. For assessment Work see §4.5.

#### B.3:4.3 - Name each characteristic by its bearer and scale

Include a characteristic result only when the assurance argument consumes it. State:

```text
AssuranceCharacteristicResult:
  bearerRef:
  characteristic:
  scaleAndUnit:
  valueOrInterval:
  interpretationForThisUse:
  basisRef:
```

One characteristic name must not silently change meaning between subjects. System reliability, replication quality, evidential support, proof inspectability, and relation congruence are different characteristics even when a local source labels several of them `R` or `CL`.

The letters `F`, `G`, `R`, and `CL` may appear inside a declared local scheme, but B.3 assigns them no universal cross-domain meaning:

- **Formality or inspectability.** Formal structure can make assumptions and inference steps easier to check. It raises assurance only when the named argument explains which uncertainty or verification need it closes. Making a wrong model proof-grade does not improve truth or empirical adequacy.
- **Claim scope.** `U.ClaimScope` stays an A.2.6 value. It is not a quality coordinate. Widening or narrowing scope changes the claim and its applicable use under the declared scope rules.
- **Reliability-like characteristics.** Use the domain definition, bearer and scale, with any applicable unit and the population or trials, conditions and qualification window required by that definition or the receiving use. A system reliability measure and an evidence-quality judgment are not interchangeable.
- **Relation congruence.** Characterize one mapping, calibration, interface, or other relation occurrence only under a declared scale and interpretation. The value neither changes the participants nor supplies a universal penalty.

Never average ordinal values. Do not subtract an ordinal value from a ratio quantity. Thresholds and order comparisons are valid only under the scale that defines them.

#### B.3:4.4 - Aggregate only under an applicable model

B.3 supplies no default fold. When the assurance argument combines quantitative or ordered inputs, cite:

1. the result claims being combined;
2. the dependency or alternative-path structure;
3. the domain aggregation rule or model;
4. the assumptions required by the rule or model, including any independence, dependence, calibration or unit assumptions;
5. the calculation or ordered comparison;
6. any rival rule that is plausible at comparable effort and could change the result or its warranted use.

Use `min` when the subject model explains what it means for the target quantity. For a bottleneck model it may give the value itself. For a probability of joint success, the smaller marginal probability gives an upper bound. State the direction of the bound before using it to decide a threshold.

When unlike quantities have no common aggregation rule, keep their meanings and use the criterion for the decision. Separate limits on accuracy and response time can support one conclusion when both limits hold in the required operating conditions. A direct observation, bound or qualitative argument can settle a question without assigning an overall score. State which part of the conclusion remains open when the available grounds run out.

Several independent evidence lines may strengthen an argument only through the rule that states how their dependence and coverage are handled. Claim-scope intersection or union follows A.2.6 and the evidence model; it is not an assurance arithmetic shortcut.

#### B.3:4.5 - Add the proof detail the assurance use needs

**Compact path.** Stop when the six fields in §4.2 decide the use and their basis and limits are recoverable.

**Calculated or model-bearing path.** Add the model and calculation under §§4.3–4.4 and 5.2.

**Replay path.** Add only what matters for competence, independence, timing, reproducibility, contest or redress (§5.3). For each assessment Work identify the performer under A.13 and establish the dated occurrence independently under A.15.1. Add F.6 only when the question also concerns which assignment the Work fulfilled. Keep the Work, performer, Method, application bindings, result, witnesses, note and publication distinct.

#### B.3:4.6 - Keep visible authority outside the result

What does the recipient have in hand? A dashboard tile or attestation may point to a source, supply evidence or display another party’s decision. For a question confined to that status, decision, permission, warning or source use its own pattern (§6.2).

For a question about past reliance, identify the result available to the decision maker at the time and the grounds used for that decision. A decision record can establish reliance directly. If asked whether that result changed the choice, establish what would have happened without it. A binding rule can establish what would have been permitted or required without that result. To infer what the decision maker would actually have chosen, establish that the rule controlled the choice under those conditions or use other causal grounds under C.28. A result can have been considered even if the same choice was already warranted.

If an assurance claim is current, cite the item only for the property it establishes. A valid signature or provenance chain can establish origin and integrity without establishing safety, truth, compliance, or readiness.

#### B.3:4.7 - Leave domain obligations with their patterns

Cite each governing rule as a premise or limitation. If it requires assurance, state the claim and assess it here. For a decision, permission, disclosure, contest, redress or allocation apply the governing rule. §7 identifies other duties that remain with their domains.

#### B.3:4.8 - Preserve time, currentness, and design/run distinctions

State the window only when time changes the assurance conclusion. Monitoring, drift, incidents, evidence refresh, version change, policy change, gate change, or a newly discovered defeater can narrow, reopen, or withdraw a result while the target fact and target-claim identity remain unchanged.

An argument about a design can establish what follows if its assumptions hold. Evidence from an implementation can establish that specified assumptions held for a given run. Combine the two when the design, implementation and conditions match in the respects the receiving claim uses. A successful run can demonstrate an attainable result or bear on a wider claim to the extent its selection and the domain argument warrant. Preserve the conclusions supported for each scope.

#### B.3:4.9 - Use causal-use and method-structure results

When an assurance argument depends on a causal-use claim, consume the `C.28` result and its stated supported and unsupported uses. B.3 does not re-run causal identification. An unsupported causal-use result narrows, blocks, or leaves the assurance claim unresolved; it does not become a low universal reliability coordinate.

When Method composition, fallback, selection or family organization matters to the assurance argument, first use B.1.5, G.5 or the predicate for the relied-on fact.

**Which descendants does a failure rule out?** Find a requirement each must meet and an input on which the parent violates it. Check the actual input and conditions, the observed answer and the source of the required answer. Who chose the test, who produced each answer, who compared them and who used the finding? For instance, a service that copies the running program’s answer into the test can make the comparison pass even at a wrong boundary. A reviewer with that input, the raw answer and the requirement can still detect the error. A list of discrepancies can hide it.

For a revised method, derive the expected answer again wherever the requirement changed. Establish which parts suffice to preserve the observation (B.1.5.CM §4.1). Exclude a family if every member still violates a requirement, possibly for different reasons. A failed method may still serve as a parent. For two parents, which combinations of retained parts establish a failure? Find an allowed combination that avoids them all. Can permitted edits reach it under the rules for intermediate results? Several parts may need changing together. Include any further grounds as they emerge. For failures inherited from either parent, C.40 §4.11.2 tests escape under its pair restrictions and edit limits, allowing failed intermediates. The child still needs grounds for acceptance.

Use A.22 only when a separately selected organization changes the assurance question; then recover its selection basis and all four identity discriminators. MethodRelationStructure is a local designator for that selected structure, not a universal kind or a required record for every composition claim.

#### B.3:4.10 - Use Working-Model declarations only for what they state

An E.14 Working-Model assertion may contribute its declared validation posture and grounding links. A postulate needs the empirical basis required by the assurance use; an inferential claim needs its reasoning basis; an axiomatic or constructive claim needs the construction and identity basis it relies on. The declaration, grounding link, assessment Work, assurance result, and publication remain different objects.

### B.3:5 - Proof obligations

#### B.3:5.1 - Common obligations

Every positive or narrowed B.3 result:

1. identifies the target claim and named assurance use;
2. cites only basis results and relations that bear on that use;
3. states assumptions and limitations, including any unsupported stronger use relevant to the receiving decision;
4. keeps target fact, claim, evidence, assessment, result, record, publication, and later use distinct;
5. names a reopen condition;
6. uses the domain rule for every safety, permission, access, status, release, responsibility, or controlled-action premise;
7. avoids aggregation unless its model and assumptions are explicit.

#### B.3:5.2 - Additional obligations for a calculated result

A calculated result also names every bearer, characteristic, scale, applicable unit, dependency, calibrated mapping, aggregation rule and calculation it uses. Explain sensitivity to assumption failures when it matters for the named assurance use. If a rival rule is plausible at comparable effort and could change the result or its warranted use, show why the selected rule fits the declared dependency structure.

#### B.3:5.3 - Additional obligations for replay

A replayable result adds only the Work and performance facts needed by the receiving use. Follow the §4.5 replay route for each assessment Work. Add its Method, application binding, witness, timing fact, or separate F.6 assignment check only when competence, independence, reproducibility, contest, or redress depends on that fact. No record field stands in for an obtaining relation.

### B.3:6 - Worked cases

#### B.3:6.1 - Calculated case: two necessary independent conditions

Target claim: “The protection function succeeds on a demand.” Assurance use: a bounded reliability argument for a named design decision.

The domain model requires both sensor detection and actuator response. Separate tests alone cannot establish independence on a shared demand. Each has estimated probability `0.9` under the same stated demand class and qualification window. Under the declared independence assumption, the joint probability is:

```text
0.9 × 0.9 = 0.81
```

On the independence assumption, treating `min(0.9, 0.9) = 0.9` as the joint probability would overstate it. Even with unknown dependence, joint success cannot be more likely than either necessary event. On these marginal estimates its probability is at most `0.9`. For a more demanding decision, establish the dependence or obtain other sufficient bounds.

Return to the protection function. Success requires both events, so its probability is at most `0.81` under the stated model and estimates. This rules out a required minimum above `0.81`. For a minimum of `0.80`, the assessor needs to bound the remaining failures. If the probability that both events occur and the function still fails is at most `0.01`, the model gives a lower bound of `0.80` for success. With no such bound, the upper bound alone leaves that acceptance open. To claim equality with `0.81`, establish zero probability of failure with both conditions present. For a decision about the actual design, establish how well the estimates and the dependence assumption apply to its demand class, including uncertainty that could change the decision.

#### B.3:6.2 - Routed-away case: dashboard status

“The dashboard approves launch.” Which decision does it display? For example, `GD-17` records that release candidate R passed the gate. Apply A.21 and the release or permission rule. If the display identifies no decision, approval remains unresolved. Neither question calls for assurance.

#### B.3:6.3 - Episteme credibility with a compact result

An engineer wants to use model edition M’s prediction of response Y in a reversible design comparison. The validation compared predictions with observations over the required region. Its error bounds meet the comparison’s tolerance.

Return `supported-for-use` for this comparison within that region and validity window. Cite the claim, validation, A.2.4 first-use classification and direct support relation, A.10 provenance path and expiry condition. A correction to the validation reopens the dependent conclusion. Insufficient coverage or tolerance calls for a narrower or unresolved result. Release, safety and operation remain open. Here the engineer can inspect the inference through `basisRefs` without knowing who performed the validation.

To design the assessment for future comparisons, ask what the prediction must decide. For a strict ranking, a predicted advantage greater than the absolute error bound on the difference establishes its sign. A common offset cancels. For an absolute limit that offset can matter. Check whether the validation covers the quantity and range needed in each case (B.3.3 §3.4).

#### B.3:6.4 - Order-sensitive Method case

An assurance argument relies on a manufacturing sequence whose result can change when two steps are reversed. To establish what a specified order would achieve, recover the order, any applicable joins and the rule that gives their consequence. For a claim about an actual batch, an applicable final inspection may answer directly. To establish how the batch was produced, use A.15.1 to identify the relevant work, its order and its contribution. To establish which steps are constituents of one reusable Method, use B.1.5.

Use A.22 only if a separately selected organization contributes another needed premise; then identify its constituents, obtaining relations, applied constraints and use frame. The assurance result cites only the results and structure it relies on.

### B.3:6.5 - Bias annotation

| Risk | Countermeasure |
| --- | --- |
| Formal prestige | Ask what uncertainty or verification need the formalization closes. |
| One-number preference | Keep unlike characteristics separate unless an applicable model combines them. |
| Visible-authority bias | Resolve the claim and property established by the artifact. |
| Record completion bias | Add only fields the named use consumes. |
| Consequence inflation | Use domain rules; consequence alone creates no assurance claim. |

### B.3:7 - Conformance checklist

| ID | Requirement |
| --- | --- |
| `CC-B3-1` | Each assurance result identifies its target claim and use. Where independent assurance is required, the assessor can substantiate the choice of claim and grounds for the receiving decision (§4.1). For a joint decision, explain how the required conclusions apply together. An assessment design explains how the assessor selects the relevant distinctions and obtains sufficient grounds under its stated conditions. |
| `CC-B3-2` | The compact result contains target, use, basis, disposition, limits, and reopen condition; optional fields appear only when they change the conclusion or its replay. |
| `CC-B3-3` | Every characteristic has one bearer, property, scale and unit where applicable, interpretation, and basis. |
| `CC-B3-4` | Formality is not treated as monotone truth, empirical adequacy, or warrant. |
| `CC-B3-5` | Aggregation cites the domain model, dependencies, required assumptions, applicable units, calculation or ordered comparison, and any relevant rival; no default `min`, mean, penalty, or ordinal arithmetic is used. |
| `CC-B3-6` | Design and run results remain separate when their conditions or evidence differ. |
| `CC-B3-7` | Target fact, target claim, evidence use, assessment Work, input results, assurance result, witness, note, publication, and later reliance or decision remain recoverable separately. |
| `CC-B3-8` | A label, dashboard, card, provenance mark, attestation, or publication contributes only the property established through a cited relation. |
| `CC-B3-9` | Safety, rights, access, responsibility, contest, redress, status, permission, release, and controlled action remain with their patterns. |
| `CC-B3-10` | A causal-use premise cites the C.28 result. A Method premise cites its composition, selection or other result; add an A.22 structure only when independently selected organization changes the assurance question, with all four identity discriminators recoverable. |
| `CC-B3-11` | Work, performer, Method, bindings, witnesses, reusable notes, and an optional F.6 assignment check are added only for a replay, competence, independence, timing, contest, or redress need. Every Work follows the §4.5 A.13 then independent A.15.1 route. |
| `CC-B3-12` | A positive result states its reopen condition and any unsupported stronger use relevant to the receiving decision. |

### B.3:8 - Common anti-patterns and repairs

| Anti-pattern | Why it fails | Repair |
| --- | --- | --- |
| Universal weakest-link formula | `min` can be an upper bound for a conjunction and can ignore alternatives or dependence. | Use the dependency model and domain rule; otherwise report inputs separately. |
| Ordinal penalty subtraction | An ordinal label is subtracted from a probability or ratio quantity. | Use a calibrated mapping to the quantity when one exists, or keep the values separate. |
| Formality raises assurance | A more formal wrong model receives a better result. | State the inspectability gain and the uncertainty it closes; keep truth and empirical adequacy separate. |
| Same letter, different property | `R` names system reliability in one row and evidence quality in another. | Give each characteristic its bearer and definition. |
| Safety-case inflation | A warning, access value, or consequential display triggers a generic B.3 package. | Use the domain pattern; apply B.3 only to an assurance claim. |
| Evidence creates truth | New evidence is said to make the target fact obtain. | Revise the warrant or disposition unless the world-side facts changed. |
| Assessment-record collapse | A checklist, trace, witness, or note is treated as the assessment Work or result. | Identify each object separately and add only what the use consumes. |
| Design and run conflated | An assumption established for the design is silently treated as true of the installed system. | Identify the configuration and operating evidence needed to apply the design result. Use their joint implication for the installed system when those premises hold. |

### B.3:9 - Consequences

**Benefits**

- Assurance remains explicit without forcing one cross-domain score.
- A small local claim can stop with the compact result and its recoverable argument.
- Visible assumptions and dependency structure let the practitioner check whether a calculation applies.
- Domain safety, access, responsibility, status, and decision rules retain their meaning.
- Visible artifacts can contribute useful provenance or evidence without becoming authority.

**Trade-offs**

- B.3 supplies no convenient universal number. A project must use the domain model that gives its inputs meaning.
- Some assurance questions remain unresolved until a dependency model, calibrated mapping, or domain requirement is supplied.
- Reusable replay records can add cost; include them when the receiving use needs them.

### B.3:10 - Rationale

Assurance-case practice supports explicit claims, arguments, evidence, and maintenance. Reliability engineering supports calculations tied to dependency structure and assumptions. Neither supports one universal `F-G-R-CL` score across unlike subjects. B.3 therefore standardizes the boundaries and the minimum result while leaving characteristics and aggregation with the models that define them.

### B.3:10.1 - Decision-bearing SoTA account

| Practical question | Source | Contribution to B.3 | Applicability condition |
| --- | --- | --- | --- |
| What makes an assurance case inspectable? | [ISO/IEC/IEEE 15026-2:2022, edition 2](https://www.iso.org/standard/80625.html) specifies assurance-case structure and maintenance. The [GSN Community Standard v3](https://scsc.uk/gsn-standard) gives engineering-argument notation and guidance. | **Adopt** explicit claim, argument, evidence, context, defeater, and maintenance structure. **Adapt** it to the compact and replay paths. **Reject** document or diagram appearance as assurance, approval, or permission. Sections 4.1–4.2 apply this structure to the smallest result sufficient for the use. | Use the governing assurance-case edition and check that the compact result states the claim, argument, and evidence needed for the receiving use. |
| How may reliability-like inputs be combined? | NASA's [Fault Tree Handbook with Aerospace Applications, v1.1](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf), chapter 6, derives AND-event probability from conditional probability and uses a product only under independence. | **Adopt** dependency- and assumption-specific calculation. **Reject** universal `min` and any claim that it is always conservative. Section 4.4 and case 6.1 apply the dependency model before selecting arithmetic. | Use a dependence model warranted for the claim. A different validated domain model changes which calculation applies. |
| Can one trustworthiness tuple compare unlike AI or system properties? | [NIST AI Risk Management Framework 1.0](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936225) treats trustworthiness characteristics as context- and use-dependent and recognizes trade-offs and domain metrics. | **Adopt** named characteristics and use-specific thresholds. **Reject** same-letter cross-domain comparability and monotone formality. Section 4.3 keeps the bearer and scale explicit. | Keep numerical assessments of unlike properties separate unless a validated common measurement model supplies the bearers, scales, units, and interpretation needed for their comparison. |
| What can provenance and attestation establish? | [C2PA Technical Specification 2.4](https://spec.c2pa.org/specifications/specifications/2.4/index.html) distinguishes provenance validity from value judgments. [in-toto Attestation Framework 1.2](https://github.com/in-toto/attestation/releases/tag/v1.2.0) defines authenticated metadata about software artifacts. | **Adopt** subject, source, binding, and verification claims. **Reject** a valid credential, manifest, attestation, or display as automatic truth, safety, compliance, readiness, or release. Section 4.6 and case 6.2 distinguish the verified property from the later decision. | Check the property warranted by the applicable specification and whether the domain rule makes it sufficient for the named use. |

### B.3:11 - Relations

- **Builds on:** `C.2.1` for target and assurance-result epistemes; `A.2.4` for evidence-use classification; `A.10` and `G.6` for source-provenance paths and bounded reliance; `A.2.6` for ClaimScope; `C.16` and `C.16.Q` for characteristic and scale discipline; and the domain patterns for every input result.
- **Coordinates with:** `A.15.1` and `A.6.1` only when assessment Work and applications matter; `G.11` for currentness; `F.10` for status; `A.21` for gates; permission, commitment, release, access, responsibility, contest, redress, safety, and controlled-action patterns for their results; and `E.17`, `E.24.PUB`, and `C.29` for publication and representation.
- **Coordinates with:** `C.28` for causal-use results; `B.1.5`, `G.5` or the pattern for the relied-on Method fact; `A.22` only for an independently selected organization needed by the assurance argument.
- **Used by:** a pattern or project decision that consumes one assurance result. The consumer applies its decision, permission, gate, status, or work rule.

### B.3:11a - Quantum-like claims

Quantum-like wording does not require assurance by itself. If the wording only prevents a local representation mistake, keep the note with `C.26` and ordinary evidence. Apply B.3 only when an assurance claim about that quantum-like result and use is current. A comparative superiority claim must name the rival model, baseline, claimed mechanism, scope, evidence, and loss. Mathematical novelty or prestige supplies no assurance.

### B.3:11b - Mathematical-lens use

When a C.29 mathematical-lens result is an input to an assurance claim, cite the lens-result claim, its interpretation and limits, the evidence-use and provenance relations relied on, and the named assurance use. Mathematical elegance or a structure-preserving mapping does not raise assurance by itself. Measurement construction and comparability remain with C.16.

### B.3:End
