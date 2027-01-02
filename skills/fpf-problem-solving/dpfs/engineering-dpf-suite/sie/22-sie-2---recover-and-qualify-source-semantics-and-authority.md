## SIE.2 - Recover and Qualify Source Semantics and Authority

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `SourceSemanticInventory@Use` that records the load-bearing source assets, local meanings, schemes, editions and effectivity, identifiers, claims, owners and authority scope, provenance, access, currentness, gaps, and any question or result to return to the responsible owner for this integration use.

### SIE.2:1 - Problem Frame

**Use this when** a bounded integration use exists, yet endpoint meanings are being inferred from labels, column names, class names, diagrams, sample values, or undocumented organizational knowledge. The recognizable failure is a mapping that runs while joining different concepts, editions, grains, or authority scopes.

Identify the source-local semantic premises on which the receiving use depends. The first move is to select one load-bearing source asset and recover its scheme, edition or effectivity, meaning, owner, authority, provenance, and access conditions. The first result is an inventory that identifies the usable premises and what is missing.

Distinguish what a source says, what an integrator infers and what another owner must decide. Do not use SIE.2 to construct an ontology, establish a cross-source correspondence, decide identity, fuse claims, or judge receiving-use adequacy. If model adequacy for a required distinction remains unsettled, request `UseFitSemanticModel@Use` from `SIE.3` or another qualified direct provider. Adequate reuse can finish that question; a missing distinction may require extension or construction.

### SIE.2:2 - Problem

Source inventories often list files and endpoints but omit the meanings that make their values usable. A table called `feature`, an API field called `available`, and an identifier called `partNumber` appear self-describing. Their meanings may depend on an edition, profile, configuration, interval, issuer, lifecycle state, organizational rule, or local extension.

When those dependencies are hidden, later workers can neither justify a correspondence nor trace a failure. A changed source looks like a schema defect even when the meaning changed; an access right is mistaken for authority; and a provenance record is mistaken for truth.

### SIE.2:3 - Forces

| Force | Tension |
| --- | --- |
| Selectivity | Reading every source is infeasible, while skipping one load-bearing definition can invalidate the package. |
| Formal and operative meaning | Standards and schemas provide inspectable definitions, while actual profiles, extensions, and Work can narrow or alter use. |
| Edition and effectivity | A stable name aids reuse, while its meaning or applicability can change across revisions, profiles, configurations, and intervals. |
| Authority | Publishers and stewards define bounded schemes or values, while the receiver may need a decision outside their scope. |
| Access | A source may be meaningful but unavailable, restricted, delayed, or legally unusable for the proposed integration. |
| Adequacy | Existing models reduce construction work, while forcing an inadequate model hides a semantic gap. |

### SIE.2:4 - Solution

Recover source semantics at the smallest grain that can change the receiving answer. Take a value the recipient needs. Follow it back from the file or screen to the rule for making that entry and to the object, event or other subject it describes. For example, does a part number on an order tell us which unit was fitted? Use SIE.Reference §1 to distinguish the term, concept, type, relation, schema, model, claim, data item, carrier, identifier and referent as needed. Qualify each relied-on premise by source identity, edition/effectivity, authority scope, provenance, access, currentness, and known gaps.

#### SIE.2:4.1 - Pattern-Use Unfolding

1. **Take the source cut from the use contract.** Include the sources due under the contract. Add others where they can affect an answer, its grounds, a test, a permitted loss or a decision to stop.
2. **Identify the source asset and carrier.** Record publisher or owning System, title or endpoint, profile/module, version or edition, publication and effectivity, retrieval location, and carrier kind. Keep the asset distinct from the concepts and claims it carries.
3. **Recover the local scheme and scope.** State the domain, population, lifecycle state, configuration, jurisdiction, or Work context in which the source definitions apply.
4. **Recover exact meanings.** For every load-bearing endpoint, record the designation, definition or operative rule, type/relation role, units or codes, and unresolved ambiguity. Where meanings compete, vary the object or event under the two proposed rules. They may give different entries, as for stock already reserved for another order, or support different inferences from the same entry. Compare the predictions with the operative definition and, for claims about practice, with observations of how such entries were made. Use source-local language before normalizing it.
5. **Resolve an identifier for this use.** Identify the entry, the kind and grain of entity it can designate, and the restrictions on its use. For an issued identifier, recover the applicable assignment, its authority and its interval. For a designation resolved by a rule, establish that rule and the context in which it picks out an entity. If the sources form or resolve entries differently for this use, compare their [languages of designations](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/16-e-5-2-l---languages-expressions-and-interpretation.md). When the rules agree, use that agreement and examine the particular bindings. State what remains unknown.
6. **Separate claims, data, and provenance.** Record which claim a data item represents, its scope and time, how it was derived, who or what supplied it, and which uncertainty or status accompanies it. Trace how the source obtained the entry, including defaults and corrections. Try producing the same entry under another permitted history, including one in which the supposed event never happened. Establish what the source would record, revise or omit under the rules then in force. To infer that the event occurred, check the reliability of that process for this use. Before inferring absence from a missing entry, check whether every qualifying event would have appeared in the material examined (§11).
7. **Recover authority and access.** Identify who sets the source conventions, who can issue or reassign an identifier, who decides authoritative values and who may approve extensions, grant access or authorize receiving use. Mark unsupported assumptions.
8. **Assess currentness and use adequacy.** Compare the source premise with the contract. State whether it is adequate, adequate only under conditions, unresolved, obsolete for this use, inaccessible, or missing.
9. **Locate the gap.** If the model cannot express a required distinction, request `UseFitSemanticModel@Use`. If the model allows the distinction but the source leaves the fact unknown, identify the observation or record that would settle it and who can obtain it.
10. **Record dependencies and next results.** Identify the exact definitions, editions, authority facts, and gaps consumed by `SIE.4`–`SIE.10`, plus observations that reopen this inventory.

#### SIE.2:4.2 - Record the Result

| Inventory position | Required content |
| --- | --- |
| source identity | owning/publishing System, asset or endpoint, profile/module, carrier, location |
| edition and applicability | version/edition, publication, effectivity/configuration/interval, local extension status |
| local semantic endpoints | designation, definition or operative rule, type/relation role, scope, a discriminating example or counterexample where ambiguity matters, units/codes |
| identifiers | entry and applicable syntax, resolution rule and context or assignment and its authority, use restrictions, entity grain, relevant interval and supported or unresolved referent |
| claims and data | source claim, represented data item, scope/time, uncertainty/status, derivation and provenance |
| authority and access | meaning, identifier, value, extension, access, and receiving-use authority scopes |
| qualification | adequate, conditional, unresolved, obsolete, inaccessible, missing, or model-gap return with reason |
| dependency and reopen | consuming package rows, known gaps, next result, and source/edition/meaning changes that reopen |

#### SIE.2:4.3 - What Changes in Practice

Mappings are grounded in the recovered source meanings. A later correspondence or transformation can point to exact source-local endpoints and editions, and a failure can return to the owner of the missing meaning, authority, access, or model. An inventory row can be useful even when its disposition is unresolved or inaccessible.

### SIE.2:5 - Archetypal Grounding - AP242 and QIF Source Cut

For the AP242/QIF query in `SIE.1`, the team inventories only source premises that can change the configuration-bound answer.

| Source row | Qualification for the constructed use |
| --- | --- |
| AP242:2025 edition 4 | Product-definition, configuration/change, and effectivity source for the case. Record the official publication identity and current stage 90.92, “to be revised”. The published edition supplies the model definitions. The project’s configuration decision or its governing rule establishes which released configuration applies to this query. |
| local AP242 exchange/profile | Record the exact application protocol/profile, implementation conventions, export version, local extensions, identifiers, and configuration/effectivity fields supplied. The standard title alone does not establish those facts. |
| QIF source | Record the applicable ISO 23952:2020 carrier/profile, plan, characteristic, and result meanings, identifiers, measurement context, status, and local quality authority. A QIF result identifier does not establish AP242 feature identity. |
| local source records | Record export or API occurrence, timestamps, derivation, access, issuer, local configuration or inspection status, and gaps. A reachable file is not automatically current or authorized for review. |

The inventory marks an unresolved local AP242 extension used by one feature class. Because its meaning can change the correspondence, the package stops that row and returns to the extension owner. Continue with rows whose interpretation and permitted use are independent of the missing definition. If neither AP242 nor QIF can express a required tolerance-state distinction, the inventory requests a qualified `UseFitSemanticModel@Use`; establishing the actual tolerance state also requires evidence about the feature.

### SIE.2:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | Custody or access is mistaken for semantic or value authority. | Record each authority scope and the evidence for it separately. |
| Architecture | The inventory mirrors the integration platform rather than governed sources. | Identify source assets and meanings independently of the selected realization. |
| Ontology/Epistemology | Term, concept, type, relation, identifier, claim, data, and referent collapse into one “field”. | Trace the value to its definition and the event or object it describes (§4.1). Keep the results distinct in the inventory and preserve unresolved senses. |
| Pragmatics | Exhaustive documentation delays the use without changing it. | Keep required sources and the premises needed together to support the answer, its use, the loss assessment, tests and stopping decisions (§4.1). |
| Didactics | A standards citation is read as proof that the local export conforms or is current. | Record the local profile, occurrence, evidence, extension, and effectivity separately. |

### SIE.2:7 - Conformance Checklist

- [ ] Each included source serves a named contract term or contributes to the grounds for meeting it.
- [ ] Source asset, carrier, local scheme, semantic endpoint, identifier, claim, data item, and referent remain distinguishable.
- [ ] Edition, profile/module, effectivity/configuration/interval, and local extensions are explicit where load-bearing.
- [ ] Definitions or operative rules include scope and at least one discriminating example or counterexample where ambiguity matters.
- [ ] The source entry, entity grain, relevant interval, restrictions and grounds for resolving it are explicit. For an issued identifier these include the applicable assignment and its authority.
- [ ] Claims retain provenance, scope, time, status, and uncertainty without treating provenance as truth.
- [ ] Meaning, identifier, authoritative-value, extension, access, and receiving-use authorities remain separate.
- [ ] Every row has an adequate, conditional, unresolved, obsolete, inaccessible, missing, or model-gap disposition.
- [ ] Consuming rows and reopen conditions are recoverable.

### SIE.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Data dictionary by column name | Add the source-local definition, scope, edition, units or codes and authority. Where competing meanings matter, show a case in which they would yield different entries or different readings of the same entry (§4.1). |
| Standards title as implementation evidence | Inspect the local profile, export, extension, occurrence, and conformance evidence. |
| “Same ID format means same object.” | Recover each entry’s resolution rule and context or assignment and issuer, and state the supported entity, grain and interval. Use `SIE.5` for cross-source identity. |
| Provenance equals truth | Keep derivation and source authority separate from domain truth and receiving acceptance. |
| Read every source | Start from the contract and add premises needed for the agreed result or its use. |
| Patch a model gap in code | Return the missing semantic-model result before relying on the rule. |

### SIE.2:9 - Consequences

Mappings become reviewable against exact endpoints, and source changes can be traced to the rows that relied on them. Authority, access, and model gaps appear before implementation. The same inventory can support several direct pattern entries while each use retains its own qualification.

The cost is source-local reading and coordination with publishers, stewards, domain specialists, and access owners. Some attractive automation must wait because the source meaning or applicability is unresolved.

### SIE.2:10 - Rationale

For each source, trace the assertion back to the local rule and the subject it describes. Two entries can look alike while different rules govern what they establish. A qualified inventory can settle that question. To use the sources together, check whether their assertions concern the same object and conditions, overlapping populations, different states, or different relations needed together. For each mapping used, establish what the sources permit the recipient to infer. When commissioned to design the integration, also select how the mapping, an additional observation or bounded separate uses will make the result dependable under allowed changes. Keep local sources and their authority identifiable.

### SIE.2:11 - SoTA-Echoing

The best-known line combines terminology work, metadata-registry discipline, provenance, and source-local meaning recovery. The serious default is schema inspection plus organizational folklore. Its defect is not informality alone; it leaves no stable relation among the source claim, edition, authority, and mapping premise. SIE.2 adapts the line into a use-qualified manifest with an explicit inadequate-model return.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| FPF `F.0.1` and `F.0.2` | adopt | Recover each claim in its source with F.0.1. When the integration depends on what several claims mean together, use F.0.2 to construct or assess the needed relation and its consequences for the receiving use. A qualified inventory can complete a request for source meanings and limits. A mapping design calls for grounds that it will support the intended use. To claim implementation or actual performance, establish the relevant facts under the conditions of that claim. |
| [ISO 704:2022](https://www.iso.org/standard/79077.html) | adapt | Distinguish objects, concepts, definitions and designations with ISO 704. Use the receiving contract to decide which distinctions the integration must preserve. |
| [ISO/IEC 11179-3:2023](https://www.iso.org/standard/78915.html) and its [item-mapping amendment](https://www.iso.org/standard/89914.html?browse=tc) | adapt | Contribute registry-item identity, versions, definitions, and mapping metadata; no automatic cross-source identity or fitness follows. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | adapt | Distinguishes entities, activities, agents, derivation, revision, invalidation, attribution, and primary source; provenance establishes neither truth nor permission. |
| schema-only discovery | reject as sufficient | Structure and samples can locate questions but cannot replace source-local meaning, edition, authority, and applicability. |

**Can we rely on an existing register?** Reuse its definitions and provenance when they explain how entries were made for this period. To infer absence, follow one more link. Would a qualifying event necessarily have appeared in this extract? If every such event triggers a report, reconciling the extract with an independent complete register of those reports can save a return to individual events. If a correction can disappear from the extract, compare [the source and the receiving view](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite) before drawing that conclusion.

Reopen when a source change alters a relied-on meaning, scheme, edition, effectivity, authority, access condition, or provenance chain, or when repeated cases show that an inventory position cannot support the downstream decision.

### SIE.2:12 - Relations

- `SIE.1` supplies the receiving use, source cut, answer claims, preserved distinctions, and stop conditions.
- `SIE.3` qualifies an available model for the named use or develops a missing distinction. Request that result when the recovered source model leaves the integration's model question unsettled.
- `SIE.4`, `SIE.5`, and `SIE.6` consume exact endpoint meanings, source claims, identifiers, editions, and authority limits.
- `SIE.7`–`SIE.10` consume the manifest, provenance, currentness, and gap dispositions relevant to implementation and validation.
- Domain sources, MDM, access owners, Systems Engineering, Data Engineering, and applications retain their respective meanings, values, permissions, operational results, and decisions.

### SIE.2:End
