## A.6.REL - Relation Obtaining and Individuation: Distinguish Occurrences When Needed

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.6.REL:1 - Problem frame

**Plain name.** Relation occurrence.

**Primary EntityOfConcern.** An occurrence of an admitted relation kind. Some uses require us to identify a particular occurrence. Others depend only on how many distinct occurrences the evidence establishes.

**Primary working reader.** An engineer deciding whether to report that a relation holds, establish a count or identify a particular occurrence.

**Working concern and viewpoint.** Keep the direct assertion readable. Use the subject pattern’s identity rule when the distinction between occurrences matters. An occurrence, its description, designation and representation each have their own identity.

**Use this when.** You need to say whether a relation holds, whether it held on enough distinct occasions or which occurrence a later claim concerns. A current report may need only a direct assertion. For two reports, test whether their references must coincide (§4). To cite one occurrence or use it as a participant or argument, distinguish it. This can matter even for the first known occurrence.

**First useful move.** Name the relation and its participants. Check the facts or constituting history against the subject pattern’s conditions for the relation to hold. If the supported sentence suffices, stop. If it matters how many occurrences there were or which one it was, use the same pattern’s identity rule as in §4.2.

**What goes wrong if missed.** An epistemic, designation, or representation-side object is treated as what creates the relation it is meant to describe or designate. Repeated assignments with the same participants then collapse into one. At the opposite extreme, every ordinary relational sentence is expanded into a relation-occurrence description episteme even though later work does not need to distinguish occurrences.

**What this buys.** You can sometimes settle a decision about the number of occurrences without finding an exact match for each report. When the decision concerns a particular occurrence, you know what to establish before using its identifier.

**Not this pattern when.** If the wording leaves the direct relation or participants unclear, use `A.6.P` or `A.6.RSIR`. If the defining content does not supply participant meanings, applicability and the obtaining predicate, recover that content first. When case facts do not establish obtaining, keep the claim and its polarity or uncertainty under its direct semantics; an assertion alone supplies no occurrence to individuate. Even if the evidence leaves open whether the relation ever held, it may still give an upper bound on the number of occurrences (§4.2.1). Forecasts, scenarios, counterfactuals and permissions retain their own claim families. Use `A.10` or the current evaluation for a separate reliance judgement. For reusable declaration SlotSpecs use `A.6.5`. When the direct sentence already suffices for the receiving use, stop there.

### A.6.REL:2 - Problem

A report can establish that a relation held and leave open how often it held. A count can settle a decision while leaving open which occurrence a record refers to. When an engineering use does require a particular occurrence, check which of the following claims it needs. Their dependencies concern what warrants each claim. A project can collect the records in a different order.

1. The named participants satisfy the direct relation's predicate under the stated conditions. That establishes at least one occurrence. The direct identity rule determines what counts as the same occurrence.
2. The admitted relation kind falls under `U.Relation`. Its direct pattern states the participant meanings, obtaining condition and occurrence-identity rule. For reusable descriptions a compatible `RelationSignature` declares the corresponding SlotSpecs.
3. A system applies that identity rule to distinguish a particular occurrence for the receiving use. It produces a separate relation-occurrence description episteme only if the recipient needs one.
4. An identifier designates that distinguishable occurrence under a reference scheme.
5. The selected receiving object is either an episteme whose content designates that occurrence, another direct relation that has the occurrence as a participant, or an assertion episteme whose content states that one A.6.1 operation application binds the occurrence as its actual argument value under one named `ArgumentDeclaration`.

The later claim contents do not make the earlier relation obtain. Root `U.Relation` admission is a corpus ontology decision governed by `E.24.UK`. `A.6.REL` supplies the common occurrence discipline, while each direct relation pattern supplies the relation-specific participant meanings, obtaining condition, and occurrence-identity rule used as the admission witness. Project work does not repeat that classification decision.

A system performing explicit-individuation work applies the direct identity rule so one existing occurrence is recoverably distinguishable for the current use; that work neither creates the occurrence nor by itself requires a separate description episteme.

A system performing naming work may subsequently associate a designator with the occurrence, and a receiving episteme may subsequently contain a reference that designates it.

Relation-heavy work often begins from a table row, graph edge, identifier, or reified statement. An engineer can then mistake the represented row, edge, identifier, or reifier identity for world-side relation identity. Applying this method permits use of relation-occurrence identity without reversing representation and ontology and without forcing a relation-occurrence description episteme into every readable sentence.

### A.6.REL:3 - Forces

| Force | Tension |
|---|---|
| Readable assertion vs explicit identity | Engineers need short relation sentences, while some later assertion or description epistemes need one stable occurrence as their EntityOfConcern or designated object and receiving direct relations may need it as a participant. |
| Relation obtaining vs predicate satisfaction | The world-side relation obtains; the actual relation participants, considered under their participant meanings, satisfy the truth-valued condition stated by the semantic predicate. Conflating these substitutes a formal expression for the obtaining relation. |
| Relation kind vs semantic predicate | A relation kind classifies occurrences under an identity rule; a predicate states a satisfaction condition for the jointly considered participants. One is not a synonym for the other. |
| Occurrence vs assertion or representation | An occurrence can exist before anyone asserts, describes, explicitly individuates, names, references, or represents it. |
| Participant identity vs repeated occurrences | Under A.2.1 a system can hold the same role again after an interruption. With the same complete set of participants, establish the interruption to distinguish the episodes. For another relation, recover what marks a new occurrence under its own rule. |
| Construction vs description | A system can create a relation occurrence while performing constitutive work when the direct construction rule says so; that work occurrence may contribute to identity. Producing a row or description episteme is not constitutive by form. |
| Subject-pattern variation vs universal reification | A.6.REL supplies no universal truth-maker, occurrence-identity discriminator, or representation form. Each direct relation pattern supplies its own obtaining and identity settlement; each concrete representation remains under its direct representation pattern and explicit correspondences. |
| Stable reference vs false creation | Identifiers enable later reference, but identifier assignment neither creates the occurrence nor makes the direct relation obtain. |

### A.6.REL:4 - Solution

**Local relation-occurrence mantra.** *Which entities does the claim concern? What establishes or rules out the relation for them? What would make this a new occurrence? Do we need to know how many there were, or which one it was?*

Use `A.22.CGUS` when a receiving use needs a reusable constraint-governed unfolding structure for these continuations and stops.

#### A.6.REL:4.1 - Apply the relation-object architecture discipline

**Relation-object architecture discipline** names the rule set in this subsection. Conforming prose keeps the objects around one direct relation distinct, names the direct relation between adjacent objects, and uses a recoverable name for each current object. `A.6.5` specializes only the `SlotSpec` part of this rule set.

**Short use rule.** Start with the direct relation in question and the entities the statement concerns under each participant meaning. To report actual participation, establish that the direct predicate holds in this case. Add another named object from the relation-object architecture only when the current receiving use depends on that object, and state its direct relation to the object already in view. The tables below help select that additional object and relation; they are not a mandatory form for ordinary relation prose.

The world-side relation comes first. An **actual relation participant** is one `U.Entity` participating in one obtaining relation occurrence under one relation-participant meaning. Participation leaves the entity under its independently governed intrinsic kind. A **relation occurrence** is the obtaining `U.Relation` occurrence itself. The direct relation obtains when the entities in question satisfy its predicate within its applicability. The occurrence-identity rule provides the criteria for reidentification, continuity, and distinction from another occurrence. Signatures, assertions, names, references, and representations retain their separate identities.

##### A.6.REL:4.1.1 - World-side objects

| Canonical FPF name | What this object is | Direct relation to preserve | Naming rule | Subject pattern |
|---|---|---|---|---|
| **actual relation participant** | one `U.Entity`; this is a relation-qualified use of the entity, not a new kind | the entity participates in this relation occurrence under one relation-participant meaning | use the entity's direct kind and current name; use a governed designator only when naming or reference is current; in relation prose add the domain participant meaning, as in `Robot-7 as the holder system` | the participant's direct pattern and the direct relation pattern |
| **relation occurrence** | one obtaining occurrence admitted under `U.Relation` | the occurrence has the actual participants and is classified by the direct relation kind; it obtains when those participants satisfy the relation obtaining predicate within its applicability | use the readable direct relation sentence until stable occurrence reference is needed; then use a relation-occurrence designator assigned after the identity rule is applicable | the direct relation pattern and `A.6.REL` |

The phrase **actual relation participant** says how the entity participates in this occurrence. The entity retains its own name. A separate description episteme is optional.

##### A.6.REL:4.1.2 - Relation-kind settlement

The relation kind is a classificatory distinction over relation occurrences. Every admitted direct or derived relation kind has one direct subject settlement that states relation-participant meanings, an obtaining predicate, applicability, and an occurrence-identity rule as semantic and rule content. A derived kind additionally names its base-definition and substrate dependencies. Ordinary use may omit explicit individuation when no receiver needs it; that omission does not mean the identity rule is absent. World-side entities participate according to the settlement while retaining their own kinds.

| Canonical FPF name | What this object is | Direct relation to preserve | Naming rule | Subject pattern |
|---|---|---|---|---|
| **relation kind** | a classificatory distinction whose individuals are relation occurrences; `E.24.UK` admits a durable U-kind only when the direct relation pattern supplies the required witness, while a narrower relation distinction remains governed without automatic `U.*` admission | classifies relation occurrences governed by one obtaining predicate and one occurrence-identity rule | use the accepted domain relation name; a new durable Tech name follows `E.24.UK` admission and `F.18` naming, while morphology alone establishes neither | the direct relation pattern and `A.6.REL`; `E.24.UK` when durable U-kind admission is current |
| **relation-participant meaning** | relation-local semantic content specifying one domain contribution to the obtaining predicate | specifies how an entity figures in the obtaining predicate while retaining its intrinsic kind | use the domain meaning declared by the direct pattern, such as `holder System` or `assigned local system-role kind` in an A.2.1 direct species; keep it local to that relation kind | the direct relation pattern |
| **relation obtaining predicate** | truth-valued rule content evaluated on entities under their respective relation-participant meanings | satisfaction of this predicate is the stated criterion for the direct relation obtaining | use the condition from the subject pattern, such as the predicate of one directly declared species under `U.SystemRoleAssignment`; notation used to express it keeps its source name; use `C.29` for a declared mathematical-lens use | the direct relation pattern |
| **relation occurrence-identity rule** | rule content for reidentifying one occurrence and distinguishing it from another | for an actual occurrence, first establish that the facts or constituting history satisfy the direct predicate. When comparing possible histories (§4.2.1), check the predicate and apply the identity rule separately in each history | name the world-side discriminator supplied by the direct relation pattern, such as participant-determined identity or maximal continuous obtaining interval | the direct relation pattern and `A.6.REL` |

**Public name.** `U.Relation` denotes the admitted root occurrence kind. A direct relation kind keeps its own governed name, participant meanings, obtaining predicate and occurrence-identity rule.

The named card supplies the root name used by E.24.UK and F.18:

```text
NameCard:
  NameCardId: NC-U-RELATION
  GovernedValueRef: U.Relation under A.6.REL
  SubjectPatternLocator: A.6.REL
  ReferenceScheme: FPFCoreReferenceScheme
  LocalSenseRef: individuable obtaining relation occurrence whose direct pattern supplies participants, obtaining conditions, and identity
  TechLabel: U.Relation
  PlainLabel: relation occurrence
  CandidateSet: U.Relation; U.RelationOccurrence; U.ObtainingRelation; U.IndividuatedRelation
  RejectedCandidates: longer candidates expose occurrence or obtaining but lose the established root retrieval head; U.Relation remains safe only with the A.6.REL identity discipline
  SelectionRationale: preserve the root name while distinguishing existence, kind admission, explicit individuation, identifier assignment, and reference use
  LineageEntries: existing local U.Relation declarations narrowed to individuable obtaining occurrences
  RefreshCondition: reopen if direct relation patterns cannot supply stable occurrence identity for an admitted relation kind
```

In the world-side relation, the actual entities participate directly under the relation-participant meanings. When assertions and descriptions need typed reuse, a reusable declaration episteme declares those meanings without becoming the world-side relation.

##### A.6.REL:4.1.3 - Reusable declaration episteme

| Canonical FPF name | What this object is | Direct relation to preserve | Naming rule | Subject pattern |
|---|---|---|---|---|
| **`RelationSignature`** | a `U.Signature` declaration episteme whose EntityOfConcern is the direct relation kind | its content states a reusable declaration of the relation-participant meanings, obtaining predicate, applicability, occurrence-identity rule, and only the SlotSpecs needed by receiving typed uses | name the declaration episteme from its accepted direct relation species, for example the `RelationSignature` for `MaintenanceInspectionAssignment`; the name denotes the declaration episteme, not the relation kind or an occurrence | `A.6.0` |
| **`SlotSpec`** | a declaration-content component identified inside one `RelationSignature` by its declaration-local `SlotKind` | corresponds to one relation-participant meaning and states the required `ValueKind` of the entity under that meaning and the designation mode in a receiving episteme | use the declaration-local name supplied by the subject pattern, such as `HolderSystemSlot` in the `MaintenanceInspectionAssignment` signature; refer to the complete component as that SlotSpec in the named `RelationSignature` | `A.6.5` |

`SlotKind`, `ValueKind`, and `refMode` answer different questions. `SlotKind` identifies the declaration component locally. `ValueKind` specifies the independently governed kind the designated entity must satisfy. `refMode` states how a receiving episteme designates that entity. Together they specify one declaration component; world-side entities and occurrences keep their independently governed identities.

##### A.6.REL:4.1.4 - Claim and description epistemes

| Canonical FPF name | What this object is | Direct relation to preserve | Naming rule | Subject pattern |
|---|---|---|---|---|
| **relation-participant designation** | a value or governed reference in a receiving episteme; it retains its own value kind or RefKind | identifies the entity under one relation-participant meaning through the content position corresponding to its declared `SlotSpec` | name the value or reference under its own governor and effective reference scheme; if a concrete representation field carries it, keep that field's source name and state the explicit declaration or representation correspondence to the SlotKind; equal spelling is only a representation choice, never object identity | `C.2.1`, `A.6.5`, and `F.18` when durable naming is current |
| **relational assertion** | a claim-bearing `U.Episteme` | its content states affirmative or negative assertion polarity for the direct obtaining predicate with relation-participant designations; an affirmative assertion may designate an already individuated occurrence only after current case facts or constituting history satisfy that predicate and the direct identity rule has been applied; the assertion states that result; assertion form alone does not establish or constitute the occurrence; a forecast, scenario, counterfactual, permission, or other claim family keeps its own direct semantics, while supported, refuted, or unresolved reliance belongs to `A.10` or the receiving evaluation | name the asserted direct relation and its polarity; name the direct claim family whenever ordinary affirmation or denial is insufficient | `C.2.1`, the direct claim pattern, and `A.10` or the receiving evaluation for reliance |
| **relation-occurrence description episteme** | a `U.Episteme` whose EntityOfConcern is one explicitly individuated relation occurrence | describes that occurrence without replacing it; description form alone does not supply occurrence identity | use `description of <relation-occurrence designator>` in readable prose; give a reusable description-episteme kind its own governed name only when another use depends on that kind | `C.2.1` |

A receiving episteme contains a relation-participant designation in a content position corresponding to one declared SlotSpec. A concrete representation may carry that designation in a field, but the field keeps its source name and corresponds to the declaration-local SlotKind only through an explicit declaration or representation correspondence. Reusing the SlotKind spelling for convenience does not identify the field, SlotKind, designation, or participant.

A designation can identify a `U.Entity` correctly in a negative assertion or while a claim remains unresolved. The entity is an actual participant when the direct relation predicate holds for the entities in question within its applicability. An obtaining occurrence is a `U.Relation`. The receiving episteme retains its own `C.2.1` identity.

##### A.6.REL:4.1.5 - Naming, reference, and representation

| Canonical FPF name | What this object is | Direct relation to preserve | Naming rule | Subject pattern |
|---|---|---|---|---|
| **relation-occurrence designator** | a name associated with one already recoverable relation occurrence under a naming relation and effective reference scheme | designates the occurrence; assignment of the designator does not create or individuate it | apply `F.18`; select a name that exposes enough of the direct relation and identity distinction for its receiving use | `F.18` |
| **relation-occurrence reference** | a reference value of one RefKind under an effective reference scheme | a system applying the governed resolution method obtains the already recoverable relation occurrence as referent | use the governed RefKind whose declared referent range admits this relation kind; a field ending in `Ref` names the reference value, not the occurrence | `F.18` and the direct RefKind pattern |
| **representation element** | an element of a declared representation | represents an object, claim content, or declaration, or corresponds to one independently governed object in this relation-object architecture | keep the source representation's own name and state an explicit correspondence naming both the source element and the FPF object; do not rename the source element into that object | the applicable representation or representation-transition pattern; `C.29` when a mathematical-lens use is claimed |

To find what a field or edge represents, trace how someone creates it and how the next operation uses it. Could two entries record one occurrence? Could the same entry be reused for another? Check the proposed correspondence against the source declaration and the direct identity rule. Leave an uncertain match open. Keep the source term for the source element. That correspondence never identifies a source representation element with the represented FPF object. Representation preservation stays with the selected representation or representation-transition pattern; `C.29` governs a declared mathematical-lens use. Structural equivalence goes to `C.34`, and cross-context sameness goes to `A.6.9`.

##### A.6.REL:4.1.6 - Use the subject pattern for the current object

| Current question | Subject pattern |
|---|---|
| What relation obtains, under which participant meanings, predicate, and identity rule? | the direct relation pattern, with `A.6.REL` for occurrence individuation |
| What reusable declaration and SlotSpecs are needed? | `A.6.0` and `A.6.5` |
| What assertion or description episteme is current? | `C.2.1` and the direct claim or description pattern |
| What durable designator or reference is current? | `F.18` and the direct reference pattern |
| What selected representation element is current, and what object or claim content does it represent? | the selected representation or representation-transition pattern; `C.29` when a mathematical-lens use is claimed |
| Which object is hidden by unresolved source wording? | `A.6.P`, `A.6.RSIR`, and `E.10`, followed by the subject pattern recovered there |

For an actual Work claim, recover the acting System through the applicable Work conditions. Relation occurrences obtain; epistemes carry declarations, assertions and descriptions; names and references stand in designation relations. Ordinary metonymy may remain when the capable participant and its relation are recoverable.

##### A.6.REL:4.1.7 - Name only the minimum current object

The relation-object architecture organizes the distinct objects that may become current. For each relation sentence, select only the object needed by the current use. Stable relation-kind semantics belong once in the direct relation pattern or ontic. A reusable declaration belongs once in its `RelationSignature`. A durable name belongs once in its F.18 naming settlement. Later prose names the object current for its use and cites the subject pattern for already established neighboring objects.

| Current use | Minimum sufficient text | Add another object only when |
|---|---|---|
| ordinary direct relation assertion | one readable sentence affirming or denying the direct relation for the entities in question under their respective participant meanings | predicate interpretation or occurrence identity changes the next engineering move |
| repeated typed assertion or description episteme | cite the direct `RelationSignature`; carry relation-participant designations in content positions corresponding to its SlotSpecs; if a concrete representation field carries one, keep its source name and state the explicit declaration or representation correspondence | the declaration, ValueKind, RefKind, designation, or correspondence itself is under examination |
| count or bound | say which occurrences qualify and what count the evidence supports under the direct identity rule (§4.2.1) | a disputed match, omission or change of scope could affect the count |
| assertion or description referring to a particular occurrence | use the relation-occurrence designator or reference and cite the direct occurrence-identity rule | participant meaning, obtaining, continuity, or repeated-occurrence identity is disputed |
| representation-dependent use | name the source representation element, the represented FPF object or claim content, and their explicit correspondence | representation preservation or loss is current under its applicable pattern, structural equivalence is current under `C.34`, or cross-context sameness is current under `A.6.9` |
| ontology or wording repair | recover the current object and only the adjacent relations needed to resolve the wording | the repair has not yet recovered a unique current object and subject pattern |

In recognition text, prefer the readable direct relation sentence. Put the reusable declaration, occurrence-identity rule, naming settlement, or representation correspondence in nearby Tech or assurance text governed by its direct pattern, and refer to it when another declared use depends on it. Precision comes from recoverable subject patterns and explicit relations between adjacent objects, not from repeating the complete architecture.

This rule keeps elaboration additive. Each new receiving use introduces only the object on which that use depends and the object's direct relation to an already recoverable object. When the use stops at the world-side relation, the prose adds no signature, occurrence-description, naming, or representation apparatus.

#### A.6.REL:4.2 - Apply the receiving-use test

If you have two reports that might refer to the same occurrence, try the required count, explanation or choice twice. Treat them first as accounts of one occurrence, then as accounts of different occurrences, where both readings fit. With several reports, also try the matches together (§4.2.1). Compare the answers and their grounds. Would you also have to say which one it was? If a particular occurrence matters, find out where it will be used. A claim or description can refer to it (C.2.1). It may itself participate in another relation, or supply an argument in an identified application of an operation (A.6.1). For a claim about work, establish separately who acted and what method they used (A.15.1).

1. Name the direct relation kind and participants in a readable sentence. For a report that it holds, check the relevant facts or constituting history against its predicate and applicability, or use an existing judgement with grounds for this case. When the facts leave it open, report that uncertainty. A relation sentence can also state a rule or a proposal without asserting an actual occurrence.
2. **What does the receiving use require?** Does the direct sentence suffice? Is there a count to establish? Must you identify one occurrence or tell it apart from another, even with the same participants?
3. If all you need to report is that the relation holds, the direct sentence may suffice. For a count or a bound, use §4.2.1. Continue to steps 5–7 if you need to track occurrences, compare references to them or use one as a participant in another relation or an argument of an operation.
4. Stop when the direct sentence or the count settles the question. Add a separate description of an occurrence only when someone needs it.
5. Carry forward the judgement from step 1. If the predicate is false for these entities under these conditions, there is no such occurrence. If the grounds leave its truth open, individuation lacks a premise. To distinguish an occurrence that the grounds establish, recover the direct identity rule. Use `A.6.P` when the claim itself is unclear and `A.10` when the grounds for reliance are in question.
6. Apply the identity rule across histories consistent with the evidence. Which occurrence can the reference identify? If none fits, check the reference and its grounds. When comparing two reports, first find a consistent history in which both have referents. Qualify the comparison if either reference is uncertain. Could the occurrences coincide? Could they differ? The reports may agree in every consistent history without identifying which occurrence it was. Exhibit a history for possibility and cover all for necessity. Resolve a remaining ambiguity if it matters. Assign an identifier for stable reference only once you can establish which occurrence it denotes.
7. Once you can identify the occurrence, use the subject pattern for the receiving object to check the claim you need.

   - Designate the occurrence in a receiving assertion or description episteme;
   - for a receiving direct relation, verify its obtaining with that occurrence as a participant;
   - or, for an already identified operation application, verify the named A.6.1 `ArgumentDeclaration`, designation rule, ValueKind, cardinality, and binding predicate before an assertion episteme states that the occurrence is its actual bound argument value.

Occurrence existence depends on the direct relation obtaining. Reidentification and distinction from another occurrence depend on the direct identity rule. Explicit individuation depends on a named receiving use. Identifier assignment and reference use depend on an already recoverable occurrence. None of the later moves makes the earlier relation obtain.

##### A.6.REL:4.2.1 - Do the reports establish enough distinct occurrences?

Can you prove a relation held on separate occasions even if no particular pair of reports proves it?

**What counts once?** Fix period, participants and conditions. Apply §4.3 to identify repeat reports. What could each source observe, duplicate or miss (C.2.6 §4.1.1)? Are we counting reported occurrences or all qualifying occurrences?

**Could fewer occurrences explain the evidence?** Find one consistent history or revisit the assumptions. For a positive integer minimum `h`, look for a history with at most `h − 1` qualifying occurrences.

* Start with the most restrictive report. For the next one try each possible match to an existing occurrence and a separate occurrence. Allow errors where plausible. Stop on a branch once the evidence forces the minimum however you complete it.
* Fit matches, omissions and intervening events into one history. For a total, include unreported qualifying occurrences. Pairs can fit separately yet conflict together. On contradiction return to the last choice with an alternative. To rule out a single occurrence for several reports, show that no possible match is common to them all. See §5.1.1 for an example.
* One complete history below the minimum defeats the guarantee. Ruling them all out proves it. To establish a shortfall, reverse the question. Could any consistent history reach the minimum, including occurrences the reports may have missed?

**Can you list the matches?** Suppose each report concerns one qualifying occurrence. For each report, take what the source could have recorded about the participants and occasion. Vary what it leaves open within the applicable period and terms. Use the identity rule to see which of the resulting possibilities could refer to one occurrence. List the possible matches where feasible. For a count of the occurrences reported, how few distinct matches could explain all the reports?

With a finite list of possible matches per report, take a report with the fewest remaining alternatives. Try each match in turn and set aside the reports the chosen occurrence can also explain, where matching is independent. To challenge a lower limit of `h`, stop a branch once `h − 1` occurrences leave any report uncovered. This search needs no list of arbitrary unreported events. A claim that the actual total fell short needs separate grounds limiting what could have gone unreported.

A covering choice suffices if the occurrences can coexist and reports can be matched independently. Otherwise test them jointly. For a total include other occurrences required by the evidence.

**How many had happened by the decision?** Identify the event that makes each occurrence count. In each proposed history give every report of the same event the same event time. [One clock correction must work throughout the period it covers](../09-part-c---kernel-extension-specifications/54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta44---rhythm-cadence-and-synchronization). Try placing fewer than the required number by the deadline and all the rest after it. For a total, include events the evidence requires even where nobody reported them.

If there are exactly `n` qualifying occurrences over the period, find the largest number `d` that could fall after the deadline **together**. At least `n − d` had happened by then. A history realising `d` establishes that this is the most we can guarantee. If the total is uncertain but always finite, make the subtraction for each possible total separately and take the smallest result. A later observation can settle that count. [What could the chooser already tell](12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel511---example-of-proving-a-minimum-without-identifying-the-episodes)? For that question use only what reached the chooser and was available at the choice.

**What could change the finding?** If both answers remain possible, compare a history on each side. Which record could distinguish them? What would each entry settle across all remaining histories? When a rule changes, revisit what excluded the smaller count. Before relying on totals after withdrawals, establish who can match a notice to the occurrence counted (C.29.1 §4.4.2). A new trial can add an occasion. Only evidence about an earlier one can establish what happened then (A.15.1 §5.4, E.23 §4.1a).

#### A.6.REL:4.3 - Select an identity rule that survives repetition

Two assertions about the same entities can refer to different occurrences of the same kind. The entities alone identify the occurrence only if the subject rule excludes that possibility. The `RelationSignature` SlotSpecs govern how an assertion or description designates the entities.

SlotKinds identify declaration components; database-row and representation keys identify representation elements. Neither function supplies the world-side occurrence-identity rule; apply any constitutive-participant contribution declared by that rule.

When the same participants can enter more than one occurrence, the direct pattern declares the discriminator that exists in that domain:

| Occurrence-identity condition | Direct identity contribution |
|---|---|
| One occurrence is determined by its participants | the direct relation kind and identities of the actual participants jointly determine occurrence identity |
| The same participants stand in the relation during separate episodes | participant identities together with the maximal continuous obtaining interval or another declared episode boundary determine occurrence identity |
| Performed constituting work creates a new occurrence | participant identities together with the constituting work occurrence determine occurrence identity |
| A transformation occurrence rather than its producing work contributes to identity | participant identities together with that transformation occurrence determine occurrence identity, but only when the direct transformation and relation patterns include it in the relation occurrence-identity rule |
| The relation kind uses another domain identity rule | the discriminator supplied by its subject pattern |

For a count alone (§4.2.1), apply the construction rule within each history. Vary who could have performed the construction and with which inputs subject to that rule and the evidence. A construction has to qualify in the history where you count its result. A bound common to all the histories can hold while the constructor’s identity remains open. For an account identifying a particular performed construction, recover each constructing `U.System` through A.13 and let A.15.1 independently admit the performed construction Work.

Add F.6 only when the occurrence-identity explanation or a later receiving claim expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 establishes that Work-assignment link and identifies neither the assignment nor the performer. A short explanation may omit an unused assignment identifier.

Missing or failed attribution alone leaves independently admitted construction Work intact; if the same finding defeats a consumed admission premise, recheck that premise and its dependent conclusions under A.15.1.

Also recover the enacted constructor Method, input entities, and the identity contribution of that Work occurrence.

To distinguish repeated installations of the same part, establish whether the rule governing the installation history treats the work as starting or ending an episode. Check the participants, applicability and facts that make the relation hold. A record of work alone cannot supply that identity rule. The part’s present connection to the whole may already settle a question about composition (A.14, §5.2).

Use the relation’s own identity and continuity rule. An edition or publication may be a participant, supply a required ground or change a condition for continuation. For instance, a grant can lapse on a policy change unless carried forward (A.2.8.PER §4.4). Merely learning about a relation or describing it anew leaves the occurrence unchanged.

#### A.6.REL:4.4 - Separate occurrence, assertion, reifier, relator, description, and publication

A relational assertion is an episteme whose content affirms or denies the direct obtaining predicate for the designated entities under their respective participant meanings. Keep forecasts, scenarios, counterfactuals, permissions, and other claim families under their direct governors. Record supported, refuted, or unresolved reliance separately under `A.10` or the receiving evaluation. The assertion and its reliance posture can be revised or superseded while the world-side relation remains unchanged.

A reifier is a representation-side term or node. A system may use it to represent statements about a proposition, assertion episteme, or relation-occurrence description episteme. Its presence does not make the direct relation obtain and is not a world-side occurrence-identity rule.

A direct material-relation ontology may identify a relator: a dependent material truth-maker through which its participants stand in the relation. Introduce one only when that ontology identifies the relator, its dependence relations to the participants, and its occurrence-identity rule. Do not generalize that relator to relation kinds whose direct ontology does not provide those three settlements.

An episteme can describe a relation occurrence. A second episteme can describe the first episteme.

Under a publication-relation occurrence, a selected episteme edition is available to the declared audience and use. If an information carrier is current, `E.17` governs its publication-kit use and `E.24.PUB` governs publication; carrier identity replaces neither episteme identity nor relation-occurrence identity. None of these objects replaces the direct occurrence-identity rule.

#### A.6.REL:4.5 - Use one relation occurrence as a participant of another

Before asserting or relying on one relation occurrence as another relation's participant, identify the first occurrence under its direct identity rule. The receiving direct pattern states a participant meaning whose admitted kind includes `U.Relation` or the specific relation kind. For typed reuse, its `RelationSignature` declares the corresponding SlotSpec.

In the world-side receiving relation, the occurrence itself is the participant; the designation in an assertion or description denotes it under the applicable reference rule. Individuation establishes what the assertion refers to; it does not make the world-side participation begin.

Ordinary typed participation applies here. The first occurrence keeps its kind, participants, obtaining condition, and identity. The receiving relation keeps its participant meanings, obtaining condition, and identity rule; the receiving `RelationSignature` keeps its SlotSpecs. The reference used by an assertion belongs to neither world-side occurrence.

#### A.6.REL:4.6 - Keep ordinary relation use lightweight

The direct relation pattern states the shared participant meanings, obtaining predicate, applicability, and identity rule once; later uses cite only what their branch consumes.

These branches share the same direct relation. Use the shortest branch that answers the question. The identity rule can support a bound or identify a particular occurrence. The independent `RelationSignature` branch serves typed reuse.

```text
readable direct relation with named participants and grounds for its stated status
  +-- current report supported for these participants and conditions -> use it
  +-- count or bound needed -> apply the identity rule across possible histories (§4.2.1)
  +-- receiving use needs a particular occurrence
      +-- for an obtaining relation, apply the direct same-versus-new-occurrence rule
      +-- then add only the receiving branch that consumes the distinguished occurrence
          +-- description or assertion designation
          +-- identifier or stable reference
          +-- occurrence as another direct relation's participant
          +-- occurrence as a declared operation argument
  +-- RelationSignature and SlotSpecs independently, only when typed reuse matters
```

To refer to a particular occurrence in a description, give it a stable identifier or assert that it participated in another relation, first establish which occurrence you mean. The relation can hold before anyone identifies or records it.

#### A.6.REL:4.7 - Keep world-side change separate from episteme editions

Whenever current wording or work says that a relation occurrence, claim, reusable declaration, name, reference, description, or publication "changed," ask what differed before and after. Compare the claim or record, if any, with the grounds for the relation to hold or cease. Could the record be different with the same relation, or the relation different with the same record? Identify each change the evidence supports and apply that object's own continuity, identity, revision or edition rule. This selection does not require an A.10 evidence relation:

| Changed object | Move |
|---|---|
| direct relation occurrence | apply the direct identity rule to the current case facts or constituting history and determine continuation, cessation, split, or another occurrence; for a temporally extended occurrence, use only the temporal boundary declared by that rule |
| relational assertion | identify changed claim content under `C.2.1`; a content change identifies another episteme, while retraction or supersession concerns how the assertion is used |
| `RelationSignature` | identify the changed declaration under `A.6.0` and `C.2.1`; establish an edition relation when continuation as another edition is claimed |
| identifier assignment | assign, retire, or replace the designator under `F.18` |
| reference use in an episteme | reinterpret or retarget the designation under `F.18` and the receiving SlotSpec |
| description episteme | identify changed content as another episteme under `C.2.1`; establish an edition relation when that continuation is claimed |
| publication occurrence | end the current publication occurrence or establish another under `E.24.PUB`; use `E.17` when a changed reader-facing form is needed |

A relation occurrence has identity under its direct rule; a temporally extended occurrence also has temporal history under that rule. Revising an episteme about an occurrence does not by itself establish a change in that occurrence.

Check whether the changed episteme or performed Work changes a participant, a ground or continuity under the direct rule. Current case facts or constituting history must separately satisfy the direct continuation, cessation, or same-versus-new-occurrence rule. Another edition of an assertion, signature, or description episteme, or another publication occurrence, therefore does not by itself entail a new relation occurrence.

Use `A.10` only for a separate evidence-based reliance question. Determine world-side continuation, cessation, or a new occurrence from current-case facts or constituting history under the direct identity rule.

### A.6.REL:5 - Archetypal Grounding

#### A.6.REL:5.1 - Repeated occurrence of one direct system-role-assignment species

Suppose a maintenance practice has declared a species of `U.SystemRoleAssignment`. The question is whether matching the complete participant set identifies one assignment across two observations.

1. **World-side participants and occurrence.** `Robot-7` remains an admitted `U.System`; `InspectorSystemRole` remains one local C.3 kind. `InspectionAssignment-17` is an occurrence of directly declared `MaintenanceInspectionAssignment <: U.SystemRoleAssignment`. `Robot-7` participates as the holder system and `InspectorSystemRole` as the assigned local system-role kind. Those two values are the complete participant set of this direct species.
2. **Direct settlement.** The maintenance domain declares the participant meanings, predicate and applicability of `MaintenanceInspectionAssignment`. This example assumes that the shift facts satisfy that predicate for the two entities. Under `A.2.1:4.3`, the occurrence continues while the predicate holds without interruption for the same complete participant set. The assignment ends when the predicate ceases to hold. If it holds again later, a new assignment begins. A gap in the observations leaves open what happened in between.
3. **Reusable declaration.** For typed reuse, the `MaintenanceInspectionAssignment` `RelationSignature` contains `HolderSystemSlot : U.System / U.EntityRef` and the declaration-local `AssignedSystemRoleKindSlot` with `MaintenanceSystemRoleKindDomain` as ValueKind and `ByValue` as refMode. In `InspectionAssignment-17`, `InspectorSystemRole` is the assigned-kind participant value. A stronger direct species adds only its identity-bearing participants. `assignmentInterval` remains assertion or occurrence-description content, not another participant SlotSpec.
4. **Assertion and participant designations.** An `InspectionAssignmentAssertion` carries designations corresponding to the species' declared SlotSpecs and states the currently known `assignmentInterval` separately. For a staffing report, the assertion can simply state who is assigned as inspector during the shift. A receiver who needs to cite the particular assignment can use `InspectionAssignment-17` for the occurrence identified in this example.
5. **Occurrence identity, designator, and reference.** Suppose two episodes of the same direct species have the same complete participant values but occur in inspection shifts separated by a demonstrated predicate-false period. To prepare a history or Work-attribution claim that must distinguish the episodes, a practitioner applies the A.2.1 continuity rule, distinguishes the second occurrence, and assigns a designator only if stable reference is needed. A roster-row identifier, copied field set, taxonomy edition, reference scheme, or reused source key cannot collapse or split the two episodes.
6. **Representation.** A roster row or diagram edge may represent the assignment assertion or an occurrence-description episteme. A roster row's fields and key retain their representation-side meanings; the source elements of a diagram edge retain their representation-side meanings.

   An explicit declaration or representation correspondence relates a source field to the SlotKind and the carried value or reference to the participant designation; using the same spelling for field and SlotKind is optional and establishes no identity. Representation identity does not replace the A.2.1 occurrence rule.

The practical payoff is visible at each stop. In a current staffing report, keep the readable direct sentence. For typed reuse, consult the existing declaration. When history or Work attribution must distinguish a repeated episode, apply the A.2.1 continuity rule and distinguish that episode; assign a designator only if stable reference is needed.

##### A.6.REL:5.1.1 - Example of proving a minimum without identifying the episodes

A maintenance planner checks the roster once per shift for three days. How many distinct assignments of Robot-7 as inspector were in force at those three checks? The plant’s records establish that Robot-7 held no inspection assignment during either break between shifts. Three reliable roster extracts each confirm that the robot was assigned at one check, but the exact dates have been lost. Several extracts may describe the same check. The dates can vary independently within the limits shown below.

| Extract | Possible shifts |
|---|---|
| A | Monday or Tuesday |
| B | Tuesday or Wednesday |
| C | Monday or Wednesday |

**Were there at least two assignments?** Try one. A and B could both concern Tuesday, B and C Wednesday, A and C Monday. No shift fits all three. The breaks rule out an assignment spanning two checks. So the extracts establish at least two distinct assignments. For instance, A and B can describe Tuesday and C Monday. Three assignments also fit, with A on Monday, B on Tuesday and C on Wednesday. If the planner now needs proof of three, a complete roster for the three checks would settle it. With both breaks established, it suffices to find out whether the robot held that role at every check. The dates of the extracts can remain unknown.

**Change one premise.** Suppose instead that the log goes silent between Monday and Tuesday and there is no other evidence of release. A and B could concern Tuesday and C Monday, all during one uninterrupted assignment. The break before Wednesday would still be established. A record establishing the first release would restore the guarantee of two.

**Change what counts.** If the planner needs evidence of two completed inspections, look for the work performed on each occasion (A.15.1). Two assignments alone leave that question open.

**How many by Tuesday?** Suppose only B and C survive, with both breaks confirmed. For this count use the time of the roster check for each reported assignment. A new finding establishes that the extracts concern different roster checks. Each could concern Wednesday. At most one can do so. Of the two assignments described, at least one was in force by Tuesday’s check. B on Wednesday and C on Monday show why we cannot promise two. A manager deciding on Tuesday had no information about the assignments then. Receiving both extracts and the new finding on Thursday establishes the earlier minimum. It cannot establish that the manager could rely on it on Tuesday. With both extracts but without the new finding, both could still refer to Wednesday (§4.2.1).

**For other relations.** Keep the rule that separates occurrences and the evidence that ruled out a smaller number. When the decision calls for a different count, check which of those grounds still apply before arranging new work.

#### A.6.REL:5.2 - Hypothetical installed-part boundary

A maintenance engineer asks whether bearing B is a component of pump P now. Inspection finds B seated in the pump housing and supporting its shaft. Under A.14 these connections establish the present `ComponentOf(B,P)` claim. A matching bearing in stores can replace B later.

A different question is whether removing B and then installing it again counts as one installation episode or two. Use the plant’s rule for its maintenance history. If removal closes an episode, a recorded removal followed by a fresh installation gives two episodes with the same bearing and pump. A.14's present component claim and the names of the two parts leave that historical rule to the plant.

#### A.6.REL:5.3 - Formal reduced case

The expression `3 < 5` is assertion content written in a mathematical notation. Under the referenced arithmetic structure, the values three and five satisfy the less-than predicate. The expression is not thereby a relation occurrence. No receiving use in this case needs the obtaining less-than relation occurrence explicitly individuated under `U.Relation`, so the engineer stops at the assertion. A graph edge or RDF reifier introduced by tooling remains a representation of the proposition or assertion and is not an occurrence-identity rule in the formal subject domain.

#### A.6.REL:5.4 - Relation occurrence as a participant

`C.22.PFR` has one actual-condition relation occurrence and one problem-criterion-applicability relation occurrence as world-side participants. Each is individuated under its own direct identity rule. The PFR direct pattern states those two participant meanings, its obtaining condition, and its identity rule; the PFR `RelationSignature` episteme declares the corresponding SlotSpecs. A PFR assertion designates the two occurrences according to those SlotSpecs. PFR is a direct relation, not an episteme whose content merely groups two assertions.

#### A.6.REL:5.5 - Description and publication recursion through the relation-object architecture

Let `R1` be the already individuated second `MaintenanceInspectionAssignment` occurrence from 5.1.

1. An assignment-occurrence description episteme `E1` has `R1` as its EntityOfConcern. In the reusable C.2.1 `EpistemeConstitutionRelationSignature`, the declaration-local SlotKind `EntityOfConcernSlot` names the entity-of-concern participant meaning. In a card representation of `E1`, the source field `entityOfConcernRef` corresponds to that SlotKind only through a declared representation correspondence; its `U.EntityRef` value is the participant designation that resolves to `R1`. Neither spelling nor containment identifies the field, SlotKind, designation, or occurrence.
2. A second episteme `E2` contains the result of evaluation work concerning the adequacy of `E1`. Its EntityOfConcern is `E1`, not `R1`. A field in a reusable card or other representation may carry a `U.EntityRef` designating `E1`; it corresponds to `EntityOfConcernSlot` only through a declared representation correspondence. The two epistemes therefore have different EntitiesOfConcern and retain separate C.2.1 identities: `E1` describes `R1`, while `E2` evaluates the adequacy of `E1`.
3. Under a publication-relation occurrence, the current edition of `E1` is available to a declared audience and use. The selected episteme edition is an actual participant of that publication relation under the publication pattern's participant meaning. The publication form and its representation elements retain their own kinds and correspond to the published episteme only through the declared publication and representation relations.

A system performing revision work can establish another edition of `E1` or `E2`; a system performing publication work can establish another publication-relation occurrence for a selected edition.

`R1` continues or ceases as the facts of the assignment satisfy or cease to satisfy the species' predicate under the continuity rule of `A.2.1`. The description episteme can itself participate in another relation or be the EntityOfConcern of another episteme while the assignment retains its own identity.

### A.6.REL:6 - Bias-Annotation

This pattern has an individuation bias because it serves receiving uses that need relation identity. The stop rule prevents that bias from turning every direct relation into an explicit relation-occurrence description episteme.

The admitted system-role-assignment case can over-emphasize participant identities and temporal continuity. Another direct relation may instead use constituting Work or another world-side discriminator, but only when its own accepted pattern states that contribution. The hypothetical installed-part boundary demonstrates why A.6.REL must not invent that rule.

An engineer can record an observation before knowing which occurrence it concerns. To use a database row, graph edge or reifier to identify the occurrence, first check that the relation held and apply its identity rule. Keep an unresolved match open even if every row has a unique key.

Representing an assertion or another claim family does not by itself require an obtaining relation occurrence or explicit individuation.

### A.6.REL:7 - Conformance Checklist

1. Across the subject pattern and the current use, the relation kind, participant meanings, obtaining predicate, applicability, occurrence-identity rule and any needed `RelationSignature` SlotSpecs are recoverable. For an assertion about particular entities, identify which entity is meant under each participant meaning. For a report of actual participation, the case facts or constituting history establish that the predicate holds. An ordinary relation sentence remains complete without repeating that settlement.
2. The text does not conflate relation obtaining, predicate satisfaction, root-kind admission, explicit-individuation work, identifier assignment, and reference use.
3. Root `U.Relation` admission is governed by `E.24.UK` from the common `A.6.REL` discipline and the relation-specific witness supplied by each direct relation pattern; project use does not repeat the admission decision.
4. Does the direct sentence suffice? For a required count or bound, apply the identity rule across the histories consistent with the evidence. For a claim about a particular occurrence, establish which one it concerns.
5. Apply the subject pattern's obtaining test to the relevant case facts or constituting history and state the supported result. Assertion polarity or an evidence/reliance result supplies no occurrence merely by its form; any constitutive contribution must satisfy the direct rule in section 4.3.
6. Every admitted direct or derived relation kind has a direct governing settlement that declares its occurrence-identity rule; ordinary omission of explicit individuation or an occurrence designator does not count as absence of that rule.
7. Participant-determined identity is used only when the direct ontology establishes that the same participant identities cannot recur in distinct occurrences of that relation kind.
8. When the same participants can recur, the direct pattern declares the domain discriminator; maximal continuous obtaining interval and constituting work are possible choices only when that pattern includes them in the occurrence-identity rule.
9. When construction is constitutive, apply its conditions and identity contribution in every history used to establish a count or bound (§4.2.1). For a claim identifying the particular construction, name the constructing system, input entities, performed construction work and identity contribution. Creating a representation alone supplies none of these grounds.
10. Each object in the relation-object architecture is reidentified under its subject pattern and connected to adjacent objects only by the direct relations stated in section 4.1.
11. Before asserting or relying on a relation occurrence as another relation's participant, identify it under its direct rule. The receiving assertion's reference remains distinct from that world-side participant.
12. When the receiving use needs occurrence identity, apply the direct same-versus-new-occurrence rule without first creating a `RelationSignature`. Follow section 4.2 and add a designator or reference only when stable reference is needed.
13. Another episteme edition, publication occurrence, name association, or reference use does not by itself establish another world-side relation occurrence. Apply the direct occurrence-identity rule to the current case facts or constituting history; use A.10 only for a separate evidence-based reliance judgment.

### A.6.REL:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
|---|---|---|
| Representation-first relation | A table row, edge, or object identifier is treated as what makes the relation obtain. | State the direct relation, participants, and obtaining condition first; treat the row as a representation unless the direct ontology demonstrates that the corresponding representation-producing work is constitutive. |
| Predicate-as-relation | A semantic predicate or its expression is treated as the world-side occurrence. | Apply the direct predicate to the entities in question. When it holds, those entities participate in the world-side relation. |
| Designation treated as occurrence creation | A relation is said to exist only because another assertion designates it. | Recover the test from the subject pattern and determine whether current-case facts or constituting history satisfy it; let the assertion state the result and let designation justify only later reference, never occurrence creation. |
| Participant-identity collapse | Two assignments or part-relation episodes with the same participants become one occurrence. | Apply the direct identity rule and recover its domain discriminator; use a maximal continuous obtaining interval or constituting work only when that rule includes it in occurrence identity. |
| Observation-window identity | A new measurement or assessment window is treated as a new relation occurrence. | Keep the observation window with its measurement or assessment assertion; recognize another occurrence only when the direct relation ceases and resumes or the direct identity rule supplies another discriminator. |
| Edition-as-world-change | Another edition of an assertion, signature, or description episteme, or another publication occurrence, is called a new version of the world-side relation. | Name the changed object and apply its own identity or edition rule. Apply A.10 only when receiving work separately needs a reliance judgment about a claim and evidence; it is neither the trigger nor the source of world-side change. |
| Relator by analogy | A dependent truth-maker is introduced although the direct relation ontology does not identify its dependence relations and occurrence identity. | Introduce a relator only where the direct material ontology identifies the relator, its dependence relations to the participants, and its occurrence-identity rule. |
| Full occurrence description by default | Simple engineering prose becomes a mandatory signature-and-description exercise. | Ask whether the receiving use needs explicit occurrence identity. If the readable direct sentence suffices, stop there. |

### A.6.REL:9 - Consequences

**Benefits.** A.6.REL supplies no universal truth-maker, occurrence-identity discriminator, or representation form; for each direct relation, use the truth and occurrence-identity conditions in its defining pattern, and for the selected representation, use the form in its representation pattern.

You can establish that a relation held, bound how often it held or tell that two reports refer to the same occurrence while still being unable to say which occurrence it was (§4.2). To distinguish repeated assignments for Work attribution, use the continuity rule in A.2.1. For a formal assertion such as `3 < 5`, the direct statement suffices. In `C.22.PFR`, the actual-condition and criterion-applicability occurrences must be distinguished by their own rules before they can serve as participants.

Each assertion remains a claim-bearing episteme.

**Costs.** To count or distinguish occurrences, recover and apply the direct relation kind's identity rule. Determine whether participant identity, temporal extent, constituting Work or another domain discriminator supplies the needed reidentification or distinction. A data schema that used row identity as ontology may need to expose the domain identity it hid.

**Limits.** `A.6.REL` does not decide whether a direct relation obtains, define every relation kind, or prescribe a storage model. It does not supply evidence, comparison, publication, forecast, scenario, counterfactual, permission, or temporal semantics governed by neighboring patterns. It also does not turn assertion polarity, a separately governed claim family, or a reliance posture into an obtaining occurrence.

### A.6.REL:10 - Rationale

Applying this method lets an engineer use occurrence identity without equating ontology with documentation. A direct relation can obtain for its participants before an FPF episteme states a sentence about it.

The actual relation participants, considered under their participant meanings, satisfy the semantic predicate within the direct relation pattern's declared applicability and temporal conditions. An assertion is an episteme whose content affirms or denies that predicate under its direct claim family. `A.10` or the receiving evaluation separately governs supported, refuted, or unresolved reliance. Explicit-individuation work is performed by a system for a named receiving use. An identifier only enables later reference.

Keeping those objects and moves distinct prevents semio-bias in which an episteme is mistaken for the world-side relation.

The identity rule belongs to the direct relation pattern because the direct ontology determines whether participant identities suffice. The same complete participant set can stand in two occurrences of one A.2.1 direct species when the first assignment ends and the same participants enter a new one. The same component and whole may belong to distinct part-relation episodes only if their accepted subject pattern declares the relevant discriminator; A.6.REL supplies none. Conversely, an ordinary formal order assertion may need no explicit occurrence object in project work. A universal key would be too weak for repetition and too heavy for ordinary use.

Assertion, description, and signature epistemes can have editions; a system performing publication work can establish another publication-relation occurrence for a selected edition.

A relation occurrence instead begins, continues, or ceases under its direct rule; when a system applying that rule distinguishes another occurrence, the other occurrence has its own identity. Keeping episteme edition change, publication occurrence, and relation occurrence continuity separate makes repair local and prevents publication history from masquerading as world history.

### A.6.REL:11 - SoTA-Echoing

#### A.6.REL:11.1 - Ontological SoTA and constructional sources

This pattern uses these sources to constrain its account of occurrence existence and identity. They provide ontological comparisons, not notation selection.

| Ontological source | What it contributes | Use and boundary in this pattern |
|---|---|---|
| Florio and Linnebo, [Introduction to Constructional Ontology](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/florio-linnebo-introduction-to-constructional-ontology.pdf), 2024 | Separates constructors, inputs, construction process and output identity. | Section 4.3 recovers the acting System, enacted Method, inputs and performed Work when the direct rule makes that Work constitutive. Creating a row or assertion alone supplies no such construction. |
| Borgo and Righetti, [Towards Applied Constructional Ontology](https://doi.org/10.3233/FAIA250480), 2025 | Tests constructional reconstruction of foundational ontologies and exposes conceptual, structural, completeness and consistency questions; it is an early applied step, not a finished recipe. | The construction branch requires a recoverable direct rule rather than treating an inherited representation or taxonomy as its own justification. |
| Partridge, [BORO Ontology](https://borosolutions.net/boro-ontology), C-FORS 2025 presentation | Presents a 4D extensional, categorical and constructional ontology with an ontology-evolution method. | Temporal extent and constituting occurrences contribute here only when the direct identity rule includes them. This use does not import universal 4D identity, unrestricted composition or BORO's category architecture. |
| Almeida, Guizzardi, Sales, and Fonseca, [gUFO](https://arxiv.org/abs/2603.20948), 2026 preprint | Provides a foundational-ontology implementation with differentiated relational-aspect and reification patterns. | Section 4.4 distinguishes relation, assertion, reifier and optional relator. The OWL implementation supplies no independent proof of FPF occurrence existence or identity. |
| [OntoUML Relator](https://ontouml.readthedocs.io/en/init-ontouml/classes/sortals/relator/index.html), specification lineage | Models a relator as a dependent truth-maker for a material relation. | This lineage comparison helps delimit the optional relator branch: the direct material ontology must supply the relator, its participant-dependence relations and identity rule. |

#### A.6.REL:11.2 - Representation and implementation stress tests

This pattern uses these sources to test whether the selected ontological distinctions can be represented and used. They do not determine what relation occurrences exist or how they are identified.

| Representation or implementation line | Distinction tested | Bounded use in A.6.REL |
|---|---|---|
| [TypeDB 3.x `links` statement](https://typedb.com/docs/typeql-reference/statements/links/) | A query can expose a relation variable with named source-language *role players*, while shorthand remains available when the represented relation instance need not be referenced. That source term denotes neither an FPF system-role kind nor a system-role assignment. | This representation supports a readable direct relation and a separately referenced instance. It does not establish the FPF relation kind, obtaining condition or identity rule. |
| [RDF 1.2 Concepts](https://www.w3.org/TR/rdf12-concepts/), Candidate Recommendation Snapshot, 7 April 2026 | Distinguishes a proposition expressed by a triple term, assertion of a triple and reifiers used for further statements. | Sections 4.4 and 5.3 keep proposition, assertion and reifier distinct. Graph syntax and reifier identity supply no world-side identity rule. |

#### A.6.REL:11.3 - What incomplete records support

[Bienvenu and colleagues, *Recent Advances in Logic-Based Entity Resolution* (2025), §1](https://sigmodrecord.org/publications/sigmodRecord/2509/pdfs/03_Principles_Bienvenu.pdf) distinguish matches that hold in some or all of a chosen set of solutions. When judging a history, check that the alternatives cover what the evidence permits. A preference for merging records can leave out a possible repetition.

[Kostylev and Reutter, *Answering Counting Aggregate Queries over Ontologies of the DL-Lite Family* (2013), §3.2, Definition 3](https://cdn.aaai.org/ojs/8646/8646-13-12174-1-2-20201228.pdf) give a lower bound that holds across models. Adapt the bound in §4.2.1 to histories under the subject's identity rule. Counting only the occurrences we can identify individually can give too low a guarantee. The joint timing test in §5.1.1 settles a minimum without locating either occurrence. Recheck it when the grounds for distinguishing the occurrences change.

### A.6.REL:12 - Relations

- `A.6.0` declares RelationSignature participant SlotSpecs and restates the direct predicate, applicability, and identity rule for reuse without making the relation obtain.
- `A.6.5` separates world-side participants from RelationSignature SlotKinds and from participant designations in assertions or descriptions.
- `A.6.P` governs restoration of hidden direct relations and participants before occurrence identity is attempted.
- `A.6.RCD` governs the residual case in which participants are known but no current direct relation closes the named receiving claim; any admitted derived or primitive relation kind must include its own direct subject settlement and identity rule.
- `A.6.RSIR` governs selection among a direct relation, relation-participant meaning, declaration SlotSpec, `RelationSignature`, and another interface object when wording is ambiguous.
- Use `A.2.1` to state direct `U.SystemRoleAssignment` species, predicate obtaining, and occurrence identity, and `F.6` for later attribution to performed Work.
- `A.14` and direct mereology patterns define or constrain only the part-relation kinds and part-whole changes they declare; A.6.REL adds no installed-part settlement.
- `A.15.1` governs work occurrence identity and readable links to separately governed participation, change, operation-result, production, evaluation, delivery, and acceptance claims.
- `C.2.1` governs assertions and descriptions about relation obtaining, predicate satisfaction, and occurrences; `E.24.PUB` governs publication availability and occurrence identity; use `E.17` when an accepted account needs a reader-facing publication form.
- `C.22.PFR` supplies a worked case with two explicitly individuated relation occurrences participating in one dependent evaluative relation.
- `C.29` governs a declared mathematical-lens use, including use of a graph, tuple, or database representation as such a lens for relation structure.
- `E.24` governs ontic settlement and `E.24.UK` governs root `U.Relation` admission. `A.6.REL` supplies the common occurrence discipline, and each direct relation pattern supplies the relation-specific witness. `E.24.CD` supplies the candidate-detection rule only after the prerequisite subject results are recoverable; it does not replace the direct occurrence-identity rule.
- `F.18` governs durable names and identifier use after the relation kind and occurrence identity are settled.

### A.6.REL:End
