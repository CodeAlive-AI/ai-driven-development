## F.9 - Relate Local Meanings across Contexts (Alignment and Bridge)
> **Type:** Pattern
> **Status:** Stable

**What relation between these two local meanings would answer the question? What can the recipient infer from it?**

**Type:** Architectural pattern.
**Normativity:** Normative.
**Builds on:** F.17 for exact scheme-based `SchemeSenseCell` identity and `SenseCellAddressRef`; F.18 for designation selection; C.2.1 for assertion and description-episteme identity; F.0.1 for recovering each source-local meaning before proposing a relation between the two; F.7 and F.8 for downstream naming and reuse decisions.

**Coordinates with:** A.6.REL for demand-driven occurrence individuation; C.2.1 for assertion, occurrence-description, and Card identity; E.24.PUB for publication occurrence, form, and carrier; A.10 for descriptive evidence-provenance paths citing independently established direct relations and for local reliance dispositions; B.3 for actual named assurance claims and their bounded `AssuranceResult` values; E.10.ROLE for claim-bearing source wording with *role*; A.2, C.3, F.4, F.5, and A.2.1 for local system-role kinds and assignments; A.13 and A.15.1 for the performers credited at the claimed scale and the independently admitted Work; F.6 only for a Bridge use that explicitly relies on precise assignment-bound attribution; A.6.5 for relation-slot discipline; C.29 for mathematical-lens use; A.6.3.CSC for controlled coarsening; C.26.1 for probe effects and C.26.2 for what a report can establish about how an identified collective system acted.

**Plain entry cues (informative).** Context-to-context translator; sense bridge.

### F.9:1 - Intent and applicability

**Intent.** Govern one actual semantic `Bridge` relation between two exact F.17 `SchemeSenseCell` values from different semantic contexts. Keep that occurrence separate from every assertion, Bridge description episteme, Bridge Card, registry record, publication occurrence, publication form, presentation carrier, bounded-use claim, evidence or assurance relation, and object created when a proposed use is performed.

**Applicability.** Start with the claim the recipient needs. Comparing two standards can call for a relation between their terms, an account of how their rules apply together, or a decision about one job. Use F.9 for a correspondence or difference between local senses. F.0.2:4.1 helps construct the cross-source account if that is what the recipient needs.

**Primary EntityOfConcern in plain terms.** One actual correspondence or difference between two exact local senses. This pattern concerns the direct `Bridge` occurrence, not a card, context, transport chain, work process, local system-role kind, assignment occurrence, evidence item, or global meaning layer.

**First move.** Find the words in each source that matter to the requested answer or its grounds (F.0.1). To propose a correspondence, compare what each meaning requires. Could one apply where the other does not (§6.1)? For meanings of different kinds, look for an action, participant, property or condition with a counterpart in both accounts (§6.2). Establish the relation under its own predicate. If the question concerns a proposed use of that relation, judge the use separately, with its direction, correspondence rule and tolerated loss.

For that bounded-use claim, check ordinary reliance under A.10; use B.3 only when an actual named assurance claim is current. If the use happened, recover its Work, assertion, publication, relation, operation application, or other object under its subject pattern. Add a Bridge Card only when a reusable package is worth maintaining.

**Primary working reader.** An author, checker, or practitioner deciding first whether a cross-local semantic relation obtains and then whether it supports one named use.

**Use this when.** Use F.9 when a receiving claim needs an exact semantic relation between two local senses whose `<ReferenceScheme, LocalSenseClaim>` interpretation bases differ. Different schemes, identical spelling, a mapping implementation, or a request for comparison does not establish that relation.

**What goes wrong if missed.** Teams turn shared labels and convenient mappings into silent equivalence, substitution, structural inference, status transfer, classification under a local system-role kind, or assignment to it. They also mistake evidence about a proposed use, or a card, for the relation itself.

**What this buys.** A reader can see which relation is true, which proposed use is being judged, what evidence supports reliance on that judgement, and whether any downstream act happened. Those facts can change independently without silently merging local meanings.

**Not this pattern when.** Skip F.9 within one semantic context or when the live question is a local system-role kind, assignment occurrence, performed-work attribution, evidence use, status use, source use, publication, assurance, authorization, a gate, a decision, or a mathematical-lens operation. Use the subject pattern for that object; cite F.9 only when cross-context semantic correspondence is also needed.

**Recognition versus assurance note.** Resolving the endpoint senses and testing the direct Bridge predicate recognizes the semantic relation. A separate C.2.1 claim judges one bounded use. A.10 states whether ordinary evidence reliance passes. When an actual named assurance claim is current, B.3 supplies its bounded result for the same use. None of those steps supplies legal, policy, or deontic authorization.

### F.9:2 - Problem frame

Cross-context work fails in predictable ways:

1. **String-equals fallacy.** An identical spelling, such as "process", is taken as identical meaning.
2. **Relation-to-use jump.** A true semantic correspondence is treated as sufficient for whatever comparison, substitution, translation, or publication is wanted next.
3. **Design-run jumping.** Design artefacts are substituted for run-time occurrences, or run-time occurrences are treated as design definitions.
4. **Direction amnesia.** A symmetric relation is read as two use licences, or narrower and broader senses are used in the unsafe direction.
5. **Loss blindness.** The proposed use does not name which differences it tolerates.
6. **Evidence and permission collapse.** A score, card, or assurance record is treated as the semantic relation, authorization, or proof that the use occurred.

F.9 answers these failures by separating the direct relation, the bounded-use proposition, reliance on that proposition, optional packaging, authorization, and any actual receiving object.

### F.9:2.1 - Problem

A shared label across contexts can look like identity or permission before any semantic relation is tested. Even after a Bridge obtains, its truth does not answer whether one particular comparison or substitution is suitable. The problem is to preserve useful cross-context work while keeping the relation, the proposed use, its evidence, and the downstream act individually testable.

### F.9:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| Locality versus reuse | Senses are local to a context. Participants may need common labels and points of comparison across contexts. |
| Simplicity versus fidelity | Few Bridge kinds are teachable; too few hide material semantic differences. |
| Relation truth versus practical use | A correspondence can obtain while a proposed direction, rule, or tolerance is unsuitable. |
| `senseFamily` continuity versus explanation | Some relations compare senses within one family; others explain a cross-family connection without making them substitutable. |
| Evidence versus authorization | Evidence or assurance may support reliance on a bounded-use claim but does not grant legal, policy, or deontic permission. |
| Bridge discipline versus subject patterns | F.9 defines how to state semantic correspondence; using it must not create local system-role kinds or assignments, work, evidence relations, publications, or status occurrences. |

### F.9:4 - Solution

Identify the conclusion for which the meanings matter. For a question about their semantic relation, choose the two senses whose correspondence would settle it. For a question about the practice they describe, follow each contribution to the result the recipient needs. One may supply information to the other, or independently produced findings may both have to apply to the same case. Which distinction would change what the recipient can conclude? A semantic relation can supply a premise. Establish the connection in the practice when the conclusion depends on it. If the inquiry needs a Bridge, resolve its two local senses as exact F.17 `SchemeSenseCell` coordinates:

```text
<ReferenceScheme by value, LocalExpression, LocalSenseClaim>
```

For F.9, **semantic bounded context** is a Plain practice name for the local interpretation basis recovered from one exact cell's `<ReferenceScheme, LocalSenseClaim>` projection. It names this interpretation basis, not a separate FPF entity, relation participant, or selected model-use Structure.

Two expressions under the same projection remain with ordinary designation and scope operations. Different projections make a Bridge question possible but do not make a Bridge obtain.

When the two cells are from different semantic contexts, [identify whether the senses belong to the same family and which relation to test](14-f-9---relate-local-meanings-across-contexts.md#f96---bridge-kinds), declare one relation-semantic `BridgePredicateProfile` and test it against their current meanings. Shared spelling, different schemes, a mapping implementation, a card, a registry entry, evidence, an assessment score, or publication establishes none of those facts by itself.

#### F.9:4.1 - Direct Bridge relation

`Bridge` is a direct species of `U.Relation`. Its reusable `RelationSignature` has exactly two participant meanings:

| SlotKind | ValueKind | refMode | Participant meaning |
| --- | --- | --- | --- |
| `SourceSenseCellSlot` | F.17 `SchemeSenseCell` coordinate | `SenseCellAddressRef` | The exact source local sense, resolving its by-value reference scheme, local expression, and local-sense claim. |
| `ReceivingSenseCellSlot` | F.17 `SchemeSenseCell` coordinate | `SenseCellAddressRef` | The exact receiving local sense used by the claimed semantic relation. |

Only the two endpoint meanings are RelationSignature participants. `CL`, Loss Notes, `U.ClaimScope`, an admitted-use qualifier, evidence, counterexamples, policy, time or as-of values, `BoundedModelUseStructure`, description, Card, publication, registry identifier, form, and carrier are qualifiers or neighboring objects. No proposed-use field, use direction, use-specific rule, permitted-loss tolerance, assertion, or reliance result is a third participant.

The reusable Bridge declaration is one independently constituted C.2.1 episteme whose exact EntityOfConcern is the direct `Bridge` relation kind. The same declaration episteme is used relation-facing as the compatible `RelationSignature`; its two SlotSpecs declare participant meanings but create neither endpoint nor occurrence.

The relation kind, declaration episteme, RelationSignature use, SlotSpecs, actual cells, obtaining occurrence, assertion, occurrence-description episteme, Card, and publication remain distinct.

An F.9-local `BridgePredicateProfile` is a by-value predicate declaration, not a U-kind, participant, card, claim, or evaluation result. Direction is stated in the Bridge kind and endpoint orientation when the predicate is asymmetric. Its identity-bearing content is only:

1. the `BridgeKind` and its kind-defined symmetry or endpoint orientation;
2. the exact source and receiving endpoint-sense readings, including their `senseFamily` readings where material;
3. the relation-kind-specific congruence, difference, or loss condition, distinct from observed Loss Notes and a proposed use's permitted-loss tolerance;
4. the applicability and as-of basis for testing that condition;
5. the Boolean truth condition; and
6. every stop dependency whose absence prevents a truthful result.

The profile contains no proposed-use field, use direction, use-specific correspondence rule, permitted-loss tolerance, bounded-use proposition, assertion polarity, evidence-reliance classification, assurance claim, authorization, or receiving object.

`Bridge(SourceSenseCell, ReceivingSenseCell; BridgePredicateProfile)` obtains exactly when:

- both endpoint references resolve to exact F.17 `SchemeSenseCell` values;
- their semantic-context projections differ;
- the profile applies to those endpoint readings at its stated as-of basis;
- the current endpoint meanings satisfy its kind-specific correspondence or difference condition and Boolean truth condition; and
- every required dependency is present.

If the profile excludes the case or date, state where its applicability ends and leave the relation for that case to a profile that covers it. If an endpoint is unresolved, the projections are the same, a dependency is missing, or the predicate is false or unresolved, assert no positive occurrence and state the exact exit: ordinary designation, `unresolved SenseCell endpoint`, `same semantic context`, `missing Bridge dependency`, `Bridge predicate false`, or `Bridge predicate unresolved`.

**Admitted-use qualifier.** The Bridge declaration admits this relation only as the semantic-correspondence or semantic-difference premise for a comparison, explanation, translation, naming, or other bounded-use claim. The nearest non-use is substitution on the strength of the Bridge alone. The Bridge creates no scope result, model-use crossing, local system-role kind, assignment occurrence, Work, evidence authority, status transfer, U-kind admission, publication, or other subject relation. This use boundary is a declaration or description qualifier; it is neither a participant nor profile identity and grants no specific use.

**Non-optional occurrence identity and recurrence rule.** `BridgeOccurrenceIdentityRule` identifies the occurrence by the exact endpoint cells together with the exact profile. For an asymmetric kind, the ordered source-to-receiving tuple is identity-bearing and an inverse relation requires another profile and directed occurrence. For a symmetric kind, swapping only the readable presentation of the same canonical endpoint pair does not create another occurrence. A changed endpoint or changed relation-semantic profile identifies another candidate.

A Bridge is non-recurrent for one fixed canonical endpoint tuple and exact profile: at most one occurrence has that identity. Repeated tests, assertions, descriptions, Cards, registry rows, or publications neither split nor repeat it.

A later applicability or as-of basis changes the profile and therefore opens another occurrence candidate. If a claimed lapse and resumption cannot be represented by an endpoint or profile change, stop at `missing Bridge recurrence basis` rather than inventing two occurrences with one identity. Changed proposed use, direction, rule, tolerance, evidence path, reliance disposition, assurance claim, Card, registry entry, publication, form, or carrier never reidentifies or recurs the fixed Bridge.

#### F.9:4.2 - Judge a bounded use separately

When the question is whether an established Bridge `b` suits a particular use, work back from the recipient’s intended inference or action. Take a step the recipient must justify. Trace the distinctions it needs back to the source. Use the agreed limits on error or omission. To propose a tolerance, try dropping or blurring one of those distinctions. Which cases could then look alike to the recipient? Check losses together. When larger losses can only remove information, look for a bound within which the step remains justified. Otherwise specify which combinations it tolerates. Keep any proposed limit separate from one already accepted. Group source cases by what the recipient can tell at that step from the translation and any other information the use allows. For a guarantee in every case, take each group in turn. Does the proposed rule give an answer that meets the agreed tolerance throughout that group? The answer can differ between groups. When devising a rule for that guarantee, strike out each answer that would exceed the tolerance in even one case in the group. Among those still possible, look for a choice the recipient can make in time. If the use restricts which rules are possible, check that one permitted rule can deliver suitable choices in all the groups. If the recipient must retain a later choice, work back from each promised option to the preparation it needs. Can the recipient keep them all available together until the choice is due? If the agreement instead limits the share of errors, apply the same proposed rule throughout and compare the resulting share over the agreed population with that limit. To devise a rule for a fixed, nonempty finite population with one equally weighted decision per case, count how many errors each available answer would cause in its group. Where the groups partition the population and you can choose independently from complete finite lists, minimise the total by choosing an answer with the fewest errors in each group. The counts add and no other choice can reduce any of them. Where choices are linked, compare the totals for permitted combinations. Where a check fails, preserve the distinction, restrict the use to a range for which the rule works, or reject that use. Name the finding that must survive translation. One counterexample can refute a universal guarantee. To warrant it show how the rule preserves the finding over the stated range. Leave suitability open where neither conclusion follows.

**Which answer can you infer in each direction?** Suppose every case that passes a narrower test also passes a broader one. A pass on the narrower test entails a pass on the broader one. A definite failure on the broader test therefore rules out a pass on the narrower one. If some cases pass both tests and others pass only the broader one, a pass on the broader test alone leaves the narrower result open. Apply these rules to the same case under the conditions that warrant the inclusion. To rule out the property itself, establish that every case with that property would have passed the broader test. Check also that a reported failure was an actual negative result. For a missing report, ask which outcome would necessarily have left a report visible here by now. Its absence rules out that outcome under those conditions. If both outcomes allow silence, the absence alone leaves both open. If neither does and these are the only outcomes, check your assumptions. Judge each inference as a separate use. The orientation of the Bridge stays the same.

**Describe each use separately.** Give the following particulars in the bounded-use claim.

- `u`: what the reader proposes to compare, substitute, translate, publish, or otherwise do;
- `d`: the exact source-to-receiving direction for that use;
- `r`: the use-specific correspondence rule;
- `t`: the semantic-loss tolerance for that use; and
- whether the claim is affirmative or negative.

**Check the judgement you can actually recover.** Take the proposed transfer back to the step the recipient has to justify. Suppose the proposed correspondence rule would lose a distinction the recipient needs, exceeding the agreed tolerance. Could the assertion in the record still be true? Someone could have *proposed* that transfer. The assertion that the Bridge *suits* this use would then be false. What wording or convention supplies that difference? If both readings fit, leave the attribution open. Where the task is to decide suitability now, use the reasoning above even if nobody recorded a judgement.

For a judgement of suitability, the C.2.1 claim concerns the exact Bridge `b` (its EntityOfConcern). Its ClaimGraph affirms or denies that `b` suits `u` in direction `d` under rule `r` with tolerance `t`. Its effective ReferenceScheme makes that assertion interpretable. That C.2.1 triple identifies the claim episteme. Changing `u`, `d`, `r`, `t` or polarity changes the claim, not the Bridge.

An affirmative claim is one premise for the proposed use. It is not a permission, authorization, evidence-provenance relation, reliance classification, assurance claim, decision, or occurrence of that use. A negative claim says that the Bridge is not suitable for the named use; it does not make the Bridge cease to obtain.

For ordinary evidence reliance, recover the descriptive A.10 evidence-provenance path, the independently established direct relations it cites, and local `RelianceDisposition` for the same bounded use. Only `pass` supports reliance on the affirmative claim for that use; `degrade` supports only its named narrower use, while `abstain`, `reopen`, `evidence-needed`, `assurance-needed`, or `blocked-current-use` supplies no passing classification.

Use B.3 only when an actual named assurance claim about the proposed use is current. Require its result for the same bounded assurance use; a non-positive disposition stops or narrows that use. If a domain rule requires an assurance claim and none is current, report the need or block the use (§17.2). The Bridge, display, consequence or A.10 disposition creates no assurance claim.

Neither an A.10 passing disposition nor a B.3 `AssuranceResult` with `disposition=supported-for-use` is legal, policy, or deontic authorization. If authorization is needed, recover it under its direct pattern.

If a later claim says the use happened, recover the actual Work, assertion episteme, publication occurrence, direct relation, operation application, or other object under its own pattern; the `u` designation in the ClaimGraph names the proposed use and is not that occurrence.

### F.9:5 - Minimal vocabulary

* **Semantic context** - Plain shorthand for the interpretation basis `<ReferenceScheme, LocalSenseClaim>` recovered from an exact F.17 cell; it is not a separate entity or participant.
* **SchemeSenseCell** - the exact F.17 local composite value `<ReferenceScheme by value, LocalExpression, LocalSenseClaim>`.
* **SenseCellAddressRef** - an address that resolves one exact `SchemeSenseCell`; the address is not the cell.
* **Bridge** - an obtaining direct semantic relation between two exact `SchemeSenseCell` values from different semantic contexts under one exact profile.
* **BridgePredicateProfile** - the F.9-local by-value declaration of the direct relation's kind, symmetry or orientation, endpoint readings, correspondence or difference condition, applicability and as-of basis, Boolean truth condition, and stop dependencies.
* **Bounded-use claim** - an ordinary C.2.1 claim that says whether one exact obtaining Bridge is suitable for one named use, direction, use-specific rule, and loss tolerance. This phrase is descriptive, not a new public kind name.
* **Relation orientation** - how the Bridge kind orders or symmetrically relates its endpoint slots; it is not a use licence.
* **Use direction** - the ordered `<UseSourceSenseCell, UseReceivingSenseCell>` designated inside one bounded-use claim.
* **Observed semantic loss** - a difference or counterexample found in evidence. It can bear on a bounded-use claim but is not the use's permitted-loss tolerance.
* **Permitted-loss tolerance** - the losses or combinations of losses that a proposed use accepts, expressed as a bound where applicable; it is content of that use's C.2.1 claim.
* **Bridge occurrence description** - an independently constituted C.2.1 episteme whose exact EntityOfConcern is one already individuated Bridge occurrence. It describes; it neither makes the predicate true nor supplies occurrence identity.
* **Bridge Card** - optional claim-bearing packaging. A filled Card may itself be a Bridge description episteme when its C.2.1 triple concerns an actual occurrence; a candidate Card instead modally describes the admitted relation kind and proposed endpoints. The reusable Card layout, registry row, publication form, and carrier remain separate.
* **CL (Congruence Level)** - optional F.9-local shorthand for the strength of evidence about a stated correspondence. It is not a participant. F.9 sets no use threshold, and the level alone never grants a use.
* **senseFamily** - the local meaning family used by Part F. A `senseFamily` label is not a durable U-kind.

### F.9:6 - Bridge kinds

To choose a test, try applying both source definitions to one kind of case. If both classify entries in the same register, for example, compare the conditions for including an entry (§6.1). If one describes an operation and the other a result that operation could supply, trace the connection (§6.2). Establish which comparison the local meanings support before choosing a profile. A Bridge kind classifies the direct semantic relation tested by a profile. It says what correspondence or difference obtains; it does not settle any proposed use.

#### F.9:6.1 - Same-family relation kinds

1. **Equivalence** - the endpoint senses have the same extension and relevant intension under the stated relation condition. The relation is symmetric. A later use still names its direction, rule, and tolerance. When the extensions agree, vary what the definitions allow to change. If they require different grounds for membership, state the extent of agreement separately. Equal extensions alone need not satisfy any of these five tests.
2. **Narrower-than** - the source sense is properly included in the receiving sense. The relation is asymmetric.
3. **Broader-than** - the source sense properly includes the receiving sense. The relation is asymmetric.
4. **Partial-overlap** - in the same comparison population establish a case meeting both meanings and a case exclusive to each side. The relation is symmetric. If the question is only whether the sets intersect, one common case suffices. To establish that a case belongs to one side only, check what would show membership on the other. An absent entry rules it out only if membership would have left an entry still visible here (§12.2).
5. **Disjoint** - the senses have no common admissible case under the stated readings. The relation is symmetric.

For inclusion use §4.2 to check which finding can travel. Reversing direction may preserve a different finding. If narrower meanings are required, refine the cells and test the resulting Bridge.

#### F.9:6.2 - Cross-family relation kinds

These kinds state semantic correspondence across different `senseFamily` readings. They explain a connection; they do not create substitution, evidence authority, policy force, or a receiving occurrence.

**How do I find the correspondence?** Recover [what each source says](01-f-0-1---source-local-meaning-recovery.md#f0141---recover-one-source-local-meaning) about its subject. Compare what each account says about a common subject, participant or condition. If the accounts describe different aspects of one thing, identify it under each description and trace how the aspects are related. For an action, follow it to a participant, property or condition on which the second account relies. For a required property, work back to what could establish it. Try the proposed match with the participants each source actually allows. State the conditions under which the subjects or their properties correspond. Which condition could fail while both expressions still apply in their own sources? Use that difference to bound the correspondence. For a rule and an activity, recover who would be bound to do what and when. Can the activity still fit its description while falling outside the rule? Give grounds from both sources for the connection within that scope. Then use §4.2 to decide which conclusion can travel.

6. **Design-spec-to-run-occurrence** - a design sense corresponds to a run-time occurrence sense while remaining different in temporal and realization status.
7. **Measurement-evidence-for** - a measurement sense corresponds to the measured aspect of another sense. The kind is semantic; actual evidential support remains with A.10 or B.3.
8. **Policy-constraint-on** - a policy or deontic sense corresponds to a constrained behavioral sense. Actual obligation, permission, or authority remains with the policy or deontic governor.
9. **Viewpoint-correspondence** - a sense used in one view corresponds to a sense used in another view over an EntityOfConcern. View, description, publication, and source-use claims keep their subject patterns.

### F.9:7 - Evidence about relation and use

Evidence must answer the question it bears on:

| Evidence question | What the evidence may support | What it cannot establish |
| --- | --- | --- |
| Do the endpoint meanings satisfy the fixed profile? | the claim that the Bridge obtains, is false, or remains unresolved | suitability for an unnamed use |
| Does the Bridge suit `<u,d,r,t>`? | a warranted affirmative or negative C.2.1 claim, or an unresolved question | authorization or performance of the use |
| May the reader rely on that claim now? | an A.10 local `RelianceDisposition`; when an actual named assurance claim is current, its B.3 `AssuranceResult` for the same bounded use | the Bridge occurrence, legal permission, or a receiving occurrence |

`CL` may summarize evidence strength for a stated correspondence: `0` contradicted, `1` weakly comparable, `2` bounded support with explicit counterexamples, and `3` matched stated invariants with no current material counterexample. It is optional in F.9. Check any additional minimum set by an applicable receiving policy under that policy (G.7 §4.2.1). The level alone cannot establish suitability or permission.

A `CL=3` label does not make a type-structure use suitable; the separate claim must still name the rule and tolerance, and reliance must still pass under A.10 or B.3.

Observed losses, unit differences, counterexamples, and invariant checks can supply grounds for a relation or bounded-use claim. Use an A.10 path when provenance or reliance must remain replayable, including the ordinary reliance required by §4.2; use a Card when reusable packaging is warranted under §8.

The tolerated loss belongs in the ClaimGraph. Changed evidence can prompt review of the same claim. A reversal of polarity states a different claim.

### F.9:8 - Bridge occurrence, description, Card, and publication

Recover and, when needed, individuate the direct relation before describing it. A Bridge may obtain without any assertion, description, Card, registry row, or publication.

A Bridge occurrence description is constituted independently under C.2.1 from its complete interpreted claim content, the already individuated occurrence as EntityOfConcern, and its effective interpretation rules (`ReferenceScheme`). Its content and rules satisfy the C.2.1:4.1.2 ranges; each endpoint cell retains its own scheme and exact local sense.

A proposal may instead be a modal C.2.1 episteme whose EntityOfConcern is the admitted direct Bridge relation kind and whose ClaimGraph designates proposed endpoints and profile; it supplies no positive occurrence reference and makes no relation obtain.

Use a Bridge Card only when durable reuse, delayed handoff, evidence review, audit, publication, or costly reversal makes reusable packaging worthwhile. A particular filled Card's claim-bearing account can be the description episteme when its C.2.1 identity supports that exact use. Identify its particular expression separately from the reusable layout rules. `PublicationExpressionRelation` states which claim content can be recovered from the expression for the bounded use, and `PublicationFormConformanceRelation` states whether it follows the selected Card form. That expression witnesses the form-mediated `PublicationFormExpressionRelation`; use the same expression for any carrier-bearing claim relied on for availability.

When availability matters, publish one selected description/Card edition through E.24.PUB: its `EpistemePublicationRelation` occurrence, particular expression, reusable form, and independently identified physical or digital carrier remain distinct from the selected episteme and from the Bridge.

```text
BridgeCard:
  ClaimMode: actual | candidate | negative
  BridgeOccurrenceRef?: exact ref, actual mode only
  EntityOfConcern: exact obtaining Bridge, or admitted F.9 Bridge relation kind for candidate or negative mode
  ProposedSourceSenseCellRef?: SenseCellAddressRef
  ProposedReceivingSenseCellRef?: SenseCellAddressRef
  ProposedBridgePredicateProfile?: by-value profile
  BoundedUseClaims?: in actual mode, each affirms or denies suitability of this Bridge for u in direction d under rule r with tolerance t, read under its effective ReferenceScheme
  A10EvidenceUse?: descriptive evidence-provenance path citing independently established direct relations, plus local RelianceDisposition
  B3Use?: exact AssuranceResult for the same bounded assurance use
  ObservedLossAndCounterexamples?:
  EvidenceWarrantAndCurrentness?:
  NearestNonUse?:
  CardReferenceScheme: EpistemeInterpretationScheme, byValue // rules interpreting this description/Card's complete claims
```

For `ClaimMode: actual`, the description/Card episteme's exact EntityOfConcern is the already individuated Bridge occurrence.

In actual mode, the description/Card may package the Bridge assertion, one or more bounded-use propositions, their evidence and polarity, the descriptive A.10 evidence-provenance path, the independently established direct relations it cites, and local disposition, or the exact B.3 `AssuranceResult` when an actual named assurance claim is current, plus currentness and nearest non-use. Its C.2.1 identity is not the occurrence identity.

For `ClaimMode: candidate` or `negative`, no positive occurrence reference exists. The modal description/Card episteme's EntityOfConcern is the admitted F.9 direct `Bridge` relation kind; its ClaimGraph designates the proposed endpoints and profile. `candidate` says the proposed Bridge may obtain; `negative` says its predicate does not obtain. The graph may describe an intended use conditionally. An asserted suitability claim about the occurrence requires that occurrence. Completing, approving, registering, or publishing the description/Card creates no Bridge.

The exact `<ClaimGraph, EntityOfConcern, effective ReferenceScheme>` triple identifies each description/Card episteme. A changed description or Card edition, evidence path, reliance disposition, B.3 `AssuranceResult`, registry record, E.24.PUB publication occurrence, publication form, carrier, or layout does not reidentify a fixed Bridge. Publish only the selected description/Card edition needed by the named audience and bounded use; publication changes availability, not relation truth.

### F.9:9 - Boundary to coarsening and quantum-like export

Open F.9 when a receiving use needs an actual semantic relation between exact local senses. A lossy or approximate export is not thereby a Bridge, and an actual Bridge is not thereby a quantum-like state transition.

For a question that includes both a Bridge and its use, the use determines which correspondence to investigate. Establish the independent grounds in this order.

1. resolve the exact F.17 cells, state the relation-semantic profile, and test whether the Bridge obtains;
2. state the proposed use as `<u,d,r,t>`. Test the suitability claim or leave the question open.
3. for reliance on a judgement, recover the descriptive A.10 evidence-provenance path, the independently established direct relations it cites, and local disposition or, when an actual named assurance claim is current, its B.3 `AssuranceResult` for the same use;
4. if the use happened, identify the actual governed object and apply its subject pattern;
5. add a Bridge Card only if durable packaging pays;
6. use A.6.3.CSC for controlled coarsening, C.26.1 for probe effects or C.26.2 to establish how an identified collective system acted from the available evidence.

When a state, metric, option, causal reading, or viability claim crosses the semantic boundary, its subject pattern states what survives and what is lost. The Bridge supplies only the semantic-correspondence premise; the bounded-use claim supplies only the named suitability proposition.

### F.9:10 - Invariants

1. **Exact endpoints first.** A Bridge has exactly two F.17 `SchemeSenseCell` participants.
2. **No context object.** Semantic context is recovered from endpoint content and is not a relation participant.
3. **Different context is not enough.** Different projections trigger the question but do not establish the relation.
4. **Profile contains relation semantics only.** The proposed use, its direction, its correspondence rule, loss tolerance, polarity, reliance, authorization, and receiving objects are absent from profile identity.
5. **Obtaining before occurrence reference.** A positive Bridge reference appears only after the fixed predicate is true and its dependencies are present.
6. **Use claim is separate.** A C.2.1 judgement of suitability names `u`, `d`, `r`, `t`, polarity and the exact obtaining Bridge.
7. **Reliance is separate.** A.10 says whether ordinary evidence supports relying on the bounded-use claim. When an actual named assurance claim is current, B.3 supplies its bounded `AssuranceResult`. Neither answer comes from F.9 or the Card.
8. **Proposed use is not an occurrence.** The `u` designation in the ClaimGraph names the proposed use; any actual Work, assertion, publication, relation, or operation application keeps its own identity; apply the relevant pattern to each claim about it.
9. **Card separation.** Card identity, completion, approval, registration, and publication neither make the relation obtain nor make the use happen.
10. **Loss separation.** Observed semantic loss is evidence; permitted loss is tolerance inside the bounded-use claim.
11. **No authorization by implication.** Semantic suitability, evidence reliance, and assurance are not legal, policy, or deontic permission.
12. **No silent inverse or composition.** For an inverse asymmetric relation or a direct A-to-C relation, show why its own profile applies and holds. Reuse sufficient proofs (§14.7).
13. **Two-SlotSpec declaration.** The reusable RelationSignature declares only source and receiving SenseCell participant meanings; `CL`, Loss Notes, scope/admitted use, evidence, counterexamples, policy, time, model-use structure, description, publication, and registry values remain qualifiers or neighbors.
14. **Recurrence and identity.** The non-optional identity rule uses the canonical exact endpoints and exact profile; one fixed tuple/profile is non-recurrent, and a changed applicability/as-of basis changes the profile before another candidate is admitted.
15. **Description and publication separation.** A Bridge description/Card is independently constituted under C.2.1, and E.24.PUB independently governs any selected edition's publication occurrence, form, and carrier. None establishes relation truth or identity.

### F.9:11 - Micro-examples

The labels below are readable aliases. An actual case resolves exact F.17 cells and tests one profile before asserting suitability for a proposed use.

1. **Participant versus Agent.** To test `Partial-overlap`, compare the parties represented in the BPMN collaboration with those bearing the responsibilities in PROV, under readings that identify parties in a common population. Establish all three cases in §6.1. The diagram element itself may represent a responsible party. A separate claim may affirm use of the label "actor" in one orientation table under a rule that preserves the stated participation distinction. That claim creates no local system-role kind or assignment occurrence.
2. **Process design versus Activity occurrence.** A `Design-spec-to-run-occurrence` Bridge may explain the semantic connection. A separate claim can bound an explanatory use; it does not identify a run occurrence from a design artefact.
3. **Observation versus SLO fulfilment.** A `Measurement-evidence-for` Bridge can relate the exact senses. Check whether that Bridge suits the proposed use of the observation in one named SLO comparison. State what the check warrants (§4.2). A.10 handles ordinary evidence reliance; when an actual named assurance claim is current, B.3 supplies its bounded result for that use.
4. **Subtype across OWL and a curated taxonomy.** An `Equivalence` Bridge obtains only under a profile whose relation condition includes the required class-level invariants. For the type-structure row you propose, test whether the Bridge suits that use under the stated rule and zero material-loss tolerance. State the judgement separately or identify what remains open (§§4.2, 12.3).
5. **Accuracy in metrology versus data quality.** A `Partial-overlap` Bridge can make the shared word intelligible. A bounded-use claim may affirm that the label is suitable in one explanatory table without addressing transfer of measurement methods or values. Judge each proposed transfer separately.

### F.9:12 - Worked example and application sketches

#### F.9:12.0 - Two display glossaries

In this constructed case, display scheme A has the closed value domain `{0, 1, 2}` and uses `high` exactly for value `2`. Display scheme B has the same closed domain and uses `high` exactly for values `1` and `2`. These sentences are the complete glossary definitions for this case; no claim about a real measurement scale or acceptance status is made.

Cell A is `<scheme A by value, high, value = 2>`; cell B is `<scheme B by value, high, value = 1 or value = 2>`. The different sense claims give different semantic-context projections. Each glossary definition directly supports its cell's exact claim under that scheme, so its F.17 `LocalSenseBasisRelation` can be cited separately.

Profile P declares `Narrower-than`, oriented A → B. Its relation condition is proper inclusion of the admitted values; it applies only to the two complete definitions printed above. The Boolean test is `{2} ⊂ {1, 2}`: `0` belongs to neither set, `1` only to B's set, and `2` to both. The closed domain and both membership rules are its required dependencies; an absent or unresolved rule stops the test. All dependencies are present and the test is true, so the exact Bridge b obtains for these cells and P.

First try to carry a positive result in each direction. For the first, `u` is to explain that every A-high value is B-high; `d` is A → B; `r` is membership implication for each value in the closed domain; `t` permits no counterexample. The C.2.1 claim about b is affirmative.

For the second use, `u` is to replace B-high by A-high in the same explanation; `d` is B → A; `r` again requires membership implication for every value; `t` again permits no counterexample. Value `1` defeats that rule, so this claim is negative while b remains unchanged.

Now keep the direction B → A and ask what a finding of *not B-high* entails. Only `0` gives that result. It also fails the A test. For this third use, `u` is to explain why every value outside B's high set lies outside A's, `r` is implication between the two non-membership tests and `t` permits no counterexample. The claim about this use is affirmative. The conclusion about the value is negative.

For reliance on this bounded explanation, the A.10 descriptive account cites the two exact glossary definitions, their independently established cell-basis relations, and the complete three-value comparison. Those inputs supply the evidence required by these membership rules; `pass` is limited to this explanation of the printed definitions. No actual named assurance claim is current.

The same Bridge supports the comparison of meanings throughout this example. Of the three proposed uses, two work, one in each direction. The failed use would carry a positive result in the wrong direction. The comparison concerns only the printed definitions. It needs no Card and establishes no publication, operational classification or performed Work.

Sections 12.1–12.4 are application sketches. Their external source labels and profile placeholders must be replaced by exact cells, rules, dependencies and evidence before an actual positive Bridge or passing reliance is claimed.

#### F.9:12.1 - Service target and monitoring observation

Suppose a service team has recovered the source-local meanings of an availability target and an availability observation from the ITIL and SOSA passages it uses. The question is whether the quantity observed bears on that target and under which conditions a value can be compared with it. Profile `P-SLO-OBS-v2` states a `Measurement-evidence-for` semantic relation: the observation sense concerns a measured availability quantity relevant to the target sense, while observation and target remain different kinds of claim. The profile names the endpoint readings, direction of the semantic relation, applicability to the cited editions, Boolean condition, and required quantity-definition dependency. In the sketch, assume the two meanings satisfy that condition, so Bridge `b-slo-obs` obtains. To reach that conclusion for a real service, test the condition against its definitions of the target and the quantity observed.

The team next proposes use `u-slo-check`: compare one observation result with the target. Direction `d-slo` is observation-to-target; rule `r-slo` requires the same quantity and covered service intervals, the same denominator and the stated unit conversion; tolerance `t-slo` permits the named rounding loss but no quantity-kind change. If rounding can change the verdict, recover the original value or bounds that settle it. Suppose the checks pass. A C.2.1 claim with EntityOfConcern `b-slo-obs` affirms that this Bridge suits `<u-slo-check,d-slo,r-slo,t-slo>`.

Because this is an ordinary bounded evidence use and no assurance claim is made, the team recovers the descriptive A.10 evidence-provenance path for the observation record, checks the independently established direct relations it cites, and states `RelianceDisposition=pass` only for `u-slo-check`. The team may therefore rely on the comparison claim within that boundary. The disposition does not establish SLO fulfilment, authorize acceptance, or prove that comparison Work occurred.

#### F.9:12.2 - Behavioral participant and access role

In a given population and period compare parties represented as BPMN participants with parties assigned the named RBAC role. Use those two readings for the cells. Recover which parties each participant designation covers. If it names only a partner role, seek the evidence identifying the parties in the period or leave their identities open. Independently recover the parties assigned the access role. Match in both directions, keeping unmatched parties on each side. For `Partial-overlap` establish that one party belongs to both groups, another only to the first and a third only to the second. For each exclusion, check that the relevant source would have shown membership or establish absence on other grounds. Suppose the Bridge obtains. The team proposes the label "actor" for one glossary row read from BPMN participation to access-role assignment, under a rule that preserves assignment moment, enforcement locus, multiplicity, and accountability differences, with zero tolerance for reading the label as a local system-role kind or assignment occurrence. Can the reader still recognise a participant without the access role? Check this and the other distinctions before affirming that the Bridge suits this use (§4.2). Assess the grounds for relying on that claim under A.10.

When a later claim uses the RBAC source word *role*, apply `E.10.ROLE` and first say whether it concerns access, permission, authority, a work-facing classification, an assignment, or performed Work. For access, permission, or authority, use the direct pattern for that relation. Use A.2.8.PER for granted permission while keeping actual access separate. If access wording still hides the subject or relation, use A.6.P:4.11a; if the participants and predicate are clear but no direct pattern defines the relation, return A.6.RCD `missing-governor[direct access relation]`.

A work-facing classification requires an admitted System, one exact local system-role kind with its `KindSignature`, and the C.3.2 classification judgment under A.2 and C.3. Use F.4 only when the receiving use needs a `SystemRoleKindDescription` episteme, and F.5 only when it needs a durable designation.

An assignment claim separately identifies an occurrence of a directly declared species under `U.SystemRoleAssignment` through A.2.1.

If the use of a Bridge also depends on a claim about performed Work, identify the System or Systems whose performance the claim needs under A.13. Independently recover the dated Work, enacted Method, time and containing System under A.15.1. For an audit by a municipal service, the service's Work may suffice to interpret its protocol even when the author of a particular entry is unknown. A claim about that entry's author needs grounds for the member's own contribution.

Use F.6 only when the Bridge account or receiving use explicitly represents precise assignment-bound attribution of a particular contribution to its performer's obtaining A.13 assignment. Establish the case fact that links that Work–assignment pair. Missing or failed F.6 alone leaves independently admitted Work intact. If the same finding invalidates a premise consumed by A.13/A.15.1 admission, recheck that premise and its dependent conclusions under F.6:4.2. The Bridge, bounded-use claim, and reliance result establish none of these facts.

#### F.9:12.3 - Subtype notions in one structural row

The endpoint senses are `OWL2:SubClassOf` under a cited OWL profile and curated-taxonomy `is-a` under one named taxonomy edition. To test `Equivalence`, align the domain and class interpretation, compare which inclusions each sense admits, and test the relevant intensional criteria in §6.1. If the profile also requires acyclicity and antisymmetry, specify the objects and relation for each check. Under [OWL 2 Direct Semantics, §2.3.1](https://www.w3.org/TR/owl2-direct-semantics/#Class_Expression_Axioms), subclass inclusion allows a class to include itself and distinct names to have equal extensions. Try a path back to the starting class. A cycle among names need not be a cycle of strict inclusions. Check what grouping equal extensions would lose before using that grouping. When the full equivalence test passes and its dependencies are current, the Bridge obtains.

A second premise is still required. The C.2.1 claim affirms or denies that this Bridge suits the proposed type-structure row. It gives its source-to-receiving direction, the rule for carrying class inclusion and any further properties this profile prescribes for the relation, such as acyclicity and antisymmetry, and zero material-loss tolerance. To rely on the row, first establish a current affirmative claim of suitability. For ordinary reliance require a passing A.10 result. When a named assurance claim is current, require a B.3 `AssuranceResult` for the same use with `disposition=supported-for-use`. If the use requires such a claim and none is current, follow §4.2 before relying on the row.

A contradicted relation invariant makes the Bridge predicate false; a use-specific tolerance failure can instead make the bounded-use claim negative while the Bridge remains unchanged.

#### F.9:12.4 - Setpoint versus service target

Suppose the controller’s `setpoint` gives a physical reference value for this control calculation and the service `target` specifies a fraction of requests to be completed on time. Both are called a “target”. In this case each target entry in this register specifies just one quantity. The controller needs a temperature. The two sets of entries are `Disjoint` in this register. Transferring the fraction as the temperature would lose the required quantity, so reject that use. An explanation showing both meanings side by side can preserve the distinction. If one entry can specify both quantities, test the relation again.

### F.9:13 - Common Anti-Patterns and How to Avoid Them

| ID | Anti-pattern | Symptom | Repair |
| --- | --- | --- | --- |
| AP-1 | String-equals becomes sense-equals | Same spelling is used as proof of identity. | Resolve the exact cells and test the least-committing relation profile. |
| AP-2 | Profile as use licence | The direction, rule or tolerated loss of a proposed use is placed inside profile identity. | Keep only the meaning of the relation in the profile. Judge separately whether the Bridge suits `<u,d,r,t>` (§4.2). |
| AP-3 | Bridge-alone substitution | “A corresponds to B, therefore use A as B.” | Require both the obtaining Bridge and an affirmative bounded-use claim, then check A.10 or B.3 reliance. |
| AP-4 | Symmetry grants two directions | An `Equivalence` Bridge is treated as two approved substitutions. | State and test each proposed use direction separately. |
| AP-5 | Inclusion grants the reverse use | A broader sense is silently substituted for a narrower one. | Test the reverse use on its own rule and loss tolerance. If a positive use requires refined endpoint meanings or an inverse relation, test that new Bridge separately. |
| AP-6 | Assessment score grants use | `CL=3` is cited instead of the exact rule, tolerance, and reliance path. | Treat the score as optional evidence shorthand; write and warrant the bounded-use claim. |
| AP-7 | Loss note becomes tolerance | An observed difference is treated as automatically acceptable. | Put observed loss in evidence and the accepted limits in the claim's `t`. |
| AP-8 | Card creates relation or permission | An approved or published card is cited as obtaining or authorization. | Test the Bridge independently and recover authorization under its direct governor. |
| AP-9 | Named proposed use becomes an actual occurrence | The claim says “publication use” or “comparison use”, so a publication or comparison is presumed. | Recover a publication occurrence under E.24.PUB; recover any comparison or other receiving object under A.15.1, C.2.1, A.6.1, or its direct domain-relation pattern. |
| AP-10 | Evidence failure erases the Bridge | A stale evidence path is said to make the semantic relation disappear. | Recheck the claims that relied on that path. If it supplied the only grounds for an endpoint or the predicate, the relation itself may now be unresolved. Keep independently supported findings. |
| AP-11 | Bridge as durable U-kind | A local correspondence is used to globalize meaning. | Keep kinds context-local unless the exact admission patterns independently admit a U-kind. |
| AP-12 | Silent relation composition | A-to-B and B-to-C are used as an A-to-C occurrence. | Test and individuate the direct A-to-C Bridge separately. |
| AP-13 | Description identity becomes occurrence identity | A description/Card C.2.1 triple or registry id is used to identify the world-side Bridge. | Apply `BridgeOccurrenceIdentityRule` to exact endpoints and profile; identify the description separately. |
| AP-14 | Same-locality Bridge | Two designations under one exact projection are forced into F.9. | Use ordinary designation and A.2.6 scope operations; no F.9 occurrence is current. |
| AP-15 | Bridge creates another subject fact | Semantic correspondence is said to create a local system-role kind or assignment, perform Work, authorize evidence, transfer status, admit a U-kind, publish an episteme, or relate model-use structures. | Use the pattern that defines that subject relation or state the missing-governor stop. |

### F.9:14 - Reasoning primitives

These conceptual judgements do not supply work-enactment, card-completion, registry, publication, permission, or authorization rules.

#### F.9:14.1 - Direct Bridge occurrence

```text
P = <kind, symmetry-or-orientation, endpoint-readings,
     relation-condition, applicability-and-as-of,
     Boolean-truth-condition, stop-dependencies>

Bridge(A, B; P) obtains
iff
  A and B resolve to exact F.17 SchemeSenseCell values,
  semanticContext(A) != semanticContext(B),
  applicable(P, A, B, asOfBasis),
  bridgePredicate(P, A, B) = true,
  and requiredDependencies(P) are present.
```

The proposed use, its direction, its rule and tolerated loss, the claim's polarity, the reliance result and the Card are outside `P`. An asymmetric relation retains its endpoint orientation in `P`.

#### F.9:14.2 - Bounded-use proposition

```text
Bridge(A,B;P) obtains as b
and C is a C.2.1 claim with
  EntityOfConcern = b,
  ClaimGraph affirming or denying that b suits use u in direction d under rule r with tolerance t,
  and an effective ReferenceScheme interpreting those designations
=> C is a bounded-use claim about b for <u,d,r,t> with that polarity.
```

Here and in §§14.3–14.5 an affirmative `C` asserts suitability. Try substituting “the transfer was proposed” for “the transfer is suitable”. Even with the same participants, direction, rule, tolerance and affirmative sign, the proposed use can still fail. To judge it, apply §4.2. Changing `u`, `d`, `r`, `t` or polarity changes `C` while `b` can stay fixed. Affirmative polarity is not evidence reliance, assurance, authorization, or occurrence.

#### F.9:14.3 - Ordinary A.10 reliance

```text
C is current and affirmative for <u,d,r,t>
and EP is the descriptive A.10 evidence-provenance path for C and u, citing independently established direct relations
and RelianceDisposition(EP,u,d,r,t) = pass
=> the reader may rely on C only for that bounded evidence use.
```

A non-passing or narrower disposition supplies no support for the attempted use. The disposition is a local A.10 classification statement, not a new result kind.

#### F.9:14.4 - B.3 assurance branch

```text
C is current and affirmative for <u,d,r,t>
and an actual named assurance claim about this use is current
and its B.3 AssuranceResult carries the same bounded assurance use
and disposition = supported-for-use
=> assurance supports only that bounded use.
```

A `narrowed` disposition supports only its stated narrower use. `abstain`, `evidence-needed`, `reopen`, or `blocked` stops the attempted use. If no assurance claim is current, do not open B.3. A consequence, display, or local threshold creates no assurance claim.

#### F.9:14.5 - Receiving occurrence stays separate

```text
Bridge b obtains
and C is affirmative for proposed use u
and current reliance supports C for u
=> these premises alone do not establish that anyone carried out the use through Work, an assertion, a publication, a relation or an operation application.
```

A claim about an actual receiving object needs the participants or arguments, obtaining or performance facts, and identity supplied by its subject pattern.

#### F.9:14.6 - Direction guard

Relation symmetry or orientation does not select `d`. Each proposed direction receives its own bounded-use claim. For inclusion, a broader-to-narrower use needs its own grounds. If it requires refined meanings, test their Bridge separately. A reverse use can be rejected while the original Bridge stands.

#### F.9:14.7 - Chained-use guard

```text
Bridge(A,B;P1) obtains
and Bridge(B,C;P2) obtains
=> no Bridge(A,C;P3) follows without showing that P3 applies and holds.
```

For a proposed use through both correspondences, follow the result of the first into the rule for the second. Judge the end result against the receiving tolerance over the admissible cases. Local losses may reinforce or offset one another. Where that distinction matters, preserve their dependence or use a justified bound for the combined loss. Cite each Bridge used and establish current reliance on this composite claim. If a direct A-to-C correspondence is needed, establish it under its own profile. The first two proofs may suffice. Two proper inclusions in the same direction over one domain with the same middle meaning give a proper inclusion from the first to the last. Two partial overlaps allow even disjoint ends.

#### F.9:14.8 - Candidate-card guard

```text
candidate or negative Bridge Card exists
=> no positive Bridge occurrence follows.
```

The card concerns the admitted direct Bridge relation kind and places proposed endpoints, profile, ClaimMode, and polarity in its ClaimGraph. It creates neither relation nor receiving occurrence.

### F.9:15 - Relations

**Builds on:** F.17, F.18, C.2.1, F.0.1, F.7, and F.8.

**Coordinates with:**

* **A.10.** Use it for the descriptive evidence-provenance path, the independently established direct relations it cites, and local `RelianceDisposition` for ordinary bounded evidence use.
* **B.3.** Use B.3 only after an actual named assurance claim is current; it states the bounded `AssuranceResult` or non-positive disposition and does not create the claim, authorization, or use.
* **E.10.ROLE, A.2, C.3, F.4, F.5, A.13, A.15.1, A.2.1, and F.6.** When source wording leaves *role* ambiguous, use E.10.ROLE first. Use A.2 and C.3 for the local system-role kind and any separate System-classification judgment. Use F.4 only when a description of that kind is current, and F.5 only when its durable naming is current. Use A.13 for the Systems credited at the scale of the Work and A.15.1 to admit the dated occurrence independently. A.2.1 governs the assignment species and obtaining occurrence already required by the A.13 core. Add F.6 only when the receiving Bridge use explicitly relies on precise assignment-bound attribution through that same assignment. A Bridge establishes none of these facts.
* **F.8.** A mint-or-reuse decision may consume an obtaining Bridge plus a separately warranted bounded-use claim; it does not strengthen either.
* **A.2.6.** Scope translation may use an obtaining Bridge only together with an affirmative claim naming the exact direction, scope-correspondence rule, and loss tolerance. Use A.2.6 for the translated scope and membership.
* **A.6.1.** Use it to identify any actual operation application. The `u` designation in a Bridge claim names a proposed use and is not an application binding.
* **A.6.5.** Relation-position labels and SlotSpec claims remain governed by slot discipline.
* **C.29.** Mathematical-lens use may cite a Bridge and bounded-use claim; C.29 still governs the mathematical object, how its elements represent the subject, which operations or inferences that representation supports, what it leaves out and any actual use of it.
* **C.34.** Structural correspondence or morphism adequacy may cite an obtaining Bridge and a bounded-use claim but must establish which relations and constraints still warrant the intended architectural inference or operation in the proposed direction. Distinguish a lost connection from one the description leaves open.
* **A.6.REL.** Applies the F.9 recurrence and occurrence-identity rule only when a receiver must distinguish or reference the occurrence.
* **C.2.1.** Independently constitutes assertions, modal proposals, occurrence-description epistemes, and filled Cards; none supplies the Bridge predicate or occurrence identity.
* **E.24.PUB.** Use it for any `EpistemePublicationRelation` occurrence, particular expression, any selected reusable publication form, and actual presentation carrier for a selected description/Card edition. Publishing creates neither Bridge nor receiving use.
* **A.6.3.CSC, C.26.1, and C.26.2.** Govern coarsening, probe effects, and evidence of how an identified collective system acted when those questions are live.

### F.9:16 - Revision law

1. **Endpoint change.** A changed by-value scheme, local expression, or local-sense claim identifies another F.17 cell. If its projection now coincides with the other one, resolve the designations (§4). Otherwise test the new pair for any Bridge still needed.
2. **Profile change.** A changed kind, symmetry or orientation, endpoint reading, relation-specific correspondence or difference condition, applicability or as-of basis, Boolean truth condition, or stop dependency identifies another profile and occurrence candidate.
3. **Use-content change.** A changed proposed use `u`, direction, use-specific rule, or permitted-loss tolerance identifies another C.2.1 claim while the fixed Bridge remains unchanged.
4. **Polarity change.** Affirmative versus negative is changed claim content; it is not a changed reliance disposition.
5. **Evidence or reliance change.** A changed evidence item, path, currentness window, independently established direct relation cited by the A.10 path, local `RelianceDisposition`, or B.3 `AssuranceResult` calls for checking affected grounds for reliance without reidentifying the fixed Bridge or fixed C.2.1 claim.
6. **Obtaining change.** New endpoint facts may establish, refute, or leave unresolved the predicate for a fixed occurrence candidate without silently changing its identity.
7. **Description, Card, registry, or publication change.** Apply C.2.1 to description/Card identity and E.24.PUB to publication occurrence, form, and carrier; none creates, removes, reidentifies, or recurs the Bridge.
8. **Receiving occurrence change.** Reidentify or revise the Work, assertion, publication, relation, application, or other receiving object under its subject pattern.

### F.9:17 - Acceptance tests

#### F.9:17.1 - Static conformance

* **SCR-F9-S01 (Well-typed direct relation).** Each actual Bridge has exactly two resolved F.17 `SchemeSenseCell` endpoints and one exact relation-semantic profile.
* **SCR-F9-S02 (Different semantic contexts).** The endpoint `<ReferenceScheme, LocalSenseClaim>` projections differ; same-context aliases stay with designation resolution.
* **SCR-F9-S03 (Profile boundary).** The profile contains only kind, symmetry or orientation, endpoint readings, relation condition, applicability and as-of basis, Boolean truth condition, and stop dependencies.
* **SCR-F9-S04 (Obtaining).** Current endpoint facts satisfy the exact profile and all required dependencies are present. Scheme difference, spelling, implementation, evidence score, card, registry, or publication alone fails this test.
* **SCR-F9-S05 (Separate bounded use).** Read the claim under its effective ReferenceScheme (C.2.1). Does it affirm or deny that this exact Bridge `b` suits `u` in direction `d` under rule `r` with tolerance `t`? A proposal naming all four still leaves that question open.
* **SCR-F9-S06 (Reliance branch).** To rely on the claim obtain a descriptive A.10 evidence-provenance path citing independently established direct relations plus a passing local disposition or, when an actual named assurance claim is current, its exact B.3 `AssuranceResult`; only `supported-for-use` supports the attempted assurance use, while `narrowed` supports only its stated narrower use.
* **SCR-F9-S07 (No authorization overread).** Semantic fit, A.10 reliance, and B.3 assurance are not described as legal, policy, or deontic permission.
* **SCR-F9-S08 (Receiving-object boundary).** A named proposed use is never treated as performed Work, assertion, publication, relation, or operation application.
* **SCR-F9-S09 (Card truthfulness).** An actual card concerns an already individuated occurrence; a candidate or negative card concerns the admitted relation kind and has no positive occurrence ref.
* **SCR-F9-S10 (Plain action).** From the terms and rules available in the practice, trace the stated conclusion back to the two local meanings. Show how the account determines what relation to test, and, for a proposed use, what it involves, what would stop reliance and which downstream claims need separate grounds.
* **SCR-F9-S11 (Non-optional identity and recurrence).** The declaration states `BridgeOccurrenceIdentityRule`, asymmetric ordering or symmetric canonicalization, and the non-recurrence of one fixed endpoint/profile tuple; a later basis changes the profile before another candidate is admitted.
* **SCR-F9-S12 (Description and publication boundary).** Every actual description/Card concerns an already individuated occurrence under C.2.1; every modal proposal has no positive occurrence ref; E.24.PUB publication, form, carrier, and registry identity establish neither.
* **SCR-F9-S13 (No adjacent fact by Bridge).** No Bridge creates a local system-role kind or assignment, Work, evidence authority, status transfer, U-kind admission, publication, model-use crossing, or another subject relation.

#### F.9:17.2 - Regression checks

* **RSCR-F9-E01 (Same Bridge, changed use).** Reversing direction, changing the use rule, or changing tolerance reidentifies the C.2.1 claim, not the Bridge.
* **RSCR-F9-E02 (Same claim, changed evidence).** Stale or stronger evidence prompts a check of the descriptive A.10 evidence-provenance path or local disposition, or the B.3 branch, without reidentifying the fixed claim.
* **RSCR-F9-E03 (Required but missing assurance claim).** If a direct domain rule requires an assurance claim and none is current, return `RelianceDisposition=assurance-needed` or block the use. Do not manufacture a positive claim or a generic safety-case record.
* **RSCR-F9-E04 (Profile change).** A changed relation condition or endpoint reading identifies another profile and occurrence candidate.
* **RSCR-F9-E05 (Packaging change).** A changed card, registry entry, publication, form, or carrier leaves the Bridge and fixed bounded-use claim unchanged unless their own discriminators changed.
* **RSCR-F9-E06 (Positive proposal versus occurrence).** An affirmative claim with passing reliance does not by itself establish an actual comparison, assertion, publication, direct relation or operation application carrying out the proposed use.
* **RSCR-F9-E07 (Polarity versus reliance).** Negative claim polarity and a non-passing reliance disposition remain different facts.
* **RSCR-F9-E08 (Reliance versus authorization).** A.10 `pass` or B.3 `supported-for-use` does not imply permission.
* **RSCR-F9-E09 (No inverse or composition).** Neither an asymmetric inverse nor a direct A-to-C Bridge follows without its own profile and obtaining test.

### F.9:18 - Didactic distillation

Choose the inquiry from the recipient’s question, then use the steps that it requires.

1. What conclusion depends on a correspondence between meanings? Select the two exact senses that bear on it.
2. State the proposed correspondence or difference and test it. Report whether the Bridge obtains, is ruled out or remains unresolved.
3. If the recipient proposes using the Bridge, state the action, direction, rule and tolerated loss that still allow their conclusion. Distinguish disproved suitability from a judgement still open.
4. For reliance on a judgement, check the current evidence or assurance. Establish any required authorization separately.
5. If the use happened, identify the actual object and apply the relevant pattern to the claim about it. Make a card only when reuse is worth the maintenance.

A question about two meanings can finish with their relation. For a proposed use, follow what the correspondence preserves to the recipient’s conclusion. An account of what actually happened requires evidence about that occurrence.

### F.9:19 - Archetypal Grounding

#### F.9:19.1 - Tell

When a comparison depends on two local meanings, even of one word, establish what corresponds and which differences remain. FPF calls the established semantic relation a Bridge. Its profile says what the correspondence preserves. Use it for synonymy only when the meanings justify that particular relation. A separate claim says whether that relation suits one proposed use. Evidence, authorization, packaging, and actual performance remain separate.

#### F.9:19.2 - Show: service lane

The service team in §12.1 wants to compare an availability observation with its target. It checks that both use the same quantity, service intervals and denominator and that conversion and rounding preserve the distinction the comparison needs. These grounds let it use this observation for the comparison. Whether the target was met depends on the observed value and the target criterion. Acceptance requires the act or rule that gives that result its effect.

#### F.9:19.3 - Show: access-control lane

A process team and an access-control team both use `operator`. An established `Partial-overlap` Bridge (§6.1) plus an affirmative, warranted label-use claim can support one glossary row. It establishes no access, permission, authority, local system-role kind, assignment, performer, or Work. Recover whichever fact is claimed under its direct pattern; preserve the source term *access-control role* only when referring to the external scheme.

#### F.9:19.4 - Show: episteme lane

An actual card can package the relation claim, bounded-use claim, evidence path, and reliance disposition. It remains an episteme about the Bridge and creates neither the relation nor the receiving act.

### F.9:20 - Bias-Annotation


* **Governance bias.** A separate use claim and reliance check add work. Keep them in ordinary sentences when durable packaging has no payoff.
* **Architecture bias.** Typed relation profiles can look heavier than synonym prose. The five-part script begins with the practical action and introduces exact terms only where they stop a real overread.
* **Ontology and episteme bias.** F.9 resists global meaning claims and keeps claims separate from their subject. Explicit Bridges permit practical cross-context comparison.
* **Pragmatic bias.** Conservative separation can feel slower than reusing a mapping table. A fixed Bridge can support many independently stated uses without being reidentified.
* **Didactic bias.** An explanation using only internal nouns can obscure the action. For a proposed use, explain the action the receiving participant can take, the applicable rule and the result that would make it stop. For example, a registry service can compare terms within its authorized mapping and refer an unresolved meaning to a reviewer.

### F.9:21 - Conformance Checklist

A positive Bridge claim conforms if and only if it meets the applicable conditions below. Apply the further conditions for a use, assurance, Card or publication when it is proposed. When no positive Bridge can be asserted, give the applicable outcome in §4.1.

1. both endpoints resolve to exact F.17 `SchemeSenseCell` values;
2. their semantic-context projections differ;
3. the Bridge has exactly two participants and one relation-semantic profile;
4. the profile contains no receiving-use or reliance content;
5. the profile applies, its Boolean predicate is true, and its dependencies are present before a positive occurrence is cited;
6. each judgement of suitability is a separate C.2.1 claim naming `u`, `d`, `r`, `t`, polarity, and effective scheme;
7. observed loss stays in evidence while permitted loss stays in the bounded-use claim;
8. current ordinary reliance uses the A.10 branch for the same bounded use; when an actual named assurance claim is current, use its B.3 `AssuranceResult` for that use;
9. no reliance or assurance statement is read as authorization;
10. any actual receiving object is recovered under its subject pattern;
11. description episteme, Card, registry record, E.24.PUB publication occurrence, form, and carrier remain distinct from Bridge occurrence and receiving-use occurrence;
12. for an inverse or a direct relation across a chain, the grounds show that its own profile applies and holds (§14.7), even when the earlier proofs suffice;
13. the reusable RelationSignature declares only two endpoint SlotSpecs, while every `CL`, Loss Note, scope/admitted-use, evidence, counterexample, policy, time, model-use, description, publication, or registry value remains a qualifier or neighbor;
14. the non-optional occurrence identity and non-recurrence rule is stated and applied before a Bridge occurrence is referenced; and
15. same-context designation remains outside F.9; claim-bearing source wording with *role* first uses E.10.ROLE, and each recovered system-role kind, assignment, access, permission, authority, Work, evidence-authority, status, U-kind, publication, structure-crossing, or other subject claim returns to its direct pattern.

### F.9:22 - Consequences

**Benefits.** F.9 permits comparison, translation, and bounded reuse without collapsing local senses. One stable Bridge can support several differently directed or differently tolerant use claims, and evidence can change without silently changing relation identity.

**Costs.** A reader must state two premises instead of one: the semantic relation and the bounded-use proposition. Ordinary evidence reliance may require A.10 work. An actual named assurance claim additionally requires a B.3 result. This cost is paid only when a real cross-context use is proposed; a Card remains optional.

**Failure mode avoided.** A Bridge, score, or card can no longer act as a quiet substitute for a local system-role kind or assignment, status transfer, evidence authority, authorization, publication, or performed-work attribution.

### F.9:23 - Rationale

Cross-context comparison is unavoidable, but the truth of a semantic relation and the suitability of one action are different claims. Putting a proposed use's direction, rule and tolerated loss into `BridgePredicateProfile` would reidentify the relation whenever the proposed use changed. Putting them in a separate C.2.1 claim lets one Bridge remain fixed while several uses are affirmed, rejected, narrowed, or reopened independently.

A.10 or B.3 can reopen reliance without erasing the relation. A card can travel without becoming the relation. A proposed use can be warranted without being authorized or performed. These boundaries preserve practical reuse and make each failure local and repairable.

### F.9:24 - SoTA-Echoing

| Claim need | SoTA practice | Primary source | Alignment with F.9 | Adoption status |
| --- | --- | --- | --- | --- |
| Shared labels across contexts are not enough. | Terminology and ontology practice distinguishes objects, concepts, definitions, designations, and typed relations. | ISO 704:2022; ISO 1087:2019; ISO/IEC 21838-2:2021 (BFO). | F.9 resolves exact local senses and tests a direct relation instead of using string equality. | Adopt typed term, concept, and relation discipline. |
| Viewpoint boundaries remain explicit during reuse. | Architecture-description practice distinguishes entity of interest, description, viewpoint, view, model kind, concern, and correspondence. | ISO/IEC/IEEE 42010:2022. | F.9 keeps relation, use claim, card, view, and publication separate. | Adopt boundary-explicit correspondence. |
| Metadata and validation do not create use authority. | Web-data practice separates metadata, provenance, constraints, validation, and exchange from the governed data and act. | W3C Data on the Web Best Practices (2017); W3C SHACL (2017); W3C DCAT v3 (2024). | Evidence and packaging can support a bounded-use claim but do not make a Bridge obtain or grant permission. | Adapt provenance and validation discipline. |
| Interoperability is not semantic identity. | Terminology and controlled-vocabulary practice separates concepts from designations and distinguishes mapping relations instead of treating every mapping as identity. | ISO 704:2022; ISO 1087:2019; W3C SKOS Reference (stable mapping-relation baseline, not current-best SoTA). | F.9 tests exact relation semantics and then judges each proposed use separately. | Adapt only the term, concept, and typed-mapping distinctions; the use-specific judgement is FPF-native. Reject shared spelling, a generic mapping, or interchange success as proof of identity or suitability. |

### F.9:25 - Bridge Card publication discipline

#### F.9:25.1 - Minimal truthful card

A reusable description/Card states its mode and exact C.2.1 identity. An actual one names its already individuated Bridge; a candidate or negative one names the admitted direct Bridge relation kind and modally designates proposed endpoints, profile, and polarity in its ClaimGraph.

On a Card, distinguish an intended use `<u,d,r,t>` from a judgement about it. For a judgement, state whether this Bridge suits that use under those conditions. Give the evidence, observed loss where known, currentness and nearest non-use. For reliance give the A.10 disposition or, for an actual named assurance claim, its B.3 `AssuranceResult`.

If availability matters, use E.24.PUB to establish how the declared audience can obtain the selected edition for the bounded use. Check the particular expression on its carrier and any required form.

#### F.9:25.2 - One occurrence, several claims and descriptions

Several bounded-use claims and description/Card epistemes may concern the same actual Bridge. Their C.2.1 identities differ when their ClaimGraph, EntityOfConcern, or effective scheme differs; the Bridge identity does not. Any review Work or publication occurrence is identified separately under its subject pattern. Prefer one primary current card only when it reduces navigation cost.

#### F.9:25.3 - Revision without silent ontology change

If evidence, observed loss, reliance, assurance, wording, or publication changes while endpoints and profile remain fixed, revise the corresponding claim, evidence relation, disposition, card, or publication. Recheck the same predicate if its grounds change. A different endpoint or profile opens a different candidate (§16).

### F.9:26 - Bundle and endpoint interaction

Descriptions and displays may cite Bridges and bounded-use claims; their governed objects and rules of use remain separate.

When a quality-family claim crosses contexts, observed loss may bear on its bounded-use claim and on B.3 assurance, but neither fact retypes the quality family. An F.9.1 stance note may help readers interpret the claim; it remains a separate episteme and cannot widen the relation, proposed use, reliance, authorization, or occurrence.

### F.9:27 - C.29 mathematical-lens use relation

If the mathematics is still to be chosen, take the intended inference back to what it depends on in the work and try representing that dependence (C.29 §4.2b). Identify the mathematical object and `LensMappingMode`. When a mathematical-lens use relies on cross-local meaning, first recover an actual F.9 Bridge. Then state the exact bounded-use claim for the lens direction, correspondence rule, and tolerated loss, and recover current reliance. Trace what each part of the representation stands for. Carry out the proposed operation and interpret its result for the recipient. When the work already has a rule for that step, apply it directly in the field’s terms too. Compare that result with the one you interpreted. Check where the operations are possible and which conclusions or choices must survive in each required direction. Which distinctions has the representation lost? Where it leaves a condition open, vary it. If the required answer or its necessary grounds change, restore the distinction, obtain the missing grounds elsewhere or narrow the use. For a positive judgement establish why the representation supports the inference over the claimed range. For a claim about actual use, establish who used what and when (A.15.1, and A.1.1 for use of a model in assigned work). A Bridge can make a lens interpretable without making any lens use occur.

### F.9:28 - Review matrix

A reader can test bridge integrity with eight questions:

1. Do both endpoint refs resolve exact F.17 `SchemeSenseCell` values from different semantic contexts?
2. Does the profile say only which semantic relation holds, with its endpoint readings, condition, applicability, truth rule, and stop dependencies?
3. Is the Bridge claimed only after that fixed predicate is true?
4. Are action, direction, rule and tolerated loss clear? Which claim does the record make about this use? Does the evidence establish suitability, rule it out or leave it open?
5. For reliance on a judgement, does that use have a current descriptive A.10 evidence-provenance path citing independently established direct relations and a local disposition or, when an actual named assurance claim is current, its B.3 `AssuranceResult`?
6. Are semantic suitability, reliance, assurance, and authorization kept distinct?
7. If someone says the use happened, is the actual Work, assertion, publication, relation, operation application, or other object recovered under its own pattern?
8. Does any card remain optional packaging rather than the source of relation truth, permission, or occurrence?

For wording such as *same*, *equivalent*, *align* or *map*, begin with what the source claims to match and for what purpose. When the claim concerns meanings, recover the senses and test the proposed Bridge. When it concerns compatible designs, a performed action or another subject relation, establish that relation under its own conditions. Check a bounded use, its reliance and any required authorization when the recipient depends on them.

### F.9:End
