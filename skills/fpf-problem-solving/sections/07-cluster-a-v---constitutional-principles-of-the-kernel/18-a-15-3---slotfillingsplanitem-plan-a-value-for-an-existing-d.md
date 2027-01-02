## A.15.3 - `SlotFillingsPlanItem`: Plan a Value for an Existing Declaration Member

> **Tech-name:** `SlotFillingsPlanItem`
> **Plain-name:** planned-filling plan item
> **Short code:** `SFPI`
> **Type:** WorkPlanning pattern
> **Status:** Stable
> **Normativity:** Normative unless explicitly marked informative

> **Builds on:** `C.2.1` episteme identity, `A.15.2 U.WorkPlan`, `A.6.5` relation-declaration SlotSpec discipline, `A.6.1` operation declarations, and the pattern that defines any other target member
> **Used by:** planners who need to record a future participant, operation argument, expected result or other value for a declared member


**At a glance.** Which participant, argument or expected result did the plan specify? What did it leave open? For ordinary planning use [A.15.2 §4.2](17-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a15242---planitem-content). If the plan specifies a value for an existing declaration member, such as the instrument argument of a measurement operation, use `SlotFillingsPlanItem`. Identify the member, record what you fixed in advance and say how to settle any remaining choice ([§4.2](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15342---state-one-planned-filling-row)). When you need to know what happened, compare the plan with independent evidence of use ([§4.5](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan)). A field name, compatible type, Method phrase, form position or plan label alone establishes neither a declaration nor use.

**Use this when.** Use this pattern only when the choice points to a member already defined in a `RelationSignature`, an A.6.1 `OperationDeclaration`, or another declaration whose own pattern states both the member's meaning and the rule for its later actual use. If the plan merely says *use this method*, *reserve this resource*, or *meet this threshold* without reusing such a member, keep ordinary A.15.2 plan content.

**First useful object.** One `PlanItem` inside an identified `U.WorkPlan` with at least one row that names the intended future use, declaration episteme, declaration-local member, planned value or designation, and the conditions under which that choice applies. The row follows the member's designation rule and semantic cardinality; it does not redefine either.

**Working use order.**

1. Identify the `U.WorkPlan` episteme and the future performance being planned. Keep the WorkPlan's already identified present EntityOfConcern unchanged.
2. Open the declaration that will be used later and choose one member it defines. Verify that the declaration's own pattern states both what that member means and what must hold for actual use.
3. Record the declaration episteme, its local member designator, and the planned value or designation. Do not substitute a description, record, form field, or matching label.
4. Apply the member's ValueKind, designation rule, and semantic cardinality. Check rows for the same use together. Resolve conflicts before relying on the choice. For alternatives, identify what determines the selection and when. At each earlier decision, work out which action the selector can justify across all cases still alike to them. Establish the particular condition then if the rule requires it (§4.2). Pin editions where they matter. State prohibitions, exclusions, and completeness as separate plan claims; omission is not prohibition.
5. When a later question requires comparison, establish each claimed relation participant or operation binding independently. Identify a dated Work under A.15.1 only when that occurrence claim is needed. Compare actual with planned under the applicable policy, preserving the plan as the baseline.

**Ordinary use.** For a single choice one row may suffice. Give the declaration episteme, member designator, planned value or designation and any condition on its use. The declaration's own pattern must already define the member and its later actual-use rule.

**When a later decision depends on the choice.** Cite the exact rule and reference when coordination, replay, audit or readiness depends on them. Recover the member’s cardinality and required reference kind from its declaration. Include the conditions for choosing among alternatives, the relevant edition pins and the later comparison policy where they affect the decision.

**Stop condition.** Finish with one of these results.

1. The effective rows resolve to existing declaration members. Together they meet the ValueKind, designation, cardinality and condition rules for the use.
2. No reusable member is needed, so the choice stays ordinary A.15.2 plan content.
3. Typed reuse is needed but the member, its meaning, its actual-use rule, or the pattern that defines them is missing; return `missing-governor` for that planned use.
4. Required planning information is missing or unresolved; name what must be recovered (§12b). Reject or revise an incompatible choice.

Do not invent a SlotSpec, wrapper declaration, generic field, or actual-use relation here.

**What goes wrong if missed.** A plan silently turns method prose or a schema field into a slot, treats type compatibility as planned or actual participation, treats omission or an empty filler as a prohibition, or later edits the baseline to match what happened.

**What this buys.** You can tell what the plan settled, what remained open and, given evidence of actual use, where it differed from the plan.

**Not this pattern when.** Use the declaration predicate and ClaimGraph located through `A.6.5`, `A.6.1`, or another declared-member source when defining the member; use A.15.2 for ordinary intended work without a planned filling; use A.15.1 for dated work; and use the applicable predicates for actual relation participation, operation bindings, methods, evidence, assurance, gates, acceptance, results, publication, or representation.

### A.15.3:1 - Context

A WorkPlan may need more precision than *use this Method* or *perform this task*. An inspection team may propose `Robot_8_Ref` for `HolderSystemSlot` in `InspectionRobotSystemRoleAssignmentSignature`; §5.1 shows the declaration needed for that typed choice. A team planning a recognition test may choose `Pump_37_Ref` for the declared `candidate` argument.

The declaration already states the participant, argument, or result meaning. The WorkPlan states the intention. A.15.3 joins them only as plan content.

### A.15.3:2 - Problem

The following five failures motivate this boundary:

1. **Generic slot creation.** Any description field named input, output, role, result, or parameter is treated as a SlotSpec.
2. **Declaration-family collapse.** RelationSignature SlotSpecs and operation arguments or results are placed in one undifferentiated slot schema.
3. **Plan-as-actual inference.** A planned value is treated as a participant in an obtaining relation or an actual operation binding.
4. **Description-as-declaration inference.** A `U.MethodDescription` that mentions an input or effect is treated as if it declared a reusable participant locus.
5. **Baseline rewrite.** Performed values are copied back into the plan, erasing substitution and variance.

### A.15.3:3 - Forces

| Force | Demand |
| --- | --- |
| Planning usefulness | Preserve the value or designation intended for later work. |
| Declaration locality | Read each member only inside the cited declaration episteme and the pattern that defines it. |
| Family separation | Keep RelationSignature participants distinct from A.6.1 operation arguments and results. |
| Intention versus actuality | Permit useful planned claims without asserting work or participation. |
| Replay versus burden | Pin only the editions and conditions that can change a later planning or comparison decision. |

### A.15.3:4 - Solution

#### A.15.3:4.0 - Planned-filling content and its identity

`SlotFillingsPlanItem` is a content form inside one `U.WorkPlan` ClaimGraph. Its item and row designators have meaning only within that WorkPlan episteme.

C.2.1 and A.15.2 identify the WorkPlan episteme. Changing an identity-bearing row creates different WorkPlan claim content and therefore another WorkPlan episteme. The two are historical editions only if an `EpistemeEditionRelation` predicate obtains between them; a shared file, label, carrier, or revision order does not supply that continuity. A reference may point to the WorkPlan and this content component, but it gives the PlanItem no separate identity or edition rule.

In a **planned-filling claim** for this intended performance and under these conditions, name the planned participant or input, or state which result you expect the operation to return. A.15.2 and A.15.3 state that intention. The member's own pattern still defines what the participant, argument, or result means and what must hold for its later actual use.

A **planned filling** states the intended designation. Establish later relation participation or an operation binding under the selected member's actual-use predicate. A later claim that the plan was fulfilled, missed, or changed belongs to A.15.2, A.6.RCD, or the applicable comparison pattern.

A planned-filling row states a positive intention. To prohibit or exclude a value, require its absence, or claim the list is complete, write a separate constraint or negative plan claim with its own applicability and polarity rule. Omission, an empty filler, and a negated reference do not express those claims.

#### A.15.3:4.1 - Use only members that a declaration already defines

Each row points to one member in one declaration episteme selected for the intended future use. Start with what the plan must settle for the later work. Locate the relation that would have to hold or the operation that would use or return the value. Match the intended part of that claim to the participant, argument or result by what it contributes. For any proposed member, open the declaration and check what its pattern counts as actual use.

| Planned choice | Existing declaration member | What remains defined elsewhere |
| --- | --- | --- |
| participant in a future direct-relation claim | one `SlotSpec` in one `RelationSignature` episteme | the relation pattern defines participant meaning and the obtaining predicate; A.6.5 defines the local `SlotKind`, `ValueKind`, and `refMode`; A.15.3 records only the planned designation |
| argument in a future operation application | one `ArgumentDeclaration` in one A.6.1 `OperationDeclaration` | A.6.1 and the cited mechanism define the argument meaning, ValueKind, designation rule, binding predicate, and cardinality; A.15.3 records only the planned value |
| expected result of a future operation application | one `ResultDeclaration` in one A.6.1 `OperationDeclaration` | A.6.1 and the cited mechanism define result meaning and the result-binding predicate; an expected value is not a returned value |
| another declared future use | one declaration member whose own pattern defines both the member meaning and its actual-use predicate | cite that pattern and declaration; if either definition is absent, return `missing-governor` instead of inventing a target |

A `U.MethodDescription` is not a target merely because it mentions inputs, effects, parameters, bounds, or acceptance conditions. A table or form exposes an A.6.5 SlotSpec only when a cited `RelationSignature` contains that SlotSpec. Operation arguments and results stay in A.6.1 declarations; planning them does not turn them into A.6.5 SlotSpecs.

One item may contain several rows when they serve the same intended performance, baseline policy, and rule for revising the plan. Each row still resolves to its own declared member. Split the item if any of those three differs. The WorkPlan's present EntityOfConcern remains its C.2.1 identity discriminator; a merely possible future performance does not replace it.

#### A.15.3:4.2 - State one planned-filling row

A conforming item contains or resolves these values:

```text
SlotFillingsPlanItem:
  planItemDesignator
  workPlanRef
  intendedPerformanceDesignator
  plannedFillingRows:
    - rowDesignator
      targetDeclarationRef
      targetOperationDesignator?
      targetMemberDesignator
      targetMemberFamily:
        RelationSignatureSlotSpec |
        OperationArgumentDeclaration |
        OperationResultDeclaration |
        OtherDeclaredMember
      memberDefinitionPattern
      plannedValueOrDesignation
      planningConditions?
      declarationEditionPin?
      plannedValueEditionPin?
  baselinePolicyRef?
  laterComparisonPolicyRef?
```

`targetMemberFamily` names the family in an open local vocabulary. It defines no public kind. For an operation argument or result, supply `targetOperationDesignator` to locate the member in the mechanism episteme. Omit it for relation SlotSpecs. Read the member and its actual-use predicate from the cited declaration and the pattern named in `memberDefinitionPattern`.

Read the designation rule from the selected member instead of copying it into the plan. An A.6.5 member uses its `refMode`; an A.6.1 member uses its `bindingDesignationRule`. A ByRef value must use the concrete reference kind required there and resolve to the declared ValueKind. A generic `Ref`, `SpecRef`, stored token, or merely compatible value does not pass.

Use the selected member's semantic cardinality. For a single-valued member, conditions and a resolution rule must make at most one planned value effective for one intended use. A required choice also needs a value when due. Work back to each earlier commitment. For every situation still possible on the information the selector can obtain together by then, find which commitments let the selector finish under the rule. Keep a commitment only if it works throughout that group and leaves each promised later choice available from the same preparation. A rule that requires identifying the applicable row calls for that further distinction. A rule requiring only the same value in every case can sometimes be applied by cases without it (§4.5). Row order alone supplies neither priority nor exclusivity. A multivalued member keeps the declaration's set, sequence, multiset, repetition, and ordering semantics. If the declaration and cited policy do not decide the needed cardinality, return `missing-governor` for the member cardinality or selection policy.

Omitting a row leaves that planned filling unstated by this item. It does not say the value or later participant is absent. Prohibition, exclusion, required absence, and closed-world completeness remain separate plan claims with their own applicability and polarity rules.

`intendedPerformanceDesignator` names the future use being planned. The enclosing WorkPlan keeps its already identified present EntityOfConcern under C.2.1 and A.15.2.

**Could I use a different value under the same plan?** Start with the alternatives and constraints in the [WorkPlan](17-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a15244---plan-mereology-composition-of-plans--composition-of-methods-or-work-occurrences). Follow the selection rule up to the point when the value is due. For a proposed substitution, hold the plan fixed. Try the substitute with the other choices still available under the plan. Establish who can choose it, by when and under which rule. Work back from its use. When could we secure each prerequisite? Can we still arrange them together under the commitments already made? If both robots qualify but one needed a booking yesterday for use today, permission to choose today can leave only one available. If the rule already determines the value, uncertainty about the facts gives no discretion. For the alternatives that must remain open, [derive the entry conditions](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) if necessary. [Apply the criterion to the particular plan item](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15541---one-work-entry-readiness-claim) to find out which substitutions meet it ([§5.1](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15351---planned-holder-designation-against-one-direct-system-role-assignment-species)).

Use `planningConditions` only for conditions that can change whether the row applies or which value is selected. If the choice depends on readiness, state that condition. Where the plan or the terms require a particular condition to be established, specify how and when to establish it under its own rule. Where only the value is needed, show how to select it even if the applicable row remains uncertain. Cite the independently established results when relying on them to make or explain the choice.

When a baseline or comparison policy selects a planned value or judges a match, identify its kind, defining pattern, applicable episteme, conditions and reference scheme. A generic `PolicyRef` or shared label supplies no policy. Pin a declaration or value when another resolution could change the planned meaning, and make the reference and pin agree. Such a pin identifies the selected episteme; it asserts historical continuity only when the C.2.1 `EpistemeEditionRelation` is separately established.

#### A.15.3:4.3 - Plan a future relation participant

For a RelationSignature row:

1. open the relation pattern and its obtaining predicate;
2. choose the `RelationSignature` episteme the plan will use;
3. choose its declaration-local SlotSpec and `SlotKind`;
4. check the planned designation against the SlotSpec's `ValueKind` and `refMode`;
5. apply the declaration's semantic cardinality and participant constraints; and
6. record the row as a positive intended designation.

The row does not fill the SlotSpec. The SlotSpec remains reusable declaration content. The planned designation does not become the actual participant, and the direct relation does not obtain until its direct predicate is satisfied for independently identified participants.

#### A.15.3:4.4 - Plan a future operation argument or result

Open the cited A.6.1 mechanism episteme, choose its `operationDesignator`, then choose the `argumentDesignator` or `resultDesignator`. Apply that declaration's ValueKind, `bindingDesignationRule`, binding predicate, semantic cardinality, and the plan's stated conditions.

The row plans a value; it is not an application or binding. An actual argument binding needs an identified application whose argument-binding predicate holds. An actual result binding additionally needs that application to return the value under the declared result meaning. Type compatibility, an expected result, a method phrase, a ticket value, or a matching token establishes neither binding.

#### A.15.3:4.5 - Compare later use without changing the plan

Which planned choice applied to this use? Recover the rule then in force. Check each row’s conditions for the time and on the evidence it specifies. Set inapplicable rows aside and look for an applicable alternative. When a choice remained open, what settled it and when? To attribute it, [recover what the chooser could vary](../06-cluster-a-iv-a---signature-stack-boundary-discipline/14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a61451---did-the-selector-consider-the-missing-candidate) and what they did. If an unresolved condition matters, recover the missing fact or rule (§12b).

**Which conditions can I leave out of a plan extract?** With the retained information fixed, vary the omitted conditions together over their permitted combinations. A change in one alone may be impossible. Which rows apply? Could the effective planned value or the judgement on the same actual use change? To explain the selection, also check whether the alternatives, the chooser or the point of decision could differ. [The same match can conceal a different choice](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15351---planned-holder-designation-against-one-direct-system-role-assignment-species).

For each difference that matters, identify what would reveal it. [Check which facts you can obtain together in time](../11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use) for that use. Restore enough information to settle the question across the remaining possibilities, or state what the extract leaves open. What suffices to apply the plan may leave a later inquiry unanswered ([§5.2](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15352---planned-argument-and-expected-result-against-a61)).

Establish actual participation under the relation’s predicate or the operation binding under [A.6.1 §4.5](../06-cluster-a-iv-a---signature-stack-boundary-discipline/14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6145---bind-one-actual-operation-application). What event does the record describe? Distinguish supplying an input, using it in the declared position and returning a result. An operation can be cancelled before it uses the input.

**Can I recover an argument from the result?** Check what produced the record. Trace it to a completed return from the operation, looking for any default, cached result or later edit. Check which different returns the display could represent. For example, a displayed tie could be the interface’s way of reporting that it cannot rank the alternatives. Check how the operation and the display distinguish that case from equal scores (§5.4). If there might have been no such application, keep that possibility open. For each possible application, use its declaration to find the bindings consistent with the return and the other facts. Include departures from the plan and, for an optional argument, possible absence.

If nothing fits, resolve the discrepancy. You can recover the value if every remaining possibility requires that argument with the same value. Other inputs and even the identity of the invocation may still be unknown. Where the possibilities differ on this argument, seek evidence of how it was used ([§5.4](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15354---edition-sensitive-selector-or-archive-planning)). To attribute a binding to one particular application, identify that application.

Admit A.15.1 Work independently when the comparison needs that dated occurrence. For fulfilment of a plan item, apply [A.15.2 §4.5](17-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a15245---how-workplan-meets-work).

If the team must state whether actual use matched the plan, name the comparison policy and the independently established actual facts. A one-off comparison may use A.6.RCD disposition 2 for a local compound assertion. Repeated parameterized comparisons may use disposition 3: keep a compound law subject-bounded when every reuse concerns one subject, or identify a reusable predicate-definition episteme when the rule is used across subjects. Do not admit a comparison relation kind unless a named receiving use needs distinct comparison occurrences as such; then name that use and follow relation-kind admission. None of these comparisons changes the WorkPlan or creates a universal planned-to-actual relation.

An unplanned participant is still an actual participant when the relation's obtaining predicate holds for the complete participant set. To say that a planned value was missing, excluded, or substituted, apply the comparison policy's closure or negative criterion to the case facts. Return `missing-information` when facts required to decide the comparison are unavailable; return `missing-governor` when the required comparison predicate or policy rule is absent.

#### A.15.3:4.6 - Preserve revisions and replay

Pin the declaration episteme or edition-bearing planned value only when another resolution could change the planned meaning. A mutable name, a publication view or an untyped policy label alone cannot identify that edition. When the plan leaves a value to be selected later, what must a repeat preserve ([§5.4](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15354---edition-sensitive-selector-or-archive-planning))?

* To reuse the same value, keep what identifies it and a way to obtain it when needed.
* To select again by the same rule, preserve the rule and apply it to the facts it calls for on the new occasion. The answer may change.
* To justify the earlier choice, recover the rule and the facts that governed selection then. Check what the chooser could know and do at that point.

If only the result must match, trace how the choice could affect what you compare. Locate the first operation where the alternatives could change the result. Try fixing that input or using the same implementation there in both runs (§11, Go rebuild). Check which differences the rule still permits. Two implementations can sort by the same key yet put records with equal keys in different orders. Show why every variation you intend to allow preserves the required result, or narrow the claim. An explicit requirement to use a particular value still stands. For a claim about what happened, establish actual use under [§4.5](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan).

When a newer declaration becomes available, establish which declaration the planned use selects and whether that selection remains admissible. Retain an unchanged earlier selection while it remains admissible. A different outcome of an unchanged rule can still fulfil the original intention. Revise the WorkPlan claim content when the intended member, planned value, conditions, selection rule or selected declaration reference changes, including a change required by the governing rule. If the necessary rule or selection is unresolved, identify that gap before claiming the row is usable. An identity-bearing change creates another WorkPlan episteme; assert historical continuity only when `EpistemeEditionRelation` obtains. Preserve the earlier WorkPlan reference already cited by work or another actual use, and state substitution or variance separately. A carrier or representation change alone does not reidentify the plan while the C.2.1 discriminators stay fixed.

When presenting selected WorkPlan content, keep it traceable to the plan under the applicable publication rules. A new planned row, default, condition or baseline rule belongs in a revised WorkPlan under §4.0; it cannot acquire authority merely from that presentation.

### A.15.3:5 - Archetypal Grounding

These constructed cases supply illustrative planning facts; they do not report observed executions.

#### A.15.3:5.1 - Planned holder designation against one direct system-role-assignment species

An inspection team plans a future assignment of `Robot_8`. It proposes `InspectionRobotSystemRoleAssignment` as the species and `Robot_8_Ref` as the intended holder; `Robot_8_Ref : U.EntityRef` resolves to admitted `Robot_8 : U.System`. The proposed `InspectionRobotSystemRoleAssignmentSignature` names `HolderSystemSlot`, `InspectionRobotSystemRoleKindDomain` as the domain of its local assigned-kind slot, and `InspectionRobotSystemRole` as the required value. The enclosing A.15.2 WorkPlan separately states `InspectionRobotSystemRole` as the intended local system-role-kind condition.

**Planning result:** these inputs preserve the intended holder choice, but supply no resolving species declaration with its specific assignment predicate. A.2.1 states what each species must declare and the common occurrence-identity discipline; A.6.5 governs its declaration-local SlotKinds, ValueKinds and reference modes. Return `missing-governor` for the typed holder row until the domain declaration supplies the participant meanings, predicate, applicability and occurrence rule. The team can retain the intended holder as ordinary A.15.2 plan content.

With that declaration available, the typed row points to its `HolderSystemSlot` and records the planned holder designation under §4.3. A later affirmative assignment assertion requires the direct species predicate to hold for its complete real participant set and its occurrence law to be satisfied. Preserve the planned holder choice as the baseline when that predicate fails under a stated negative criterion or its satisfaction remains unresolved.

**Could the team have chosen another robot (§4.2)?** Suppose the assignment requires one holder. The first plan expressly requires `Robot_8` and rules out substitution. The second lets the team choose between `Robot_7` and `Robot_8` just before inspection. It requires one choice, with a row for each robot effective only if selected. Suppose both qualify, the team names `Robot_8` and the assignment is independently confirmed. The match is the same. If `Robot_8` becomes unavailable before selection, only the second plan allows `Robot_7` without revision. Can the inspection start with `Robot_7`? [Check that robot against the entry conditions for this inspection](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15541---one-work-entry-readiness-claim). Check permission to start separately.

**What if the declaration is missing?** On the [maintenance form in A.6.5 §5.2](../06-cluster-a-iv-a---signature-stack-boundary-discipline/32-a-6-5---relation-declaration-slot-discipline---slotkind-valu.md#a6552---hypothetical-physical-assembly-boundary), both the installed bearing B and the spare C fit the field. The connections to pump P establish `ComponentOf(B,P)` under [A.14 §6](14-a-14---mereology-components-portions-aspects-phases.md#a146---choosing-a-relation-decision-table). We can plan to install C in P under A.15.2. Typed planning would require a `RelationSignature` with the proposed `PartHolonSlot` and `WholeHolonSlot` and a relation pattern defining their meanings, predicate, applicability and occurrence identity. The form supplies none. With only these materials, return `missing-governor` for those rows. [Counting installation episodes](../06-cluster-a-iv-a---signature-stack-boundary-discipline/12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel52---hypothetical-installed-part-boundary) requires the plant’s own rule.

#### A.15.3:5.2 - Planned argument and expected result against A.6.1

A team intends to test Pump #37. **Only the expected result is conditional.** The team expects `true` if the criterion, construction facts, reidentification rule, interpretation basis and required fastening fact are available at evaluation and establish satisfaction. `Pump37-Classification-Plan-E1_Ref` identifies the WorkPlan, `HolonRecognitionMechanism-E1_Ref` the A.6.1:5.7 mechanism episteme and `Pump37-ExpectedTrue-Conditions-E1_Ref` the separate conditions.

The WorkPlan concerns Pump #37, already identified as a `U.Entity`. Under `PumpMaintenanceEvaluationScheme-E1` the team plans `HolonRecognitionEvaluation@FPF` for 10:00–10:15 UTC on 2026-07-21 with intended performer `RecognitionEvaluator_A`. The later application has its own grounds.

The WorkPlan carries this copyable planning content:

```text
SlotFillingsPlanItem:
  planItemDesignator: pump37-recognition-baseline
  workPlanRef: Pump37-Classification-Plan-E1_Ref

  intendedPerformanceDesignator: planned-pump37-recognition-use-01
  plannedFillingRows:
    - rowDesignator: candidate-pump37
      targetDeclarationRef: HolonRecognitionMechanism-E1_Ref
      targetOperationDesignator: recognizeAdmittedHolonCandidate
      targetMemberDesignator: candidate
      targetMemberFamily: OperationArgumentDeclaration
      memberDefinitionPattern: A.6.1
      plannedValueOrDesignation: Pump_37_Ref
      declarationEditionPin: HolonRecognitionMechanism-E1
    - rowDesignator: expected-recognition-true
      targetDeclarationRef: HolonRecognitionMechanism-E1_Ref
      targetOperationDesignator: recognizeAdmittedHolonCandidate
      targetMemberDesignator: recognitionJudgment
      targetMemberFamily: OperationResultDeclaration
      memberDefinitionPattern: A.6.1
      plannedValueOrDesignation: true
      planningConditions: Pump37-ExpectedTrue-Conditions-E1_Ref
      declarationEditionPin: HolonRecognitionMechanism-E1
```

In that operation declaration, `candidate` accepts exactly one `U.Entity` through a `U.EntityRef`; `recognitionJudgment` returns exactly one carried-by-value member of `RecognitionJudgmentValue = {true, false, unknown}`. The rows cite those rules instead of redeclaring them.

Later, `Pump37RecognitionApplication-2026-07-21T100000Z` binds Pump #37 as `candidate`. The required fastening fact is unavailable during evaluation, so the application returns `unknown` (A.6.1:5.7). The argument matches because plan and binding designate the same entity, Pump #37. The expectation does not apply. Record the two bindings and the failed condition separately from the plan (A.6.RCD disposition 2).

Making the input depend on this evaluation would leave the team unable to choose which pump to test. A prior independent check could govern a conditional input.

**Which facts does the reader need (§4.5)?** With the declaration and plan identified, the candidate row tells us which pump to present. To assess the expectation we need its condition and evidence of what was available at evaluation. Recovering the fastening facts later may let us settle the classification for the relevant time under A.1. The [earlier application](../06-cluster-a-iv-a---signature-stack-boundary-discipline/14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6157---recognition-evaluation-pump-37) still returned `unknown` at 10:00:04. Use C.2.1 for a separate result episteme when needed. Evidence and assurance keep their own grounds.

#### A.15.3:5.3 - Hardware-acceptance pseudo-slots rejected

A hardware acceptance method says to use a calibrated instrument, selected reference plane, calibration record or certificate, and threshold. That sentence describes a method; it declares no A.6.5 SlotSpecs. Keep those choices as ordinary A.15.2 plan content, each under the pattern that defines the plane, calibration or evidence reference, and threshold.

For a typed choice, suppose instead that a measurement operation has a declared instrument argument. The plan specifies meter M for that argument. A separate constraint excludes substitutes. A valid calibration certificate for N leaves the restriction in force. A record that M was issued from stores still leaves open which meter supplied the reading. Apply [§4.5](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan) to that measurement.

If typed reuse is required but the member or its actual-use rule is missing, return `missing-governor`. Neither a method description nor an equipment card declares that argument merely by mentioning the meter. Measurement, evidence sufficiency, readiness and acceptance keep their own criteria.

#### A.15.3:5.4 - Edition-sensitive selector or archive planning

A selector or archive plan may need to preserve a comparator, descriptor definition, distance definition, evidence policy, or another edition-sensitive choice. A suite description, archive card, or generated view does not make those labels declaration members.

For each planned filling, including each alternative, use a row if the declaration supplies a member meeting [§4.1](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15341---use-only-members-that-a-declaration-already-defines) and the applicable cardinality is defined. Otherwise keep the choice as ordinary A.15.2 content or return `missing-governor` for required typed reuse. Pin only editions that affect the plan. A card can convey the plan. The application, dated work, selection or archive result, evidence and any variance each need their own grounds.

**Which comparator does the plan call for ([§4.6](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15346---preserve-revisions-and-replay))?** For the two workloads in [A.19.CPM §5.1](46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm51---tell), suppose the CG-Spec admits both Pareto and weighted mean comparisons. My plan names one edition of each by `ComparatorSpecRef`. Both conditional rows target the [`ComparatorSpecSlot` argument of `Compare`](46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm41---operation-declaration-normative). Each run must use the most recently approved comparator available at its start. Both are available on Monday, when the project has approved only Pareto. Before Tuesday’s run the project approves the mean as well. Both remain available. The same instruction now selects the mean. To require Pareto again on Tuesday I must revise the instruction.

**Which did I use ([§4.5](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan))?** Suppose Monday’s completed `Compare` used one of those two specifications on the times (2, 2) and (4, 1). Each method is faster on one workload, so under Pareto they are incomparable. The weighted means tie when the second workload occurs twice as often. If the comparison returned a tie, it used the mean. Record the departure from Monday’s plan. Tuesday’s approval leaves that finding intact.

Now change (4, 1) to (4, 3). The first method is faster on both workloads and has the lower mean. The same preference fits either comparator. Look for evidence of the rule applied in that invocation. A `pass` from `CompareEligibility` alone would leave open even whether `Compare` ran.

### A.15.3:6 - Scope Declaration and Rationale

**Scope.** A.15.3 records positive planned designations against existing declared members inside one WorkPlan. When a later question requires comparison, establish actual-use claims under each member's predicate and compare the resulting facts under §4.5. Prohibitions, exclusions, required absence and completeness use separate plan claims under §4.0; other claims use the governing patterns named in §12.

**Rationale.** The practitioner gets a reusable planned baseline without another U-kind or universal slot relation. Each declaration family keeps its own member meanings and actual-use rules; A.15.3 adds only the planned choice.

### A.15.3:7 - Conformance Checklist

| ID | Requirement | Practical test |
| --- | --- | --- |
| CC-A15.3-01 | The item is declaration-local WorkPlan content. | Its designator resolves inside one cited WorkPlan episteme; no independent PlanItem identity or row authority is claimed. |
| CC-A15.3-02 | The WorkPlan keeps its already identified present EntityOfConcern; the item separately names the future performance being planned. | Use the intended-performance designator as plan content; the EntityOfConcern resolves to the already identified present subject. |
| CC-A15.3-03 | Every row points to one declaration episteme and member whose pattern defines both member meaning and actual-use predicate. | The declaration reference, local member designator, family, defining pattern, and predicate route all resolve; A.15.3 states only the intention. |
| CC-A15.3-04 | Relation rows use only conforming A.6.5 SlotSpecs inside cited `RelationSignature` epistemes. | Resolve the selected `SlotSpec` inside the cited `RelationSignature`, including the relation's predicate and participant meanings. Does the declaration supply the positions used in the plan? A form that accepts a reference may leave their meanings unspecified (§5.1). |
| CC-A15.3-05 | Operation rows use A.6.1 argument or result declarations. | Mechanism episteme, operation designator, member designator, ValueKind, designation rule, binding predicate, and cardinality resolve together. |
| CC-A15.3-06 | Any other target has a pattern that explicitly defines it. | Missing member meaning, actual-use predicate, or defining pattern yields `missing-governor`, not a generic target. |
| CC-A15.3-07 | The planned value follows the member's ValueKind, designation rule, and cardinality. | A single-valued target has at most one effective planned value; test all effective rows together. Can the selector resolve the alternatives in time and meet the declaration’s cardinality and ordering rules? Does the plan preserve each choice it must leave open? |
| CC-A15.3-08 | A row states a positive intention. | Omission is open-world; prohibitions, exclusions, required absence, and completeness use separate plan claims rather than empty or negated fillers. |
| CC-A15.3-09 | Planned filling remains planned. | Read each row as the positive intention defined in §4.0, keeping its intended performance and applicability conditions explicit. |
| CC-A15.3-10 | Plan revision follows C.2.1 WorkPlan identity. | Changed identity-bearing content identifies another WorkPlan episteme; edition continuity is asserted only when `EpistemeEditionRelation` obtains, and PlanItems gain no separate edition ontology. |
| CC-A15.3-11 | Later actual facts are established independently. | Establish actual relation participation and operation bindings under their direct predicates. Identify Work under A.15.1 only when that dated occurrence claim is needed; none follows from a plan row. |
| CC-A15.3-12 | Later comparison preserves the cited baseline and polarity. | Substitution or variance uses a stated comparison policy; a missing-filler or negative result needs its closure or negative criterion and case facts. |
| CC-A15.3-13 | Edition, reference, and policy pins are concrete and decision-relevant. | No implicit *latest*, generic RefKind, generic PolicyRef, publication face, or conflicting pin controls a row. |
| CC-A15.3-14 | Conditions retain their own grounds; a view alone adds no plan authority. | Cite the governing conditions from their own patterns. Trace a view to its WorkPlan; any new planned row or rule requires the corresponding plan revision. |

### A.15.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Generic slot-bearing description | Any description with fields is treated as a reusable declaration. | Point to a declared `RelationSignature` SlotSpec, A.6.1 argument or result, or another member whose pattern defines its meaning and actual use. |
| Dependent PlanItem U-kind | A ClaimGraph component receives a rival identity and ontic settlement. | Keep `SlotFillingsPlanItem` as declaration-local WorkPlan content. |
| Planned SlotRelation | The plan claim is reified as an obtaining world-side relation. | Keep planned filling as positive claim content; open an actual relation only under its direct predicate. |
| Declaration/plan responsibility blur | The declaration pattern is said to make the planning intention, or A.15.3 is said to define actual use. | Let the declaration pattern define member meaning and actual-use predicate; let A.15.2 and A.15.3 state the intention. |
| Method-description slot | Generic method wording is mistaken for a declaration member. | Keep it as ordinary plan content or return `missing-governor` when typed reuse is required. |
| Relation/operation collapse | A.6.1 arguments and results are written as A.6.5 SlotSpecs. | Dispatch by target family and keep each declaration vocabulary local. |
| Row-count cardinality | Row count or order silently defines multiplicity, alternatives, or sequence. | Use the declaration's cardinality; for alternatives, state conditions and a resolution rule. |
| Empty filler as prohibition | Omission, null, or a negated reference is read as *must not use*. | State prohibition, exclusion, required absence, or completeness as a separate plan claim. |
| Plan-as-actual | A planned value is treated as actual participation or a returned result. | Establish the relation or application binding independently; identify Work separately when that occurrence claim is needed. |
| Generic reference or policy | `Ref`, `SpecRef`, `PolicyRef`, or a shared label is treated as sufficient. | Use the concrete RefKind and identify the policy's kind, defining pattern, episteme, applicability, and reference scheme. |
| Latest-as-baseline | A mutable label stands for a declaration or value episteme. | Pin the selected episteme when another resolution could change the planned or comparison result. |
| Backfilled plan | Actual values replace planned rows after work. | Preserve the cited plan episteme and state a neighboring substitution or variance claim. |

### A.15.3:9 - Consequences

| Benefit | Cost and control |
| --- | --- |
| The plan shows which choices a repeat must preserve. | Identify each declared member and its defining pattern. Distinguish reusing a value, applying the same selection rule and reproducing the result (§4.6). |
| Declaration families remain coherent. | Planners must dispatch relation participants and operation values separately. |
| Actual-use claims have separate grounds. | A matching plan row supplies neither relation participation nor an application binding; add Work admission only when the claim consumes it. |
| Missing declared semantics becomes visible. | Return the specific missing-governor result when the member or actual-use rule is absent; distinguish missing planning information under §12b. |

### A.15.3:10 - Rationale

Planning needs a way to preserve intended values without turning every planning field into ontology. Existing `RelationSignature` SlotSpecs, A.6.1 operation declarations, and other declarations already define reusable member meanings and actual-use predicates. A.15.3 records only the intended use of those members inside one WorkPlan.

The declaration pattern defines member meaning and actual-use rule; A.6.5 or A.6.1 defines the applicable declaration form; the WorkPlan records intention under C.2.1 and A.15.2. Establish a later application, relation occurrence, result or comparison under its own predicate. Identify dated Work only when its occurrence is claimed. The planning row supplies none of those actual-use facts by itself.

### A.15.3:11 - SoTA-Echoing

| Source contribution | Adoption in A.15.3 | Rejected shortcut |
| --- | --- | --- |
| [ISO/IEC/IEEE 12207:2017](https://www.iso.org/standard/63712.html) describes software life-cycle processes, activities and tasks; it is retained as a historical anchor, withdrawn on 29 April 2026 and superseded by [12207:2026](https://www.iso.org/standard/90219.html). [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) provides system life-cycle process descriptions without prescribing a specific life-cycle model and refers detailed information-item content to ISO/IEC/IEEE 15289. | Keep the declaration, intended plan content, and performed work separate. | Treating a process-tooling layout or checklist field as an FPF declaration. |
| [SLSA v1.2 build provenance](https://slsa.dev/spec/v1.2/build-provenance) distinguishes supplied parameters, resolved dependencies and run details. Coverage of resolved dependencies can be incomplete even at Build L3. An [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) specifies subjects and a typed predicate. | For the [comparison in §4.5](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan), check what the statement attests about which artifact and run. A dependency absent from a partial account could still have been used. | Taking a provenance field for the member declaration or a resolution for proof of use in the declared operation. |
| [Nix lock files](https://nix.dev/manual/nix/2.26/command-ref/new-cli/nix3-flake.html#lock-files) map original inputs to locked inputs through the dependency graph, including revisions where applicable and content hashes. The root itself is outside this mapping. [Nix build](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-build.html) allows an input override without rewriting the lock file. | Preserve the root sources separately. Check the invocation for overrides. Did the plan allow the substitution? Who could authorize it? | Inferring from an unchanged lock file that two attempts used the same inputs. |
| [GitHub Actions reruns](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations#behavior-of-reusable-workflows-when-re-running-jobs) use the original commit of a called workflow when rerunning a failed job. Rerunning all jobs uses the specified reference, which can now resolve to a different commit. | [§4.6](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15346---preserve-revisions-and-replay) distinguishes using the earlier value from applying the earlier rule again. | Taking the same workflow reference to guarantee the same revision. |
| The [Go team](https://go.dev/blog/rebuild) removed a source of variation by building with the target source tree’s sorting code even during bootstrapping. Its [rebuild report](https://go.dev/rebuild) records the bootstrap toolchain separately from the outcome of comparing the archives. | Where the result matters, look for a dependence you can remove (§4.6). To identify an input, go back to the particular step (§4.5). | Inferring the original bootstrap compiler from a matching archive. |

### A.15.3:12 - Relations

- **Builds upon:** C.2.1 and A.15.2 for WorkPlan identity, present EntityOfConcern, intended-performance designators, and intended-work content; A.6.5 for SlotSpecs inside `RelationSignature` epistemes; A.6.1 for operation argument and result declarations; and the pattern that defines any other admissible declaration member.
- **Coordinates with:** A.15.1 for dated Work; relation patterns for actual participants; A.6.1 for applications and bindings; A.6.RCD for local fulfilment or variance claims when no comparison relation is already defined; A.15.5 for work-entry readiness; and the evidence, gate, evaluation, result, production, delivery, acceptance, publication, and currentness patterns when those claims are made.

### A.15.3:12a - P2W planned-filling use

When P2W reaches intended work and a planned value reuses a member already declared under §4.1, carry the WorkPlan, intended-performance designator, declaration episteme, member designator, defining pattern, planned value, and each condition or pin whose change would alter the effective planned value or later comparison. When the question concerns a choice still open, carry [who can choose what and until when](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15342---state-one-planned-filling-row). For a past selection, [recover what settled it](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan). The declaration pattern defines the member and actual-use rule; A.15.2 and A.15.3 state the intention.

If no reusable member is needed, carry ordinary A.15.2 plan content. If typed planned use is needed but the member, its meaning, its actual-use predicate, or its defining pattern is absent, carry `missing-governor` for that intended use. For an incomplete or unresolved plan, name the planning information to recover (§12b). The row may cite a separately established condition when it controls the planned choice. Establish other claims under their own patterns—for example, A.15.1 identifies performed Work and A.15.5 decides work-entry readiness.

### A.15.3:12b - Lowering, repair, and refresh conditions

Use ordinary A.15.2 plan content when no reusable declaration member is needed. For typed use, name any missing or unresolved planning information, including the intended-performance designator, declaration episteme or member designator; an operation argument or result also requires its operation designator. Recover that information so the row identifies the intended use and resolves to an existing declaration member. For the declaration, return `missing-governor` when the necessary member, defining pattern, meaning, designation rule, cardinality or actual-use predicate is undefined. For a required selection or comparison rule with no applicable definition, return `missing-governor` for that rule (§§4.2, 4.5). Do not replace that blocker with a generic slot-bearing description.

State prohibitions, exclusions, required absence, and completeness under their plan-constraint or negative-claim patterns instead of using omission or an empty filler. Apply §4.5 to claims of absence or substitution. For variance compare the planned value or permitted set with the established actual value or its bounds (A.15.2 §4.5).

Apply §4.6 to decide whether the selected declaration must change. Revise the WorkPlan ClaimGraph when its selected target member, planned value, intended-performance designator, condition, selection rule or relied-on declaration reference changes. If a C.2.1 identity discriminator changes, identify another WorkPlan episteme and claim that it is an edition of the earlier one only when `EpistemeEditionRelation` obtains. Preserve the earlier WorkPlan reference already cited by work or another actual use. Refresh only a declaration, reference resolution, policy, or WorkPlan episteme whose changed resolution could affect the planned meaning, remaining choices, comparison, conclusion or grounds for the later use. Re-evaluate an actual-use change under its relation predicate or A.6.1 application predicate.


### A.15.3:End
