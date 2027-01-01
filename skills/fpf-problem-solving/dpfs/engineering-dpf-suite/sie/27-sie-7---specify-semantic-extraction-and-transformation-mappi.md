## SIE.7 - Specify Semantic Extraction and Transformation Mappings

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** an `ExecutableSemanticMappingSpecification@Use` that states source and target schemes, accepted correspondence premises and any relied-on identity or claim-composition premises, extraction and transformation rules, selection and cardinality, units and codes, conditions, defaults, errors, information loss, trace, tests and any examples needed to distinguish expected responses.

### SIE.7:1 - Problem Frame

**Use this when** accepted semantic correspondences must become repeatable extraction or transformation behavior, or existing code contains joins, conversions, defaults, and exclusions that cannot be traced to their semantic premises. The recognizable failure is a pipeline that runs successfully while changing meanings, merging unresolved identities, dropping conflicts, or inventing values through defaults.

For the named use, specify the executable semantic rules independently of the pipeline that may run them. First bind each output claim to accepted input senses and any relation, identity or composition results it relies on. The specification must be precise enough to implement and test without reopening its semantic choices in code.

Data Engineering or another implementer receives the mapping specification, and validation can trace its rules to their premises. Do not use SIE.7 to choose virtual versus materialized realization, build or operate the pipeline, or authorize access. A correspondence set is an input, not executable behavior; a running transform is evidence, not the specification itself.

### SIE.7:2 - Problem

Mapping logic is often dispersed across SQL, ETL configuration, model transformations, lookup tables, API adapters, and undocumented operator knowledge. The same “mapping” word then refers to a semantic relation, an extraction query, a unit conversion, a data movement, and the Work that ran it.

When these objects collapse, semantic review happens after implementation and cannot identify what was intended. Defaults conceal missing inputs, many-to-one mappings drop distinctions, identifiers are normalized without issuer context, and error rows vanish. A code diff reveals mechanics but not the receiving-use claim it is allowed to produce.

### SIE.7:3 - Forces

| Force | Tension |
| --- | --- |
| Executability | Rules must be precise enough to run, while binding them to one technology can hide their semantic intent. |
| Completeness | Every output branch needs behavior, while invented defaults make an incomplete rule appear total. |
| Performance | Efficient joins and precomputation matter, while optimization must preserve semantic premises and trace. |
| Cardinality | Source and target structures differ, while one-to-many and many-to-one choices can create loss or duplication. |
| Error handling | Operational systems prefer a value or null, while semantic failure needs distinct unresolved, incompatible, stale, and source-error branches. |
| Change | Stable rule identifiers aid maintenance, while source editions and accepted correspondences can invalidate a rule. |

### SIE.7:4 - Solution

*Start with what the receiver counts as one result. Follow the records that could support it through each join or split. Compare the results, their multiplicity and the evidence that survives with what the receiver needs (§4.1, steps 5–9).*

Specify semantic mapping rules separately from their implementation. Bind every rule to a receiving-use contract, the source and target schemes, accepted correspondence premises, and any identity or claim-composition premise on which that rule depends. Make selection, cardinality, conversions, defaults, errors, loss, trace, and tests explicit. Require implementations to preserve these behaviors or return a named discrepancy.

#### SIE.7:4.1 - Pattern-Use Unfolding

1. **Name the output claim and receiver.** State the target field or proposition, its meaning, grain, interval/effectivity, and any action it supports.
2. **Bind source and target schemes.** Reference the `SIE.2` source rows and target interface/model definitions, editions, profiles, units, codes, identifiers, and access assumptions.
3. **Bind semantic premises.** Identify the accepted `SIE.4` rows that warrant a positive mapping and any `SIE.5` identity or `SIE.6` composition or conflict results it needs. An unresolved premise stops the dependent assertion. Use the reported dispositions to specify the response. [Can the requested conclusion still hold across all the admissible matches?](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together)
4. **Specify selection and extraction.** State source records, predicates, joins, windows, configuration/effectivity filters, ordering, and behavior for missing or duplicate inputs. For a negative answer, specify how the rule distinguishes no event from no visible record. What must the source cover? Which [corrections](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite) must the extraction still find if it filters on an earlier event date?
5. **Specify transformation.** Start with an allowed input. From the source definitions and the receiving rule, derive what to return or why to withhold a value independently of any particular implementation. For a design, you can construct an input that meets the source rules. A small case worked by hand can help you start. Check actual data only through permitted access. Trace each split, aggregation, conversion, normalization and lookup back to the source and target rules that warrant it. Vary the entries and state which operation applies in each case, including when to withhold the value. Specify the direction, inputs and derivation so another implementer can reproduce it. Name the authority for any conversion or code table.
6. **Specify cardinality and identity preservation.** State one-to-one, one-to-many, many-to-one, or conditional behavior. Keep source identifiers and disposition references when rows combine or split.

   **What counts once?** Start with what counts as one result for the receiver. For an admissible input, form the combinations allowed by identity, role and time together. Where the links remain uncertain, derive the result separately for each way the records can fit. Pooling possible joins can count mutually exclusive links together. Several combinations may justify one result, describe separate results or leave the match open. Vary allowed omissions, repeats and overlaps. Which required result would be lost or counted twice? If several paths supply evidence for one occurrence, preserve each required source link even when the occurrence counts once. To obtain the exact count by counting the returned occurrences, establish that each occurrence in scope contributes once and only those in scope contribute. If some identities remain open, can you [establish the same total across all admissible correspondences](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together)? That can settle a request for a number while leaving a request to name the occurrences open. [What would joining every matching row count?](27-sie-7---specify-semantic-extraction-and-transformation-mappi.md#sie75---archetypal-grounding---ap242qif-mapping-rules)
7. **Specify defaults and errors.** Distinguish absent, unknown, not applicable, inaccessible, stale, incompatible, unresolved, source failure, and actual zero or empty value. When several failures coincide, preserve every distinction needed to act, repair or establish the result. If one failure prevents a check, leave that check open. Permit a default only when the contract and semantic warrant state its meaning and loss.
8. **State information loss and forbidden reuse.** Try making two allowed inputs produce the same output. Vary a value within the rounding interval, change its provenance or add a conflicting entry. Hold fixed what else the recipient can use in time. If the common output leaves the recipient unable to establish the required answer or its grounds, restore the distinction by a permitted route or limit the use (SIE.1 §4.1). If one workable action will do, try one instruction across all cases that still look alike. For a promised choice, can the recipient still take any of the offered options when the choice is due, starting from the same preparation? If the reply falls short, [test a different reply](29-sie-9---connect-a-receiving-use-through-a-semantic-interface.md#sie941---pattern-use-unfolding) or limit the use. A reply may have to supply a document even if it tells the recipient nothing new. What did the parties agree to supply, in what form and by when? State what was dropped or coarsened and where that loss is accepted.
9. **Specify trace and expected behaviour.** Identify each rule and how to trace its input to its output. State the expected response where different inputs or source conditions could change a promised use. Use a discriminating example, boundary or error case when it makes the required behaviour testable.
10. **Define implementation conformance and reopen.** State observable behavior an implementation must match and source, premise, contract, or target changes that invalidate the rule.

#### SIE.7:4.2 - Record the Result

| Mapping position | Required content |
| --- | --- |
| rule and use | stable rule identifier, receiver, output claim, grain, interval/effectivity |
| schemes | source/target assets, models/schemas, editions/profiles, fields/types/relations, units/codes |
| semantic inputs | correspondence dispositions, conditions for an accepted mapping, required identity and composition or conflict results |
| extraction | selection, joins, filters, windows, effectivity, duplicates, missing-input behavior |
| transformation | direction, construction/decomposition/aggregation, conversions, lookups, derivation |
| cardinality and identifiers | source-target multiplicity, split/merge behavior, source-ID and premise preservation |
| defaults and errors | distinguished states, permitted default and meaning, coexisting failures, blocked checks, quarantine or stop |
| loss and trace | accepted/forbidden loss, provenance, rule and premise references, input-output trace |
| examples and conformance | observable input-to-output behaviour over the promised branches, discriminating cases where needed, reopen conditions |

#### SIE.7:4.3 - What Changes in Practice

Semantic rules and their premises become independently reviewable. Data Engineering can optimize or replace an implementation while preserving the mapping behavior, and a failed output can be traced to a source premise, rule, implementation discrepancy, or receiving-use change.

### SIE.7:5 - Archetypal Grounding - AP242/QIF Mapping Rules

The AP242/QIF package needs a row set for the configuration-bound inspection query. Its specification includes these constructed rules:

| Rule | Semantic and executable behavior |
| --- | --- |
| `MAP-SIE-APQ-01` | Select the released AP242 product-definition revision/configuration supplied by Systems Engineering and filter features by effectivity `E`. Do not select “latest” as a substitute. |
| `MAP-SIE-APQ-02` | For each accepted `SIE.4` plan-characteristic-concerns-feature row, join exact source identifiers only under the referenced `SIE.5` feature disposition. Preserve AP242 and QIF IDs and issuers. |
| `MAP-SIE-APQ-03` | Compose AP242 definition/effectivity and QIF plan/result claims through the referenced `SIE.6` result. Emit compatible qualified claims, explicit contradiction, non-comparability, or unresolved branches; never overwrite. |
| `MAP-SIE-APQ-04` | Convert units only through the contract-approved code/unit table and retain original value, unit, conversion rule, precision, and loss. An unknown unit stops that result row. |
| `MAP-SIE-APQ-05` | Report the applicable reasons together (SIE.9:5). When both objects are identified, distinguish an incomplete plan excerpt leaving assignment unknown from a governing plan establishing no assignment at this revision and effectivity. |

Suppose two distinct observations concern one characteristic and two plan excerpts each confirm the same assignment. Joining each observation to each excerpt produces four rows. The receiver asks for observations. On evidence of the two observation identities and full coverage, return two observations and preserve both plan references for each. Counting the rows would count supporting combinations. Counting distinct values could lose an observation when both readings agree. For a question about the number of characteristics the same evidence gives one ([§4.1, step 6](27-sie-7---specify-semantic-extraction-and-transformation-mappi.md#sie741---pattern-use-unfolding)).

Positive examples cover one known configuration/feature/characteristic/result chain. Boundary cases cover one-to-many characteristics and repeated results. Negative cases cover an obsolete revision, incompatible feature, unresolved identity, unknown unit, contradictory result status, and absent QIF plan. A SQL view, R2RML mapping, QVT transformation, or application code may implement the rules. None changes the specification without reopening the affected rule.

### SIE.7:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | Mapping code silently decides source priority, identity, or authoritative value. | Require references to accepted premises and the direct authority for conversions or defaults. |
| Architecture | A tool's expressiveness defines the semantic rule. | State implementation-independent behavior and return an implementation gap when the tool cannot preserve it. |
| Ontology/Epistemology | Correspondence truth, transformation rule, performed transformation, and output claim collapse. | Keep the rule and its evidence separate from execution occurrences and resulting claims. |
| Pragmatics | The specification reproduces every implementation detail. | Include only behavior needed to preserve semantics, errors, trace, and conformance. |
| Didactics | Examples are copied as the complete rule. | State the rule for the allowed inputs. Derive the expected response independently of the implementation. Use an example as a test only for the behaviour it distinguishes. |

### SIE.7:7 - Conformance Checklist

- [ ] Every rule names a receiving output claim and use.
- [ ] The specification identifies the source and target schemes, editions/profiles, meanings, units, codes, and identifiers used by each rule.
- [ ] Accepted correspondence premises and any relied-on identity or composition premises are referenced rather than re-decided in code.
- [ ] Selection, joins, filters, windows, effectivity, duplicates, and missing inputs are explicit.
- [ ] Transformations, conversions, external lookups, and their authority are explicit.
- [ ] Cardinality, split/merge behavior, and source-identifier preservation are specified.
- [ ] Absent, unknown, not applicable, inaccessible, stale, incompatible, unresolved, source failure, zero, and empty values remain distinguishable where relevant.
- [ ] Defaults have a semantic warrant, accepted loss, and test.
- [ ] Information loss, forbidden reuse, provenance, and input-output trace are inspectable.
- [ ] The specification defines observable conformance for the promised branches, including interacting errors, boundaries or changes where they affect a receiving use.
- [ ] The specification claims no running pipeline, service level, or receiving-use validation.

### SIE.7:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| SQL execution treated as semantic justification | Recover the semantic rule, premises, loss, errors, and tests; check the SQL implementation against them. |
| Crosswalk equals transformation | Add selection, direction, cardinality, conversions, defaults, errors, trace and observable results over the allowed inputs. |
| Null for every failure | Define distinct semantic and operational states and their receiver behavior. |
| Latest record wins | Use the direct configuration/effectivity or justified interval rule. |
| Replace the source entries with a normalized identifier and lose their meaning | Keep the original entries and how they were resolved. Preserve the context for a rule and the issuer for an assignment. Reference the identity disposition. |
| Hidden unit conversion | Record source/target units, authority, precision, loss, and counterexample tests. |

### SIE.7:9 - Consequences

Implementers receive a bounded contract that can survive technology change, and reviewers can distinguish a semantic defect from an implementation defect. Before adopting a faster implementation, check that over the required inputs it still yields the promised answers, distinguishes missing or conflicting evidence as agreed and preserves the links from each claim to the rules and inputs the recipient is entitled to inspect (§4.1, steps 6–9). In §5, joining faster but counting four observations instead of two fails that test.

The cost is specifying the rules and any cases needed to test them before or alongside coding. Some tools cannot represent the required branches or trace and must be wrapped, changed, or rejected for this use.

### SIE.7:10 - Rationale

A semantic correspondence states a relation; an executable mapping states how source occurrences produce target claims under conditions. Making that extra structure explicit gives the implementer a specification of the selected meaning and grounds for returning a gap. The undertaking determines who may choose or change that meaning.

### SIE.7:11 - SoTA-Echoing

The best-known line combines declarative mapping languages, model transformation, traceability, and representation-preservation checks. The serious default is code-first ETL that leaves semantic premises and loss implicit. SIE.7 makes the receiving-use mapping contract independently recoverable, including its negative states. Code and its documentation can carry that contract. Derive the acceptable results and losses from the source meanings and agreed use (§4.1, steps 5–9). Compare the code’s behaviour with that derivation. Include missing and conflicting inputs.

**Where should we remove duplicates?** If an occurrence has a reliable key, grouping by that key before a join can reduce repeated work. Before replacing the rows by one, check what the join will need from each row. Try changing which values occur together while keeping the proposed summary fixed. If the join would select a different required result or lose evidence the receiver needs, keep those combinations or compute the affected part of the join first. Keep the evidence the receiver may need from each row. If one key covers assertions with different effects, apply the source rules for those assertions first ([EPCIS error declarations](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite)). Reopen the grouping rule when the source changes what the key identifies.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| Current FPF `A.6.3.RT` | adopt | Governs preservation through representation transition; it does not specify this domain mapping. |
| [R2RML](https://www.w3.org/TR/r2rml/) | adapt | Demonstrates declarative relational-to-RDF mapping structures; RDF and relational sources are optional technology families. |
| [OMG QVT 1.3](https://www.omg.org/spec/QVT/) | adapt | Contributes model-query/view/transformation and trace forms; MOF/QVT is not mandatory. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | adapt | Supports derivation and activity/agent/entity trace; provenance does not prove semantic preservation. |
| code-first ETL with implicit semantic premises | reject as sufficient | Execution must be checked against an independently recoverable rule, loss, and branch contract. |

Reopen when an input or target scheme changes, a correspondence/identity/composition premise changes, a counterexample defeats the rule, the receiver changes accepted loss, or implementations cannot produce the required claims, error responses or evidence under the agreed conditions.

### SIE.7:12 - Relations

- `SIE.1` supplies the output claims, accepted loss, service conditions, tests, and stop.
- `SIE.2` supplies source and target semantics, editions, identifiers, units/codes, provenance, and gaps.
- `SIE.4` supplies accepted correspondence premises; `SIE.5` and `SIE.6` supply identity and composition results when a rule relies on them.
- `SIE.8` consumes rule behavior and implementation conditions to compare realization alternatives.
- `SIE.9` determines which outputs and error branches each recipient needs and may receive. Keep the distinctions needed to trace the rules even when several branches share a reply.
- `SIE.10` tests both specification semantics and implementation conformance. Data Engineering supplies methods for pipeline construction, operation, observability, reliability and recovery. Use the actual service arrangement to identify the responsible providers.

### SIE.7:End
