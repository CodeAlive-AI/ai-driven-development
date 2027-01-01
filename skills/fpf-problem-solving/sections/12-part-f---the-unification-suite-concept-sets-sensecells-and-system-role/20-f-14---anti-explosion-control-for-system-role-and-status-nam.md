## F.14 - Anti-Explosion Control for System-Role and Status Name Families

**"Name less; recover the governed values first."**

**Type.** Architectural pattern.
**Status.** Stable.
**Normativity.** Normative.
**Builds on:** `A.2` for exact context-local system-role kinds; `A.2.1` for `U.SystemRoleAssignment`; `A.2.5` for assignment-state predicates and direct state relations; `A.2.7` for exact substitution, incompatibility, qualification, and bundle relations among system-role kinds; `A.15.1` for performed Work; `F.4` for system-role-kind descriptions; `F.5` for local naming discipline; `F.8` for one mint-or-reuse decision; `F.9` for actual relations between exact local senses; `F.10` for status families and windows; `F.18` for durable naming; and `A.6.5` for relation-slot discipline.

**Coordinates with:** `A.2.2` for capability, `A.3.1` and `A.3.2` for Method and MethodDescription naming, `A.10` and `B.3` for evidence and assurance use, `E.10.D2` for description use, `E.24.PUB` for publication occurrence, expression form, and carrier, and `F.17` for exact local meanings and, where needed, public rows.

**Plain entry cues (informative).** Name explosion guard; system-role-name economy; status-name economy; stop before another card or row.

### F.14:1 - Intent and applicability

**Use this when.** Proposed names, aliases, cards, local-sense cells, or rows begin to multiply faster than the independently governed distinctions. Before minting a NameCard, `SchemeSenseCell`, Unified Term Sheet row, or durable name family, ask: **does an existing designation, alias, local expression, or direct-pattern name already let the practitioner perform the proposed use?**

**First useful move.** Identify what the proposed name must help its reader pick out. Compare uses that have the same words or the same constituents. Would a change in how the constituents are organized require the reader to refer to something different? Recover the value or relation that answers that question, its kind and the applicable naming rules (`ReferenceScheme`).

If no such value or relation is independently recoverable, keep the expression local or keep it with the exact assertion that recovers its subject or value; do not pass a value-less expression to F.8 or manufacture an object so that the name has something to denote.

For a single expression, F.8 uses this judgement on the recovered subject and proposed use. Settle any outstanding choice there.

**Intent.** Keep system-role-facing, role-like, and status-like vocabularies small without losing real distinctions. F.14 reviews candidate expressions and name families. It defines no system-role kind, status, assignment, sense, card, row, Bridge, or publication. Use it to decide whether a simpler naming choice suffices.

**Primary working object.** One candidate family and one proposed use, with its recovered values and direct patterns. A durable control record is optional; no generic context object, selected structure, card, or table row identifies the pass.

**Primary working reader.** A practitioner deciding whether proposed system-role or status names preserve independently governed distinctions or merely multiply labels.

**What goes wrong if missed.** System-role-kind labels become capability models, status labels become system-role families, access-control labels become work-facing kinds, and every local wording difference acquires a card, sense cell, row, or identifier. The corpus then contains many near-duplicate naming objects whose apparent precision hides different kinds and uses.

**What this buys.** A smaller vocabulary with stronger type separation and a way to stop early. Use no durable name, an existing designation, an alias, or a local expression when it preserves the distinctions readers need at no greater total cost over the intended uses. Count the work of explaining it each time. Otherwise use the smallest justified durable naming object.

**For one naming decision**, use F.8 with the recovered value or relation, kind, governing pattern and proposed use. Carry this sufficiency judgement into it. Revisit it if the need changes.

Assignment claims go to A.2.1. For a claim about performed Work, identify its A.13 performer at the claimed scale and its dated occurrence under A.15.1. A specific contribution under an assignment requires an F.6 link for that contributor's Work and obtaining assignment. Status, evidence, authorization, publication, and other relation claims require exact predicates in their direct patterns.

Add a reader-facing F.17 row only after kind recovery, the F.14 stop, any needed F.8 or F.18 naming decision, and satisfaction of the public-row threshold; treat publication availability as a separate E.24.PUB question.

**Recognition versus assurance.** Recognition is the visible name-growth pressure plus the first kind-and-use recovery. Assurance is the optional record, invariants, worked countercases, and conformance tests. Neither turns F.14 into naming authority or ontology.

### F.14:2 - Problem frame

Name explosion usually begins with a helpful shortcut:

1. **Hybrid-system-role shortcut.** `RequestApproverSystemRole` is minted because several local system-role kinds often appear together.
2. **Modifier-as-system-role shortcut.** `NightOperatorSystemRole` is minted because a qualifier is visible.
3. **Status-as-type shortcut.** `PreValidated` is minted as if time stance or status value established a new kind.
4. **Source-suffix shortcut.** `EvidenceRole` is minted because a source tradition uses role-like language.
5. **Prestige shortcut.** `SeniorReviewer` is minted to bypass a separation, capability, or assurance question.
6. **Locality shortcut.** The same spelling under two local-sense bases is treated as one value, or every difference is answered with a Bridge, card, cell, and row before a receiving use exists.

Use F.14 to test whether these shortcuts justify a durable naming object.

### F.14:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| Parsimony versus real difference | A small vocabulary is useful only if every real governed distinction remains recoverable. |
| Local expression versus durable reuse | Most wording can remain local. Public or repeated reuse may justify a durable settlement. |
| Recognition versus assignment | A good system-role-kind name helps recognition; it does not assign a system or prove Work. |
| Relations versus a new kind | Substitution, incompatibility, qualification, and bundle relations among system-role kinds may be useful without admitting another local kind. |
| Status family versus status-name growth | Time windows, values, confidence, and presentation labels should not multiply status families. |
| Discoverability versus naming-object cascades | Cards, cells, rows, identifiers, and publications can help retrieval, but none is justified merely because the previous one exists. |

### F.14:4 - Core idea

Use this sequence before minting a durable name or any supporting naming object:

1. **Identify what the reader would name.** Start with the reader’s task. Distinguish a name for each of several values from a name for their governed relation or an independently admitted whole. For the latter, recover what makes the constituents one whole for this use. Trace the intended value to its exact kind and defining or constraining pattern. Separate genuinely different naming decisions. Ordinary wording can stay local.
2. **Set the naming scope.** State the proposed use and effective naming rules (`ReferenceScheme`). A request for a name already in use can be answered from its naming settlement. When the choice is yours, test whether cases the proposed expression groups together require the reader to distinguish values. An independently selected `BoundedModelUseStructure` matters here only if its organization changes the naming use.
3. **Select a sufficient treatment.** Try ordinary wording, an existing designation, an alias, a local expression, the subject pattern’s name or a current public row in the proposed uses. What will another author have to look up or explain again? What will someone have to maintain as a result? Try the names together in the same instruction and the same lookup. Trace each name through the local rules to the value and the grounds for that answer. Where possible, change what justifies one answer while leaving the other intact (§10.5). If the answers must coincide, check which rule establishes each and whether the wording gives access to both grounds. Use F.8 §4 to compare adequate choices over the expected repetitions and changes. Count any shared teaching or maintenance work once.
4. **What does the next object add?** Resolve the `SchemeSenseCell` when the exact sense matters, including both ends of an F.9 test. Give it a separate address where needed. For a durable name, reuse the applicable F.18 settlement or record a new one in a NameCard. Try the later citation before adding a term row (F.17 §6). To establish availability for an audience, check E.24.PUB.
5. **Use exact relations instead of fused names.** Bundles and incompatibilities among system-role kinds remain A.2.7 relations; assignment claims remain A.2.1.

   A review panel may have performed the review even when the author of an individual observation is unknown. Use A.13 and A.15.1 for the performance being named. If a naming use attributes that observation to a particular member under an assignment, establish the member's contribution and the F.6 link.

   Status families and windows remain F.10; qualifiers remain with their direct patterns.
6. **Treat cross-local wording as a relation question only when one is current.** Resolve the exact local senses first. Same spelling proves nothing; different local-sense projections only open F.9. Cite a Bridge only when its predicate obtains, then state the proposed use and reliance separately. A Bridge does not merge governed values or require a public row.

Give the lightest treatment that meets the need when the comparison establishes one. If one choice saves readers time and another reduces work for maintainers, identify who can settle that trade-off. Each choice depends on the subject and relations established under their own rules.

### F.14:5 - Minimal vocabulary

* **Anti-explosion control pass** — one bounded review of related candidate expressions before durable naming objects are added.
* **Candidate name family** — proposed expressions that appear to designate related values or relations.
* **Recovered governed value** — the exact typed value or relation the expression is trying to designate, under its direct pattern.
* **Naming use** — what the reader or practitioner proposes to do with the expression.
* **Light disposition** — no durable name, existing designation, alias, local expression, or existing row reuse.
* **System-role-kind relation expression** — an expression designating an exact A.2.7 substitution, incompatibility, qualification, or bundle relation rather than another local system-role kind.
* **Status-family expression** — an expression for a status family, value, window, confidence claim, or status-use relation defined under F.10 or a direct status pattern.
* **Blocked minting** — the explained decision to keep the candidate as local wording or reuse an existing designation rather than create a new durable name or naming object.

### F.14:6 - Optional anti-explosion record

Ordinary use needs no record: recover the value, choose the lightest sufficient disposition, and stop. Persist this C.2.1 description episteme only when several related candidates, a contested decision, or later replay makes the family-level reasoning useful.

```text
AntiExplosionControlRecord:
  CandidateNameFamily:
  ProposedNamingUse:
  EffectiveNamingReferenceScheme:
  CandidateExpressionRefs:
  RecoveredGovernedValueRefs:
  GovernedValueKindRefs:
  PatternContributionByClaimOrValue:
    - ClaimOrValueRef:
      PatternRef:
      Contribution: defines | constrains | tests
  ExistingDesignationOrAliasRefs:
  LocalSenseRefsOrCellRefs?:
  LocalSenseBasisRelationRefs?:
  ModelUseStructureRef?: only when an independently selected structure changes this use
  ExactSystemRoleKindRelationRefs?:
  AssignmentOrWorkRefs?:
  StatusFamilyOrWindowRefs?:
  QualifierOrDirectPatternRefs?:
  ActualBridgeRefs?:
  BlockedMinting:
  DurableNamingRefs?:
  RemainingLocalExpressions:
  ReopenTrigger:
```

The record describes the control result. It creates no governed value, naming decision occurrence, designation, local sense, Bridge, row, publication, evidence, system-role kind, status, assignment, or Work.

A field is omitted when its object is not independently current; filling the record is never a completeness goal.

### F.14:7 - Levers

#### F.14:7.1 - Recover kind before naming

| Candidate shape | Likely recovery | Direct pattern |
| --- | --- | --- |
| `ReviewerSystemRole`, `OperatorSystemRole` | exact local system-role kind or its separate `SystemRoleKindDescription` episteme | A.2, F.4, F.5, F.18 |
| `AliceAsReviewer` | ordinary wording for a candidate classification, system-role assignment, or precise performed-Work attribution | A.2 with C.3 for classification; A.2.1 for assignment; A.13 then independent A.15.1 for performer and Work; F.6 only for an expressly consumed precise assignment-bound attribution |
| `SeniorReviewer` | a proposed system-role-kind name that may hide a qualifier, assignment-state condition, capability, or assurance claim | A.2, A.2.2, A.2.5, B.3, F.18 |
| `RequestApproverSystemRole` | a system-role-kind bundle expression; a distinct kind only after independent admission | A.2.7 for the bundle; A.2 with C.3 for kind admission; F.8 for naming |
| `AtRisk`, `Grace`, `PreValidated` | status value, window, confidence, or presentation label | F.10 or direct status pattern |
| `EvidenceRole`, `RequirementRole`, `AccessRole` | first recover the exact claim: evidence reliance, an actual assurance claim, ambiguous description use, publication occurrence or form, or a need in the work, request, design proposal, clause, standard, source, access or policy use | A.10 for evidence reliance; B.3 only for an actual assurance claim; E.10.D2 only to recover description-use ambiguity; E.24.PUB for publication occurrence, form, or carrier; otherwise the pattern that directly defines, constrains, or tests the recovered claim, or `missing-governor` |
| same spelling under two local-sense bases | two designations or an exact F.9 relation question | F.18, F.9; F.17 cells for the test, a row only at its own threshold |

#### F.14:7.2 - Reuse before minting

Reuse only when the exact recovered value, kind, direct pattern, proposed use and admitted naming scope match. Before creating a card, cell, row, policy id or new U-kind candidate, ask which use ordinary wording or an existing designation would prevent, or which work a new name would save. Compare the burden of repeated explanation with that of introducing, learning and maintaining a name over [the same expected uses](13-f-8---mint-or-reuse-decision-for-a-name.md#f84---solution). Reuse available grounds for that decision.

Local-sense reuse does not imply sameness with another local sense; row reuse does not widen the row's admitted use.

#### F.14:7.3 - Use relations among system-role kinds before hybrid kinds

Start with the contributions the job needs together. Which can one holder supply, how many different holders are needed and when? For assignments to several kinds together, recover the bundle condition and allocation rule in A.2.7 §4.5. If several independent judgements by holders of the same kind are due, retain that number and the independence condition in the receiving rule. Listing the kind once loses that distinction. If one kind requires a separately established qualification, recover that relation. If they must stay apart, recover the exact A.2.7 incompatibility.

When checking actual assignments against one of these rules, identify their occurrences under A.2.1 and any applicable A.2.5 currentness condition. Use F.6 only when the receiving claim separately says that dated Work was performed under one of those assignments. When an assignment to one system-role kind may satisfy a condition written for another, use A.2.7:4.2 to establish in which direction and for which use that substitution holds. The relation expression assigns no system and does not become a new kind by name.

#### F.14:7.4 - Use a status window before multiplying status families

If the proposed name marks evaluation, active use, grace, archival state, confidence, or presentation, keep the status family and use F.10 windows, values, or direct status-use relations. A new status family needs a recovered governed difference, not another adjective.

#### F.14:7.5 - Keep qualifiers with the claims they qualify

Time, location, object type, seniority, permission, Method, capability, evidence, source, and publication are not system-role-kind or status identity by suffix. Try varying the condition for the same system or status target where that is possible. If it cannot vary there, compare what the applicable rules require of candidates on either side of the distinction. Trace which rule uses it and how it bears on membership, assignment, performance, status or another claim. Keep a qualifier with the claim it qualifies and use the pattern that defines, constrains, or tests that claim. Retain the qualifier in a durable name only when the already governed value and named use require that designation.

#### F.14:7.6 - Stop before a naming-object cascade

A candidate can justify one object without justifying all later objects. Durability alone requires no cell. A stable local sense may need a cell but no NameCard. An F.18 NameCard can record a durable settlement with the exact local meaning stated directly and no public row. A row may exist without a current publication occurrence. Publication availability creates neither row truth nor governed-value truth. Apply the next gate only when its own use is current.

### F.14:8 - Invariants

1. **Governed value first.** No durable naming object is added until the exact value or relation, kind, proposed use, and the pattern contribution that defines, constrains, or tests each needed claim are recoverable.
2. **Lightest sufficient disposition.** Prefer the dispositions `no durable name`, existing designation, alias, or local expression whenever one supports the expected uses within their limits without hiding a distinction and at no greater overall burden than the proposed alternative.
3. **No status roles.** Status, evidence, clause, source, publication, and access uses do not become system-role kinds by suffix.
4. **No assignment by name.** A designation, `SystemRoleKindDescription`, system-role-kind relation expression, card, cell, or row assigns no system and proves no Work.
5. **No hybrid kind by convenience.** Exact A.2.7 relations remain relations even if A.2 with C.3 independently admits a different local system-role kind.
6. **No capability or authority by label.** System-role-kind and status names prove no capability, skill, permission, assurance, evidence use, Method validity, or publication authority.
7. **Local senses do not globalize.** Same spelling and different local-sense projections establish neither governed-value identity nor an F.9 Bridge.
8. **Check the requirements for each object.** Keep expression, designation, alias, cell, NameCard, row, identifier, publication occurrence, form and carrier distinct. A term row can require a NameCard without every NameCard needing a row.
9. **Selected structure is conditional.** A `BoundedModelUseStructure` is cited only when its organization changes the naming use under consideration and never becomes a locality slot or naming identity field.
10. **Lineage is not ontology.** Historical spelling may be recorded as lineage without carrying its former fused commitments forward.

### F.14:9 - Reasoning primitives

```text
candidateExpression(e) and recoveredGovernedValue(e, v) and proposedUse(u)
  -> choose a naming disposition for <v,u>, not an ontology for string e.
```

```text
existingDesignationOrLocalExpression(v, u) is sufficient and no more burdensome over the intended uses
  -> keep it. Use F.8 for the comparison and resolve exact cells for any separate semantic test.
```

For a bundle involving `K1` and `K2`, take the set of kinds together with the rule for admitting assignments jointly (A.2.7 §4.5). Requiring one holder for both and requiring different holders give different rules for that same set. Neither arrangement by itself establishes a new `K1K2` system-role kind. Any such kind requires independent admission under A.2 with C.3.

```text
statusVariant(S, windowOrValue)
  -> keep status family S unless the pattern that defines the status claim establishes a different family.
```

```text
differentLocalSenseProjections(c1, c2)
  -> test F.9 when a named use needs a correspondence. Different projections alone leave the Bridge claim undecided.
```

The presence of a naming object establishes neither that its governed value exists nor that another naming object is required. Recover the value independently and test the receiving-use condition for the next object.

These are stopping and dispatch rules. They create no values or relation occurrences.

### F.14:10 - Worked cases

#### F.14:10.1 - Requester and approver

Candidate family: `RequesterSystemRole`, `ApproverSystemRole`, `RequestApproverSystemRole`, `SeniorApprover`.

Premise: the local practice has already admitted `RequesterSystemRole` and `ApproverSystemRole` as exact local system-role kinds under A.2 with C.3. If that independent basis is absent, the case returns two candidates whose kind status is unresolved; the spellings do not admit them.

Result after that premise:

* Reuse the two admitted kinds and keep separate `SystemRoleKindDescription` epistemes only when descriptions are needed.
* The two existing kinds alone give no grounds for a third. Use an A.2.7 bundle when the practice requires both assignments and specifies how holders may fill them. If the reader needs a name for a committee that decides requests jointly, identify that committee under its own rule. Its members’ two role-kind names can stay exactly as they are when the committee changes.
* If the same holder must not carry both assignments in the same change window, use the A.2.7 incompatibility relation. To check an actual pair against that rule, recover its assignments under A.2.1 and any applicable A.2.5 currentness condition. Use F.6 only if a separate claim says that dated Work was performed under one of them.
* `SeniorApprover` is not proof of independence or assurance. Recover the intended local system-role kind, exact assignment-state predicate or relation, capability, assurance, or policy claim before durable naming.

#### F.14:10.2 - Operators across shifts

Candidate family: `OperatorSystemRole`, `NightOperatorSystemRole`, `RemoteOperatorSystemRole`, `OnCallOperatorSystemRole`.

Premise: A.2 with C.3 has independently admitted `OperatorSystemRole` as an exact local system-role kind. Without that basis, `OperatorSystemRole` is still a candidate name and the case makes no kind claim.

Result after that premise:

* Reuse the admitted `OperatorSystemRole` kind.
* `night`, `remote`, and `on-call` are qualifiers in the proposed wording. Recover the claim each qualifies—for example, a schedule, location relation, `SystemRoleAssignmentStatePredicate`, WorkPlan, or policy condition—and use the pattern that defines, constrains, or tests that claim.
* A new system-role kind is blocked unless A.2 with C.3 independently recovers a distinct local kind through its `U.System` candidate domain, operative work-facing membership condition, useful member/non-member boundary, and continuity rule.

  Its criterion may use, for example, a capability, Work, or an assignment established separately, but assignment conditions, a Method, and Work implications may be irrelevant to classifying a particular System. A practice, source, suffix, or naming ReferenceScheme does not create the kind or its difference.

#### F.14:10.3 - SLO compliance labels

A service display proposes the labels `Compliant`, `AtRisk`, `Grace`, `Breached` and `Waived`. Ask what changes when a displayed value changes. Suppose the same operator keeps the same assignment while the display records whether a service has met its target or whether the customer granted a waiver.

Result:

* On those meanings the labels concern the service, its evaluation or a policy decision. To interpret one, identify the target and the rule under which that value applies.
* Use F.10 for the status family, value and window. For a waiver check who could grant it, what they actually waived and how the policy treats the measured shortfall (F.10 §4.5).
* Presentation labels may stay local or be named by the direct status pattern. They do not become a system-role kind, `SystemRoleKindDescription`, or relation structure among system-role kinds.

#### F.14:10.4 - Evidence and clauses in proposed role names

Candidate family: `EvidenceRole`, `RequirementRole`, `StandardRole`, `SourceRole`.

Result:

* No work-facing system-role kind is recovered from suffix alone.
* Route each recovered claim separately: bounded evidence reliance goes to A.10; an actual named assurance claim goes to B.3; description-use ambiguity goes to E.10.D2 for recovery only; and publication occurrence, form, or carrier goes to E.24.PUB. For `RequirementRole`, ask what the entry lets its reader conclude. In a register, “reply by Friday” could record a request, an accepted deadline or when the following operation needs the reply. Find out what depends on the date. Identify who, if anyone, proposed it, requested a reply by then or undertook to meet it. Use E.10:0.2b.1 and the direct pattern for the use, proposal, request, commitment, standard, source, access or policy in question. If none exists, return `missing-governor`.
* A durable name may be admitted for the recovered relation, but not as a local system-role kind.

#### F.14:10.5 - Same spelling across two local-sense bases

A plant team uses `Operator` for one local system-role kind. An access-control team uses `Operator` for one permission grouping. Recover both independently under their direct patterns; neither spelling nor organizational proximity makes them one value.

Where readers encounter both meanings, follow the instructions they will use before deciding to keep both names. For example, use the duty rule and shift list to find who should respond and the access policy and relevant assignments to find who may open the file. Even when the same agent qualifies for both, check that each instruction leads to its own rule. Try changing one assignment if the other rules permit. Keep both names in their local uses if they still make the required distinctions and cost no more over the combined uses, counting shared costs once (§4). Otherwise apply F.8 to the choices still open. If a cross-local naming use needs a semantic correspondence, resolve the two exact F.17 `SchemeSenseCell` endpoints and test the proposed F.9 relation. Cite a Bridge only when its predicate obtains, then state the use direction, rule, tolerated loss, polarity, and reliance separately.

A Bridge, NameCard, cell, or row imports no access permission as `U.SystemRoleAssignment`, capability, authority, or performed Work. Publish an F.17 row only when the public or durable reuse threshold independently holds.

#### F.14:10.6 - Ordinary composite role-like phrases

A project says: "Vasya is an engineer, he works on musical robots, and he is also a musician who teaches robots to play music."

Result:

* Ordinary prose may remain `engineer and musician` when the reader needs only an informal identification by occupation. If the reader needs to know who teaches the robots, retain that action and its performer. Create no Tech kind merely to explain the phrase, and do not require a `SystemRole` suffix in ordinary prose.
* If the sentence supports a load-bearing FPF claim, apply E.10.ROLE and recover only the supported branch: for example, a local system-role kind and classification, an assignment occurrence, a capability, a participation or contribution relation, a Method or Work claim, or a finding that no pattern yet defines the needed claim. Do not infer two kinds from the two nouns.
* Any claim about an engineering or music-teaching Method, robot-training Work, or performed music Work stays under its direct pattern and remains separate from the ordinary phrase. Such a claim does not by itself justify a system-role-kind name.
* A durable qualified system-role-kind name becomes a candidate only after A.2 with C.3 independently admits that exact local kind through its candidate domain, operative work-facing membership condition, member/non-member boundary, and continuity rule.

  Differences in, for example, assignment conditions, capability expectations, incompatibilities, or Method or Work implications matter only when the `KindSignature` or named use draws on them. A readable suffix does not perform that admission.

### F.14:11 - Anti-patterns and repairs

| ID | Anti-pattern | Symptom | Repair |
| --- | --- | --- | --- |
| AP-1 | Hybrid-system-role minting | `RequestApproverSystemRole` becomes one kind. | Use exact A.2.7 relations; admit a new kind only under A.2 with C.3 and later naming gates. |
| AP-2 | Modifier-as-system-role | Every circumstance yields `NightOperatorSystemRole` or `RemoteOperatorSystemRole`. | Recover schedule, location, state, plan, or policy qualifier. |
| AP-3 | Status or evidence role | `ReadyReviewerSystemRole` or `EvidenceRole` becomes a system-role family. | Use F.10 for the recovered status claim. Route bounded evidence reliance to A.10, an actual assurance claim to B.3, description-use ambiguity to E.10.D2 for recovery only, and publication occurrence, form, or carrier to E.24.PUB. Route every other recovered request, clause, standard, source, access, or policy claim to its direct pattern, or return `missing-governor`. |
| AP-4 | Prestige bypass | `SeniorReviewer` substitutes for assurance or separation. | Recover the relevant capability, state, assurance, policy or assignment checks. Keep the existing kind unless a distinct membership rule is independently established (§10.2). |
| AP-5 | Row duplication | Another row is added for an already admitted name and use. | Reuse the exact row within its admitted use; retain old wording as lineage when useful. |
| AP-6 | Assignment hidden in a name | `AliceReviewerSystemRole` looks like a kind but encodes one assigned system. | Use A.2.1 to recover the exact assignment occurrence. Use F.6 only when a separate claim attributes dated Work to that assignment; keep the local system-role kind separate. |
| AP-7 | Method hidden in a system-role name | `PressureTestReviewerSystemRole` fuses a Method and a kind. | Keep the Method and system-role kind under their direct patterns; name either only after recovery. |
| AP-8 | Presentation as status family | Red, amber, or green becomes status ontology. | Recover the exact status criterion and keep display form separate. |
| AP-9 | Naming-object cascade | A word automatically gets a cell, card, row, id, and publication. | Apply each gate separately and stop at the lightest useful disposition. |
| AP-10 | Spelling-based cross-local identity | Same label merges values or automatically creates a Bridge. | Resolve exact local senses; test F.9 only for a named use and keep governed values distinct. |

### F.14:12 - Conformance checklist

| Check | Question |
| --- | --- |
| CC-F14-01 | Does the naming decision concern the value or relation the reader needs to distinguish, including an independently established whole when that is the subject? Is each retained candidate grounded for that use or left local? |
| CC-F14-02 | What unmet need or saving over the expected uses justifies the proposed naming object? Does it meet the conditions for that kind of object? |
| CC-F14-03 | Are the system-role-kind designation, local kind, `SystemRoleKindDescription`, exact relation among kinds, assignment, capability, Method, and performed Work distinct? |
| CC-F14-04 | Are status family, value, window, use relation, evidence, and presentation distinct? |
| CC-F14-05 | Are effective naming ReferenceScheme and exact local-sense basis used instead of a generic context slot? |
| CC-F14-06 | Is a selected model-use structure absent unless its organization changes this naming use? |
| CC-F14-07 | Does any cited F.9 Bridge obtain between exact cells, with proposed use and reliance separate? |
| CC-F14-08 | Are NameCard, cell, row, id, publication occurrence, form, and carrier independently justified and mutually distinct? |
| CC-F14-09 | Does every stronger ontology, relation, system-role kind, status, Work, evidence, authority, or publication claim require its direct pattern? |
| CC-F14-10 | Are lineage spellings retained without carrying fused ontology or widening admitted use? |

### F.14:13 - Regression checks

Recheck the affected choices if the audience, workload, shared costs or possible confusion changes. Reopen only the affected naming use when candidate expressions grow faster than recovered values, when a name starts carrying assignment, capability, method, Work, evidence, status, source, publication, equivalence, or authority, when a row is reused beyond its admitted use, when local wording is silently globalized, or when one naming object begins to imply the next. A changed spelling alone does not require a new governed value or full family replay.

### F.14:14 - Relations

* **A.2, A.2.1, A.2.5, and A.2.7** define or constrain system-role kinds, assignments, assignment-state predicates and direct state relations, and relations among system-role kinds.

  For a dated performance, **A.13** identifies the performer at the scale claimed and **A.15.1** admits the actual occurrence. **F.6** supplies the link to an assignment when that attribution matters. A fused name establishes none of these facts.
* Supply the sufficiency judgement to **F.8** for one expression.
* **F.9** defines only an actual relation between exact local senses. Shared spelling and cell presence establish none.
* **F.17** defines the public term-row form and its entry threshold; **F.18** defines the durable naming-settlement NameCard form; neither defines the governed value.
* Use **C.2.1** to identify every persisted NameCard, row, or control-record episteme and its `EpistemeEditionRelation`; use **E.24.PUB** to state row publication occurrence, particular expression, any selected reusable form and its conformance, and actual carrier bearing.
* Use **F.10, A.10, B.3, E.10.D2, and the direct policy, access, and source patterns** for the corresponding status, evidence, assurance, description, policy, access, and source claims that often arrive with role-like suffixes.

### F.14:15 - SoTA-Echoing

F.14 does not import access-control, terminology, credential, or modeling-language taxonomies as FPF ontology. It uses the sources below only where they change the anti-explosion rule.

| Anti-explosion question | Exact source and source-use status | Adoption or rejection in F.14 | Currentness and reopen condition |
|---|---|---|---|
| Why is a system-role-kind label insufficient for authorization? | Rose et al., NIST [SP 800-207, *Zero Trust Architecture*](https://doi.org/10.6028/NIST.SP.800-207) (2020), is a **current security-architecture reference** that separates a subject's access to a resource, policy decision, policy administration, and policy enforcement. | **Adapt the separation.** Keep the kind name, assigned System, request, requested resource and action, policy decision, permission, and Work distinct. Reject authorization, capability, or trust inferred from a system-role-kind label. | Reopen when NIST replaces SP 800-207 or a stronger authorization architecture changes the separation among subject, policy, decision, and enforcement used by this rule. |
| Why should role-like convenience names not replace an explicit policy relation? | Cutler et al., [*Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization*](https://arxiv.org/abs/2403.04651) (OOPSLA 2024 extended version), is a **current primary policy-language source** separating principal, action, resource, context, policy, and authorization decision while supporting role-, attribute-, and relation-based policies. | **Adapt only the explicit-policy lesson.** Recover the direct policy relation and its participants instead of minting a hybrid system-role kind. Reject importing Cedar entities, schema, or evaluator as FPF ontology. | Reopen if current policy-language practice shows that the explicit boundary between participants and policy no longer prevents the name explosion addressed here. |
| Why must a governed value be recovered before a durable designation or family is minted? | [ISO 704:2022](https://www.iso.org/standard/79077.html) is a **current terminology standard** connecting objects, concepts, definitions, and designations. | **Adopt.** Recover the value and use first; then choose no durable name, an existing designation, a local expression, a NameCard, or a public row only at its own trigger. Reject shared spelling as value identity or semantic equivalence. | Reopen when ISO 704 or F.17 and F.18 change the distinction between a value and its designation or the publication threshold used here. |
| Why are credential presentation, status, and relying use different from the governed value? | W3C [Verifiable Credentials Data Model v2.0](https://www.w3.org/TR/vc-data-model-2.0/) (2025) is a **current W3C Recommendation** separating issuer, subject, holder, verifier, credential, presentation, and credential status, and leaving authorization decisions outside the data model. | **Adapt.** Keep status, evidence, credential, view, verifier action, and relying decision distinct. Reject a suffix, badge, credential view, or dashboard row as a system-role kind, assignment, permission, assurance, or decision. | Reopen when the VC Recommendation or its status family changes the boundaries among presentation, status, and relying use applied in the worked cases. |


### F.14:16 - Didactic distillation

When names multiply, recover the exact values and the proposed use. Compare the work of explaining, learning and maintaining the alternatives over the same uses. Keep adequate ordinary wording or an existing designation when it costs no more overall. Keep relations among system-role kinds, status windows, capability, Method, Work, evidence, source, policy and publication under their direct patterns. Create a cell, NameCard, row, identifier or publication only for the named use that needs it.

### F.14:End
