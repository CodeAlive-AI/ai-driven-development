## C.3.3 - KindBridge and CL^k — Correspondence between Distinct Kinds

> **Use this when** a claim about one kind has to serve a purpose stated in terms of another. Compare their definitions first. A change of language or supplier can leave the kind intact. For distinct kinds establish the directional correspondence. In either case check what the recipient can conclude about a candidate (§5) or obtain for a whole population (§7.2).

**Normativity:** Normative in **Part C**. Identifier **C.3.3**.

> **Status:** Stable
**Audience.** Engineering managers, architects, assurance leads, editors.

**Depends on.**

- **C.3.1 — U.Kind and U.SubkindOf:** kind identity follows candidate domain and membership distinction; subkind facts form a preorder; locality and scheme editions are not identity keys.
- **C.3.2 — Kind intent, admissibility, judgment, and extension:** check `admissible | not-applicable` before establishing the `true | false | unknown` receiving judgment.
- **A.2.6 — USM:** Claim scope and selected context slices remain separate from kind identity and kind correspondence.
- **C.2.2 — F–G–R:** justified bridge penalties affect reliance R, not F or G.
- **C.2.3 — Formality assessment:** the assessed expression properties belong to the declaration or assertion episteme.

**Use boundary.** Kind correspondence leaves scope translation and local-sense correspondence to their own patterns when needed. `CL^k` is an ordinal assessment for a declared kind-correspondence use, not a universal interoperability score.

### C.3.3:1 - Purpose and Audience

Can you reuse an earlier classification, or did the import lose a distinction you need? Compare the definitions first (§5). For missing cases available only in batches, see §7.2. A catalogue editor importing `Vehicle` as `TransportUnit` needs to know which distinctions survive (§9.1). A change in claim scope or word sense calls for a separate check (§7.1).

### C.3.3:2 - Context

One source can use different kinds, several sources the same kind. Names, compatible schemes and even identical current extensions leave kind identity open.

### C.3.3:3 - Problem

1. **False splitting.** A locality change creates two apparent kinds and a bridge even though the membership distinction is unchanged.
2. **Semantic drift.** A different receiving kind is treated as the source kind because names or extensions look alike.
3. **Hidden order loss.** Subkind facts collapse, invert, or become unsettled without being reported.
4. **Entangled channels.** Scope, sense, and kind correspondence are bundled into one score or record.
5. **Classification transfer.** A source judgment is copied as receiving truth without checking receiving admissibility and criterion satisfaction.
6. **Unreplayable use.** An unspecified mapping or implicit latest edition leaves a guard with no stable basis for deciding whether the bridge use is current.

### C.3.3:4 - Forces

| Force | Tension to resolve |
| --- | --- |
| Same-kind reuse vs bridge discipline | Do not invent a bridge for provenance, but make real distinct-kind correspondence explicit. |
| Minimal disclosure vs precision | State only what the receiving use consumes while keeping direction, definedness, and loss inspectable. |
| Local autonomy vs reuse | Receiving kinds keep their membership distinctions; correspondence does not merge them. |
| Separate channels vs workload | Scope, sense, and kind correspondence remain separate without forcing all three into every use. |
| Receiving classification and source evidence | A prior judgment can settle the receiving case if its conditions apply or a justified implication gives the receiving answer. An independently commissioned evaluation also requires the specified performance. |

### C.3.3:5 - Solution — Compare Identity, Then Relate Distinct Kinds

1. **Compare kind definitions.** Recover source and receiving candidate domains, membership distinctions, and continuity rules. A changed locality or scheme prompts this check; it does not decide it.
2. **For the same kind, skip the bridge.** Use the receiving declaration and KB-04. For a population check which qualifying cases the source could omit (§7.2). If the receiving rule or commission calls for a current or independent examination, carry it out on its own terms. Changing practice, team, source, scheme or wording alone requires no bridge.
3. **Open a bridge only for two distinct kinds.** A `KindBridge` occurrence is an obtaining direct relation between one source kind and one target kind. Its directional predicate states the correspondence and definedness required by the named receiving use. Identify each kind independently under C.3.1. To propose a correspondence, take one condition the recipient checks. What could establish it or rule it out? Follow the candidate to the point where the supplier classifies it. Look for the observation, rule or event that would establish that condition there. Check that it concerns the same candidate at the relevant time, or derive the connection to the receiving candidate. Try expressing the target test using what the supplier keeps. Where a condition is missing, see whether the source criterion at least implies a positive or negative answer in part of the range. Trace what the supplier classifies or records through the resulting mapping. Hold fixed just what the recipient would get from the import. Vary the source cases within the rules while keeping that result fixed. A change in the required finding reveals a limit on using the import alone (§6.4).
4. **Keep the assertion separate.** A C.2.1 bridge-assertion episteme designates the relation when needed and carries paired `KindSignature` editions, mapping rule, selected order-preservation results, loss notes, evidence, and admitted use. Include `CL^k` when the consumed assurance or calibration account requires it. A card, row, F.9 relation, or publication does not make the bridge obtain.
5. **For candidate-bearing use, evaluate the receiving candidate.** First establish admissibility under the receiving signature and slice (§6, KB-04). For an admissible request, return `true`, `false`, or `unknown` from the target criterion. A supported source fact can determine that answer if its implication for this candidate, criterion and slice is established. Reuse those grounds. Where the mapping loses a difference the target criterion needs, retain the uncertainty or obtain the missing fact.
6. **Route consequences narrowly.** When a receiving claim relies on the obtaining bridge, apply only the justified `CL^k` consequence to R. Scope and any sense relation retain their own objects and rules; F and G do not change.

The ordered kind pair determines the relation occurrence. Check correspondence for the receiving use. A different use, scheme or signature can change what the same pair supports (§6.2).

`KindBridge` is the direct relation kind governed here under A.6.REL. This spelling does not by itself admit a public dependent U-kind named `U.KindBridge`. If admission later matters, E.24.UK must close it separately.

### C.3.3:6 - Norms & Invariants (normative)

> The **KB‑01…KB‑12** rules below govern kind correspondence.

#### C.3.3:6.1 - Direct Relation Subject and Scope

**KB-01 (Distinct participants and obtaining).** One `KindBridge` occurrence has exactly two ordered participants: an independently identified source kind and an independently identified distinct target kind. It obtains only when its directional correspondence predicate holds within declared definedness. A different locality, label, scheme, or extension supplies no bridge. Signatures, assertions, evidence, `CL^k`, loss notes, and slices are not participants.

**KB-02 (No Scope or sense substitution).** A `KindBridge` maps neither Claim/Work scope nor local wording. Scope translation uses A.2.6 when the receiving claim consumes it. An F.9 relation is added only for a current distinct-sense use. Neither channel is required merely because a kind bridge exists.

**No blended score.** Scope congruence, sense-relation loss, and kind congruence remain separate. Do not aggregate them into one interoperability score.

#### C.3.3:6.2 - Settlement, Assertion, and Identity

**KB-03 (Direct settlement).** The C.3.3 settlement SHALL make recoverable:

1. ordered source-kind and target-kind participants and the proof that they are distinct;
2. the directional correspondence predicate, applicability, and definedness; and
3. participant-determined occurrence identity for that ordered pair.

The separate bridge assertion states whether obtaining is affirmed, denied, or unresolved; only an affirmative assertion may designate an obtaining occurrence. It also names the declaration and scheme editions used to interpret the predicate, selected source and target subkind facts, preservation/collapse/non-preservation/unknown results, loss, evidence, and admitted use. Include `CL^k` when the consumed assurance or calibration account requires it.

Another assertion, mapping expression, card, signature, scheme edition, or publication does not create another relation occurrence. A changed interpretation prompts a renewed obtaining test. If the same ordered participants and correspondence continue, the same relation continues; if not, the prior obtaining claim is no longer current.

**KB-04 (Receiving classification).** Check admissibility for the receiving candidate, signature edition and slice. `not-applicable` forms no classification judgment. Unresolved admissibility leaves the check open (C.3.2 §6). For an admissible case, use `true`, `false`, or `unknown` under the receiving criterion. An earlier answer can settle that judgment when its conditions still hold, or when an established correspondence makes its result sufficient under the target criterion. If the target distinguishes cases that the earlier result leaves open, obtain the needed grounds or return `unknown`. An unavailable bridge limits conclusions that depend on it.

#### C.3.3:6.3 - Order & Monotonicity

**KB-05 (Monotone order).** To claim that source fact `SubkindOfObtains(k1, k2; sourceRS)` survives transfer, identify its two target endpoints. For each endpoint that changes kind, establish the directional `KindBridge` from source to target. For an endpoint that remains the same kind, establish identity under the two declarations. Establish `SubkindOfObtains(k1', k2'; targetRS)` using the target criteria or its closed-domain test (C.3.1). If another claim relies on that order, check separately that the premises it needs survive the transfer. Identify a target `R_sub : U.SubkindOf` occurrence only when its identity matters to the receiving use.
**KB-06 (No inversions).** A bridge assertion MUST NOT state preservation when the mapped target order is inverted. If `SubkindOfObtains(k2', k1'; targetRS)` holds for distinct mapped kinds and the required forward fact `SubkindOfObtains(k1', k2'; targetRS)` is established not to hold, state non-preservation and the loss. If the required target order cannot be settled, state `unknown`; do not turn non-settlement into either preservation or inversion.
**KB-07 (Collapse semantics).** A bridge assertion may classify selected source subkind distinctions as collapsed when several source kinds correspond to one target kind. The assertion SHALL designate the affected obtaining `U.SubkindOf` relations and state the lost properties; the direct bridge relation does not alter either local order.

#### C.3.3:6.4 - Congruence & Assurance

**KB-08 (Kind congruence and KindAT neutrality).** For `CL^k`, state which properties and order relations the correspondence preserves for this use (§8.3). Establish the evidence separately. F.9’s CL rates support for a sense correspondence, so its numbers do not rate preservation of kind distinctions. The bridge-assertion episteme labels it kind-congruence. KindAT remains editorial under C.3.5 and independent of `CL^k`.
**KB-09 (Effect on R only).** After receiving admissibility has been checked and the receiving judgment for an admissible candidate has been established, a claim that relies on both that result and an obtaining KindBridge may apply only the bridge assertion's justified monotone `Ψ(CL^k)` consequence to R, alongside any independently established scope-relation consequence. A `not-applicable` candidate forms no judgment; `unknown` stays `unknown`; F and G do not change.
**KB-10 (Chaining).** A minimum over comparable link assessments reports the lowest link rank on their common scale and calibration question. It does not by itself assess the composed correspondence. For a receiving use that depends on preservation through the chain, recover the mappings and intermediate interpretations, establish their joint definedness, and check that the required source distinctions survive every link and the composition. Keep each obtaining KindBridge and its assertion distinct. Return the preserved structure and any losses. Identify what the recipient still cannot establish. Where an essential distinction is unavailable, use another correspondence, a narrower application or additional grounds.

**Where is the distinction lost?** Start with the exact question to be answered from the transferred information. Take two admissible source cases requiring different answers. Follow what the recipient could receive from each through the chain, including any information carried alongside the mapped kinds. Where can the two first give the same complete input to the next step? Any further step using only that input can give the same result in both cases. To recover the distinction, carry the deciding fact past that point or find an independent source the recipient can use in time. The latter can restore an answer without establishing that the chain preserved it.

For an exact answer, work backwards from each reachable final input. If all compatible cases require the same answer, the information determines it. To deliver it, try reconstructing one such case and applying the rule, or deriving the answer directly from the input. Allow time for the recipient to do this (§5 and C.3 §5). If compatible cases require different answers, the input cannot settle the question. Check which intermediate values the earlier mappings can actually produce. A later mapping can preserve differences elsewhere while erasing every difference in the range it receives.

For example, take the order `0 < 1 < 2`. Let each of two successive maps take 0 and 1 to 0, and 2 to 1. Each is monotone and preserves some distinction. The second receives only 0 and 1, so the composition is constant.

Conversely, an established composition that preserves the required common structure remains usable. A local law may derive a composition characteristic from a minimum when its domain and preservation argument justify that law; there is no universal chain-minimum rule. Any numerical consequence for R still requires the receiving model under C.2.2 and B.3.

#### C.3.3:6.5 - Loss Notes & Definedness

**KB-11 (Loss notes).** The bridge-assertion episteme SHALL state which `KindSignature` invariants are not preserved, which obtaining source `U.SubkindOf` relations are collapsed or not preserved, and any higher-equality caveats. These claims do not rewrite the source or target kinds.
**KB-12 (Definedness and guard use).** The bridge predicate and assertion SHALL state definedness. Outside it, a receiving guard declines that bridge use. Independently, receiving classification keeps `not-applicable` or its admissible `true`, `false`, or `unknown` result; bridge inapplicability rewrites none of them.

### C.3.3:7 - Interactions (informative)

#### C.3.3:7.1 - With Scope and Sense Relations

A receiving use may need none, one, or several independent relations:

- an A.2.6 scope relation when the claim's admitted extent is translated or compared;
- a C.3.3 `KindBridge` when two distinct kinds are directionally related; and
- an F.9 relation when distinct local senses are related for a bounded use.

Open only the channels the receiving claim consumes. Keep their definedness, losses, and R consequences separate.

#### C.3.3:7.2 - With Receiving Classification

For a named candidate apply KB-04 under the receiving `KindSignature`. Author a new signature separately if the mapping calls for one.

**Who else could qualify?** Which members of the receiving kind could the supplier miss? Find out how each needed candidate could reach you (C.3 §5). Suppose the supplier only releases whole groups. If there is one partition, request each group that could contain a required case. With two partitions, you may be able to pay less.

* There are finitely many batches. Each case belongs to one row and one column. Its record comes with either batch and bears the same identity in both. These are the only sources. You must obtain every required record. Choose once, before learning which cases occur. All requests can be met together at fixed additive nonnegative fees.
* Mark each crossing where a required case can occur, even if some cannot occur together. Request rows and columns covering every mark, counting duplicate deliveries once. An uncovered mark allows a missing case. Establish that the source itself would receive the case.
* For equal fees use [matching and cover](109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms433---who-can-use-the-limit-we-found). For unequal fees use the [minimum cut in C.40 §4.11.2](122-c-40---develop-branching-search-from-reusable-material.md#c404112---which-child-can-we-test-with-the-means-we-still-have). Give each source-to-row and column-to-sink arrow capacity equal to its fee. At each mark draw a row-to-column arrow of capacity greater than all fees combined. **Buy rows on the sink side and columns on the source side.** A row-to-column arrow crosses forward exactly at a missed mark. Buying all rows costs less than one such arrow. Thus every minimum cut gives a cheapest cover and every cover yields a cut at its price.

**What if we do not know all the crossings?** Start with those shown possible, even in different admissible situations. Find a cheapest cover for those marks. Its price is a lower bound. Try to construct a required case with both groups unbought. If successful, add that mark and choose again before ordering. Each return adds a new crossing. Ruling out all such cases proves optimality. An unsuccessful search alone leaves it open. For a sufficient order cover the known marks and all crossings still in doubt. If its price meets the lower bound, stop. If the least price is required, close any gap or report it. For optional inquiry, compare its burden with the saving still possible.

If a source cannot supply a missing candidate at all, change where you look or what you can generate (C.40 §§4.2.1, 4.11). If only counts are available, [C.3.2 §7](16-c-3-2---kind-intent-membership-judgment-and-extension.md#c327---extension-as-representation) examines what can still be inferred. Inferring membership cannot meet an order for an original record.

#### C.3.3:7.3 - With Kind-use Adaptations

For the same kind, select the receiving C.3.4 declaration. When it is applied to a candidate, establish the result under its constraints using KB-04. For distinct kinds, recover the obtaining `KindBridge`, its assertion, the receiving adaptation declaration, and any correspondence needed for differences in constraints or bindings. Check what the source adaptation result warrants under those conditions.

#### C.3.3:7.4 - With Guards

A typed receiving guard first determines whether the same kind continues or a distinct-kind bridge is current. When the guard's use is candidate-bearing, it checks receiving admissibility and, when admissible, the judgment under the receiving criterion. It independently checks any scope or sense relation the claim consumes and applies only justified consequences to R. `not-applicable`, `unknown`, absent bridge, and guard refusal remain different results.

### C.3.3:8 - Authoring, Review & Rating Guidance (informative)

#### C.3.3:8.1 - Authoring a KindBridge assertion

* Compare kind definitions first (§5). For distinct kinds prefer a suitable existing target. Author a needed new declaration before asserting the bridge.
* Name the relevant standards, editions and environmental conditions. Give the direction, the properties preserved, relaxed or lost and the order facts needed. Mark unresolved order claims `unknown`.
* Say what the loss changes. For example, “The catalogue groups electric vehicles with combustion vehicles. The import also drops battery readings, so we can no longer select by battery health from these data.”
* Show which target condition follows from which source facts. Justify any required `CL^k` against the chosen anchors using preserved properties and actual losses.

#### C.3.3:8.2 - Review prompts

1. **Identity checked first?** Same kind reused without a bridge, or two distinct kinds and the obtaining correspondence shown? Add Scope or F.9 relations only when the receiving use consumes them.
2. **Check the order claims.** Any `⊑` inversions? Collapses disclosed?
3. **Is the `CL^k` rating supported?** When rated, can you recover it from the anchors and the stated losses (§8.3)?
4. **Loss consequences clear?** Could two cases need different answers and give the same information after transfer (§6.4)? Could a required case be missing altogether (§7.2)? Do the losses change the justified inference, require more grounds or leave the intended use adequate?
5. **Definedness area clear?** Outside it, does the guard decline this bridge use while preserving the independent classification result?
6. **Reliance consequence justified?** Any numerical change to R needs its receiving model; F and G remain unchanged.

#### C.3.3:8.3 - Rating `CL^k` (rules of thumb)

* **High.** Equivalent signatures for the use, possibly up to isomorphism. Required order preserved, losses cosmetic.
* **Medium.** Some invariants relaxed or lost, some subkinds collapsed, required order facts preserved.
* **Low.** Properties diverge, order lost or only names match. A bare match of names still needs a correspondence predicate that holds (KB-01). Narrow the use or repair the correspondence if needed. For a numerical effect on R apply KB-09 and the receiving model (C.2.2, B.3).

### C.3.3:9 - Worked Examples (informative)

#### C.3.3:9.1 - Vehicle → TransportUnit (manufacturing)

A catalogue editor imports a factory's vehicle classifications. Can a query over transport units include passenger transport units? Can the editor select units by battery health?

Source kinds `Vehicle` and `PassengerCar`, target kinds `TransportUnit` and `PassengerTransportUnit`, and their declaration editions are independently identified. One KindBridge relation obtains from `Vehicle` to `TransportUnit` and another from `PassengerCar` to `PassengerTransportUnit` under the pinned scheme editions.

Suppose the target definition requires every passenger transport unit to qualify as a transport unit (§6.3). The bridge assertion records that source fact `SubkindOfObtains(PassengerCar, Vehicle; sourceRS)` is preserved by target fact `SubkindOfObtains(PassengerTransportUnit, TransportUnit; targetRS)`. Under the declared correspondence, the separate source subkinds of battery-electric and combustion-only passenger cars both map to `PassengerTransportUnit`. The assertion records this collapse and the loss of battery-health data and limits the mapping to `registryAPI v1.4` in the selected time window.

The editor checks receiving admissibility and classification under KB-04. The preserved order allows inclusion of passenger transport units. Any scope translation has its own grounds. The kind correspondence leaves F and G unchanged.

**Now require the original battery test record for each unit that could need service.** Two units with different battery health can have the same imported classification. The factory supplies records in batches by model or by depot (§7.2). Suppose the only possible model and depot pairs for the affected units are R–D, R–E and S–D. The R and D batches cost 2 each. S and E cost 5 each.

Request R and D for 4. Match duplicates by unit and test. Can we spend less? R–E requires R or E, and S–D requires S or D. These two demands share no batch, so together they cost at least 4. If S could also have reached E, our order could miss a test record. Order both models for 7. Covering the disjoint pairs R–D and S–E costs at least that much. If S at E was never tested, no choice of batches can recover that missing result.

#### C.3.3:9.2 - Same AuthenticatedRequest kind across services — no bridge

The frontend and gateway use the same request domain, signature-validity condition and membership distinction. A trusted earlier judgment suffices for the same request if it covers the gateway’s criterion and validity window. If a rule or a separate commission calls for the gateway to verify the request itself, that check is still due (§5). The name `x-auth` may need a C.3.4 vocabulary binding. Use F.9 only for distinct local senses. Neither spelling nor the service boundary creates a kind or bridge.

#### C.3.3:9.3 - AdultPatient across jurisdictions (clinical)

In this example the minimum age is 18 for `AdultPatient` and 21 for `AdultPerson_Y`. The bridge assertion states the jurisdictional editions and the loss. A source pass on the same date establishes the lower bound of 18, leaving ages below and above 21 possible. Suppose the other target conditions hold. A source judgment compatible with both 20 and 22 on the target date leaves the receiving judgment `unknown`. A guard requiring a positive result can refuse use. Any admitted evidence settling the threshold will do, for example a lower bound of 22. A separately required birth-date record remains due.

### C.3.3:10 - Anti‑patterns & Remedies (informative)

| Anti‑pattern                                 | Why it’s wrong                         | Remedy                                                                              |
| -------------------------------------------- | -------------------------------------- | ----------------------------------------------------------------------------------- |
| One interoperability score, or mandatory scope-plus-kind bridges | Blurs independent channels and invents unused relations | Open only the Scope, kind, and sense relations consumed by the receiving use; keep their losses and R consequences separate |
| Claiming preserved `⊑` while inverting order | Makes typed reasoning unsound          | Mark as **not preserved**; add **loss note**; consider adapter or subkind redesign  |
| Hiding collapses | Overstates coverage | State the collapsed subkinds and their consequence for the receiving use; apply only a justified R consequence. |
| Implicit latest mapping | Non-deterministic and non-auditable | Pin both scheme editions and the mapping-rule edition in the bridge assertion; outside bridge definedness decline that bridge use without changing an independently obtained receiving result. |
| Using KindBridge to widen G                  | Conflates kind correspondence with claim-scope translation | Keep Scope edits in **USM** (ΔG±); KindBridge never widens Scope                    |
| Adjusting F/G for poor `CL^k`                 | Violates F–G–R & USM separation             | Route consequences to **R** only; consider narrowing Scope or adding adapters       |

### C.3.3:11 - Conformance Checklist

| ID | Requirement |
| --- | --- |
| **KB-01** | A locality or scheme change first triggers kind-definition comparison. A bridge has ordered, independently identified distinct kind participants and an obtaining directional correspondence predicate. |
| **KB-02** | A KindBridge maps neither Scope nor sense; add A.2.6 when the receiving use needs a scope relation, and F.9 when it needs a sense relation. |
| **KB-03** | Participants, distinctness, direction, predicate, applicability, definedness, and participant-determined identity are recoverable. Scheme/signature/assertion/card/publication editions qualify interpretation or reliance but do not reidentify the occurrence. |
| **KB-04** | Establish receiving admissibility and the three-valued judgment for an admissible candidate. Show why an earlier result applies, why further grounds are needed or why a separate evaluation is required. A bridge refusal affects the use that depends on it. |
| **KB-05** | An order-preservation assertion names the source and target subkind facts and establishes identity or a directional bridge at each endpoint. |
| **KB-06** | Inversion is non-preservation with loss; unsettled order remains unknown. |
| **KB-07** | Collapse designates affected source order facts and lost distinctions without rewriting either kind order. |
| **KB-08** | `CL^k` is an assessment in the bridge assertion and does not alter kind identity, formality, scope, or abstraction facet. |
| **KB-09** | Reliance applies only justified `CL^k` consequences to R; admissibility, F, G, and classification truth stay unchanged. |
| **KB-10** | A comparable-link minimum remains a link summary; a claim about composed correspondence establishes joint definedness and preservation of the distinctions required by the receiving use, keeping occurrences and assertions distinct. |
| **KB-11** | Loss notes state non-preserved criteria or subkind facts and do not change either kind. |
| **KB-12** | Definedness is explicit; outside it the guard declines that bridge use while independent receiving classification keeps its own result. |

### C.3.3:End
