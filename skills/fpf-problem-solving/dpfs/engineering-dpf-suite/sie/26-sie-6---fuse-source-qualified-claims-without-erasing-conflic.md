## SIE.6 - Fuse Source-Qualified Claims without Erasing Conflict

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `SourceQualifiedClaimFusion@Use` that preserves each source claim, subject and any relied-on identity premise, scope, interval, authority, uncertainty, derivation, and relation to other claims, then returns a qualified view, explicit conflict, non-comparability, or unresolved result for one receiving use.

### SIE.6:1 - Problem Frame

**Use this when** a receiving answer must combine claims from separately governed sources and a simple union, priority rule, average, overwrite, or “golden record” would hide differences in meaning, subject, time, authority, or uncertainty. The recognizable failure is one clean value whose provenance can be displayed but whose conflict or non-comparability can no longer be recovered.

For one receiving question, state the source claims and the subject relation it requires. The first result is either a qualified view with its derivation or a conflict, non-comparability or unresolved branch.

The receiver can interpret the answer and its grounds. Do not use SIE.6 to decide domain truth, authoritative value, survivorship, risk acceptance, or action. The authorized domain or receiving participant may use the composition to choose. Preserve the basis for that choice.

### SIE.6:2 - Problem

Claims that share a field name can concern different concepts, entities, grains, intervals, or authority scopes. Claims that do concern the same entity can disagree without either being malformed. A timestamp does not settle whether one claim supersedes another; a source rank does not explain why the rank applies; and an average can be meaningless across different measurement definitions.

If composition silently collapses these differences, later validation can test only the fused value. It cannot test the losing claim, the identity premise, the conflict rule, or the receiver's permitted use. Provenance survives as a list of sources but no longer constrains meaning.

### SIE.6:3 - Forces

| Force | Tension |
| --- | --- |
| Simplicity | Receivers may prefer one view even when the source claims warrant several qualified rows or an explicit conflict. |
| Authority | Some sources are authoritative for bounded claims, while no source may own the whole receiving question. |
| Time | Newer claims may supersede older ones, while differing intervals, effectivity, or observation times can make them jointly informative. |
| Identity | Composition needs a subject relation, while an unresolved identity premise must stop only the dependent branch. |
| Uncertainty | Quantification can support comparison, while unlike confidence, status, or evidence forms should not be normalized without warrant. |
| Performance | Precomputed canonical values are convenient, while preserving source-qualified alternatives and derivation costs storage and query work. |

### SIE.6:4 - Solution

Compose claims only after their meanings, subjects, scopes, intervals, authority, uncertainty, and provenance are explicit. Classify the relation among claims before applying a rule. Preserve the source claims and any relied-on identity premises in the result. Return a qualified view only under a stated rule and use boundary; otherwise return conflict, non-comparability, or unresolved.

#### SIE.6:4.1 - Pattern-Use Unfolding

1. **Name the receiving question and any action the answer must support.** State what the composed answer may change and which outcomes are acceptable: one qualified row, several rows, conflict, non-comparability, unresolved, or stop.
2. **Identify the source claims.** Reference `SIE.2` rows and `SIE.4` correspondences. Record each proposition or data-derived claim, scope, interval/effectivity, units, status, uncertainty, derivation, source, and authority.
3. **Bind the subject relation needed by the use.** Reference `SIE.5` when composition depends on claims concerning the same entity. For separately attributed claims about distinct subjects, preserve their subjects and attribution. Keep an explanation of unused identity only when it affects interpretation or later reliance. A correspondence alone does not establish subject identity.
4. **Test comparability.** Try stating each claim for the same proposed comparison. Reconstruct what each side counted, observed or authorized, for which subjects, units and times. A common unit may still count stock on one side and promises on the other. Keep any conversion and its limits visible. Preserve non-comparability as a result.
5. **Classify the claim relation.** Distinguish compatible conjunction, refinement, overlap, duplication, supersession under a justified rule, contradiction, non-comparability, and unresolved relation. Where the claims can be compared, try to describe a case that satisfies both. Failure to find one is inconclusive. To establish a conflict, show what one claim requires that the other rules out, accounting for uncertainty and any shared assumptions. For refinement, compare what the two claims permit for the same receiving question under the established interpretation. Match their subjects, meanings and applicable times or conditions. Show a case the proposed refinement admits and why every such case satisfies the earlier claim. To establish a strictly narrower answer, identify an answer to the receiving question that has been ruled out. A later report about a different time can instead supersede an earlier report for a current decision under the applicable rule.
6. **Choose a bounded composition rule.** Examples include retaining all qualified claims, selecting one claim under an explicit domain authority/effectivity rule, deriving a new claim through a stated calculation, or returning conflict. Choose from the receiving operation. For a threshold, use the admissible joint values to bound the quantity that actually matters. For a common action, keep options the receiver can take under the terms in every case still indistinguishable at the decision. Check what evidence of the claims the receiver can pass on with that action. For a guarantee, require success in each of those cases. For a target fraction, apply the [same test as the recipient](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie141---pattern-use-unfolding) to the results of the rule over the agreed population. [Which of those options can the participants carry out together?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain) For a list of individual claims, retain the distinctions needed to settle membership. Explain any loss that affects reliance.

   **Can one claim settle just one side of the question?** For the same subject and time, work out what must be true whenever the receiving test succeeds. A source that rules out a necessary condition can rule out a candidate even if it could never justify acceptance. To see what you still need, keep the source answer fixed and vary what the two rules treat differently. Take one case that passes and one that fails. Trace the difference to what the source counted or excluded. Try a further question about those items. For a definite answer, check that each possible outcome, including silence where possible, with what the recipient already knows, leaves only passing cases or only failing ones. Several checks may be needed. Check whether the receiver needs that distinction before seeking it (F.9:4.2, SIE.4).
7. **Construct the qualified output.** Include the source claims or stable references, applied rule, any relied-on identity premise, derived value if any, provenance/trace, authority boundary, uncertainty, conflict/non-comparability status, and permitted receiving use.
8. **Expose failure and challenge.** Define missing-source, stale-source, unresolved-identity, incompatible-unit, contradictory-authority, and unsupported-default branches. Do not convert them into null or a chosen value without the contract's permission.
9. **State downstream and reopen conditions.** Identify mappings and interfaces that consume the composition and the source, identity, rule, authority, or use change that reopens it.

#### SIE.6:4.2 - Record the Result

| Composition position | Required content |
| --- | --- |
| receiving use | question, any action served, acceptable output branches |
| source claims | propositions or data claims, meanings, subjects, scopes, intervals/effectivity, units, status, uncertainty, source and derivation |
| identity premise | referenced `SIE.5` disposition when composition relies on identity; an explanation of unused identity only when it affects interpretation or later reliance |
| comparability | compatible dimensions and any difference that prevents comparison |
| claim relation | conjunction, refinement, overlap, duplicate, qualified supersession, contradiction, non-comparability, unresolved |
| composition rule | rule, authority/evidence basis, conditions, rejected alternatives, semantic loss |
| output | qualified view or explicit conflict/non-comparability/unresolved result, provenance/trace, permitted use |
| downstream and reopen | mapping/interface references, failure branches, changes that reopen the composition |

#### SIE.6:4.3 - What Changes in Practice

The team stops treating a canonical value as the natural output of integration. A receiver can see why claims were combined, retained separately, or stopped, and can return to the source, identity, authority, or rule that changes the answer.

### SIE.6:5 - Archetypal Grounding - Provider Availability Claims

Two providers expose availability for the same buyer-recognized product family. Provider A returns `onHand = 12` at 10:00; Provider B returns `availableToPromise = 9` at 10:02. A purchasing integration initially proposes a single `available = 21` value.

The source inventory shows that `on hand` is current physical stock before reservations, while `available to promise` is the quantity B can offer under its reservation rules for the stated horizon. That figure alone does not establish a commitment to this buyer. The values are not additive and are not globally equivalent. A product-family correspondence exists, but individual inventory objects are not asserted identical.

| Claim relation question | Constructed result |
| --- | --- |
| Can the two values be summed? | non-comparable for summation because definitions, allocation rules, and authority scopes differ |
| Which provider can supply eight units now? | For one source, establish that one provider can deliver eight units of the right product now on the buyer’s terms. If the buyer needs a commitment, also check that the provider has made it for this order. For a complete list, settle both providers under their own rules. Use A's reservations and B's promise horizon where their values determine eligibility. |
| What if Provider A reports 12 and a later status reports 4? | classify by source occurrence, observation interval, and justified supersession rule; retain both claims and derivation rather than overwriting silently |
| What if product identity is unresolved? | retain the `SIE.5` alternatives. If there are admissible bindings and all of them give the same answer to the buyer’s question, return it with the identity limit. Withhold an individual match or recommendation that changes with the binding |
| What if one API times out? | return available source-qualified rows plus an incomplete-result flag if the contract permits; never substitute zero |

**Example of deriving the missing comparison.** Suppose the buyer needs to know whether A had at least eight units free at 10:00. Take one product in one stock pool. Under A's rule for this example, every unit on hand was either reserved or free, never both, and only units on hand could be free. Fewer than eight on hand would settle a negative answer. With twelve on hand, four reserved would leave eight free and five would leave seven. Ask A whether at most four of those twelve units were reserved at that instant. Either answer settles this question. An exact reservation count would add nothing to this decision.

If both providers' systems display `available`, qualify each heading by what its source counts. For the inference above, the narrower test is “at least eight free” and the broader test is “at least eight on hand” **for A at the same instant**. The rule for A warrants this inclusion. B's figure of nine concerns another provider and may cover a different horizon. Check the horizon (SIE.11:5.2). For example, B might count an inbound delivery that will arrive tomorrow. To name one supplier now, stop if B alone meets all the buyer's terms. To list every eligible supplier, check A as well, including whether its earlier balance still applies.

The interface can return two qualified provider rows, explicit non-comparability for arithmetic aggregation, and a missing-source branch. Purchasing owns supplier choice and risk acceptance.

### SIE.6:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | A source priority table silently decides truth or business action. | Name the authority and claim scope for every selection or supersession rule. |
| Architecture | The target schema requires one value and erases alternatives. | Change the output shape or expose conflict/non-comparability as first-class branches. |
| Ontology/Epistemology | Data values, claims, facts, and decisions collapse. | Record propositions, scope, uncertainty, derivation, and receiver decision separately. |
| Pragmatics | Every disagreement becomes an elaborate dispute. | Check the subjects and periods. What could the recipient conclude from each claim and from the claims together (§4.1)? Classify only relations that can affect the answer, its required grounds or the use of the claims. Retain independent claims without forced comparison. |
| Didactics | “Fusion” is read as merge or averaging. | Show examples where the correct fusion is a qualified set, conflict, or non-comparability. |

### SIE.6:7 - Conformance Checklist

- [ ] The receiving question and every allowed output branch are explicit.
- [ ] Source claims retain meaning, subject, scope, interval/effectivity, units, status, uncertainty, source, and derivation.
- [ ] Every load-bearing subject identity premise is referenced and tested.
- [ ] Comparability is judged before aggregation or selection.
- [ ] Compatible, refining, overlapping, duplicate, superseding, contradictory, non-comparable, and unresolved relations are distinguishable.
- [ ] A composition rule states its authority/evidence basis, conditions, rejected alternatives, and loss.
- [ ] Source claims remain recoverable from the output.
- [ ] Missing, stale, unresolved-identity, incompatible-unit, contradictory-authority, and default branches are explicit where applicable.
- [ ] The result does not claim domain truth, authoritative value, preference, authorization, or action beyond its source and receiver boundaries.

### SIE.6:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Last write wins | State why time establishes supersession for this claim and interval; otherwise retain both. |
| Trusted source always wins | Name the scope of the source’s authority and preserve losing claims and conflict. |
| Average the values | Establish compatible meaning, subject, unit, interval, and aggregation semantics first. |
| Null means zero or absent | Preserve missing, unavailable, unknown, not applicable, and zero as distinct branches. |
| Provenance after fusion | Keep source claims and derivation as inputs to the composition, not decoration on the result. |
| One canonical fact | Return a qualified view only when the use and authority rule warrant it; otherwise return plural claims or conflict. |

### SIE.6:9 - Consequences

Receivers obtain explainable views and conflict branches. Corrections can target the source claim, identity premise, composition rule, or receiving use without reconstructing an opaque golden record. Different receiving uses can justify different bounded views of the same preserved claims.

The cost is richer output and explicit rule ownership. Some applications must handle plural, incomplete, or conflicting results instead of one scalar value.

### SIE.6:10 - Rationale

A source claim asserts something about a subject within a stated scope. Composition is a new derivation whose premises and authority must remain inspectable. Preserving the inputs is what makes conflict, correction, and changed-use replay possible.

### SIE.6:11 - SoTA-Echoing

The best-known line combines claim individuation, provenance, authority-aware data integration, and explicit uncertainty. The serious default is master-record survivorship or source ranking. Those Methods can be valid under an authorized MDM use, but they are defective as a universal semantic-integration default because they hide non-comparability and transfer authority. SIE.6 adapts the line by making the qualified composition or explicit conflict the domain result.

| Source line | Adopt, adapt, or reject | Role and limit |
| --- | --- | --- |
| Current FPF `C.2.1` | adopt | Keeps claims as distinct representational objects; SIE supplies the cross-source use composition. |
| Current FPF `A.10` | adopt | Governs claim-bound evidence and provenance reliance; evidence law does not choose the domain truth or action. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | adapt | Supports derivation, attribution, revision, and invalidation traces; provenance alone establishes no truth, priority, or comparability. |
| MDM survivorship and golden-record practice | adapt only under direct authority | May supply an authoritative-value result for a bounded domain; SIE preserves its source and scope rather than generalizing it. |
| last-write, average, or global source-rank defaults | reject as universal | Each may be a justified local rule, but none is semantically safe without compatible claims and authority. |

**How much agreement does the buyer need?** In §5 one authoritative figure for free stock would let the buyer check several thresholds for the same product, pool and time. For one threshold, a bound can save the work of obtaining that figure. When the bound leaves the order open, ask about the reservations that could change the answer. Even agreement on eligibility can leave a choice of provider open. [Can the buyer give one instruction that will work?](33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain)

Reopen when a source claim, identity premise, authority rule, interval, uncertainty model, or receiving use changes, or when representative conflict cases cannot be expressed without hiding action-changing information.

### SIE.6:12 - Relations

- `SIE.2` supplies source claims, meanings, editions, authority, provenance, currentness, and gaps.
- `SIE.4` supplies the qualified correspondences needed to compare claim predicates or values.
- `SIE.5` supplies load-bearing subject identity dispositions; claim conflict does not alter those identities by itself.
- `SIE.7` may implement the qualified composition rule but must preserve its branches and trace.
- `SIE.9` determines how to report qualified views, plural claims, conflict, non-comparability and incomplete information from a source under each recipient’s disclosure terms.
- `SIE.10` tests the composition rule and negative branches. MDM, domain, and application owners retain truth, value, preference, authorization, and action.

### SIE.6:End
