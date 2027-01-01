## SIE.11 - Trace Semantic Change and Revalidate Affected Uses

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** qualified results for the semantic-integration uses affected by a changed premise; an `AffectedSemanticUseRevalidationAccount@Change` assembles them when a receiving use needs a common account.

### SIE.11:1 - Problem Frame

**Use this when** a relied-on source definition, model commitment, identifier meaning, mapping premise, or interface interpretation changes and the integration's continued use needs a decision. A familiar warning sign is an unchanged API field that now answers a different question.

Start by comparing the earlier and later meaning at the receiving question. A compatible documentation move can finish with a reference repair. A changed meaning can require repair or renewed validation of the integration results that relied on it.

The object is the affected semantic reliance and its consequences for receiving uses. The gain is a justified continuation, repair, narrowed use, or scoped unresolved result. To assert that all uses remain unaffected, establish adequate coverage of the relevant uses and their reliance.

Use the applicable domain Method directly for a known operational change that does not alter a relied-on source or semantic premise. If one already identified use is the whole question, resolve it with the relevant domain Method and retain the source, currentness and result-specific grounds that the use needs. Use A.10 when the source-to-use account is still implicit or needs to be made replayable. A.10.1 is needed when affected uses must be discovered across a scope.

### SIE.11:2 - Problem

A source update can be treated as harmless because the schema still parses, or as universally disruptive because its version changed. Both responses miss which uses depend on the changed meaning. Some consumers use a definition that changed; others use a different proposition from the same source; still others are merely mentioned in nearby records.

Indiscriminate revalidation consumes work without settling those differences. An incomplete search can create the opposite error: one repaired mapping is reported as proof that the entire integration remains valid.

### SIE.11:3 - Forces

| Force | Tension |
| --- | --- |
| Selectivity | Only affected reliance needs reopening, while hidden consumers can remain dependent on changed meaning. |
| Continuity | Matching earlier results save work, while changed assumptions can invalidate them. |
| Coverage | A local answer can finish promptly, while a wider no-impact claim needs wider support. |
| Authority | An integrator can repair its mappings and interfaces, while source and receiving decisions retain their owners. |
| Evidence effort | Additional inquiry can change a decision, while unavailable or low-value information can consume the work needed for repair. |

### SIE.11:4 - Solution

*Which answer could change, for whom and since when? Can we still answer the same question? Which uses depend on this distinction? Where can we keep the earlier evidence?*

#### SIE.11:4.1 - Pattern-Use Unfolding

1. **Compare the relied-on meaning.** Identify what the receiving question depended on in the earlier source or premise and what the later content says. Include changed applicability, subject grain, interval, assumptions or limits where relevant. If the difference is unclear, hold a displayed value fixed and try accounting for it under each rule. Then hold the underlying events fixed and compare what the two rules would report (§5.2). A notice from the definition owner can establish the continued meaning and applicability of a specified clause when accepted for this use. If the available evidence still permits different answers, identify the unresolved premise.
2. **Finish a compatible repair when sufficient.** If the meaning and applicability remain adequate, retain the supported use. For a request to repair a reference or supply the new text, follow the reference under the intended reader’s access rules. Check the target edition and the permissions at each step. To establish working access, use evidence that this route serves the material under those permissions. A version or URL change alone does not require every downstream Method to run again.
3. **Find affected uses when their scope is unsettled.** Apply A.10.1 to discover which uses rely on the changed premise within the question's scope, using source-side and receiver-side evidence or an index that adequately covers both. Distinguish a material dependency from a mention. Retain coverage gaps that limit the intended conclusion.
4. **Select the integration result that the change can alter.** Use the domain returns below. Follow a further consumer when the changed premise could affect its result, required grounds, obligation to act or ability to use the result. A number can stay the same while the old justification fails. The physical proximity of files is not a dependency rule.
5. **Repair or revalidate that result.** Apply its defining Method to the changed premise. Reuse earlier evidence whose conditions still match. Return a supported continuation, repair, permitted narrower use, or scoped gap. Source truth, master identity, product release, and application decisions go to the owners of those decisions.
6. **Return the completed branch.** Give the receiver the result it needs, with the changed premise and remaining limits where those affect reliance. A completed direct result is sufficient for its own receiving question.
7. **Combine results when a receiver needs the wider answer.** State the covered uses, their relevant results, unresolved uses or discovery gaps, and the continuation that those results support. A broader no-impact conclusion requires the corresponding coverage; completed local branches cannot supply unexamined ones.

**When does the change apply?** Establish which definition governs each observation. One query may return earlier rows under one definition and later rows under another. Before comparing across the change, hold the receiving question fixed. Recover a common measure from each side where the evidence permits. If some records are missing, consider all assignments of meanings and values that fit together. Establish that at least one fits. A conclusion that holds throughout can survive even when no exact conversion is possible. Otherwise seek the distinction that changes it or qualify the comparison (§5.2).

**A correction can affect an entry that nobody edited.** When two records competed for the same place, changing one entry can free that place for the other. Follow each reassignment that could affect the answer. Include shared assumptions about coverage, timing and repeated entries. Recompute the result the recipient uses. A new pairing can become possible without changing a total, or a count for one group can lose its support even though the overall count stays the same. [SIE.5 §4.1.1](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) shows how to test this.

**What did we leave out?** Follow the earlier selection rule back to the population it examined. Could the changed premise have excluded a record, suppressed a warning or made a search appear complete? Use the retained inputs or recover the affected part of the source. If the old output is all that remains, establish [what it still rules out](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1347---reopen-changed-reliance-and-reconnect-the-result). Trace the correction through stored results and notices to decisions already made and those still open. Compare the arrival and access times for each version with the earlier decision time. For a claim about actual use, inspect the basis of that decision. For a correction now, check who can still revise the action and when the change could take effect.

A correction can also leave the result of a calculation intact and change who owes a response. Where the use depends on who may or must act, [check the party, the grounds and the choices still available](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain) before returning an unchanged answer for use.

Perform the checks the receiving use requires. For optional inquiry, use `C.11.DUA` to weigh what it could establish for the finding, decision or grounds for reliance against its cost, delay, downside and displaced work. If further inquiry would not justify that burden, state what remains unresolved and what the available evidence still supports.

#### SIE.11:4.2 - Domain Returns

| Changed reliance | Integration result to revisit |
| --- | --- |
| A concept, relation, or model constraint | SIE.3 model adequacy and any affected SIE.4 correspondence. |
| Identifier assignment, formation or resolution rule, entity grain or interval | Follow the changed premise to its direct users. Reassignment may affect one entry. A general rule may change the entries SIE.2 can resolve or the requests SIE.9 accepts and the SIE.10 tests for those requests. Reopen a SIE.5 identity disposition and its dependent uses when the changed premise supported that disposition. |
| Source-claim scope or interpretation | SIE.6 composition, conflict, or non-comparability result. |
| A transformation premise | SIE.7 mapping and its affected outputs. |
| Availability, permissions, freshness or service conditions | Revisit the test in SIE.1 if the intended use or promise changes. Check the affected SIE.8 realization or SIE.9 interface against the applicable test through SIE.10 even when the promise stands. |
| Receiving meaning or acceptance condition | SIE.1 receiving contract, affected semantic premises, SIE.9 interface and SIE.10 validation. |

This table locates the defining result; the dependency determines which returns are needed and their useful order.

#### SIE.11:4.3 - Record the Result

For a direct repair, use the result already needed by its consumer. For a common account, retain the following content at the scope the receiver needs:

| Account position | Receiving content |
| --- | --- |
| Change and reliance | Earlier relied-on meaning, later meaning, and the affected question. |
| Covered uses | Dependencies and the basis for the stated discovery scope. |
| Direct results | Completed repairs, revalidation, permitted continuation, or narrowed uses under their defining Methods. |
| Unresolved reach | Unexamined or inaccessible reliance, discovery gaps, and their effect on the conclusion. |
| Continued use | What the receiver can now rely on and which changed conditions would reopen it. |

The account summarizes its constituent results.

#### SIE.11:4.4 - What Changes in Practice

The maintainer can say which interface meaning changed, which mapping or identity result was revisited, and what can continue. A corrected local reference can finish immediately. A broader claim remains bounded by the uses discovered and assessed.

### SIE.11:5 - Archetypal Grounding

#### SIE.11:5.1 - Compatible Reference Repair

A publisher moves a vocabulary definition to a new documentation address. The integrator can compare both texts and the intended reader can open the new one. The definition, applicability, and access needed by the mapping remain compatible.

The integrator updates the reference used by that mapping. Its existing qualification still answers the unchanged question. That completes the reference-maintenance request.

Suppose the engineer cannot open the new definition, but an authoritative notice identifies the old and new editions and confirms that the definition and its scope are unchanged. The mapping may keep its qualification if that evidence meets its terms. To complete a working-link repair, check the target and working access under the intended reader’s permissions (§4.1, step 2). Return a gap in meaning or in reader access to the owner of the affected result.

#### SIE.11:5.2 - Changed Promise Horizon

A provider changes `availableToPromise` from the quantity it can offer for immediate dispatch after allowing for reservations to the quantity it can offer for dispatch on a future date. The provider can make either offer now. The API field and its numeric type stay the same. The semantic-integration maintainer compares the two meanings and inspects how the consumers use the quantity.

| Use | Reliance and result |
| --- | --- |
| Present-availability endpoint | Its mapping treated the quantity as answering “available now”. That premise changed. Repair the mapping and interface meaning, or withhold that answer until a qualified present-time source is supplied. SIE.10 checks the supported receiving result. |
| Future planning view | It can use the new quantity when it exposes the horizon and the receiving question agrees. Validate those conditions instead of assuming that every use must stop. |
| Descriptive product catalogue | Its definitions and product descriptions do not consume the changed quantity. Where that independence is established, retain its matching result. |
| A consumer with unavailable interpretation | The maintainer cannot determine how it uses the quantity. Return that scoped uncertainty; the other completed branches retain their own results. |

If the service owner needs an integration-wide continuation decision, the account combines those results and the remaining uncertainty. It does not state that all uses are unaffected. The provider controls its source definition; the integrator controls the supplied semantic interface; each application owner determines whether the qualified answer is adequate for its decision.

**Which date changed the answer?** In the [Shopify inventory reports](https://changelog.shopify.com/posts/inventory-reports-now-show-on-hand-quantity) covered by the change of 1 October 2026, earlier dates retain available quantity. Later dates, starting on the 1st, show quantity on hand. Take a constructed comparison for the same active item and location. The report shows 8 for 30 September and 10 for 1 October. Did the quantity available for sale rise?

Under [these inventory states](https://help.shopify.com/en/manual/inventory-and-locations/fundamentals/inventory-states), subtract the units committed or unavailable on 1 October from 10. Fewer than two such units means a rise, two a tie, more than two a fall. For the question about a rise it suffices to learn whether there were fewer than two. Test with one and with two. The same reported quantities require different answers (§4.1). Ask instead about physical stock. If the earlier 8 excluded three such units, stock fell from 11 to 10. If they excluded none, it rose from 8 to 10. The missing distinction has moved to the earlier date.

### SIE.11:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | The integration maintainer appears to authorize the application's decision. | Return the qualified integration result to the receiving decision owner. |
| Architecture | Every linked component is treated as an affected consumer. | Follow the changed proposition through dependencies that can alter results. |
| Ontology/Epistemology | An unchanged field name is read as unchanged meaning. | Compare the definition, applicability, and receiving interpretation. |
| Pragmatics | All validation restarts after every source version change. | Retain matching results and finish sufficient direct repairs. |
| Didactics | A list of completed checks looks like complete coverage. | State which uses the evidence covers and preserve unresolved reach. |

### SIE.11:7 - Conformance Checklist

- [ ] The compared change concerns a premise used by an identified receiving question.
- [ ] Compatible reference repair can complete without a wider account.
- [ ] Discovery, where needed, supports the stated scope and distinguishes dependencies from mentions.
- [ ] Each affected integration result uses its defining Method.
- [ ] Each earlier result reused for this conclusion is valid under the conditions of the use under review.
- [ ] Independently supported branches finish at their own scope.
- [ ] A common account has a receiving use and preserves unresolved coverage.
- [ ] A wider no-impact claim has support for the uses it covers.

### SIE.11:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Schema compatibility as semantic compatibility | Compare the question answered by the field, including its horizon and applicability. |
| Every reference occurrence requires revalidation | Establish whether the result relies on the changed proposition. |
| One repaired branch clears the whole integration | Bound the conclusion by discovered and assessed uses. |

### SIE.11:9 - Consequences

Supported uses can continue while affected branches receive focused repair. Dependency evidence becomes useful because it points to a changed receiving result. Local completion no longer waits for an unnecessary integration-wide account.

Finding hidden reliance and interpreting source changes can require domain and receiver participation. A wider assurance claim may remain unavailable while an actual consumer or later definition is inaccessible. The result preserves that limitation without erasing completed branches.

### SIE.11:10 - Architectural Rationale

The changed proposition, rather than the changed carrier, determines semantic impact. Use the relevant domain methods to resolve each affected result. Discovery identifies where those questions arise. Keeping those contributions distinct permits reuse, independent completion, and limits on wider conclusions.

### SIE.11:11 - SoTA-Echoing

Which uses must change when one premise changes? **Adopt** A.10 and A.10.1 for comparison and discovery. **Adapt** the [Shopify reporting change](https://changelog.shopify.com/posts/inventory-reports-now-show-on-hand-quantity) as a test of §4.1. Applying today’s definition to the whole history could reverse a trend (§5.2). This notice establishes the split for the affected reports. Inspect the actual coverage and any restatement before applying it to an export.

**Check selectively or rerun the suite?** In either case establish the receiving scope and update the tests for the use under the changed definition. In §4.1 steps 3–7 investigate dependence when that saves enough work or lets an independent use continue sooner. In §5.2 the catalogue can continue as soon as we establish its independence. Checking every identified use can cost less for a small suite or give better evidence when dependencies are hard to trace. Include the work of establishing independence in the comparison. Neither route clears an unidentified consumer. One known use can finish on its own grounds (§1).

**Adapt** [LOT4KG](https://lot.linkeddata.es/LOT4KG/), *Knowledge Graph Update*, in §§4.1–4.2. From an ontology or source change follow the affected mappings, graph content, constraints and validation. A graph update still leaves the applications’ reliance to establish. In other realizations follow the corresponding semantic dependencies. **Reject** a version change alone as evidence of failure and an unchanged carrier as evidence of continued fitness.

Reopen the choice in §4.1 when a missed use, a faulty dependence claim or a change in cost could reverse it. Each changed result still needs the evidence for its use.

### SIE.11:12 - Relations

- A.10.1 governs affected-use discovery when the scope of reliance needs to be found.
- SIE.2 supplies the source meaning, edition, authority, and access premises used in the comparison.
- SIE.3–SIE.9 supply the domain results located in §4.2; SIE.10 supplies validation for the affected receiving claim.
- SIE.12 supplies the module dependencies and material-change arrangements when participants depend on shared semantic modules.
- Use the relevant source, master-data, engineering and operating methods to revalidate affected results. Return an outstanding decision to the party authorized to make it for the use in question.

### SIE.11:End
