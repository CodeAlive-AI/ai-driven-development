## A.6.RCD - Relation Claim Derivation and Relation-Kind Admission

> **Type:** Kernel relation-foundation pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Derive the needed relation claim before admitting a relation kind.

### A.6.RCD:0 - Use This When

Use this pattern when you can identify the participants and the conclusion or action that depends on their relation, but the available direct predicates cannot express the claim you need.

Typical first-minute situations are:

- several base-relation facts seem to imply the needed claim, but `related to` or a convenient verb hides how;
- a formula, query path, graph edge, or rule appears to define the answer, and the team is about to treat it as a relation kind;
- the same compound claim recurs and the team needs to decide whether to keep deriving it locally, publish reusable predicate semantics, or admit a relation kind;
- a proposed primitive relation appears to be only a composition, projection, closure, aggregation, or cross-algebra juxtaposition of existing claims.

**Primary EntityOfConcern.** One needed relation-bearing claim for one named receiving use. The application also settles whether that claim remains local, receives a reusable predicate-definition episteme, or justifies a derived or primitive relation kind.

**First useful move.** Write the blocked receiving use and the participant meanings in ordinary domain language. Then use `A.6.P` to recover the pattern containing the current subject predicate and ask whether that predicate can already state the needed affirmative, negative, or rule-qualified modal claim for those participants. If it can, apply its test and use the blocker boundary below when the result cannot yet be stated. Derive a compound predicate only when no current direct predicate can express the needed claim.

**What goes wrong if missed.** A team either leaves the claim as vague connective prose or promotes a formula, query, graph path, definition, or convenient name into ontology. The first loses replayable meaning. The second invents relation kinds without an obtaining law or occurrence identity.

**What this buys.** You can stop with an existing direct relation or a local compound claim when that settles the question. Reuse may call for a predicate definition, possibly accompanied by a separately admitted derived relation kind. A primitive relation kind requires grounds for its irreducibility. The ontology grows only when the receiving use needs occurrence semantics that claim content alone cannot supply.

**Ordinary non-use boundary.** If a current direct predicate settles the claim, use it and stop. A negative, hypothetical, forecast or rule-qualified modal claim needs no obtaining relation occurrence. If the test fails or a fact is missing, use §0.1. For wording, mathematical-lens adequacy, naming, evidence, assurance and publication questions use `E.10`, `C.29`, `F.18`, `A.10`, `B.3` and `E.24.PUB` respectively. Use E.17 for views.

**Cheap stop.** If a readable current direct relation closes the receiving use, stop before constructing a compound claim. If a local compound claim closes it, stop before publishing a reusable definition. If a reusable definition closes it, stop before admitting a relation kind.

#### A.6.RCD:0.1 - Name the blocker

If you cannot establish the claim, what would help?

- `missing-governor` means that, for the stated participants and use, no current predicate definition, applicability condition, occurrence rule, or other governing rule can state or test the attempted relation claim. It says nothing about whether case facts exist.
- `factually unsupported` means that the facts suffice to apply the relevant test for the attempted claim and it fails. Failure for one polarity leaves the other to its own test.
- `missing-information` means that at least one fact needed to decide the current test is unavailable, so the test cannot yet return its positive, negative, or inapplicable result.

For a negative claim the facts must satisfy an applicable non-obtaining criterion or establish closure and absence within it. When the case falls outside a known applicability rule, report that rule’s inapplicable result. Reserve `missing-substrate` for unavailable constructor semantics (§4.2). These are reasons to give the recipient, without introducing new U-kinds or result records.

### A.6.RCD:1 - Problem Frame

FPF permits rich claims over already identified entities and admitted relations without requiring one primitive relation kind for every useful sentence. The difficult case begins after relational precision restoration: the participants are recoverable, the receiving use is real, and simpler direct relations exist, but no one current direct relation carries the needed claim.

The ordinary result of this pattern is claim content in a `C.2.1` episteme. Deriving that content is not the constitution of an actual relation occurrence. A receiving use that needs one stable rule definition can justify that content, including for anticipated reuse. Only a further occurrence-semantics need can justify a derived relation kind, and only irreducible action-facing semantics can justify a primitive relation kind.

### A.6.RCD:2 - Problem

Two errors compete.

1. **Under-definition.** `Related to`, `fulfils`, `enacts`, `reachable`, `supports`, or another convenient phrase hides the base facts, participant meanings, polarity, intermediate participants, applicability, or rule by which the claim follows.
2. **Premature admission.** A repeated expression, formula, query, graph path, table row, definition, or name is treated as a relation kind or relation occurrence although no direct subject settlement states obtaining and occurrence identity.

Authors MUST preserve expressive claims while preventing representation-created ontology and primitive-kind inflation.

### A.6.RCD:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| Exact semantics vs readable use | Authors MUST make each conforming derivation replayable without making every practitioner read formal notation. |
| Local affordability vs repeated reuse | One local claim should stay cheap; repeated semantics should not be copied inconsistently. |
| Expressive claims vs small ontology | FPF should permit compound truths without minting one kind per compound predicate. |
| Reuse vs hidden dependencies | Reusable definitions need visible base-relation and substrate editions. |
| Truth conditions vs occurrence semantics | A predicate can be satisfied without supplying a way to reidentify relation occurrences. |
| Formal power vs substrate authority | Constructor names are available only where the selected substrate gives them semantics. |
| Mathematical representation vs ontology | A formula, path, graph, or query can represent a rule without making that rule obtain in the world. |

### A.6.RCD:4 - Solution

Name the blocked receiving claim and participants. Reuse a current direct predicate when it can state that claim. Derive only what the selected substrate warrants. Identify reusable predicate semantics when a receiving use needs a stable rule definition, including anticipated reuse. Admit a relation kind only with its direct obtaining and occurrence-identity laws. Stop when the receiving use works.

#### A.6.RCD:4.1 - Execute the demand-first method

1. **Name the blocked use.** State the claim, check, decision, or continuation that cannot proceed, and what answer would close it.
2. **Recover participants and direct relations.** Use `A.6.P` to name the participant referents under their relation-participant meanings and look for facts or rules bearing on each participant. Trace a needed connection backwards from the conclusion and forwards from what you can establish. Where could they meet through the same participant, condition or event? Retrieve the pattern content or declaration that defines each candidate predicate and its obtaining law. Similar tokens, shared field names, or adjacent graph edges are not a base.
3. **Build the link needed for the conclusion.** Which participant must be the same in two relations? Which conditions must hold together? Which intermediate participants can remain unnamed? Choose a construction in §4.2 whose admitted semantics supply that connection. State the base claims it uses. Drop a step only if the conclusion still follows.
4. **Check the derivation and its use.** Establish that the base claims and selected constructor support the required result and that it answers the named receiving use. Reuse an adequate existing proof or check; add positive or discriminating cases when needed to establish or explain applicability or failure. Keep hidden intermediates, polarity, scope, time, and base-definition editions visible when they change the result.
5. **Select the lightest disposition.** Choose exactly one of the four dispositions in section 4.3 and stop at its stopping rule.
6. **Open reusable semantics when the receiving use needs one stable definition.** This can support planned reuse or a reference to the rule; previously observed repetition is unnecessary. Decide whether the rule concerns one subject or is parameterized across subject instances. For one subject, identify a subject-bounded compound-law episteme whose EntityOfConcern is that subject and state the reuse limit. Across subjects, identify the reusable predicate definition itself as EntityOfConcern; that episteme may satisfy A.6.0 U.Signature membership before relation-kind admission, but it is not a RelationSignature.
7. **Open kind admission only when occurrence semantics are consumed.** A derived kind needs a direct subject settlement with obtaining, applicability, base dependencies, and a non-optional occurrence-identity rule. For a primitive candidate show why the accepted constructions lose a distinction needed in practice. Seek two admissible situations agreeing on all inputs available to these constructions but requiring different conclusions. Every construction determined by these inputs gives the same answer to both. If the inputs distinguish all the required answers, can you express the answer using the allowed operations? For a finite calculation list every admissible case and participant assignment, every permitted starting predicate and every constructor. Tabulate each predicate’s answer and applicability throughout the list. Keep the participant positions and their types with each table. Apply the constructors to all eligible combinations of tables. For each new table keep one expression that produced it and try the enlarged collection again. This works when there are only finitely many possible typed tables and the tables determine both whether each construction is allowed and its resulting table. A match gives the expression. If no new table appears, even the outermost operation of any longer expression can only combine tables already covered, starting with the predicates on the list. A missing table then rules out every expression in this family. State which inputs and constructors the argument covers and apply §4.3.

When a separate note helps the live decision, use the applicable prompts below:

```text
A.6.RCD working note:
  blockedReceivingUse:
  participantMeanings:
  candidateBaseRelationClaims:
  selectedSubstrateAndEdition:
  constructorSemantics:
  positiveCaseIfNeeded:
  discriminatingFailureCaseIfNeeded:
  receivingUseReplay:
  disposition:
  predicateDefinitionModeIfCurrent: subjectBounded | reusableAcrossSubjects
  predicateDefinitionEntityOfConcernIfCurrent:
  subjectBoundReuseBoundaryIfCurrent:
  directSubjectSettlementIfKindCurrent:
  stopOrReturn:
```

The note is a pattern-local prompt. A filled, claim-bearing use is an episteme under `C.2.1`; the printed shape is not a new record kind, `RelationSignature`, relation kind, or relation occurrence.

#### A.6.RCD:4.2 - Respect substrate authority

A constructor probe is usable only when the selected substrate defines its inputs, output claim, applicability, and relevant laws. The following table is a non-exhaustive set of recurring single-substrate semantic probes. It is neither a universal operator registry nor a claim that any substrate supports the whole list.

| Recurring single-substrate semantic probe | Minimum semantics to recover | Boundary |
| --- | --- | --- |
| typed restriction | the base predicate, restricted participant kind or condition, and scope | a narrower claim is not automatically a new relation kind |
| participant permutation or converse | participant correspondence, polarity, and whether the direct subject ontology treats the inverse reading as the same occurrence | syntax does not decide occurrence identity |
| composition | the base predicates, direction, order and exact shared participant at each join. Can all the links hold together under the required conditions? | A query can hide the intermediate participant. Check whether the law also works backwards before inferring a chain from its conclusion. |
| projection | the source claim, retained participants, hidden participants, and existential or other projection law | projection can yield claim content without yielding an occurrence-identity rule |
| conjunction | all conjuncts, their common applicability, and one truth condition for the compound claim | co-truth does not create a cross-subject relation kind |
| negation or complement | the substrate's closed-world, open-world, constructive, probabilistic, or other negation law | absence of a base assertion is not automatically a negative relation fact |
| transitive or path closure | admitted edge relation, direction, path rule, zero-length policy, cycle policy, and subject structure | check what each edge permits in the subject and whether each step can extend the path already taken. A path can witness reachability under those rules. Its drawing alone identifies no relation occurrence. For a transfer, establish separately whether anything actually travelled |
| aggregation | the population or collection, grouping rule, aggregated value, aggregation operator, empty or duplicate treatment, scope, and applicability | an aggregate or scalar summary does not silently become a relation predicate or occurrence |
| probabilistic operator | the event or sample space, random variables or events, probability operator or model, conditioning, threshold or decision rule, applicability, and uncertainty boundary | a probability, likelihood, or posterior does not silently become a relation predicate, and shared event labels do not bridge algebras |

**Can I establish a route?** Fix the network and the path rule. Check that a proposed chain uses eligible links in the right direction and joins them at the same participants. If the facts are uncertain, show that the links of one complete chain can hold together in an admissible case. To claim a route exists whichever case obtains, check each remaining case. The route can differ. If someone must commit to a route before the case is known, keep only routes that work throughout the cases they cannot distinguish. For a choice made in stages check what can be learned and done at each step (A.6.3.RT.OE §4.3.1).

For ordinary directed reachability use [finite state exploration](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property) on the eligible links. If a path of length zero counts, start at the source. If it takes at least one link, start at the ends of the eligible first links and keep those links when tracing a path back. The source itself can then be reached by a cycle. For a rule that depends on earlier steps include the relevant history in the state. The finite procedure requires finitely many such states and a way to find all successors.

**How do I rule out every route?** Start with the permitted starts. Add successors until no new state appears, if the finite procedure above applies. Otherwise compare a target with the starts. Try a difference that no step can overcome, such as a required crossing with no eligible link, or a quantity unchanged by each step. Test the proposed condition at every start and after every allowed step from any state satisfying it. Exhibit the resulting set or any other set containing the starts, closed under the allowed steps and containing no target state. Every possible path stays in that set. This argument can work even with extra links included to cover uncertainty. A path using those extra links needs its own justification.

**Must the route use this link?** First establish a route. Then exclude paths using the link, keeping the other conditions fixed. A surviving path avoids it. If none survives, every route needs it. To test a participant, exclude every visit to that participant, including any at an endpoint. Distinguish a necessary part of a route from evidence of an actual journey ([§5.3](27-a-6-rcd---relation-claim-derivation-and-relation-kind-admiss.md#a6rcd53---supply-chain-reachability-subject-bounded-query-or-reusable-predicate-definition)).

**Cross-algebra claim-use boundary.** For a relation between claim contents, try a local derivation or §4.5a. To establish that a decision or Work used a result, apply its premise-use, reference-use, decision-use or other subject predicate to the facts. An actual operation application may instead use its A.6.1 argument binding. If the claim remains open, say why (§0.1). A decision record may document use. Co-publication, a shared topic and the presence of the record alone leave it open.

Stop there when those independent uses close the named decision or work question. Otherwise keep both uses fixed and try varying how the results correspond. Would the conclusion still follow if a shared term referred to different participants, ranges or occasions? If the decision needs a joint condition the separate uses leave open, state it. Recover what each algebra warrants about the participants and establish the correspondence needed for this inference. Apply §§4.1–4.2 with a rule that licenses the combination, or state what is missing. Do not add a generic joint-use relation or record merely because one decision cites results from two algebras.

When a consumed result relies on an obtaining F.9 Bridge between two exact F.17 `SchemeSenseCell` values, cite that Bridge and the separate bounded-use claim; add `CL` or a loss note only when the receiving use needs it. When the result instead crosses exact ReferencePlanes, cite the applicable plane relation and policy. If both facts are current, state both under their own predicates. A cell or plane difference alone creates neither relation, and one branch never fabricates the other. A Bridge-related penalty is current only when a named B.3 assurance claim uses an applicable declared domain model, calibrated mappings where needed, stated dependencies and assumptions, and current case facts whose rule yields that penalty. It affects only the calculated assurance result for that named use; it supplies no default fold and changes no independently stated characteristic.

A local compound claim needs recoverable constructor semantics, but it does not need a separately materialized substrate document. Authors MUST name and pin the substrate when the derivation is nontrivial, intended for interoperability, used as proof, or becomes a reusable predicate definition. If no current substrate supplies the proposed operator, return a missing-substrate blocker rather than improvising a universal constructor algebra.

#### A.6.RCD:4.3 - Select one of four dispositions

| Disposition | Test | Result | Stop |
| --- | --- | --- | --- |
| **1. Existing predicate** | One current ClaimGraph supplies the participant meanings, obtaining predicate, applicability and claim family. | State the affirmative, negative or modal claim in a claim-bearing episteme. Give the facts or constituting history that support it. Use the source pattern as a locator. If the test fails or a deciding fact is missing, apply §0.1. | Stop. No synonym predicate or duplicate relation kind is needed. Satisfaction of the subject predicate makes the relation obtain. The assertion reports it. Use A.6.REL when the receiving use needs the occurrence’s identity. |
| **2. Local compound relation-bearing claim** | A substrate-admitted composition of current base predicates closes this one receiving use, and no separately reusable definition or occurrence semantics is needed. | Put affirmative, negative or rule-qualified modal compound claim content in one identified `C.2.1` episteme. An information-sufficiency or reliance assessment stays with the evaluation or evidence pattern and uses the blocker boundary in section 0.1; it is not a third predicate value. | Stop. Introduce no relation kind, `RelationSignature`, or `U.Relation` occurrence. |
| **3. Reusable predicate semantics, with derived-kind continuation only when needed** | A receiving use needs a stable definition, for example for a rule reference or repeated application. A rule limited to one subject is subject-bounded; a rule parameterized across subject instances is reusable across those subjects. | Publish one C.2.1 episteme with the branch-specific `EntityOfConcern`: the subject for a subject-bounded compound law, or the reusable predicate definition for cross-subject reuse. The latter may independently satisfy A.6.0 `U.Signature` membership. If a receiving use also needs stable relation-occurrence semantics, return a derived-kind candidate plus its proposed direct subject settlement and handle that candidate under `E.24` and `E.24.UK`, and under `A.11` when parsimony is current. | Stop at the selected definition unless occurrence semantics are named and the proposed settlement is supplied. A definition is not a kind. A.6.0 membership does not make it a `RelationSignature`; only an admitted relation kind opens that specialization. |
| **4. Primitive relation kind** | Identify the distinction needed for the action. Show that no accepted derivation preserves it (§4.1 step 7). The candidate must also have independent receiving uses plus its own obtaining, recurrence, applicability, and occurrence-identity laws. | Carry the candidate to `A.11`, `E.24`, and `E.24.UK`, and author a standalone direct subject pattern. | Stop or block if the failed derivation, lost distinction, independent use, direct pattern, or identity law is absent. A convenient name never passes this test. |

These are economy dispositions, not maturity stages. Later need can reopen a local claim or definition.

#### A.6.RCD:4.4 - Keep kinds, predicates, claims, and occurrences distinct

The admitted relation kind classifies occurrences; its direct predicate states their obtaining condition. The subject facts or constituting history determine whether the relation obtains. A claim-bearing episteme asserts affirmative, negative or rule-qualified modal content about that relation. Available evidence supports, refutes or leaves that assertion unresolved; lack of a deciding fact does not itself settle obtaining. Apply §0.1 to the unresolved claim, and use A.6.REL §4.2 if you need a count or the identity of an occurrence.

| Object | What it is | What it is not |
| --- | --- | --- |
| admitted direct relation kind | the admitted classificatory distinction over its possible obtaining occurrences | not the direct predicate, one case result, an assertion, or an occurrence |
| direct obtaining predicate | the declared test for named participant meanings under its applicability conditions | not proof that the test is satisfied in this case and not an occurrence |
| direct relation-bearing assertion | one `C.2.1` episteme whose claim family states affirmative, negative, or rule-qualified modal content about the predicate for named participants | not the world-side obtaining result and not an information-sufficiency or reliance disposition |
| obtaining direct relation occurrence | one world-side relation occurrence for which current case facts or constituting history satisfy the direct predicate; its direct identity rule exists even when no named use needs an explicit designator | not created by the assertion, evidence, a representation, or an identifier |
| local compound relation-bearing claim | claim content in one `C.2.1` episteme, stating an affirmative, negative or rule-qualified modal claim about a substrate-admitted compound predicate | not a relation kind and not a relation occurrence |
| subject-bounded compound-law episteme | one `C.2.1` episteme whose `EntityOfConcern` is the promise-content edition, subject structure, decision occurrence, or other subject to which the rule is explicitly limited | not a predicate definition reusable across subject instances, not a `RelationSignature`, and not a classifier of relation occurrences |
| reusable predicate-definition episteme | one `C.2.1` episteme whose `EntityOfConcern` is the reusable predicate definition itself and whose claims define its parameterized semantics across subject instances | may satisfy A.6.0 `U.Signature` membership, but is not a `RelationSignature` before relation-kind admission and does not classify relation occurrences |
| admitted derived relation kind | a classificatory distinction over relation occurrences, with obtaining defined through admitted base relations | not the definition episteme; it needs its own direct subject settlement and identity rule |
| admitted primitive relation kind | a classificatory distinction whose needed action-facing semantics cannot be preserved by accepted derivation | not a reward for a familiar word or notation |
| claim or derivation representation | formula tokens, trees, query paths, graph elements, tables or diagrams interpreted under the selected scheme; C.29 applies when a separate mathematical representation or transfer question remains | the presence of a representation alone is neither satisfaction, obtaining, admission nor occurrence identity; its content may express the claim and grounds |
| designator or typed reference | a name or reference associated with an already settled definition episteme, relation kind, or individuated occurrence | not one token that silently creates or identifies all three |

#### A.6.RCD:4.5 - Settle a reusable predicate definition

When a receiving use needs a stable rule definition, establish its intended reuse boundary before publishing it.

- **One subject.** If every use asks about the same promise-content edition, subject structure, decision occurrence, or other subject, identify a subject-bounded compound-law episteme whose `EntityOfConcern` is that subject. State plainly that the rule may be reused only for claims about that subject; a familiar formula does not make it portable to another subject.
- **Across subject instances.** If the same parameterized rule is intended to apply across independently identified subject instances, identify one reusable predicate-definition episteme whose `EntityOfConcern` is the predicate definition itself. If its claim graph supplies the subject and value range, Vocabulary, Laws, and Applicability required by A.6.0, the already identified episteme may satisfy `U.Signature` membership without relation-kind admission. It remains a predicate-definition declaration, not a `RelationSignature` or a classifier of occurrences.

In either branch, the definition content states:

- parameter and participant meanings;
- the base-relation claims and the pattern content or declarations that define their predicates and obtaining laws;
- the derivation rule under the selected substrate;
- claim polarity and applicability, with any scope or time arguments the rule consumes;
- base-definition and substrate dependencies plus their editions when current;
- justification of the derived rule and its applicability, with cases where needed to expose a deciding condition;
- the admissible claim use, plus a restriction on occurrence or ontology inference only when F.19's independent-ground, plausible-reader and consequence test warrants it.

If neither the subject nor the reusable predicate definition is the `EntityOfConcern`, keep the needed results as local compound claims. Do not manufacture a union concern or alternate opportunistically between the rule and a nearby domain subject.

#### A.6.RCD:4.5a - Reusable rule-content predicates stop before relation-kind admission

`RuleContentBasisFindingDefinition@R7` is the disposition-3 declaration and ordinary `U.Signature` in A.6.0 §4.6a. Its EntityOfConcern is the reusable predicate definition. Both `SubjectKind` and `RangedValueKind` are `NonemptyClaimContent` (C.2.1 §4.1.2). Both arguments of each predicate are semantic parameters. Neither occupies an A.6.5 SlotSpec. Assertions belong in C.2.1 epistemes. This requires no separate result kind, `RelationSignature`, relation kind, occurrence or registry.

- `derivedUsingRuleContent(dependentContent, baseContent)` requires an identified derivation claim and actual use of the specified nonempty base subgraph as a formal premise in deriving the dependent content under the declared inference rule or application.
- `evaluatedAgainstRuleContent(dependentContent, baseContent)` requires an identified criterion-selection claim. Establish from the evaluation or its governing record which exact base was selected as the criterion for that bounded evaluation of the dependent content.

**Which rule was used?** Recover what fixed the expected answers for this evaluation and which comparison was made. If several instructions remain possible, ask whether every one selects the same exact criterion content. The content can be known while its source remains open. Where the criteria differ, even complete agreement on the tested inputs can leave the selection open. Seek the instruction, configuration or comparison record that distinguishes them. [Whether a proposed basis would suffice](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6046b---candidate-basis-establishment-and-family-disposition) is a further question.

**Which checks ran?** For a compound criterion, follow the execution rule as well as the verdict. At each possible stop ask which steps must already have run and which could still be skipped. Establish that at least one course fits the evidence. A step common to all fitting courses ran if the execution rule was followed. Where they differ, look for a trace of the step on this occasion. Check separately which content served as a premise and [who did what with the result](26-a-6-p-wmr---relation-recovery-for-method-and-work-claims.md#a6pwmr47---recover-a-result-and-reuse-its-established-meaning). Compare the checks made with the checks independently required. A decisive verdict can leave some of that work outstanding. To [reconsider a rejection](../09-part-c---kernel-extension-specifications/121-c-39-mc---continue-method-development-from-changed-condition.md#c39mc441---when-should-i-go-on-checking-a-method-i-have-already-ruled-out), find out whether the omitted steps could still change the answer ([§5.6](27-a-6-rcd---relation-claim-derivation-and-relation-kind-admiss.md#a6rcd56---a-failed-test-after-a-software-change)).

**When to stop.** For a comparison, replay, conflict or reliance question, try dispositions 1 and 2 first. A subject-local assertion may already identify the defining or constraining ClaimGraph. Use R7 when the question needs its parameterized semantics, even on the first application. Evaluate evidence and later sufficiency separately. Go beyond the definition only if the use needs to identify an obtaining occurrence, for example as a comparison object or participant.

#### A.6.RCD:4.6 - Prepare derived or primitive relation-kind admission only with occurrence semantics

When a named use consumes occurrence semantics, A.6.RCD yields a relation-kind candidate and the settlement material needed for admission: a derived-kind candidate plus its proposed direct subject settlement, or a primitive-kind candidate plus its candidate standalone subject pattern. Apply the admission predicates defined in `E.24` and `E.24.UK`, and the parsimony predicate in `A.11` when that question is current. Neither a proposed settlement nor a candidate pattern locator admits the kind. For a candidate that is admitted, the resulting direct subject settlement states:

1. the classified relation occurrences and participant meanings;
2. the obtaining predicate and applicability;
3. for a derived kind, the derivation law and base-definition dependencies;
4. a direct occurrence-identity rule for identification and reidentification, including repeated occurrences when possible;
5. recurrence, cessation, and continuation conditions when those distinctions matter;
6. at least one named receiving use that consumes occurrence semantics;
7. the standalone subject pattern.

An admitted relation kind never has `identity intentionally absent`. Ordinary use can omit explicit individuation, occurrence records, and designators because no named use consumes them; the direct identity rule still exists.

A pure converse preserves one base occurrence only when the direct subject ontology explicitly says that inverse wording concerns the same occurrence. Restriction, projection, composition, closure, aggregation, and hidden intermediates require an explicit identity decision. Their syntax does not decide whether the derived occurrence inherits one base identity, is constituted as a composite occurrence, or has a new direct identity rule. If no truthful rule is available, remain at local-claim or predicate-definition level.

Before relation-kind admission, authors MAY ask A.6.0 whether a reusable predicate-definition episteme satisfies ordinary `U.Signature` membership. That declaration's `EntityOfConcern` is the predicate definition, not a candidate relation kind, and the result neither classifies occurrences nor admits a kind.

Authors MAY publish under A.6.0 a `RelationSignature` whose `EntityOfConcern` is a relation kind only after that kind is admitted. The `RelationSignature` declares reusable SlotSpecs and restates the direct laws; it does not admit the kind or make an occurrence obtain.

#### A.6.RCD:4.7 - Separate recognition from assurance

**Recognition branch for ordinary receiving use.** Ask only:

1. What receiving claim or action is blocked?
2. Who or what are the participants, and under which meanings?
3. Does one current direct predicate already state the needed affirmative, negative, or rule-qualified modal claim?
4. Otherwise, what must the relations share, and which conditions must hold together (§4.1)? Which admitted combination gives that connection and answers the question (§4.2)? Could you remove a step and still get that answer?
5. Which of the four dispositions lets the receiving use proceed now?

The ordinary branch can stop at a readable direct claim or one readable compound claim. It does not require a named substrate document, predicate-definition publication, new relation kind, signature, explicit occurrence, or designator when the receiving use consumes none of them.

To rule out a relation from an absent entry, trace how each possible occurrence in scope would have produced an entry. The entry may be necessary for the relation to take effect or may record it afterwards. Establish that every such occurrence would have left a trace this search would still find. For an assignment, check coverage of the holder, role, place and interval in question ([§5.2](27-a-6-rcd---relation-claim-derivation-and-relation-kind-admiss.md#a6rcd52---system-role-assignment-and-performed-work-recover-a13-and-a151-first-then-use-f6-directly-when-attribution-is-current)).

**Check a compound claim or proposed definition.** DPF and FPF authors verify the applicable grounds below when authoring a compound claim, reusable predicate definition, or relation-kind admission candidate, including a durable local compound claim that stops at disposition 2:

- exact base patterns, definitions, editions, and applicability;
- selected substrate and constructor semantics;
- the derivation's validity and receiving-use result, with positive or discriminating cases when needed to settle a consequential condition;
- one truthful definition `EntityOfConcern` when reusable semantics are published;
- dependency and currentness conditions;
- direct occurrence-identity and recurrence rules for every admitted relation kind;
- the representation conventions needed to recover the derivation, with C.29 only for a separate mathematical representation or transfer question;
- naming only after the definition episteme, kind, or occurrence is settled;
- A.10 when evidence reliance is claimed, B.3 for an assurance claim, A.21 for a gate result, and C.11 or the direct decision pattern for a decision result.

Passing the assurance branch does not make evidence constitutive of relation obtaining. It makes the derivation and admission decision replayable for the declared use.

#### A.6.RCD:4.8 - Stop and return

Stop at the first disposition that closes the named receiving use. Use this pattern when:

- a relied-on base relation or predicate definition changes;
- the selected substrate edition or constructor semantics changes;
- applicability, polarity, participant meaning, scope, time, or hidden-intermediate policy changes;
- the derivation becomes unreadable, computationally unsuitable, or unable to interoperate for the declared use;
- a receiving use begins to need one stable definition or explicit occurrence identity;
- a purported primitive gains an accepted lossless derivation, or a derived kind loses a truthful identity rule.

`G.11` supplies currentness, dependency closure, and scoped refresh when a relied-on base definition, substrate edition, or applicability settlement changes. Re-evaluate only affected claims and dependent kinds; do not rebuild a global relation registry.

### A.6.RCD:5 - Archetypal Grounding — Worked Cases

#### A.6.RCD:5.1 - Promise-content fulfilment: use the existing direct A.2.3 predicate

**Situation.** To judge whether a delivery fulfilled a particular promise, begin with the promise that governed this work. What facts about the delivered item satisfy its outcome and acceptance conditions? Evidence that the item was already in the right place can leave open whether this work delivered it under that promise. Here `PromiseContent_Housing42_v3` says that housing `Housing_42` must be delivered to `AssemblyCell_B` during `Interval_42`, satisfy `OutcomeSpec_Housing42_v3`, and satisfy the acceptance predicate in `AcceptanceSpec_Housing42_v3`. The delivery work is the independently identified `U.Work` occurrence `Work_DeliverHousing42`; it is not the delivered entity, the post-delivery state, the evaluation, or the acceptance result.

**A.2.3 predicate and required subset.** A.2.3 already supplies the direct predicate `fulfilsPromiseContent(W, SC)`, so disposition 1 is available. For this promise-content edition, the necessary and sufficient world-side subset is:

1. `PromiseContentUse(Work_DeliverHousing42, PromiseContent_Housing42_v3, Interval_42)` obtains;
2. `PromisedOutcomeDeliveryRelation(Work_DeliverHousing42, OutcomeSpec_Housing42_v3)` obtains because the selected work facts, delivered entity `Housing_42`, and its post-delivery state satisfy that OutcomeSpec; and
3. the acceptance predicate in `AcceptanceSpec_Housing42_v3` is satisfied for those facts and states.

No production or entity-inception claim is current because `Housing_42` already existed before this delivery work. This edition requires no additional generic transfer or institutional-acceptance relation beyond the two A.2.3 relations and its acceptance predicate. If another edition requires one, it must name that direct relation and its participants rather than adding a `delivery work` bundle.

**Evaluation, result, and evidence.** Separate evaluation work `Work_InspectHousing42` applies the declared acceptance method. Its exact operation-result binding carries the verdict value; optional episteme `InspectionVerdict_Housing42` states that evaluation result. An A.10 evidence-use relation may support reliance on the affirmative fulfilment assertion. The evaluation work, result binding, verdict episteme, and evidence-use relation neither become parts of `Work_DeliverHousing42` nor make `PromiseContentFulfilmentRelation` obtain. The three world-side conditions above make the direct relation obtain; evaluation and evidence only support an assertion about it.

**Positive case.** All three required conditions above are satisfied, so the direct predicate is satisfied and a claim-bearing episteme may state `fulfilsPromiseContent(Work_DeliverHousing42, PromiseContent_Housing42_v3)` without creating the occurrence.

**Discriminating failures.** The occurrence of `Work_DeliverHousing42` and the required physical state of `Housing_42` alone leave delivery under the promise open. If the applicable rule and case facts establish that no qualifying `PromiseContentUse` resolved this `OutcomeSpec` for that Work, the outcome-delivery relation does not obtain. A qualifying use of a different promise edition that resolves the same `OutcomeSpec` can ground the outcome-delivery relation for this Work and specification. Fulfilment of the edition under review still requires its own `PromiseContentUse` and acceptance conditions. Or the delivery relation can obtain while one acceptance condition is false; an `accepted` label or report cannot repair that failure. Missing evidence leaves reliance on the assertion unresolved; it creates neither fulfilment nor non-fulfilment.

**Disposition and stop.** Stop at disposition 1 under A.2.3. No new compound-law episteme, predicate definition, relation kind, or `RelationSignature` is needed. Use A.6.REL if a later use must identify or reidentify this fulfilment, distinguish it from another occurrence, refer to it or use it as a participant.

#### A.6.RCD:5.2 - System-role assignment and performed Work: recover A.13 and A.15.1 first, then use F.6 directly when attribution is current

**Situation.** A work record needs the readable claim that one system performed one Work occurrence under one assignment to a system role.

**Base and direct result.** Recover `S : U.System` as the performer through A.13 and let A.15.1 independently admit `W : U.Work`. When the work record expressly needs the under-assignment claim, reuse the same obtaining A.13 assignment `RA`, apply F.6 to the direct predicate `performedUnderAssignment(W, RA)`, and compare `RA.HolderSystemSlot` with the already recovered `S`. F.6 identifies neither assignment nor performer. A C.2.1 episteme may assert that result for the receiving use. The system performs the Work; the assignment supplies its holder and assigned-kind projection but neither acts nor creates another participation relation. If an F.6 deciding fact is unavailable, attribution remains unresolved; contrary facts refute it. In either case, withhold the under-assignment assertion. Retain the Work while its independent admission grounds hold; recheck any admission premise invalidated by the same finding and its dependent conclusions under A.15.1.

**Positive case.** A.13 has already recovered `S` through the same obtaining `RA`, A.15.1 has independently admitted `W`, `RA` covers `W`, `RA.HolderSystemSlot = S`, and F.6's direct Work-attribution predicate holds for the pair. The readable result is “S performed W under RA.” No generic enactment object is needed.

**Discriminating failure.** The assignment obtains, but another system performs the Work, or `S` performs Work outside the assignment's extent. Assignment plus nearby Work is insufficient; capability, responsibility, authority, and a result also remain separate claims.

**Disposition and stop.** Stop at disposition 1 under A.2.1 and F.6. Admit no `RoleEnactment` kind, compound relation, occurrence, or `RelationSignature`. If a later use needs another participation or functioning relation in addition to Work attribution, name its direct predicate or return that missing governor instead of generalizing from *enacted*.

**Negative direct-claim case.** A staffing check asks whether Robot_7 is assigned as InspectorSystemRole for Cell_3 during Interval_T under the declared CellInspectorAssignment species of U.SystemRoleAssignment. The species is the relation kind, not an assignment occurrence. A.2.1 and the species definition supply participant meanings and the positive predicate for the holder, cell and interval; taxonomy and reference scheme are not participants. Suppose only an entry in this register can assign the role for that cell and interval. If the complete register for this cell and interval contains no such entry, a C.2.1 episteme can state non-assignment under disposition 1 without identifying an obtaining assignment. If a missing page could contain the entry, the question remains open. Failure to find a positive entry alone cannot establish non-assignment.

#### A.6.RCD:5.3 - Supply-chain reachability: subject-bounded query or reusable predicate definition

**Situation.** One planner asks whether `Supplier_A` can reach `Plant_B` inside `SupplyNetwork_North_2026`. Other planners want the same directed-reachability rule for independently identified supply-network structures.

**Base and derivation.** Name the direct edge-relation kinds, direction, structure parameter, source and target parameters, path or closure rule, zero-length and cycle policies, applicability, and edge-definition editions. A one-off answer is a local compound claim. Repeated queries only about `SupplyNetwork_North_2026` may use a subject-bounded compound-law episteme whose `EntityOfConcern` is that structure and whose reuse boundary excludes other structures. When the same parameterized rule is reused across independently identified structures, publish `DirectedReachabilityPredicate_v1` as a predicate-definition episteme whose `EntityOfConcern` is that reusable definition. If its claim graph supplies A.6.0's subject and value range, Vocabulary, Laws, and Applicability, it may independently satisfy ordinary `U.Signature` membership without becoming a `RelationSignature`.

**Which links are essential?** Suppose the only eligible links are from `Supplier_A` to depot D and from D to `Plant_B`. Both hold in this edition. The chain reaches the plant. Excluding visits to D leaves only the supplier reachable from the supplier, allowing zero steps. Every route uses D (§4.2). We still have no evidence of a shipment.

**Discriminating failure.** Keep the same drawing. The first link held only in the preceding edition and the second only in the current one. If a route must lie within one edition, neither allows it. For the current edition the set containing only the supplier is closed under all eligible outgoing links and excludes the plant. A reversed link into the supplier would leave that proof intact. An unexamined list of possible outward links could invalidate it.

**Disposition and stop.** The one-off query stops at disposition 2. Repeated use confined to one structure stops at disposition 3's subject-bounded branch. Cross-structure reuse stops at disposition 3's reusable predicate-definition branch and may add ordinary A.6.0 `U.Signature` membership. If a subject practice later needs reachability occurrences with action-facing identity, recurrence, continuation, or participation in another relation, the A.6.RCD application records a derived reachability-kind candidate plus a proposed direct subject settlement; apply the E.24 and E.24.UK admission tests and the A.11 parsimony test when current. Create a `RelationSignature` only for an admitted relation kind. Path identity, query-result-row identity, predicate-definition identity, subject-structure identity, and relation-occurrence identity are not interchangeable.

#### A.6.RCD:5.4 - Formal and probabilistic result use: preserve separate algebras

**Situation.** One engineering decision-work occurrence consumes one formal result episteme and one probabilistic result episteme.

**Base and derivation.** Keep the formal result in its formal substrate and the probabilistic result in its probability substrate. State the two result-use assertions under their predicates in one `C.2.1` episteme whose `EntityOfConcern` is the engineering decision-work occurrence. The formal and probabilistic result epistemes remain distinct used results; neither their pair nor a union of nearby objects replaces that concern.

No F.9 Bridge is needed for this case as stated: the two result epistemes enter the decision through separate direct use relations, and no obtaining relation between two exact F.17 cells is claimed. No ReferencePlane crossing is claimed either, so no plane relation or policy is added. Either fact could later become current without creating the other.

**Positive case.** Both direct use relations obtain for the decision-work occurrence under their own applicability, so the decision rationale can cite each result for its admitted use.

**Discriminating failure.** The two results are co-published or mention the same subject, but the decision work has no current direct use relation to one of them. Shared carrier, topic, or notation does not establish decision use.

**Disposition and stop.** The apparent combined need decomposes into two independently stated receiving claims. Each closes under disposition 1 with its direct decision-use relation. Do not publish a cross-algebra conjunction predicate merely to join the sentences, and do not infer one composite relation occurrence from a decision record.

#### A.6.RCD:5.5 - Primitive-candidate stop test

A practice proposes a primitive relation. If the accepted constructions use only co-occurrence and shared participants, hold both fixed. Does a change in a further fact alter the required decision? Establish that both situations are admissible and give grounds for the different decisions. This rules out those constructions (§4.1 step 7). Still apply the other tests for disposition 4.

#### A.6.RCD:5.6 - A failed test after a software change

**Compliance or regression?** The specification accepts integers from 10 upwards. So did the previous release. The new release requires more than 10. On 9, 10 and 11 it rejects, rejects and accepts. Comparing it with either the specification or the saved answers of the previous release shows the same discrepancy at 10.

Suppose the test record establishes that the expected answers were copied from the previous release. Did the evaluator intend to detect a change, check the specification or do both? Recover the instruction actually followed (§4.5a). If two documents carry the same selected rule, we can establish the content even when the copy consulted is unknown. If the specification changes to require more than 10, the old answers cease to represent it. The new release then meets the revised requirement on these inputs and still differs from its predecessor.

**Did the second check run?** Suppose an overall pass on those inputs needs both agreement with the specification and agreement with the saved answers. The checker first compares the responses with the applicable specification. If that check fails, it reports failure and stops. If it passes, the checker compares the responses with the saved answers and reports the outcome of this second check. On its own, an overall failure establishes that the first check ran. Either check could have failed.

Apply this procedure under each specification, using the same three responses. Under the original specification the first comparison fails at 10. The checker stops. Under the revised specification the first comparison passes and the second fails at 10. The same overall verdict accompanies different work. In the first run we can work out what the second comparison would have shown. We cannot credit the checker with making it. If both comparisons were ordered, the first run left work undone. If agreement with the specification ceases to be a criterion for this verdict and agreement with the saved answers still matters, [recover the second finding or make the missing comparison](../09-part-c---kernel-extension-specifications/121-c-39-mc---continue-method-development-from-changed-condition.md#c39mc441---when-should-i-go-on-checking-a-method-i-have-already-ruled-out) while the necessary evidence is available.

### A.6.RCD:6 - Bias-Annotation

This pattern corrects primitive-kind bias: a useful repeated phrase or representation can look ontologically important before its claim and occurrence semantics are recovered. It also corrects false-parsimony bias: if every accepted derivation loses a distinction that changes real work and the subject supplies its own obtaining and identity laws, refusing the primitive would hide needed ontology.

The formal examples can bias authors toward syntax-first reasoning. The method therefore begins from the blocked receiving use, direct participants, and direct relations. The ordinary branch stays readable; formal apparatus appears only when it changes replay, reuse, proof, interoperability, or admission.

### A.6.RCD:7 - Conformance Checklist

1. **Blocked use.** The claim, check, decision, or continuation under repair is named.
2. **Participants first.** Referents and relation-participant meanings are recovered before constructor or notation choice.
3. **Direct-predicate stop.** Use `A.6.P` first. Does the current subject predicate settle the requested affirmative, negative or rule-qualified modal claim? If so, stop. For an open claim distinguish a failed test from a missing fact or rule (§0.1). Before declaring a rule missing, check whether current predicates together already suffice under an available construction.
4. **Base.** Every base predicate names the pattern content or declaration that defines it and its obtaining law. The current case separately supplies the relevant facts or constituting history; an assertion or representation does not turn that rule into an obtaining occurrence.
5. **Substrate authority.** Every used constructor has semantics in the selected substrate; nontrivial, interoperable, proof-bearing, or reusable derivation pins the substrate and edition.
6. **Derivation and use.** The selected constructor and base claims support the result required by the receiving use. Existing proof or verification may suffice; positive or discriminating cases are added where needed to establish or explain a consequential condition.
7. **Lightest disposition.** Exactly one of the four dispositions closes the current use; later branches are not opened by habit.
8. **Claim polarity and occurrence boundary.** Direct and compound assertions may be affirmative, negative, or rule-qualified modal claims. The subject predicate defines the test, current case facts or constituting history determine its satisfaction, and the assertion states the result without creating an occurrence. The three blocker phrases in section 0.1 remain distinct and are not predicate values. For a count or bound, apply the identity rule in each possible history ([A.6.REL §4.2.1](12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel421---do-the-reports-establish-enough-distinct-occurrences)). Before referring to a particular occurrence, establish that the relation held on that occasion and identify it.
9. **Definition identity and reuse boundary.** A subject-bounded compound-law episteme names the subject as its `EntityOfConcern` and states that reuse does not travel to another subject. A reusable predicate-definition episteme names the reusable predicate definition as its `EntityOfConcern`. Both state applicability and visible base dependencies.
10. **Definition/signature boundary.** A reusable predicate-definition episteme may satisfy ordinary A.6.0 `U.Signature` membership before relation-kind admission. It is not a `RelationSignature`, does not classify relation occurrences, and does not make one obtain.
11. **Derived-kind candidate and admission.** Under disposition 3 (§4.3), when the predicate has been derived and a named use also needs stable relation-occurrence semantics, the A.6.RCD application records a derived-kind candidate plus a proposed direct subject settlement covering derivation and dependencies, obtaining, applicability, recurrence where current, and a direct occurrence-identity rule. Apply the admission predicates defined in `E.24` and `E.24.UK`, and the parsimony predicate in `A.11` when current. Neither the proposal nor a `SubjectPatternLocator` admits the kind. Only an admitted relation kind proceeds to an A.6.0 `RelationSignature`. Ordinary `U.Signature` membership of a predicate-definition episteme is independent of that branch.
12. **Primitive-kind settlement.** A primitive candidate records why the accepted derivations cannot suffice, action-facing loss, independent uses, own obtaining and identity laws, and standalone direct pattern before A.11/E.24/E.24.UK admission can pass.
13. **Identity never absent.** Explicit individuation can be omitted from ordinary use; an admitted relation kind's identity rule cannot.
14. **Representation boundary.** Formula, query, graph, tree, path, diagram, row, and name remain representations or designators connected to independently recovered content.
15. **Neighboring claims.** Apply A.10 when the evidence source-to-use account is implicit or must remain replayable, B.3 for assurance, A.21 for gates, A.15 for work, C.11 or the decision pattern for decisions, E.24.PUB for publication availability and identity, E.17 when a reader-facing form is needed, F.18 for naming, and G.11 for currentness.
16. **Stop or return.** The result states the current stop and the dependency or use change that would reopen it.

### A.6.RCD:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| `RelatedTo` as a universal fallback | Vague wording substitutes for participants and predicate. | Name the blocked use and derive just the claim it needs (§4.1). |
| Formula-as-fact | A formula tree or theorem token is treated as predicate satisfaction. | Interpret the formula and examine its claim, applicability and grounds. Add C.29 when a separate mathematical representation or transfer question remains. |
| Query-path ontology | A path match is treated as an obtaining relation occurrence. | Separate base-edge obtaining, closure semantics, query result, and any later occurrence identity. |
| Definition-as-kind | A reusable episteme is treated as a classifier of occurrences. | Keep its one `EntityOfConcern` and claim content; run separate derived-kind admission only for an occurrence-semantics need. |
| Kind-by-name | A good relation name is treated as admission evidence. | Use `F.18` only after the definition episteme, kind, or occurrence is settled. |
| Identity intentionally absent | An admitted kind has truth conditions but no occurrence identity because current prose does not expose occurrences. | Supply the direct identity rule or remain at claim or definition level. |
| Universal constructor algebra | Restriction, negation, closure, probability, and cross-algebra conjunction are assumed to mean the same thing everywhere. | Use only operators supplied by the selected substrate; return a blocker otherwise. |
| Hidden intermediate erased | Projection removes an intermediate from notation and therefore from semantics. | State the shared participant and witness policy even when the receiving claim projects it away. |
| Cross-algebra conjunction | Formal and probabilistic results are merged because one decision uses both. | Establish each use under its own rule. Does the conclusion also depend on how the results correspond? Derive any required joint condition under an applicable rule or give the limit (§4.2). |
| Primitive by exhaustion | Failure to find a derivation is treated as proof of irreducibility. | Show why all accepted derivations fail for the required distinction (§4.1 step 7), or leave irreducibility open. |

### A.6.RCD:9 - Consequences

**Benefits.** FPF can state many compound claims without multiplying primitive relation kinds. Repeated subject semantics become reusable without confusing a definition with ontology. When occurrence semantics matter, derived and primitive relation kinds enter with direct obtaining and identity laws rather than with syntax or names.

**Costs.** Authors MUST expose base dependencies and substrate semantics for nontrivial reuse. Authors of a direct subject pattern MUST supply the additional settlement content required by section 4.6 before a relation kind is admitted. Some familiar relation words remain local claims or blockers.

**Boundary.** This pattern reduces public primitive kinds and duplicate declarations; it does not reduce the number of true compound claims or obtaining base-relation facts.

### A.6.RCD:10 - Rationale

Claim composition and relation-kind admission answer different engineering questions. A claim asks whether a predicate, possibly built from admitted base predicates, is satisfied for named referents. A relation kind classifies obtaining occurrences and therefore needs a rule for reidentifying those occurrences. Repetition of the first question can justify publication of the predicate rule; it does not answer the second.

The demand-first order is asymmetric. An adequate existing direct predicate avoids a new derivation because its definition already supplies the needed meaning. Local compound claims preserve expressive reach without public ontology cost. Predicate-definition epistemes prevent repeated derivations from drifting. Derived relation kinds add occurrence semantics only where named uses consume them. Primitive relation kinds remain available for irreducible distinctions rather than being prohibited by abstract minimalism.

### A.6.RCD:11 - SoTA-Echoing

| Practice or source line | What this pattern uses | What it rejects or bounds |
| --- | --- | --- |
| W3C [OWL 2 Structural Specification](https://www.w3.org/TR/owl2-syntax/) and [Direct Semantics, Table 6](https://www.w3.org/TR/owl2-direct-semantics/) | Recover the direction of inverse properties and the shared individuals in a property chain (§4.2). A chain inclusion licenses the conclusion from a matching chain. | That inclusion alone does not license an inference from the conclusion to the existence of the intermediate individuals. Use the actual path definition for §5.3. |
| [Alloy language reference](https://alloytools.org/spec.html) relational restriction, transpose, join, product, union, difference, and closure | This mature explicit-operator substrate constrains 4.2 and the supply-chain reachability replay in 5.3, including direction, closure, zero-length, and cycle policy. | Alloy syntax is not a universal FPF constructor algebra and does not admit relation kinds; case 5.3's kind branch remains stopped until a direct subject practice supplies action-facing occurrence semantics and identity. |
| W3C [SPARQL 1.1 Query Language §§9, 18.4](https://www.w3.org/TR/sparql11-query/) | For a single directed link predicate, `*` allows zero steps and `+` requires at least one. This changes the initial states in §4.2. | A query can establish reachability in its graph. Check coverage before excluding a route outside that graph (§5.3). A result row supplies no identity rule for a relation occurrence. |
| [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots) and Open Policy Agent [early exit](https://www.openpolicyagent.org/docs/policy-performance#early-exit-in-rule-evaluation) and [query explanations](https://www.openpolicyagent.org/docs/rest-api#explanations) | Playwright can save a reference image after successive captures agree. Trace how a baseline was selected. OPA can stop eligible searches once a binding matches. Trace the actual evaluation (§4.5a). | Reproducibility leaves conformity to an independent criterion open. Use the evaluator's own stopping rule. The order and first-failure rule in §5.6 are assumptions of that case. |
| Florio and Linnebo, [Introduction to Constructional Ontology](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/florio-linnebo-introduction-to-constructional-ontology.pdf), 2024, and Borgo and Righetti, [Towards Applied Constructional Ontology](https://doi.org/10.3233/FAIA250480), 2025 | Their constructor, input, process, and output-identity distinctions are adapted as a discriminating probe for the occurrence-semantics gate in 4.6 and the primitive-candidate stop in 5.5: authors MUST state in the candidate's direct subject rule which construction is identity-bearing. | A construction description or inherited source category neither constitutes FPF work or a relation occurrence nor admits a relation kind; 5.5 remains stopped until the direct subject practice supplies its own obtaining and identity law. |
| Chris Partridge, [BORO Ontology](https://borosolutions.net/boro-ontology), C-FORS 2025 presentation; bounded extensional comparator | Its temporal-extent, recurrence, and ontology-evolution pressure is adapted for the occurrence-identity requirements in 4.6 and the primitive-candidate stop in 5.5: a temporal gap distinguishes repeated occurrences only when the direct subject rule adopts that discriminator. | FPF rejects universal 4D identity, unrestricted composition, and BORO category architecture. Reopen this bounded comparison if a later BORO edition or a direct FPF identity rule changes whether temporal extent is action-relevant for the 4.6/5.5 stop. |
| Almeida, Guizzardi, Sales, and Fonseca, [gUFO](https://arxiv.org/abs/2603.20948), 2026 preprint relation-reification comparison | Its differentiated relational-aspect and reification patterns stress the object boundary in 4.4 and the occurrence-identity and primitive-candidate stops in 4.6 and 5.5. | FPF adapts those distinctions for this comparison but rejects an OWL class, property, reifier, or imported category hierarchy as proof of obtaining or occurrence identity; the candidate remains stopped until its direct subject rule supplies both. |

Reopen these source-use decisions when a selected substrate changes its operator semantics, a newer practice invalidates one of the representation boundaries, or a direct FPF relation pattern supplies a more action-capable derivation or identity rule without worse ontology truth, reader use, or modeling cost.

### A.6.RCD:12 - Reopen Conditions

Reopen the affected disposition, not the whole relation foundation, when:

- a base relation definition, participant meaning, obtaining law, or applicability changes;
- a substrate edition changes a constructor used by the claim;
- a receiving use needs a stable definition, including for planned reuse;
- a reusable definition gains or loses a truthful single `EntityOfConcern`;
- a named use begins or ceases to need stable occurrence identity;
- an admitted derived kind loses a base dependency or identity rule;
- an admitted primitive gains a lossless derivation or loses its independent action-facing use;
- the wording, read with the applicable conventions, lets a definition, kind, occurrence, representation or designator stand for another in an inference that the rule does not support (§4.4), or repeated errors in use show confusion between them.

### A.6.RCD:13 - Relations

- **Entered from:** `A.6.P` only after participants are recovered and no current direct relation closes the named receiving claim.
- **Builds on:** `A.6.REL` for relation obtaining and occurrence identity; `A.6.5` for participant declaration discipline; `C.2.1` for local claims and predicate-definition epistemes; and the direct subject patterns supplying base relations.
- **Coordinates with:** `A.11`, `E.24`, and `E.24.UK` for parsimony, ontic settlement, and durable admission; `A.6.0` for possible ordinary `U.Signature` membership of a reusable predicate-definition episteme before relation-kind admission, and for `RelationSignature` only after the relation kind is admitted; `C.29` for a separate mathematical representation or transfer question about a derivation; `F.9` only when a consumed result relies on an obtaining Bridge between two exact F.17 cells and its separate bounded-use claim; the applicable plane relation and policy only when an exact ReferencePlane crossing is current; `B.3` only when a named assurance claim uses an applicable declared domain calculation for a Bridge-related penalty, with any resulting penalty confined to the calculated assurance result for that named use; `F.18` for names and designators after settlement; and `G.11` for dependency currentness and scoped refresh. Bridge and plane branches may coexist, but neither supplies or requires the other.
- **Does not replace:** direct subject relation patterns, `A.6.P`, `E.24.UK`, `C.29`, `F.18`, evidence or assurance patterns, or work and decision patterns.

### A.6.RCD:End
