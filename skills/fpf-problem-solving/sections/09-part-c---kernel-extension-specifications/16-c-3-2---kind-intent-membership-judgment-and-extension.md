## C.3.2 - Kind Intent, Membership Judgment, and Extension

> **Type:** Kind declaration and classification pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is explicitly informative

### C.3.2:0 - Use This When

Use this pattern to declare a reusable kind criterion, judge one entity or value in a particular slice, or find which candidates qualify or how many do, including after the rule changes.

**What goes wrong if missed.** A kind is confused with its declaration, a practice label splits one kind, a measurement or schema label creates membership, an out-of-domain request becomes `unknown`, missing information becomes `false`, a set becomes ontology, or a guard decision rewrites the classification.

**What this buys.** You can tell whom to examine and when a total suffices. You can change declaration formality, assurance for an assertion or claim scope independently.

**Primary EntityOfConcern.** One classification use: candidate, kind, `KindSignature` edition, context slice, pre-judgment admissibility, and—only when admissible—the judgment value.

**First useful move.** Ask what has to be true of this candidate at the time in question. Does the criterion apply? If so, could the available evidence be the same if the candidate qualified and if it did not? Use §6 to make the judgement. For a reusable criterion or a judgement someone must retrace, recover the declaration (§5). A query may also require the extension (§7).

**Other questions.** Establish the candidate and criterion-bearing condition under their direct patterns. See §18 for collection membership, distinct-kind correspondence, mathematical transfer and public admission.

### C.3.2:1 - Problem Frame

One kind can have a reusable declaration, individual judgements and a list of confirmed members without a public `U.*` name. A revised judgement can change who belongs on the list. Reformatting the list need not change any judgement (§§7–8).

What does membership require? A flow reading can establish circulation without causing it. Registration can itself qualify a supplier (§9.7). The same certificate may only be evidence in another use. Recover the condition under its own rules, regardless of ontology language, schema, rule engine or programming type system.

### C.3.2:2 - Problem

Does `MemberOf(e,k,slice)` assert membership in a collection (A.14), record a classification, name an occurrence, report a lookup or express a guard decision? Could the criterion even apply? Each reading calls for different grounds.

### C.3.2:3 - Forces

| Force | Tension |
| --- | --- |
| Readable use vs reusable declaration | One classification can be stated in ordinary terms. Repeated use or reliance may require a stable criterion and recoverable assumptions. |
| Admissibility vs uncertainty | A candidate or slice outside the declaration receives no judgment. An admissible candidate receives `unknown` when the available facts leave its membership undecided. |
| Criterion condition vs evidentiary use | The direct condition named by the criterion can be physical, relational, epistemic, institutional, or publication-dependent; use as evidence alone creates none of them. |
| False vs unknown | Known criterion failure differs from unavailable support or dependency. |
| Intent vs extension | A declaration can stay fixed while candidate state or selected slice changes the true-candidate set. |
| Set use vs ontology | A query may need a set without creating a collection holon, direct relation occurrence, or `U.EntitySet`. |
| Scope vs evaluation input | Claims may be scoped; the kind is not. The context slice is an explicit input. |

### C.3.2:4 - Four Objects and One Applicability Result

| Object | Meaning | Identity and governor |
| --- | --- | --- |
| `U.Kind` and its order | Membership distinction and obtaining `U.SubkindOf` facts | C.3 and C.3.1 |
| `KindSignature` | A `U.Signature` declaration episteme about the kind | A.6.0 and C.2.1 |
| Judgment | Evaluation of one admissible candidate under one edition and slice | §6, separate from a relation occurrence and guard result |
| `KindExtension(k, slice)` | Optional set of confirmed members | §7, with C.29 for a separate transfer problem |

First evaluate `ClassificationAdmissibility(candidate, kind, signatureEdition, slice)`. Only `admissible` permits a judgment. A candidate outside the declared `ValueKind` or interpretation, or a slice outside applicability, gives `not-applicable`. If admissibility cannot yet be established or ruled out, leave this examination open. Neither a classification judgement nor exclusion follows.

Claim scopes belong to declaration and assertion epistemes. The slice is an evaluation input.

### C.3.2:5 - KindSignature Declaration

Author a reusable `KindSignature` when needed for reuse or reliance and no suitable declaration is available. If the distinction is yours to devise, start with what the recipient must learn or do. Group cases the recipient cannot yet tell apart. For a list or count, try varying which candidates qualify and see whether the required names or total would change (§7). For an action, try the permitted choices on each group. Where no common action works, use the conditions that rule out the alternatives to propose a distinction the recipient can apply (C.3 §5). When an existing rule governs, recover that rule and its range. The declaration specifies:

- the exact kind that is its `EntityOfConcern`;
- the candidate `ValueKind` or exact value interpretation admitted as input;
- the membership condition in terms of directly governed candidate qualities, relations, constructive grounding, epistemes, registrations, certifications, publications, legal statuses, or other conditions;
- the exact `U.ContextSlice` applicability in which the evaluation may be formed;
- the effective reference scheme: designation and interpretation rules for reading that declaration;
- the assumptions and dependencies on which the criterion relies, including any required standards, versions, units, or temporal policy;
- the expression properties needed for its intended use under C.2.3; and
- an optional `ExtentRule` for a named extension-consuming use.

In A.6.0 terms, `SubjectKind` is the broad candidate kind and `RangedValueKind` is `{true, false, unknown}`. `not-applicable` is returned before this ranged evaluation. `ExtentRule` is declaration content, not a new ontic relation. Formality characterizes the declaration episteme, not the kind, candidate, truth, or extension.

A changed membership condition, candidate-domain declaration, `EntityOfConcern`, applicability, or effective scheme identifies another episteme. Recheck its signature membership under A.6.0 and its `KindSignature` content under this section; claim an edition relation under C.2.1 only when that relation obtains. C.3.1 separately decides kind continuity.

### C.3.2:6 - Admissibility and One Candidate Judgment

For exposition, this pattern uses:

`A(candidate, kind, signatureEdition, slice) ∈ {admissible, not-applicable}`

and, only when `A = admissible`:

`J(candidate, kind, signatureEdition, slice) ∈ {true, false, unknown}`

These symbols denote results. Unchanged governed conditions, available support and declared dependencies for the same four inputs yield the same answer. The slice resolves every declared selector, including time and version. For a relation occurrence see the end of this section.

1. **Recover the candidate first.** An entity is already individuated under its direct pattern. A non-entity value keeps the identity, unit, scale, and interpretation supplied by its governor.
2. **Pin the inputs.** Name candidate, kind, exact signature edition, and exact slice; avoid implicit `latest` or `current`.
3. **Check admissibility.** If the candidate does not satisfy the declared candidate `ValueKind` or interpretation, or the slice is outside declared applicability, return `not-applicable` and stop. Do not form `J`. When even applicability remains uncertain, recover the missing condition before assigning either value of `A`.
4. **Evaluate the governed condition.** For an admissible candidate, a satisfied criterion gives `true`; a known failed criterion gives `false`.
5. **Keep non-settlement visible.** Use the evaluation rule for the criterion. If it requires two conditions and one is known to fail, the conjunction is `false` even when the other is unmeasured. Return `unknown` when the available facts leave the criterion unsettled.
6. **Distinguish condition from evidence.** Does the signature require the measurement, source episteme, certification, registration, publication occurrence, status or record itself? If so establish it directly. Its evidentiary use alone creates neither the condition supported nor membership.
7. **Separate guard disposition.** A guard checks admissibility, scope coverage, and any judgment as separate predicates. It may decline use on `not-applicable` or `unknown` without converting either to `false`.

When a separate claim-bearing classification assertion is current, it is a C.2.1 episteme. Its content designates the candidate, kind, signature edition, slice, admissibility, any judgment, and relied-on support. Its `EntityOfConcern` is the governed entity about which classification matters; a value classification may stay in another claim's content rather than fabricating a value-shaped entity. The assertion creates neither candidate nor kind.

A domain that needs a durable classification-relation occurrence must supply a separate direct pattern with exact participants, obtaining condition, identity, and relation to these results. C.3.2 does not mint that occurrence.

### C.3.2:7 - Extension as Representation

Materialize `KindExtension(k, slice)` only when a named query, quantification, comparison, review, or publication needs the current true-candidate set.

- Pin the signature edition even though the compact name shows only `k` and `slice`.
- State the candidate domain without inventing `U.EntitySet`.
- Include every admissible candidate judged `true`. This counts confirmations. Keep an inconclusive evaluation (`unknown`) distinct from an unevaluated case. An inadmissible request gives `not-applicable` without a judgement.
- Treat braces, rows, indexes, or database results as representations. They create neither a collection holon, A.14 membership occurrence, direct classification relation, nor criterion condition.
- Use C.29 when interpretation, preservation or transfer of the represented set leaves a separate mathematical question. Otherwise finish the local calculation under the kind and query rules.

Candidate state or a later slice can change an extension without changing the signature or kind. An extension row cannot repair an inconsistent declaration or subkind fact.

**Do you need the population total?** Count distinct confirmed members for a lower bound. For a complete inventory add everyone else who might qualify to obtain an upper bound. For an incomplete inventory allow for omissions as well. A cap on the population bounds the number omitted once we know how many distinct candidates are listed. Check that the conditions allow at least one assignment. When separate allowances are too wide, try assigning membership to the unsettled candidates together. Rule out assignments that violate the totals, dependencies or eligibility rules (§9.1). In a finite inventory, count the members in each remaining assignment or bound those counts directly. If needed, find the smallest and largest attainable totals. Without a bound on omissions the upper limit can remain open. For an inclusive minimum, a lower bound reaching it suffices and an upper bound below it rules it out. To show that the answer is still open, establish a possible count on each side. To list the members, check which identities could change even at a fixed count.

**Who is missing after the rule changes?** Ask who supplied the candidates and what made each appear. A complete list of old confirmations can omit an unexamined case or an `unknown`. Neither means the case failed. On the common domain, if the new condition implies the old one, a known old failure still fails. If the old implies the new, an established old member still qualifies. Reuse only facts that still hold. Check new admissions separately (§8).

For a criterion about an earlier interval, compare the coverage of the surviving records with the times and candidates the criterion covers. Could a qualifying occurrence have gone unrecorded? Seek evidence from that interval or establish what the later evidence implies about it (C.2.6 §4.1.1). A present capability alone leaves past performance open (§9.1).

**Can totals identify the members?** Establish what was counted. If reports count confirmations, apply the reconstruction below to confirmations. What would establish coverage of actual membership? For two exact breakdowns of one finite inventory, check that each candidate occurs in exactly one group in each breakdown. Both reports must count the same yes-or-no result for that candidate over the same interval. Subtract each known contribution from both totals that include it. A group with one candidate left settles that candidate. Repeat from either grouping.

If this stops early, use [C.29.1 §4.4.1.1](61-c-29-1---mathematical-result-transfer.md#c2914411---which-individual-results-must-i-keep-alongside-two-sets-of-totals) to construct a membership assignment consistent with the totals, or locate an inconsistency. Which candidates can exchange places while keeping every total fixed? A name is settled if it belongs in every admissible assignment or in none. For a new selection, look at how many of the qualifying candidates fall inside it. Exchanging two names can preserve this count. Check any further restrictions on who can qualify together before relying on an exchange. C.29.1 §4.4.1.1 also derives which individual results to keep **before** seeing the totals, when the choice must work for every possible report. See [§9.1](16-c-3-2---kind-intent-membership-judgment-and-extension.md#c3291---physical-pump) for what the totals can settle about a selected group.

### C.3.2:8 - Subkind Comparison and Change

Whenever `SubkindOfObtains(k1,k2)` holds under C.3.1, its practical consequence is checked only where both candidate requests are admissible under the aligned declarations:

> For the same candidate and slice, an admissible `true` judgment for `k1` must not coexist with an admissible `false` judgment for `k2` within the relation's declared applicability.

C.3.1 decides whether exact criterion entailment or exhaustive evaluation over a deliberately closed finite domain makes the relation obtain. One admissible candidate with established `true` for `k1` and `false` for `k2` on that slice refutes inclusion. On a closed finite inventory, account for every candidate. Even totals can rule out exceptions if they show that every candidate qualifies for `k2` (§7). For an open domain, show why the criteria exclude exceptions throughout the intended range (C.3.1 §5). A `not-applicable` request is outside the comparison.

Cross-local use first compares kind identities: reuse the same kind directly when its membership distinction continues; only distinct kinds with an obtaining correspondence use C.3.3. A bridge never transfers source classification truth.

Keep these changes distinct:

| Change | Direct consequence | What does not follow automatically |
| --- | --- | --- |
| practice, source, team, or locality changes | compare the exact kind definitions and declaration meanings | another kind or `KindBridge` |
| two distinct kinds and a directional correspondence are current | test C.3.3 obtaining; for a candidate-bearing receiving use, evaluate the candidate under the receiving declaration | transferred source truth |
| criterion, candidate domain, applicability, `EntityOfConcern`, or scheme changes | another declaration episteme; `KindSignature` qualification and any edition relation are checked separately as in section 5; C.3.1 decides kind continuity | another kind merely by edition |
| candidate fails ValueKind or slice applicability | `not-applicable`; no judgment | `unknown` or `false` |
| candidate state changes | reevaluate in the relevant slice when admissible | a new signature or kind |
| support or a dependency becomes unavailable | recheck admissibility if affected (§6). For an admissible request retain any independently settled judgement or return `unknown` if the criterion remains open | automatic non-membership or an automatic judgement before admissibility is established |
| publication form changes | another form or carrier may express the same episteme | another signature, kind, or classification |

### C.3.2:9 - Required Worked Cases

#### C.3.2:9.1 - Physical pump

`CoolingPumpSignature-2` admits physical pump candidates and applies in plant slice `S-14`. Pump #14 is independently identified as a physical pump, so the request is admissible. Governed flow, heat-transfer, and operating-state conditions satisfy the criterion; a calibrated measurement result supports that claim without becoming the pump or its performance. The result is `true`. A maintenance-query extension may represent Pump #14 but does not create its classification.

**Does the old survey cover the new selection (§7)?** A maintenance team needs the pumps that circulated coolant in the last 24 hours and have replaceable seals. If the old survey identified exactly the pumps that circulated coolant then, check their seals. If the supplier checked only the day shift, look for night records that could identify pumps used only at night. A fresh run might settle what a pump can do now without settling what it did last night.

**Can we identify which pumps circulated coolant?** Use [§7](16-c-3-2---kind-intent-membership-judgment-and-extension.md#c327---extension-as-representation). We know each pump’s circuit and model and which pumps have replaceable seals. We have exact counts of pumps that circulated coolant through the required part of their circuit in the last 24 hours, once by circuit and once by model. Which pumps with replaceable seals circulated coolant?

* A circuit with one pump settles that pump. Subtract its contribution from the model count.
* With two circuits, each containing one pump of each of two models, suppose all four counts are one. Make a table with circuits as rows and models as columns. Suppose the plant permits either pair of pumps on a diagonal to do the work. If only the two pumps on one diagonal have replaceable seals, either both circulated coolant or neither did. Recover one pump’s result for that interval to tell. Repeating a circuit count adds nothing.
* If only the pumps in the first circuit have replaceable seals, its total tells us that one of these pumps circulated coolant. The two possible diagonals disagree on which one.

#### C.3.2:9.2 - Episteme and publication form

Maintenance-instruction episteme `MI-22` is admissible for `DiagnosticInstructionKind` and is evaluated through its claim-bearing content and governed subject. `MI-22-PDF-Layout` and `MI-22-HTML-Layout` are different publication forms for the chosen episteme edition; files that bear them are presentation carriers. Suppose the criterion asks whether the instruction tells a maintainer how to distinguish two faults. Find the observation it calls for and how its result distinguishes them. Changing only layout or carrier preserves the episteme and kind. With the same access to the relevant claims and the same grounds, the judgement stands. A reader unable to access the relevant part may still have to withhold a positive judgement (§§6, 8).

#### C.3.2:9.3 - Non-entity temperature value

Value `87 °C`, with declared scale, unit, interpretation, and time, is admissible for `HighTemperatureValueKind` when the signature's ValueKind accepts that quantity. It can then be judged against the declared interval without fabricating a value-shaped entity.

#### C.3.2:9.4 - Schema label

A row carries label `Customer`, but the claim asks whether account holder #441 is a contractual customer. If the kind admits account-holder Systems or persons rather than database rows, the row itself is not an admissible candidate. For the account holder, use the account identifier or the recorded party details to find the applicable agreement. Check whether the holder is the customer under its terms at the time in question. The row label alone need not establish that relation. A contact listed for that party need not be the customer. A different row-shape kind could make the row admissible under its own criterion.

#### C.3.2:9.5 - Unavailable measurement

For `S-15`, the maintenance team verifies that the edition of `CoolingPumpSignature-2` in use also applies to that slice and that Pump #14 is an admissible candidate. The required flow reading is missing and the remaining evidence leaves the criterion unsettled. The judgement is `unknown`. The safety guard may decline reliance. The result recorded for `S-14` retains its own basis.

#### C.3.2:9.6 - Not-applicable request

The value `87 °C` is submitted to `CoolingPumpSignature-2`, whose candidate ValueKind is physical pump. The request is `not-applicable`; no cooling-pump judgment is formed. Lack of a pump judgment says nothing about whether the temperature value is known.

#### C.3.2:9.7 - Registration-defined membership

A `KindSignature` for `RegisteredSupplierKind` declares supplier candidates and requires an exact obtaining registration-status relation under the current register rule. Supplier #27 is admissible. If that governed relation obtains, it is part of the membership condition even though a registration episteme may also be used as evidence. A copied row or certificate image alone does not create the relation. This preserves legitimate institutional kinds without treating every record as a world-side fact.

### C.3.2:10 - Additional Transfer Cases

| Case | Repaired use |
| --- | --- |
| Vehicle and PassengerCar | Check candidate admissibility and use C.3.1's obtaining branch; a registry result is an extension representation, not `U.EntitySet`. |
| AuthenticatedRequest | Name the standard and key-validity dependency. If the remaining facts do not settle authentication, an admissible request with unavailable key support yields `unknown`; a non-request value is `not-applicable`. |
| AdultPatient | Pin the applicable age threshold, date and candidate identity. With an inclusive minimum age, a supported lower bound at or above the cutoff establishes that condition. An upper bound below the cutoff rules it out. If the available evidence leaves both answers possible, its value is `unknown`. A non-person value rejected by ValueKind is `not-applicable`. |

### C.3.2:11 - Work Boundary

For a Work classification, keep these distinctions:

- `U.Work` is the admitted kind;
- `W : U.Work` is one independently grounded dated 4D work occurrence under `A.15.1`;
- a plan, record or description about W remains distinct from W; identify any claim-bearing episteme through C.2.1, separately from its publication form or carrier; and
- further claims about W, such as its resource use or result, follow their direct subject patterns.

A kind may classify an already identified W. A kind symbol, work label, plan, or record never occupies W's individual position, and record existence does not make planned Work actual.

### C.3.2:12 - Authoring Rhythm

1. State in ordinary words what the classification must settle. If you must devise the distinction, use §5. For a declaration alone specify the domain and criterion there and check any proposed reuse under step 3. For a particular judgement continue with step 2. For a list or count start with §7 and check individual candidates as needed.
2. Recover the candidate and the governed criterion conditions before discussing support.
3. Reuse an existing signature edition only when it governs candidate ValueKind, criterion, applicability, scheme, and dependencies.
4. Check admissibility. Stop with `not-applicable` when candidate or slice lies outside the declaration. Resolve uncertainty about applicability before judging.
5. For an admissible request, return `true`, `false`, or `unknown` without folding in the guard decision.
6. Create an extension only for a named set-consuming use. Does it cover what the recipient must find (§7)?
7. If a separate assertion is required, give its C.2.1 episteme the EntityOfConcern, content, scope, support use, and edition.

### C.3.2:13 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-C32-1` | Kind, `KindSignature`, pre-judgment admissibility, admissible three-valued judgment, and optional extension remain separately recoverable. |
| `CC-C32-2` | The signature's EntityOfConcern is the kind, and its content names candidate ValueKind/domain, criterion, applicability, scheme, assumptions, dependencies, formality, and any extent rule. |
| `CC-C32-3` | Candidate mismatch or slice outside applicability yields `not-applicable` and no judgment; unsettled applicability leaves the check open. Only admissible requests return `true`, `false`, or `unknown`. |
| `CC-C32-4` | The directly governed condition named by the criterion decides satisfaction. Evidentiary use alone does not constitute an independently governed condition; an episteme, relation, status, or publication occurrence may be the condition when its direct pattern says so. |
| `CC-C32-5` | An admissible evaluation yields `unknown` when missing support or an unavailable dependency leaves the criterion unsettled. Preserve a conclusion established by the remaining facts. |
| `CC-C32-6` | No world-side collection-belonging claim, `U.EntitySet`, collection holon, or direct classification occurrence is inferred from judgment or extension. |
| `CC-C32-7` | A separate classification assertion is a C.2.1 episteme and creates neither candidate nor kind. |
| `CC-C32-8` | Subkind checks compare admissible judgments and use C.3.1's criterion-entailment or exhaustive closed-domain branch; a sample can expose a counterexample but cannot prove inclusion beyond the cases covered. |
| `CC-C32-9` | Locality change triggers kind-definition comparison. Only independently identified distinct kinds with an obtaining correspondence use C.3.3; establish receiving membership under the target definition for the candidate and slice, using an applicable prior judgement when it settles that question. |
| `CC-C32-10` | The kind carries no scope; the slice is an evaluation input and declaration/assertion scopes stay on their epistemes. |
| `CC-C32-11` | In the physical, episteme/publication, value, schema, unavailable-support, not-applicable, registration-status and Work cases, check what the criterion classifies and whether it applies before deciding what the evidence establishes (§§6, 9–11). Apply the same test to other candidates. |
| `CC-C32-12` | Ordinary use stays readable, and declarations or extensions appear only for named receiving uses. |

### C.3.2:14 - Common Anti-Patterns and Remedies

| Anti-pattern | Remedy |
| --- | --- |
| Treating a kind and its `KindSignature` as one object | Identify the kind and declaration episteme separately. |
| Returning `unknown` for a candidate outside ValueKind or applicability | Return `not-applicable` and form no judgment. |
| Returning `false` for missing support | Use what still settles the criterion. If neither answer follows for an admissible case, retain `unknown`. |
| Treating any evidence item or record as membership | Ask whether the criterion directly concerns that governed episteme, relation, status, or publication occurrence. If not, keep it only as support. |
| Reusing a world-side belongs-to predicate or minting a relation by notation | Keep the result as a classification judgment unless a direct relation pattern is justified. |
| Treating an extension or braces as ontology | Keep the candidate domain and extension as representations. Resolve a separate mathematical representation or transfer issue through C.29; an adequate local calculation needs no additional lens account. |
| Attaching scope or formality to the kind | Keep them on their declaration or assertion epistemes. |
| Editing an extension to hide a subkind counterexample | Repair the relation proposal, declaration alignment, or distinct-kind bridge. |
| Classifying a record as actual Work | Recover an independently grounded `W : U.Work`; keep its record separate. |

### C.3.2:15 - Consequences

**Benefits.** Classification becomes inspectable without ontology growth, evidence-created truth, or coercion among non-applicability, uncertainty, and falsity. Repeated criteria can be reused, and set-consuming uses can receive a bounded representation.

**Costs.** Reliance-bearing uses must pin a declaration and slice, check candidate/slice applicability, preserve `unknown`, and recover any criterion-bearing status or relation under its direct pattern.

### C.3.2:16 - Rationale

An old classification can remain sound even when it no longer answers the question. The new use might need a different property, an earlier observation or an item nobody thought to examine.

### C.3.2:17 - SoTA-Echoing

Refusal can settle the guard decision. For further action, distinguish an unsuitable request, an undecided case and a known failure (§6). For a complete selection, check whether the available sources cover the question. [Corman, Nutt and Savković](https://arxiv.org/abs/2407.20932) study complete approximations to conjunctive queries. Trace how cases entered the records. Could a qualifying case fall outside the time or population they cover (§7)? Section 9.1 shows what a survey limited to one shift can miss.

### C.3.2:18 - Relations

- **Builds on:** `C.3`, `C.3.1`, A.6.0 declaration identity, C.2.1 episteme identity, A.2.6 context slices and claim scope, and direct patterns for candidate identity and features.
- **Coordinates with:** `C.3.3` correspondence between independently identified distinct kinds, `C.3.4` local adaptations, `C.29` mathematical representations, C.2.3 formality, F-G-R evidence and assurance, A.14 collection membership, and `E.24.UK` durable U-kind admission.
- **Does not replace:** the direct subject pattern, evidence-use relation, collection membership, claim-scope governor, guard decision, public-kind admission, or a separately justified durable classification-relation pattern.

### C.3.2:End
