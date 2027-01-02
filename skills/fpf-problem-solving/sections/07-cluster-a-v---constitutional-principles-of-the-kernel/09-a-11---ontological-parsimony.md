## A.11 - Ontological Parsimony

> **Type:** Kernel parsimony and admission discipline pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### A.11:0 - Use This When

Use this pattern when FPF work proposes a new U-kind, core relation, dependent durable value, or public structural name and the question is whether existing ontology can express the claim without the proposed durable ontology addition.

Typical moments:

- a new U-kind seems useful after `E.24.UK` recovers the candidate object;
- a proposed root kind may be a dependent value, slot, relation, record, publication form, lens, local frame, or C.3 `U.Kind`;
- two candidates overlap strongly;
- a name is convenient but the ontology may already be expressible through existing patterns.

**EntityOfConcern.** The parsimony claim for one candidate ontology addition.

**First useful move.** Recover the candidate with `E.24.UK` or the subject pattern, then ask what facts would warrant the required claim or action. Try to express those conditions together with existing kinds, relations and rules. One adequate construction settles reuse. For necessity see §2.

In this pattern, an **existing governed expression** is an expression whose use is defined by an applicable pattern. It can identify an admitted kind or dependent value, slot, relation, record, publication form, lens or local frame, or state a claim governed by the applicable pattern.

**What goes wrong if missed.** FPF grows duplicate kinds for claims already carried by governed expressions. Later patterns then argue over words instead of recovering the EntityOfConcern, relation or slot, and admissible claim.

**What this buys.** The practitioner can show how to express the claim with existing terms, justify the need for a new one within stated bounds, or identify the alternatives still untested. A positive parsimony finding contributes to the complete admission test.

**Not this pattern when.** The question is only a local display name, publication title, naming taste, or ordinary glossary cleanup. Use the relevant Part F naming pattern unless the name is being asked to carry durable ontology.

### A.11:1 - Problem Frame

FPF needs enough primitives to be useful, but a new primitive can call for new learning, comparison with local terms and future repair. Ontological parsimony is not anti-growth. It tests whether composition, reuse, dependent-value settlement, and subject patterns can express the action-facing claim without material loss. A positive parsimony finding is necessary for the proposed addition; it does not complete its admission.

When source or draft wording proposes a candidate durable value in `U.*` form, treat that as a proposal requiring an admission decision. Apply A.11 after `E.24.UK` recovers the governed object and before naming patterns choose a public label.

For a relation-kind candidate, first apply `A.6.P`. If the participants are exact but no current direct relation expresses the named receiving claim, apply `A.6.RCD`. Stop when it returns an existing predicate, a local compound claim, or subject-bounded or reusable predicate-definition content. A derived relation-kind candidate continues only when a named use needs stable occurrence semantics and supplies its proposed settlement; an irreducible primitive relation-kind candidate continues only under A.6.RCD disposition 4.

### A.11:1.0 - Problem

A useful project word, slot-position label, publication form, diagram element, mathematical lens, or repeated source term can start acting like a durable FPF kind before the governed object and subject pattern are recovered. The problem is to decide whether the candidate preserves an action-facing distinction that the best existing governed expression cannot carry, or should remain that expression or a local name.

### A.11:1.1 - Forces

| Force | Tension |
| --- | --- |
| Expressive reach vs. kind inflation | FPF must name durable objects clearly, but each proposed root kind calls for a comparison with what users would have to learn, check and relate without it. |
| Local usefulness vs. universal burden | A local project name may be helpful in one context, while a U-kind becomes a cross-corpus obligation. |
| Composition vs. material loss | Existing slots, relations, and patterns often express the claim, but some candidates preserve a distinction that composition would hide. |
| Reader clarity vs. ontology compactness | A plain label can help users, but a convenient label must not conceal a relation, slot position, publication form, or mathematical lens. |
| Growth vs. reopenability | FPF needs new primitives when problems demand them, but admitted values need reopen conditions when overlap or fuzziness appears. |

### A.11:2 - Solution

Work back from the required claim or action to the distinctions the expression must carry. To build a first expression, state the conditions that would warrant the claim or action without using the proposed term. Look up how the subject patterns identify the things involved and test those conditions. Try a direct expression first. Where several rules contribute, match the subjects, scope and time their joint use requires. Vary the facts as the rules allow, together where necessary. Seek a claim or action justified under one account but left open or excluded under the other. To establish adequacy, derive the required distinction from the existing expression and available facts for an arbitrary case in scope. If the task includes making a choice, show how to make it from what is available at that point. Where a difference disappears, look for an existing rule or value that carries it. Use the strongest applicable combination you can justify. Show how to use it. If it suffices, the ontology question can stop here unless a complete assessment is required. When deciding how to teach a recurring method built with these terms, [ask whether practitioners need to recognise and select that method as a whole](../11-part-e---the-fpf-constitution-and-authoring-guides/06-e-4-cm---develop-connected-methods-as-framework-contribution.md#e4cm45---choose-the-public-owner-by-problem-and-scale). If the existing expression fails, could a different combination repair the loss? For the same question and rules, two cases cannot be distinguished on the information in identical descriptions alone. If the work needs different answers, identify what else it must distinguish. A limit on one family of descriptions leaves alternatives outside that family open.

For a positive parsimony finding or a complete assessment, apply all four tests to the same candidate, use and facts. Take any admission question to E.24/E.24.UK or the subject-kind governor.

| Gate | Test question | Pass condition |
| --- | --- | --- |
| Composition | What necessary claim, boundary or admissible use would be lost? | Show why the loss persists across the compositions under consideration. One way to rule out a family of expressions is to find two cases that require different answers. Show that every expression you can start with gives the same information in both, and that each permitted way of combining expressions uses only that information. Then no number of those combinations can tell the cases apart. Check for rules that can consult additional facts. If the inputs do distinguish the cases, see whether the permitted operations can express the required distinction (A.6.RCD §4.1, step 7). If coverage is incomplete, limit the finding to the alternatives ruled out. |
| Non-redundancy | How far does the candidate overlap an existing governed value or relation, and what discriminates the remainder? | Pass only when the bounded remainder changes an admissible claim for the same use. |
| Action-facing contribution | Which claim or action becomes admissible because this addition exists? | Pass only when that contribution reaches the named use rather than supplying naming comfort or source prestige. |
| Boundary | What is the one-sentence inclusion test, and which nearest case is excluded? | Pass only when both cases can be distinguished from stated facts without private author intent. |

The questions can be answered as an ordinary comparison. The following view may help retain or communicate the result. If an E.24-family decision is current, put or reference the parsimony evidence there and resolve this view back to that decision, preserving every required E.24:4.0a value. The view is not a second independently editable admission decision; a local wording or existing-expression answer need not create one.

```text
ParsimonyAdmissionRecord:
  Candidate: candidate examined by this parsimony inquiry
  RecoveredGovernedObject:
  E24FamilySettlementDecisionRef: E.24:4.0a shared decision when one is current
  ReceivingClaimOrUse:
  CurrentFactsRef:
  ExistingExpressionAttempt: best supported attempt for that use, grounds and range covered
  MaterialLossIfComposed: lost claim, boundary, or admissible use
  OverlapWithExistingValues: extent plus discriminator
  ActionFacingContribution: newly admissible claim or action
  BoundaryTest: inclusion test plus nearest excluded case
  Disposition: parsimony finding and continuation; cite the separate admission result when current
```

Possible continuations of the parsimony finding:

- retain as a root U-kind only with the corresponding complete admission result;
- retain as a dependent durable value only with its complete root-coupled settlement: same-individual dependence keeps the root individual's identity and adds a stable membership condition implying root-kind membership for that same individual; identity dependence identifies a distinct individual through a governed relation to a named root individual and all additional discriminators;
- retain as a local C.3 kind or typed claim under its rule;
- express through an existing governed expression;
- keep as source wording or a local name;
- for a relation-kind candidate, stop at the `A.6.RCD` existing-predicate, local-compound, subject-bounded-law, or reusable-predicate-definition result; none of these stops admits a relation kind;
- continue a derived relation-kind candidate only with the required stable occurrence semantics, named receiving use, and proposed settlement; or
- continue an irreducible primitive relation-kind candidate only when `A.6.RCD` disposition 4 passes: every accepted derivation loses the action-facing distinction, and independent receiving uses and obtaining, recurrence, applicability, and occurrence-identity laws are supplied.

These are continuation alternatives, not a single admission-result vocabulary. A U-kind decision uses E.24.UK:4.1–4.2: `root`, `same-individual-dependent`, `identity-dependent`, `reuse`, `local-kind`, or `reject`. Only the first three are positive admissions after the complete test; the remaining three are non-admission exits.

**When would the addition cease to earn its place?** Recover a distinction for which it was retained. Try the best current alternative on the uses that still need the distinction, including combinations of uses. If it now works, check what existing users would have to change to recover the same result. State when to reopen the finding and admission under the governing rule. Reconsider them when an existing expression now suffices, use declines sharply, overlap emerges, a boundary becomes unclear or the wording conceals the claim. Schedule a review only where it could detect such a change.

### A.11:2.1 - Archetypal Grounding - Maintenance

| Candidate claim | Parsimony result | Why |
| --- | --- | --- |
| `CoolingPump` as a new root U-kind | First recover the project claim that distinguishes role classification, function, capability, component relation, or another governed expression. If that claim identifies an admitted `U.System` in a local cooling-circulator role, use the C.3 classification. Otherwise try the supported function or other subject reading. Return the missing discriminator if the choice still matters and remains open. Add an assignment occurrence, capability, Method, or Work only when its predicate is current. | The useful result follows the grounded project claim; the noun alone neither selects the role reading nor creates a universal kind. |
| `Actuator` or another transformer-like noun | Recover the governed object and predicate needed by the candidate use; keep an ordinary functional or other subject claim with its rule. Use A.3 for a grounded acting-side claim and A.3.4 to identify any independently claimed actual change. An asserted Work needs the complete A.13 core and independent A.15.1 admission, with F.6 only when precise attribution is needed. If the facts do not select the predicate, return the missing discriminator. A new durable value needs the parsimony finding and complete E.24.UK admission. | Neither the noun nor an identified change supplies an acting System, assignment, or Work. Those claims need their own facts. |
| Provenance-chain wording | Use A.10 for one source-to-use account and bounded reliance. Open G.6 when the use needs path identity, slicing, citation, or local refresh through already established objects and relations. Continue a new durable-value proposal only if the evidence or provenance patterns cannot express the needed claim without material loss; complete admission remains separately required. | Parsimony tries subject patterns before minting a kernel addition; a chain label does not itself require an addressable path. |
| `SmallPart` or similar vague size class | Keep local under a stated rule. Without one, withhold the classification. | The boundary depends on private scale expectations unless a measurement or classification pattern supplies a crisp rule. |

**Worked case: retain a local classification.** A maintenance inventory needs to select the installed pumps whose specified function is coolant circulation in Loop-L. The stated project facts admit P-17 as a `U.System` and establish that it is an installed pump with that function. P-18 is also an installed pump, but its only specified function is fuel supply. The project already has a C.3.2 declaration of the local kind `CoolingPumpInLoopL` whose membership rule is the inventory selection condition; its classification admits P-17 and excludes P-18.

The proposal is to add a root `U.CoolingPumpInLoopL` with the same membership rule. The four gates give one result. Composition already expresses the selection without loss; the proposed extension coincides with the local kind; the new root admits no additional claim or maintenance action; and the P-18 boundary is already supplied by the local rule. Retain that local classification. If the proposal is carried into an E.24.UK decision, record `local-kind` through the existing C.3.2 declaration. If later work needs a claim the local classification cannot express, reopen that loss and the applicable admission test; the useful project label remains available in the meantime.

### A.11:4 - Bias-Annotation

A.11 corrects kind-inflation bias. A useful word, field name, record label, or diagram element can start behaving like a universal kind because it appears often, feels important, or has prestige in a source tradition. The repair is ontological: recover the governed object and try the best existing governed expression before admitting a new durable value.

It also corrects false-parsimony bias. A compact ontology is not achieved by refusing every new value. If composition hides a reviewable distinction or blocks an action-facing claim, a positive parsimony finding supports continuing the candidate's admission test and states its boundary, overlap, and reopen condition.

### A.11:3 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-A11-1` | The candidate's governed object is recovered before parsimony is judged. |
| `CC-A11-2` | If the candidate uses `U.*` force, `E.24.UK` is applied before F.5, F.8, or F.18 naming. |
| `CC-A11-3` | Show the existing construction. For a necessity claim justify the reach of the loss under §2. For a relation-kind candidate this includes the `A.6.P` / `A.6.RCD` disposition. A representation may supply evidence. A derived relation-kind candidate requires its justified stable occurrence semantics, receiving use, and settlement; only a primitive candidate requires A.6.RCD disposition 4's irreducibility test. Admission remains the complete governing result. |
| `CC-A11-4` | Material loss is stated as a lost claim, lost distinction, lost boundary, or lost admissible use, not as naming discomfort. |
| `CC-A11-5` | Strong overlap lowers or rejects the candidate unless the difference changes claims. |
| `CC-A11-6` | The parsimony finding identifies the applicable section 2 continuation and, for a relation-kind candidate, the `A.6.RCD` result. Any U-kind admission cites the complete E.24.UK result rather than treating a continuation as admission. |

### A.11:5 - Common Anti-Patterns and How to Avoid Them

* **Slot label becomes kind.** A system-role designation, transformation-participant label, source-maintenance position, carrier position, or boundary slot is renamed as if the label created a new universal kind; recover the admitted System, local system-role kind or direct relation, any separately obtaining assignment, and Work only when each is current.
* **Publication form becomes ontology.** The appearance of a card, record, view, dashboard, figure, or report title does not establish a new durable kind or make a depicted relation obtain. Recover what the claim selects: claim-bearing content, a publication form, a carrier, or another subject. Use C.2.1/E.24.PUB when that distinction changes the claim; a form can be a legitimate subject, and a view-episteme remains distinct from its carrier.
* **Mathematical lens becomes object.** A graph, tuple, algebra, metric, coordinate, or threshold does not establish a new durable kind by mathematical appearance. Trace its construction and its use to identify the object and the claim about it. In a maintenance graph, a vertex inherited by a replacement pump may designate a mounting position. Check the installation records and the rule for updating the graph. To take the position count as the pump count on this basis, establish that each counted position holds exactly one pump in scope and that each pump in scope occupies exactly one counted position at the time in question. Use C.29 when a question about choosing, transferring, or relying on a mathematical representation remains unresolved; say what the mathematical objects stand for, which comparisons a user can still make and which distinctions they can no longer recover. An ordinary threshold, measurement, formal declaration, or other governed claim stays with its subject rule.
* **Local project name becomes kernel vocabulary.** A useful project label is promoted to durable FPF vocabulary before composition and pattern expression are tried.
* **Overlap is ignored.** A candidate is admitted even though an existing pattern already carries the same claim with clearer boundaries.
* **Parsimony as refusal.** A new value is rejected because "fewer kinds is better" even though existing composition loses a distinction users need to claim, compare, repair, stop, or rely on.

### A.11:6 - Consequences

| Consequence | Benefit | Cost or boundary |
| --- | --- | --- |
| Smaller durable vocabulary | Reusing adequate expressions reduces the number of U-kinds that readers must learn and relate across domains. | Show the expression used and what the comparison covers. Keep it recoverable when later use depends on it. |
| Better U-kind admissions | Complete admission requires the parsimony evidence: material loss, non-redundancy, action-facing contribution, boundary test, and reopen condition; these do not replace the other admission conditions. | Some attractive names remain local or dependent even when they are common in source traditions. |
| Clearer neighboring-pattern use | The question selects the rule. Use E.24.UK for U-kind admission, A.8 for kernel placement, C.3 for local kinds, Part F for naming and the subject pattern for the claim itself. | The pattern supplies the parsimony finding; the governing admission test decides admission and Part F chooses the public name. |

### A.11:7 - Rationale

Ontological parsimony preserves FPF's ability to handle many domains without turning every local distinction into a root object. The pattern follows the same discipline used by `E.24.UK`: recover the governed object first, then decide whether a new durable value is needed. Using an existing governed expression is a successful result, not a failure to mint a kind.

The practical criterion is not abstract minimalism. A candidate earns a positive parsimony finding only when users gain a claim, comparison, repair, stop condition, reliance condition, or boundary they cannot recover by composition without material loss. Admission still requires its complete governing test. That keeps parsimony tied to FPF's work-facing purpose rather than to a taste for small vocabularies.

### A.11:8 - SoTA-Echoing

**Receiving use and reuse.** Two historical ontology-engineering contributions supply comparison methods. Noy and McGuinness, [*Ontology Development 101* (2001), §3](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf), use competency questions to specify the intended application and test whether an ontology supplies enough information, and recommend considering existing ontologies for reuse. Shimizu, Hirt and Hitzler, [*MODL: A Modular Ontology Design Library* (2019), §§3.2–3.3](https://arxiv.org/pdf/1904.05405), develop reusable, adaptable modules whose competency questions identify the intended answers. A.11 applies this comparison to the receiving claim or use and the best existing FPF expression.

**Construction and identity.** Florio and Linnebo, [*Introduction to Constructional Ontology* (2024), §§1 and 3](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/florio-linnebo-introduction-to-constructional-ontology.pdf), distinguish constructors, inputs and constructional processes, and show how construction choices bear on identity: a set has its particular elements, while the same sum can have different decompositions. Borgo and Righetti, [*Towards Applied Constructional Ontology* (2025), §§3–5](https://journals.sagepub.com/doi/full/10.3233/FAIA250480), explore reconstructions of BFO, DOLCE and UFO with explicit choices about dependence, parthood, inherence and participation. Their exploratory comparison helps expose which construction and relation account a candidate uses.

**FPF synthesis.** Recovering a candidate's construction and identity establishes what the proposed addition concerns. A.11 then asks whether a new durable kind changes admissible claims, boundaries or work-facing use. Its four gates combine material loss, non-redundancy, action-facing contribution and a boundary for the same candidate, use and facts. The complete E.24.UK admission decides the proposed U-kind's disposition and root or dependent form.

### A.11:9 - Relations

- **Builds on:** `E.24.UK`, `A.6.P`, `A.6.RCD`, `A.8`, `C.3`, `F.8`, `F.18`, and subject patterns.
- **Coordinates with:** `E.24.CD` for candidate detection and `E.24.PUB` when a publication form or structural name created the admission claim.
- **Does not replace:** universal-core testing in `A.8`, typed claim quantification in `C.3`, or naming discipline in Part F.

### A.11:End
