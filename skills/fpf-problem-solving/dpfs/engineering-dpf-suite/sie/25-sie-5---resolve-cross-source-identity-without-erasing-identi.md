## SIE.5 - Resolve Cross-Source Identity without Erasing Identifier Authority

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `CrossSourceIdentityDisposition@Use` that states, for each load-bearing endpoint pair or set, what counts as the same entity for the decision and any interval on which that judgement depends, identity-related disposition, the source entries, the rules and contexts or assignments and issuers that resolve them, evidence, authority boundary, unresolved cases, and the exact mappings, claim compositions, interfaces, and tests that may consume it.

### SIE.5:1 - Problem Frame

**Use this when** an integration needs to decide whether records or identifiers from different sources concern the same entity, a part, a version, a variant, an alternate description, a family, or different or unresolved entities. The recognizable failure is a join, merged key, or `sameAs` assertion that makes identifiers appear unified while erasing their issuers, grains, intervals, and authority.

For one bounded cross-source identity question, establish what must remain the same for the named use. If time or effectivity can change the attribution, identify the relevant interval. The first result is a disposition that downstream work can inspect and challenge without replacing source identifiers or master-data authority.

The payoff is that the integration can join only warranted cases, identify which branches remain unresolved, and preserve source trace. Do not use SIE.5 to create identifiers, choose enterprise master identity or survivorship, decide authoritative values, or prove a source claim true. Those decisions remain with identifier owners, MDM, or the direct domain authority.

### SIE.5:2 - Problem

The same real-world item can carry manufacturer, supplier, enterprise, lot, serial, package, event, and temporary process identifiers. Conversely, the same character string can be reused by different issuers or at different times. Version, configuration, part-whole, and alternate-description relations can be mistaken for identity because they support some joins.

If an integration collapses those distinctions, the merged record no longer shows which source made each claim, the identifier it used, or the time and issuer rules that qualify that use. Contradictory events appear to concern one thing without evidence, and a master key silently becomes a domain decision.

### SIE.5:3 - Forces

| Force | Tension |
| --- | --- |
| Joinability | A common key makes computation easy, while premature merging can create false identity and irreversible provenance loss. |
| Grain | Receivers want one “item”, while wafer, die, device, package, lot, feature, version, and event answer different questions. |
| Time and effectivity | Identity may be stable across one interval, while reuse, replacement, split, merge, and revision change the warranted claim. |
| Authority | Identifier issuers and master-data stewards govern different schemes and decisions; crosswalk custody transfers neither authority. |
| Incomplete evidence | A bounded decision is needed, while some pairs must remain unresolved without blocking independent rows. |
| Reuse | A disposition can help several mappings, while its grain, interval, and use boundary prevent blanket equivalence. |

### SIE.5:4 - Solution

*Start with the finding or action that depends on the match. Follow each entry to the assignment or rule that identifies its subject at the relevant time. Change a doubtful match and follow the changes it forces in other entries. Keep what still holds across the possible accounts (§4.1.1).*

Decide what the source entries designate at the grain required by the receiving use. Establish the interval when the attribution depends on time. Preserve every source identifier and the applicable context or assignment, including its issuer when it was issued. Compare the entity criteria, relation evidence, version/effectivity, and authoritative decisions that matter. Return same, different, part, version, variant, alternate-description, family, or unresolved only at the precision supported. A useful link can hold between different things.

#### SIE.5:4.1 - Pattern-Use Unfolding

1. **Name the receiving identity question.** State which mapping, claim composition, query, or decision needs an identity premise and what a wrong merge or split would change.
2. **Set the identity criterion for the receiving use.** Try replacing the unit at the same location, or repeating the operation on the same unit. Check which change would make a statement about the earlier unit or occasion unusable for this decision. Use the applicable rules to establish whether the records must identify the same location, unit, occurrence or other subject. Include composition, version, state, jurisdiction, issuing organization or effectivity when differences there could change the attribution. For an occurrence, the assignments themselves can establish which event the identifiers designate. Its internal composition need enter only where the attribution depends on it.
3. **Resolve each source entry.** Use SIE.2 to establish what each entry can designate. Recover its assignment and issuing authority when it was issued, or the rule and context used to interpret it. Retain the applicable syntax, restrictions, source edition and provenance. If the evidence leaves several candidates or fails to identify one, record that outcome.
4. **Separate candidate relation kinds.** Consider same individual at the stated grain, different individuals, part/whole, earlier/later version or specialization, variant, alternate description, an individual satisfying a type criterion, or membership in a declared product family. When several readings still fit, check which trace or decision differs between them. Return an answer common to every admissible reading at the requested grain. Preserve any finer relation still in doubt.
5. **Collect discriminating evidence.** Use the evidence that establishes the relevant attribution, such as an issuer record, source assertion, physical characteristic or event history. Examine configuration, effectivity or a possible counterexample when it can change the conclusion. A shared string or co-occurrence is only candidate evidence.
6. **Recover authority.** Identify who may bind a source identifier, govern the master identity, decide authoritative values or establish the domain relation. SIE records the disposition for its stated use under those authorities.
7. **Assign the narrowest warranted disposition.** State conditions, confidence or uncertainty where meaningful, rejected alternatives, and unresolved evidence. Preserve source IDs even for accepted same-entity rows.
8. **Link consumers to the identity disposition.** Reference the disposition from every mapping, claim composition, interface row, and identity test that relies on it. Never copy only the merged key.
9. **Test difficult cases and reopen.** Select the alternatives that could change this use, such as identifier reuse, another part or assembly, or a split in the event history. When different admissible identities still entail the same required conclusion, return that conclusion and the limit on exact attribution. State the source or observation change that reopens the row.

##### SIE.5:4.1.1 - What can the records establish together?

You may be able to answer a new question about past work even when you cannot establish which entries in two logs describe the same event. Ask what the recipient needs to establish and for which time. Use a direct answer if the evidence already settles that question.

**Which uncertainty matters?** To test whether the evidence settles a question, try to change the answer while keeping the evidence fixed ([FPF C.2.6:4.1.1](../../../sections/09-part-c---kernel-extension-specifications/10-c-2-6---sources-evidence-and-conditions-for-using-an-epistem.md#c26411---recover-the-relations-needed-for-one-receiving-use)). For records from different sources, keep the entries and what you know about how they were made. Vary which entries refer to the same occurrence. If you change one match, which other matches have to change with it? Test the recipient's conclusion on the resulting account of *all* the affected entries. To draw a conclusion about what happened, establish which source claims you can rely on. Otherwise the answer may concern only what the sources report.

**How were the entries made?** Start with the event the question concerns. What would each party have observed and recorded? Follow an observation into the report you can read. Could a later stage have filtered it out, copied it twice or combined it with another? To infer that an event did not occur from a missing entry, establish that it would have produced a visible entry under the conditions in force. A shortlist based on similar names can miss a possible match.

**Build an account that fits.** For each entry try a subject and an occurrence that could have given rise to it. Use the issuer’s assignments and the configuration in effect at the event. Which version of the rule governed its recording? Which version produced the extract? Distinguish when something happened, when it was recorded and what could have reached a decision maker by a given time. Follow any shared assumption into the other entries it constrains. An assignment to the right subject can still refer to a different occasion.

Work back from the records too. Could the proposed events and their reporting histories together have produced what you see, including the omissions? Allow for events with no record, repeated reports and reports in error wherever the evidence leaves them possible. If no account fits, trace the contradiction back to the records, recording rules and assumptions used to derive it. Check each premise against the sources, including which subjects and times they cover and what could be missing. Resolve the conflict or leave the affected conclusion open. One account that fits establishes possibility. For a definite conclusion rule out every remaining account that would defeat it. [What if two entries with the same identifier play different parts?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie1354---which-receipt-can-we-cite)

One common case has two complete lists of the same occurrences, each occurrence recorded once on each list. Here is how to use that fact.

1. For each entry in the first list, mark the entries in the second that could refer to the same occurrence. Keep a doubtful pairing possible unless you have grounds to exclude it. Retain restrictions that apply across entries. Which assumptions about timing or source coverage must hold for all of them together?
2. Try to account for both lists together. Choose an entry with few alternatives, try one, and reserve its partner. Follow the consequences for the remaining entries. If you run out of partners or contradict a known fact, undo that choice and try another. If you can rule out every arrangement, revisit the records and assumptions, including completeness. An inconsistency cannot establish what happened.
3. Take one complete arrangement that fits. Answer the question on it. Now try to overturn that answer by rearranging the pairs while respecting the same facts. To test a particular link, try to complete the lists without it. To test a claim about every member of a group, try to place a counterexample anywhere in that group. A second arrangement giving another answer shows what remains open. For a firm answer, exclude every arrangement that would overturn it. Stopping after a few attempts may leave the question open.
4. When answers differ, look for a trace that would distinguish the arrangements. Before relying on that trace, consider each result it might give. Could arrangements giving different answers still look the same? If so, that result would leave work to do. [Which change of partner could affect the group?](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie551---which-tests-belong-to-the-spares)

**For a count**, try to make the number as small and as large as the evidence allows. A bound can settle a decision before you know the number. Does each pair tell you on its own whether to add one to the count? If several pairs together determine whether to count an item, count such items in each complete arrangement or model that dependence explicitly. When you already have a pairing and need only to know whether the count can change, try the cycle test below. Seek the minimum and maximum when you need the extremes.

When each contribution depends on one pair alone and only the allowed pairs and the one-to-one rule constrain the match, you can use a linear assignment solver. Give each contributing pair one point and every other allowed pair zero. Minimize and maximize the sum over complete assignments using only allowed pairs. Each assignment describes one possible pairing and its score counts exactly the contributions in that pairing. If the solver treats zeros as missing links, score each contributing pair two and each other allowed pair one. Subtract the number of pairs from the total. Every complete assignment uses the same number of pairs. If there are further restrictions on combinations, include them in the calculation or use the simpler bounds only as outer limits. If either list can omit or repeat an occurrence, establish what coverage and repetition are possible before drawing an inference from unused entries.

**Could another match change the count?** For two complete lists, start with a feasible pairing. Suppose the permitted pairs and the rule to use each entry once are the only constraints. On the first list draw an arrow from one entry to a different entry whenever the first could take the second’s partner under the pair restrictions. Follow the arrows. Can we return to the entry where we started without visiting any other entry twice? Along such a cycle, give each entry its successor’s partner. This yields another feasible pairing. Conversely, any other pairing gives each entry the former partner of exactly one entry, with each partner taken once. Following these transfers brings us back to the start. The entries that change partners therefore form disjoint cycles. A proposed new pair is possible exactly when the corresponding arrow has a path back.

For an additive count, label each arrow with the change in the contribution from the entry at its tail if it takes the proposed partner. A cycle with nonzero sum changes the count. If all cycle sums vanish, no rearrangement changes it, even though individual attributions can change. [Try a corrected timing restriction](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie551---which-tests-belong-to-the-spares).

**Can we check all the cycles without listing them?** For an entry on the first list, follow the arrows outward, keeping every entry reached. Do the same with the arrows reversed. Entries reached both ways, including the start itself, form one group. Repeat from an ungrouped entry. These groups collect entries that can reach one another. An arrow between groups belongs to no cycle. Within each group give one entry the value zero and follow arrows to reach the others. On an arrow from u to v with change d, require `value(v) = value(u) + d`. Set each new value on the first visit. Test the equation on every arrow within the group. If all agree, adding the differences around any cycle gives zero. If they disagree, two paths from the start to one entry have different sums. Complete both with the same path back to the start. At least one closed walk now has a nonzero sum. Split it wherever it revisits an entry. The sums of the resulting cycles add to the original sum, so one cycle changes the count. Reassign along it to exhibit the alternative.

Read a reassignment back as a proposed history of the work. Check, for instance, that the new test times fit when the units could have been present. With further restrictions a cycle alone may be impossible to carry out, yet several cycles together can fit. Test the complete arrangements against those restrictions.

**What if the lists overlap only in part?** Establish what counts as one item and whether it can occur more than once on either list. Suppose each list contains each of its items once. The lists have `n` and `m` entries and share exactly `k` items. Is the overlap known before or after selection? Establish what each side retained and whether keeping an item on one side constrains the other. [Use the bounds for those selections](../../rmp/38-rmp-7---synthesize-a-research-evidence-corpus.md#rmp744---perform-the-synthesis-the-question-permits) if they settle the question. To [count across overlapping readings](../kcae/18-kcae-survey---report-what-a-collection-of-documents-says.md#kcaesurvey43---count-across-overlapping-readings), check whether the same judgement applies wherever a unit occurs. If evidence about particular entries matters, include those entries even when they contribute nothing directly to the count.

1. Which entries could match? Which could be absent from the other list? Add `m − k` empty places to the first list and `n − k` to the second. Allow an entry to take an empty place opposite it only if it could have no counterpart. Never pair two empty places.
2. Match the two extended lists completely under the known restrictions. Every empty place takes a real entry. This leaves exactly `k` real pairs. Conversely, any possible arrangement with `k` real pairs can put its remaining entries against the empty places. Renumbering empty places supplies no new evidence.
3. Apply the question to each possible arrangement. To count how many items qualified on both sides, give one point only to real pairs meeting both conditions. Keep the restrictions on the other entries too. A record excluded from the count may be the only possible partner of a retained entry.

When several values of `k` are possible, keep the answers from all feasible values, including zero if the lists could be disjoint. A failed match may rule out one proposed overlap. If none works, return to the evidence for coverage, identity and the restrictions on matches. Use the assignment calculation above only when the permitted pairs, including the empty places, express all those restrictions and the contributions add up pair by pair. [Which question survives a gap in coverage?](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie552---a-scheduled-test-may-be-missing)

**One record or the whole list?** Start with a complete account that fits and identify its qualifying records. For a proposed citation, try to complete the matches with that record disqualified. If you can, try another from the first set. Anything outside that set already fails in one account. If none survives, [what would a further enquiry have to distinguish](../kcae/20-kcae-compose---connect-contributions-to-a-feasible-whole-res.md#kcaecompose42---establish-the-connection-not-just-the-adjacency)? To list all and only the qualifying records, test every member of the first set for possible exclusion. Also try to bring in any record outside it. The count can stay fixed when one record replaces another. The list is settled exactly when no member can leave and no outsider can enter.

When new evidence excludes a pairing, remove the accounts that need it and check that at least one remains. When a correction allows a pairing previously excluded, include the newly possible arrangements before relying on the conclusion.

**Back to your decision.** State the result at the precision established. Keep the alternatives that matter to a different use. When a correction lets one entry take a different place, check who else could have occupied either place. Follow those dependencies even to records whose own contents have not changed ([SIE.11](31-sie-11---trace-semantic-change-and-revalidate-affected-uses.md)). When the answer stands, [can the recipient act on it without identifying the match?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain)

#### SIE.5:4.2 - Record the Result

| Identity question | What to record for the decision |
| --- | --- |
| identity question and use | receiver, the finding or action that depends on the match, wrong-merge/wrong-split consequence |
| entity boundary | kind and criterion for the same individual or occurrence. Include part–whole relations, version, configuration, effective interval and context where they can change the attribution |
| source identifiers | each source entry, the supported referent, remaining candidates or unresolved designation, the relevant rules and context or the assignment and its issuer, restrictions, edition and provenance |
| candidate relations | alternatives that matter here, such as the same entity, a part, version, variant or alternate description, and any distinction the sources still leave open. Retain restrictions on which links can hold together when a conclusion relies on them |
| warrant | the grounds for the disposition. Record material counterevidence, exceptions, rejected alternatives and uncertainty where they affect the conclusion or its use |
| authority | scheme-local, master-data, domain, and receiving-decision scopes |
| disposition | narrowest warranted relation or unresolved result, conditions, source-ID preservation rule |
| downstream and reopen | mapping/composition/interface/test references and the change or observation that reopens the disposition |

#### SIE.5:4.3 - What Changes in Practice

The integration stops minting a common key as proof of identity. Every load-bearing join points to a disposition with grain, interval, source identifiers, evidence, and authority. If a match remains open, find an account that fits the evidence and try to overturn its answer by changing the matches (§4.1.1). Give the finding if at least one account fits and all that fit support it. Keep the remaining alternatives explicit in the interface and its tests.

### SIE.5:5 - Archetypal Grounding - Semiconductor Recall Trace

A recall-triage query crosses a wafer identifier from a fabrication source, die coordinates, device serials, package identifiers, supplier lot identifiers, GS1 event identifiers, and an enterprise material master. The receiving question is whether a shipped device can be traced to an affected fabrication lot.

| Endpoint question | Constructed disposition |
| --- | --- |
| wafer `W-204` and supplier lot `L-88` | not identity; the supplier record asserts that the wafer is a member/output associated with the lot under a bounded process interval. Preserve both identifiers and relation provenance. |
| die coordinate `(x17,y9)` on wafer `W-204` and device serial `D-771` | Suppose the packaging record shows that this die was incorporated in the serialized device. Trace the die as a constituent of that device for the recorded interval. A serial assigned to the singulated die itself can instead identify the same die as the wafer coordinate when the designation rule or identifiable context establishes that referent. In either case retain both source identifiers, their applicable intervals and the assignment, issuer or context that establishes each designation. |
| device serial `D-771` and package code `P-55` | unresolved because the package identifier is reused after rework and the event history lacks effectivity. Keep the exact package history open. Test whether this uncertainty changes the lot-level answer. |
| enterprise material master `M-12` and device serial `D-771` | The master record describes a product class and carries the enterprise attributes it governs. To classify the particular device, establish that it meets the class criterion. Membership in a catalogue family would require the catalogue's own grouping rule. The master and the device each retain their identity. |
| GS1 event `E-901` and device `D-771` | event and object are different entities; the event may concern the device. Never merge their identifiers. |

Tests cover reused package identifiers, a die split/merge error, contradictory supplier events, a missing cross-enterprise link, and a later correction. If the records admit at least one package history and every such history traces the shipped device to the affected lot, the interface can return that lot finding while keeping the `P-55` history unresolved. If at least one history fits and every admissible history excludes the affected lot, return that negative finding. If some lead to the affected lot and others exclude it, obtain the distinguishing rework or effectivity evidence or report the attribution still open. MDM or the domain steward may later decide a master identity. SIE.5 leaves that decision to them. Return to [varying the match while preserving the evidence](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together).

#### SIE.5:5.1 - Which tests belong to the spares?

For a separate decision about spare devices, an engineer asks whether the tests of two spare units both passed. One log identifies the units tested. A and B are the main units, C and D the spares. A second log gives a reliable result for each of the four runs in order. Run 1 failed. Runs 2, 3 and 4 passed. Each unit was tested once. The logs cover the same tests, but the link between the entries is missing. The only timing constraint is that A and B were tested in the first two runs. Either order is possible. The entries for C and D give no time. A device number alone would leave the test occasion open if a device could be retested. Two test identifiers can refer to the same run by their assignments. Check the issuers’ records.

A and B together account for runs 1 and 2. That leaves 3 and 4 for C and D. Both spares passed. The engineer can also report one failure among A and B without knowing which unit failed. To name the unit to remove, the engineer needs the missing link. Could the engineer instead ask the test crew to remove the unit from run 1? The run number identifies the unit for the crew if they still have the link. For removal, check that both parties have the necessary authority and that the crew can receive the order and carry it out in time. Return to [the receiving action](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain).

**Now correct one entry.** B could also have been tested on run 3. Everything else stays the same. Start with A, B, C and D on runs 1, 2, 3 and 4 respectively. In [§4.1.1](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) the new arrow from B to C says B can take C’s run. Can C’s loss of a place change the group result? Follow B → C → A → B. B takes run 3, C takes run 1 and A takes run 2. B and A contribute nothing to the count of spares that passed. C’s contribution drops from one to zero. Give B the value zero. On B → C and C → A the changes are zero and −1 respectively, giving C zero and A −1. The zero change on A → B would now require B to have value −1. This disagreement locates the cycle that changes the answer. The change to B’s timing matters even though nobody corrected C’s entry. Here are two accounts with B on run 3.

| Possible account | Run for A | Run for B | Run for C | Run for D | Did both spares pass? |
| --- | --- | --- | --- | --- | --- |
| First | 1 | 3 | 2 | 4 | Yes |
| Second | 2 | 3 | 1 | 4 | No |

Even finding a ticket confirming run 3 for B would leave the two answers open. A reliable entry saying whether the failed run tested a spare would settle the question. A new test can tell the engineer about present functioning. By itself it cannot identify the unit in that earlier run. If a single clock supplied several times with the same unknown error, check each proposed account with one correction for all those times. Separate corrections might produce an impossible account.

#### SIE.5:5.2 - A scheduled test may be missing

Return to the original timing condition. Now the first list names four units scheduled for testing. The four runs tested four different units, only three from the list. Any listed main unit that was tested occupied run 1 or 2. Add one empty place to each list. One listed unit has no run and one run tested an unlisted unit. Use the [extended lists in §4.1.1](25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together).

How many listed spares passed in these runs? If a spare was absent, A and B occupied the first two runs, so the other spare passed. If a main unit was absent, both spares ran and at most one failed. At least one spare passed either way. Both could have passed, with A first, the unlisted unit second and the spares last. Knowing that the failed run concerned neither spare would still leave a question. To tell whether both spares were tested, look for the crew’s record of which listed unit went untested, or match the spares to the units actually tested in the run records. A record that names only the failed unit can leave this second question open. A listed unit can have no run at all. Allow for that when bounding the count (§4.1.1). A gap in reporting raises a further question. Would the event have left a record we could see? Compare the [missing receipt](../kcae/20-kcae-compose---connect-contributions-to-a-feasible-whole-res.md#kcaecompose5---archetypal-grounding).

### SIE.5:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | The integration registry becomes the de facto master-data authority. | State the bounded disposition and retain MDM/domain decision ownership. |
| Architecture | One canonical key is required because the platform prefers it. | Carry a surrogate technical key only with source IDs and the identity disposition it indexes. |
| Ontology/Epistemology | Same individual, part, version, variant, alternate, and family relations collapse. | Fix grain and interval, then choose the narrowest warranted relation. |
| Pragmatics | Every identifier pair receives a costly adjudication. | Decide only pairs that are load-bearing for the receiving use; leave independent rows untouched. |
| Didactics | “Same” is read as timeless universal identity. | Display conditions, interval/effectivity, scheme, and forbidden reuse beside the disposition. |

### SIE.5:7 - Conformance Checklist

- [ ] Which finding or action depends on the attribution? What could a wrong merge or split change?
- [ ] The referent kind and identity criterion are clear. The conclusion retains the distinctions in composition, version, context or interval on which that criterion depends.
- [ ] Each entry can be traced to its source and edition. The rule and context or the assignment and its issuer, the restrictions and the available evidence support the stated result, including an unresolved result.
- [ ] Useful non-identity relations are not compressed into a boolean same/different field.
- [ ] Shared strings, co-occurrence, and crosswalk membership are treated only as candidate evidence.
- [ ] The evidence supporting the disposition is inspectable, together with any material counterevidence, unresolved uncertainty or counterexample.
- [ ] Scheme-local, master-data, domain, and receiving-decision authority scopes remain separate.
- [ ] Accepted same-entity rows do not delete source identifiers.
- [ ] Every dependent mapping, composition, interface, and test references the disposition.
- [ ] Reuse, split/merge, version/configuration, part-whole, contradiction, and absent-link cases are tested where applicable.
- [ ] Where several matches depend on one another, the answer accounts for those dependencies and for the possibility of missing or repeated records. At least one account fits the premises of a definite answer. The grounds exclude a different answer at the resolution claimed.

### SIE.5:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Same string, same entity | Resolve each entry under its own assignment or contextual rule, then compare the entities at the required grain and interval using evidence for the claimed relation. |
| Universal `sameAs` | Use the narrowest relation and record unresolved or different cases. |
| Master key by integration fiat | Return master-identity and survivorship decisions to their authority. |
| Version equals object | State whether the use concerns one continuing entity, a version-specific configuration, or a relation among them. |
| Part joined as whole | Fix the entity grain and preserve part-whole relations explicitly. |
| Drop unresolved rows | Expose them as interface and validation branches with dependent actions. |

### SIE.5:9 - Consequences

The package can join warranted identities without losing source trace and can stop only the branches that depend on unresolved identity. Corrective source or steward decisions can be replayed against explicit consumers. The method also reveals when the useful relation is part, version, membership, or event participation rather than identity.

The cost is domain evidence and authority work. Some convenient global keys remain technical indexes rather than semantic truths, and some desired traces return incomplete.

### SIE.5:10 - Rationale

A formation rule determines whether an identifier is well formed. For each entry, recover what its source establishes under the applicable rule, context or assignment. Then ask what the evidence establishes about the relation at the required grain and interval. A record of reassignment can link two entries to the same entity before its serial number is known. Where the evidence permits several identities, preserve those alternatives. Retaining the source entries allows the engineer to reconsider the result as new evidence appears. Master-data and domain decisions remain with their responsible authorities.

### SIE.5:11 - SoTA-Echoing

Which links do we need to settle? For a decision under an agreed model of error and loss, [Sadinle’s partial estimate](https://arxiv.org/pdf/1601.06630#page=20) can leave doubtful links for review. This can save adjudication where the loss is acceptable. For a guarantee under the source constraints, keep even an unlikely alternative if it can defeat the conclusion. The work in §4.1.1 can settle the question without settling all the links. In either approach, establish what the identifiers denote and who can decide the attribution.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| Current FPF identity and relation law | adopt | Keeps identity and direct relations as explicit claims; generic law does not decide a domain pair. |
| [ISO 8000-115:2024](https://www.iso.org/standard/88847.html?browse=tc) | adapt | Contributes identifier owner, use restriction, semantics, and resolution inputs; excludes identifier creation, query/response syntax, and resolution method and does not decide equivalence. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | adapt | Supplies specialization, alternates, derivation, attribution, revision, and invalidation relations useful to evidence; provenance relations are not blanket identity. |
| [SEMI traceability standards](https://www.semi.org/en/products-services/standards/traceability) and [GS1 EPCIS 2.0.1](https://ref.gs1.org/standards/epcis/2.0.1/) | adapt | Supply semiconductor and event-based identity/traceability probes; scheme use does not create enterprise master identity or authorize recall. |
| [Sadinle, *Bayesian Estimation of Bipartite Matchings for Record Linkage*](https://arxiv.org/abs/1601.06630) and [*Quality assessment in data linkage*, §5](https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage) | adapt | Reason about links together and follow false or missed links into the intended analysis. A plausible match can guide inquiry. A guarantee under the stated facts has to survive the alternatives those facts leave open. |
| [Console, Guagliardo and Libkin, *On Querying Incomplete Information in Databases under Bag Semantics*](https://www.ijcai.org/proceedings/2017/138) | adapt | Use the range of counts over possible completions. Here the constraints come from how the two records were made. The complexity results for their query languages do not carry over by analogy. |
| [Bienvenu et al., *Recent Advances in Logic-Based Entity Resolution*](https://sigmodrecord.org/publications/sigmodRecord/2509/pdfs/03_Principles_Bienvenu.pdf) | adapt | In LACE, constraints restrict which merges can coexist. A merge can hold throughout the preferred solutions or only in some. In §4.1.1 the receiving question can concern a count even when a particular merge remains open. Restrict the alternatives to preferred solutions only if the use warrants that restriction. |
| [Kuhn, *The Hungarian Method for the Assignment Problem*](https://doi.org/10.1002/nav.3800020109) and [SciPy, full bipartite matching](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csgraph.min_weight_full_bipartite_matching.html) | adopt within §4.1.1 | Optimize an additive count over allowed one-to-one pairings. Neither the algorithm nor the score establishes that the lists are complete. |
| [Tassa, *Finding All Allowed Edges in a Bipartite Graph*, Theorem 2.2 and Algorithm 2](https://arxiv.org/pdf/1107.4711#page=3) | adapt in §4.1.1 | With a perfect matching, a return path tests whether a proposed exchange can be part of another perfect matching. To test a count, we also sum the changes along the cycle. That step needs additive contributions. Further restrictions can couple cycles. |
| [A. Volgenant (2004), *Solving the k-cardinality assignment problem by transformation*](https://doi.org/10.1016/S0377-2217(03)00205-4) | adapt in §4.1.1 | Reduce a prescribed number of pairs to a full assignment. The records must supply the possible overlaps and the conditions for leaving an entry unmatched. The reduction preserves feasible matches under those conditions. It cannot establish that a source would have recorded every event. |
| golden-record or score-only merging | reject as sufficient | It may support candidate generation or a steward decision. Preserve source identifiers, relation kinds and authority. |

Reopen the affected dispositions when an issuer reassigns one code, or when a change to a formation or resolution rule alters which entries a query can accept or resolve. New event or configuration evidence, a changed grain or interval, and repeated failures to express an action-changing relation can also reopen the result.

### SIE.5:12 - Relations

- `SIE.1` supplies the receiving use, any action it calls for, identity-sensitive answer claims, loss boundary, tests, and stop.
- `SIE.2` supplies the source entries with the contexts for their rules or the issuers of their assignments, restrictions, source claims, editions, provenance and authority gaps.
- `SIE.4` may expose an identity question but does not answer it merely by accepting a semantic correspondence.
- `SIE.6` consumes identity dispositions when composing claims about the same bounded entity; it preserves contradictory claims separately.
- `SIE.7` and `SIE.9` reference dispositions rather than copying only merged keys.
- `SIE.10` tests every load-bearing identity premise. MDM and domain authorities retain master identity, authoritative values, and action.

### SIE.5:End
