## A.21 - Gate Decisions from Independent Check Results

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Gate decision.

**Technical result name.** `GateDecisionResult`.

### A.21:0 - Use this when

Use A.21 to decide whether a bounded action or transition may proceed under a named gate profile.

**First useful move.** Identify the action and profile. Establish the subject and criterion of each check the profile uses. Apply it to each result or absence. With consistent inputs one `block` settles the worst value even with a check outstanding (§4.5). Before starting, check what the rule authorizes and which other entry conditions apply.

An unknown outcome needs the profile’s explicit mapping. A pass may complete an operator’s authority to start or leave a separate permit outstanding (§§5.1–5.2). A policy may accept a bounded uncertainty only through an explicit rule that names the subject, tolerance, consequence, and validity window.

**Short boundary.** A gate decision is neither work-entry readiness nor performed Work. Use `A.15.5` for the ordinary readiness question. An asserted later Work uses the independent admission grounds in §4.9. The gate, plan item and prospective claim do not identify that later Work.

**What goes wrong if missed.** A green display is mistaken for permission, an unknown required check disappears as a neutral value, two different check subjects are merged by label, or a new path slice is treated as authority to weaken policy.

**What this buys.** The practitioner can recover what was decided, which rule applied, which facts supported the decision, what action follows, and when the decision must be made again.

**Not this pattern when.**

- Use `A.20` for one internal-constraint result.
- Use `A.15.5` for full-kit or work-entry readiness without a gate decision.
- Use `E.18` for transformation-flow positions, paths, slices, and structural crossings.
- Use the pattern that defines the policy, safety rule, regulatory rule, evidence claim, channel condition, or system-role claim for the truth of that check.
- Use `E.17` when the decision needs a source-backed reader face and return to source; use `E.24.PUB` when its publication occurrence, form, carrier, or availability matters.

### A.21:1 - Problem frame

A gate combines results defined elsewhere. A.20 may report an internal constraint; A.10 or B.3 may support an evidence or assurance check; E.18 may establish a structural crossing; a regulatory or safety pattern may define another criterion. A.21 does not redefine those truths. It records how one applicable profile maps their results to one bounded decision.

The gate is optional. A guard, dashboard, readiness label, plan item, path boundary, or publication form does not create a gate decision by resemblance.

### A.21:2 - Problem

How can one gate decision remain reproducible without:

- losing the identity and result of each check application;
- treating not applicable, not run, unknown, and policy consequence as one value;
- allowing a missing required result to vanish beside a passing result;
- inferring policy selection or weakening from a `PathSlice` boundary;
- requiring semantic-Bridge, publication, replay, crossing, or LaunchGate apparatus for an ordinary local decision; or
- turning a prospective work-entry question into a future Work individual?

### A.21:3 - Forces

| Need | Tension |
| --- | --- |
| One usable decision | The practitioner needs one action, while every contributing result must remain recoverable. |
| Order independence | Evaluation order should not change the decision, but early failure may justify deferring expensive work. |
| Policy flexibility | Different profiles may react differently, but no implicit default or path boundary may supply policy authority. |
| Plain entry | “Worst result wins” is easy to use, while result and rule identities are needed for replay. |
| Conditional assurance | Crossing, publication, regulation, safety, and reuse can need more evidence, but ordinary local use should stop earlier. |

### A.21:4 - Solution

#### A.21:4.1 - The decision result

`GateDecisionResult` is a C.2.1 result episteme. Its EntityOfConcern is the bounded action or transition being decided. Its ClaimGraph identifies the applicable profile and complete effective set of requirements, accounts for available and missing results, and gives the grounds for the decision value and its action consequence.

Minimum content:

```text
GateDecisionResult:
  resultId
  gateRef
  decisionSubjectRef
  boundedActionRef
  profileApplicationRef
  requiredCheckApplicationIds[]  // identifies each application required by the profile, including separately required evaluations
  optionalCheckApplicationIds[]
  checkApplicationResultRefs[]   // the available results; retain each missing required result in the rationale
  scope
  qualificationWindow
  decisionValue: abstain | pass | degrade | block
  actionConsequence
  recheckCondition
  rationale
```

`decisionSubjectRef` names the proposal, transition, crossing, or prospective work-entry claim being decided. `boundedActionRef` names what the practitioner may do or must hold. Neither identifies a later Work occurrence.

Identify the result by the gate, decision subject, bounded action, profile application, canonical sets of required and optional check application IDs, consumed result refs, scope and window. A change to any of these inputs requires a new result. Contradictory values for the same inputs indicate an error.

Explain how each result or absence bears on the decision and why any outstanding check cannot change a settled value. An optional `GateDecisionExplanation` gives that rationale and action consequence in ordinary language for the same decision.

#### A.21:4.2 - One check application

A `GateCheckApplicationResult` is a C.2.1 result episteme that identifies one check application, its evaluation state, and any available source result for the gate-facing use:

```text
GateCheckApplicationResult:
  checkApplicationId
  checkKind
  checkedSubjectRef
  criterionRef
  criterionEdition
  ruleApplicationRef?
  caseFactsRefOrValue
  scope
  qualificationWindow
  requirement: required | optional | notApplicable
  evaluationState: evaluated | notRun
  sourceResultRef?
  sourceOutcome?
  mappingRuleRef
  mappingRuleEdition
  mappedDecisionValue?: abstain | pass | degrade | block
  witnessOrReasonRefs[]
```

The pattern governing the source claim defines `sourceOutcome`. A.21 applies the profile’s mapping rule. State the reason for `notApplicable`. Use `notRun` when it is established that the named evaluation did not run. If its past performance is unestablished, retain the requirement and the missing source evidence. A gate-facing assessment made now can establish that a required report is unavailable without assigning an outcome or a performer to an earlier evaluation. An evaluated source can return `unknown` or `error` under its own rule.

Identify each application by subject, criterion and edition, rule application, case facts, scope and window. Keep checks of different systems or under different regulators distinct. Include the occasion or result identity for an actual evaluation. For separately required performances, establish who did each, with what authority and independence. Two copies of one finding supply at most one performance. Resolve discrepancies between copies. Independent assessors may disagree. Apply the profile to both findings.

When a publication or selected structure needs a short `GateCheckRef`, that value refers to one identified `GateCheckApplicationResult`. It is not the old `{aspect, kind, edition, scope}` record and cannot omit the checked subject, criterion or rule application, case, scope, or window needed to resolve that result.

#### A.21:4.3 - Profile application

A `GateProfile` describes a policy. It does not show that the policy applies. Match the proposed action, actor, subject and time against the conditions in the governing instructions. Keep concurrent obligations. Resolve conflicts by the stated authority and precedence. If the profile is still unclear, identify who can settle the question under the governing instructions. Obtain their ruling before relying on the profile. Every gate decision points to the current application of one profile rule. That application identifies:

- the profile rule and edition;
- the gate, decision subject, and bounded action to which it applies;
- its scope and qualification window;
- the complete required and optional check set;
- the mapping rule for each applicable source outcome;
- the consequence attached to each aggregate decision; and
- any separately required authority or responsibility relation.

A.21 has no implicit default profile. A branch name, `PathSlice`, sentinel, publication mode, product label, or earlier decision does not select or authorize a profile. A new slice may bound changed data or trigger reevaluation; it cannot weaken inherited safety, regulatory, evidence, or other obligations. Any weakening needs another current rule application that permits it and any authority relation required for that change.

#### A.21:4.4 - Complete check set and independent results

Recover each required check from the profile, including every separately required occasion (§4.2). Link the finding or apply the missing-result rule. Keep the requirement visible even when you cannot identify the evaluation, performer or result.

- `notApplicable` is allowed only when the application gives its scope or applicability reason.
- `notRun` never becomes `abstain` or `pass`.
- `unknown` and `error` remain visible before their explicit profile mapping.
- a failed A.20 result can prevent passage but cannot make freshness, channel, role-fit, regulatory, crossing, or another independent check inapplicable.
- after a blocking result, defer a required check only if the evaluation rules permit it. Keep the check in the required set as `notRun` until performed. Before deferring, identify any deadline for reporting and the times when the recipient could still use the finding. Check whether receipt exactly at each limit suffices. Work back through delivery and testing. Check when a qualified performer, equipment and evidence can be available together, allowing for their other commitments. If the work will no longer fit, arrange another way to meet the obligation or report the shortfall before deferring (§4.6).

If a profile deliberately accepts known uncertainty, its mapping rule names the checked subject, tolerated uncertainty, permitted bounded action, consequence, and expiry or recheck condition. A generic neutral fold is insufficient.

#### A.21:4.5 - Aggregate and action meaning

**The worst mapped value wins.** Map required results and absences. Include optional checks where the profile gives them effect. Establish at least one completion consistent with the facts and rules. Resolve contradictions before inferring a value. A common worst value is settled, for example by one established `block`. Leave it open if it can still vary. Keep outstanding checks and reporting duties. Combine values in this order.

`abstain <= pass <= degrade <= block`.

The join is associative, commutative, and idempotent. `abstain` is neutral and `block` absorbs other values, but those algebraic properties do not change the source results.

**What may the operator do?** Apply the profile to the action it governs. Check authority for that actor, action and time and any other entry conditions. A standing rule can authorize a start on this pass alone. One value can leave different restrictions open. Proceed only with an action allowed in all remaining cases, or obtain the deciding facts first. Retain established restrictions until an authorized rule changes them. Apply all concurrent restrictions even when the grades coincide (§5.2). If restrictions conflict, no action is permitted unless an applicable rule resolves the conflict.

| Decision | Meaning for the bounded action |
| --- | --- |
| `abstain` | The applicable profile says this gate makes no decision for this action and names the remaining decision route or absence of one. It grants no permission. It is not used for missing, unknown, failed, or unrun required checks. |
| `pass` | Every required application is present and the current profile accepts the bounded action without an added restriction, within the stated scope and window. |
| `degrade` | The profile accepts only the named restricted or conditional form of the action. The result states the restriction, stop or exit condition, and recheck condition. It is not an unspecified “proceed carefully”. |
| `block` | The profile refuses or holds the bounded action under the current facts and states what change or new result can reopen the decision. |

An optional application affects the aggregate only when the cited profile rule says it does. A required missing or `notRun` result can map to `degrade` or `block` under an explicit rule, never to `pass` or neutral `abstain`.

#### A.21:4.6 - Scope, composition, and change

Compose check sets only through the profile applications that cover the decision subject and scope. A more specific application may add, replace, or remove a check only when its policy rule and applicability fact say so. Preserve parameterized identities such as regulator X and its rule edition.

`lane`, `locus`, `subflow`, and `profile` may be used as scope values only when the selected structure or policy defines the corresponding boundary for this application. A scope label alone neither selects a profile nor merges check applications.
When an input in §4.1 changes, establish the consequence under the effective profile. A refresh, new edition, expired evidence window or changed crossing or path slice matters when it changes such an input under its own rule. Preserve deferred checks. Apply the gate anew when the profile or commission requires it.

**Which findings will we need after a change?** Before access ends, take each revision the responsible party could authorize. Predict the gate value and the restrictions separately. The same gate value can leave a different choice of actions. First consider revisions that only withdraw checks, leaving at least one in force.

* **Which value?** Take the worst surviving grade. With bounds, find the worst value already assured by the lower bounds. Only checks that could exceed it can raise it ([C.29.1 §4.4.2](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn)).
* **Which action?** When all restrictions must be met, take a form of the proposed action and mark every check that would rule it out. That form clears these restrictions exactly when the revision removes every mark. Try each acceptable form. If one will do and the choice comes after the revision is known, a feasible form whose marks are a subset of another’s will clear these restrictions whenever the other does. If the recipient must keep the choice, keep the answers for each promised form ([C.40 §4.12.2](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c404122---which-losing-variants-might-the-next-developer-need)). Both shortcuts assume unchanged findings, mappings and effects for the surviving checks. Recompute what depends on any other change.

**Which reports should I obtain now?** To predict the answer with all findings in hand, vary unknown findings together within the case constraints. Apply the proposed revision and compare the resulting grades or permissions. For every pair of possible accounts with different answers and the same other information at decision time, trace the difference to reports you could secure now. Include the possible delivery histories in the accounts, down to which reports would reach the decision maker in time. Count nonreceipt by a given time as an observation only if the decision maker can establish it then and still respond in time. Include every possible finding consistent with that silence. For a first calculation, suppose the possible accounts and reports form finite lists. Hold the decision time and the other information available then fixed within each account. What the recipient would observe for each report is also fixed and does not depend on which others were requested. If two conflicting accounts still look alike with every report, these reports cannot guarantee the answer. Otherwise take an unresolved pair, choose a report that distinguishes it and set aside every pair that report separates. Repeat across all requested revisions. Check that the selected reports can be obtained together. Where those assumptions fail because one request changes the contents or timing of another or displaces another source of information, work out what the whole request could reveal in each case. Try other choices if needed. Cover every conflicting pair and the surviving accounts agree on the answer. Any uncovered pair defeats the guarantee.

**Which reports would let me choose one action?** For the same finite calculation with a finite list of options and the permitted actions fixed in each account, start with the accounts that would look alike to the decision maker without further reports. For each group [look for a common action](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice) that meets the obligations in every account. If none works, name an account ruling out each proposed action, covering all the options. Some requested report must vary among those accounts. Try such a report, split each group by what it would reveal and repeat. Every way to choose by reports has to split the conflicting accounts, even if every pair permits an action. If no report splits them, these reports cannot guarantee a choice. Keep the common actions available in each group. If the choices are independent, select one per group. If one setting governs several groups, try the settings that can be used in time. Does one give a suitable response in every group? If none does, reconsider the reports even when each group has a common action. A report may let the decision maker use a different rule. For finite lists, try each feasible set of requests with its allowed settings until one works or none remain. Check the requests together too. Try other splits if they compete for resources. If requesting a report can itself change a permission, a deadline or another report, derive the available actions and observations afresh for each arrangement.

**At decision time** apply §§4.3–4.5 with the findings actually available. A prediction cannot replace a required check. Where the report itself is required, even a correct inference about its content leaves it missing. If a check was deferred, find who can still run it. Check who got each finding and whether that person or system could still act in time. Look for who actually used it and what decision, if any, followed. To see whether it stopped the proposal, check the cited grounds and whether another condition already prevented the action. If the rule kept a proposal from being generated, [recover the earlier decision](52-a-22-cgus---which-continuations-are-available-constraint-gov.md#a22cgus45---replay-and-change-localization). Who can change the rule and generate the missing proposal? See [§5.2](49-a-21---gate-decisions-from-independent-check-results.md#a2152---unknown-and-failed-checks) for the difference between predicting the grade and establishing what may proceed.

#### A.21:4.7 - Optional LaunchGate use

Use `LaunchGate` only when an A.21 gate decision is needed for one prospective `workEntryClaimRef`, WorkPlan or PlanItem entry question, and bounded attempted action. The gate refers to that prospective claim; it never targets a not-yet-existing Work individual.

`A.15.5` remains the ordinary route for full-kit and work-entry readiness. Add a LaunchGate only when the selected transformation-flow structure contains that gate use. Freshness, design-run-tag consistency, A.20 ingress validity, structural crossing, and SquareLaw are checks only when their claims, rules, and defining patterns are current. No one of them is mandatory merely because the word “launch” appears.

If a required ingress A.20 summary is not `satisfied` and the applied profile defines a pre-run barrier, the aggregate is `block`. Other available results remain visible; deferred checks remain `notRun`.

#### A.21:4.8 - Crossing and semantic-Bridge boundary

For a structural crossing, receive the changed-binding and crossing facts from E.18. Add a crossing check only when its criterion applies. SquareLaw is required only when the E.18 crossing rule for that case requires it.

A structural crossing does not imply an F.9 semantic Bridge. Add an F.9 Bridge, bounded-use claim, reliance, optional Bridge Card, or optional `CL` only when the separate semantic-correspondence relation and downstream use obtain. A gate whose decision does not rely on semantic correspondence carries none of this apparatus. Do not encode absent Bridge material as mandatory fields with `none` values.

#### A.21:4.9 - Guards and check families

A guard event is not automatically a GateCheck. When a selected structure assigns a guard failure to a gate, the current profile may consume that identified event through a declared check application and mapping rule.

The following names are recognition aids, not a universal catalogue: freshness, design-run-tag consistency, reference-plane crossing, comparator constraints, evidence completeness, safety envelope, regulator conformance, system-role fit, channel fit, equivalence preservation, outflow audit, and snapshot consistency. Each application names its checked subject, criterion, rule edition, case, evaluation state, and any available source result.

Use A.10 for claim-bound evidence reliance and B.3 when a named assurance claim is current. Use A.2 and C.3.2 for system-role classification, A.2.1 for assignments, and F.6 only for a consumed assignment-bound Work attribution. A.2.6 answers whether a claim covers the selected slice; channel criteria remain with their domain pattern. Use E.18 for crossing claims within its applicable structure and the applicable comparison pattern for comparator claims.

If later Work is asserted, first establish its A.13 core: the performing System, local agential-role kind and membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits that performance; F.6 applies afterward only for assignment-bound attribution.

#### A.21:4.10 - Publication, rationale, and reuse

For one ordinary use, §4.1 with a short rationale suffices. Existing descriptions can supply it without a new form or publication.

For publication under E.24.PUB show the result identity, decision subject, profile application, check refs, decision, action consequence, scope, window and recheck condition. Add crossing, evidence, regulation, safety and assurance details only for those claims. Use E.17 for a reader face with return to source. Changing the form leaves the profile, checks and decision intact.

An optional `DecisionLog` cites decisions for audit or reuse. It may retain outcomes, mappings, rationale, evidence refs and change history. It has no effect on the decision.

What do you want to reuse? To use the same decision result, establish that the inputs in §4.1 still match. Resolve the profile application, including its edition, both check sets and their mappings (§4.3). For each check in use, match the subject, criterion and edition, case, scope, window and result or absence (§4.2). A change to an input that identifies the result requires a new result. You may already know its grade. Carry a finding forward where its grounds still hold and determine the permitted action under the effective rule (§§4.5–4.6). Perform a fresh application where required. For reuse, cacheability or stability over an interval, give the grounds for the required agreement throughout the claimed use (the equivalence witness).

### A.21:5 - Worked cases

#### A.21:5.1 - Ordinary local pass

To start `CalibrationCycle-17` before 16:00, `WorkshopEntryProfile-E5` requires a current calibration certificate for the wrench and a closed enclosure. Here `CalibrationCertificate-44` for `TorqueWrench-12` is current under `CalibrationRule-E3`. `WorkshopEnclosure-2` is closed under `EnclosureRule-E2`. Both checks were performed. Both results map to `pass`, so `WorkshopEntryGate-4` returns `pass`. The pass completes the assigned operator’s start conditions if the operating rule so provides and the authorization is current. Where a further release is required the same pass settles only the equipment question. Recheck if the instrument, certificate edition, enclosure state, profile edition or time window changes. Neither publication nor a replay record is required here.

#### A.21:5.2 - Unknown and failed checks

If the state of `WorkshopEnclosure-2` cannot be established, that application is `unknown`; it does not disappear as `abstain`. The profile maps it to `block`, so the action is “hold the cycle and inspect the enclosure”. If `CalibrationCertificate-44` is expired while the enclosure check passes, the certificate application maps to `block`; the passing enclosure result remains available for repair and need not be rerun unless its own recheck condition is met.

If inspection was not performed after the block was already known, record that check as `notRun`. It remains in the required set and cannot support `pass`.

**Which finding could change the trial?** Apply [§4.6](49-a-21---gate-decisions-from-independent-check-results.md#a2146---scope-composition-and-change). A team wants to try a proposed method. A supplier ran three checks. Under the profile the result of check A bars the trial (`block`) and that of B limits it to a simulator (`degrade`). The team knows that C either requires supervision (`degrade`) or adds no restriction (`pass`). Only the supplier has that report. Predict the decision value with all findings available. Suppose any one check may be withdrawn and the other findings, mappings and restrictions stand. While A remains, predict `block`. Without A, B ensures `degrade`. To tell whether the profile would allow an **unsupervised** simulator trial then, get C’s finding while you can. If it never reaches the team, apply the profile’s rule for missing evidence before acting. If C could itself block the trial, even the value after withdrawal of A could depend on C.

#### A.21:5.3 - Conditional high-consequence extension

`RegulatedReleaseProfile-E9` adds `RegulatedConformance(Regulator-X, Rule-E9)` and evidence-completeness applications for `ReleaseLot-27`. Unknown regulator conformance maps to `block`. The profile cites Regulator X, Rule E9, the evidence tolerance, the refusal consequence, and the window. If the decision is published, apply E.24.PUB for the publication occurrence, form and carrier, adding E.17 when a source-backed reader face and return to source are needed. If reuse is claimed, supply the equivalence witness for the reused inputs; an audit record remains optional. Internal reuse alone does not require publication.

### A.21:6 - Bias annotation

- **Green-display bias.** A display can look like a decision. Recover the gate result and applicable profile.
- **Neutral-value bias.** An algebraic neutral can hide an unknown or unrun check. Preserve applicability and evaluation state before mapping.
- **Profile-label bias.** A profile name can look authoritative. Require its applicable rule and any separate authority relation.
- **Infrastructure bias.** Publication and replay fields can look like the gate itself. Keep the decision result primary and add infrastructure only for its triggered use.

### A.21:7 - Check the ordinary gate decision

1. **Decision.** Name the gate, the action or transition being decided, its scope, and its time window.
2. **Applicable rule.** Point to the profile rule and edition that apply to this gate and subject. Recover its required checks, mappings, consequences, scope and window, and any authority the rule itself requires.
3. **Checks.** For each check, identify the subject, criterion and edition, case, requirement, mapping rule and any available source result. State the evaluation status on its grounds. Use performer, authority and independence grounds where the profile requires them.
4. **Required set.** Keep each required check visible, including a missing result, a known `notRun`, `unknown`, error or failure.
5. **Worst result wins.** Use §4.5 to decide whether the established mappings already settle the value. A required check with a missing result or a known `notRun` cannot support `pass`. Keep any outstanding work and any separate conditions on action visible.
6. **Next action.** State what `pass`, `degrade`, `block`, or `abstain` means for this action, check the proposed action against all remaining restrictions (§4.5), and state when to decide again. If the conclusion authorizes a wider operation, give the rule and conditions that carry the gate result to it.
7. **Boundary.** Do not turn the decision into work-entry readiness or performed Work, and add no crossing, Bridge, publication, or assurance claim that is absent.

#### A.21:7.1 - Triggered additions

| Current use | Add | Pattern |
| --- | --- | --- |
| Launch decision | Prospective work-entry claim and only the checks selected by the applicable profile | `A.15.5`, `E.18`, and the pattern defining each check |
| Structural crossing | Changed-binding and crossing facts; SquareLaw only when its crossing rule applies | `E.18` |
| Semantic correspondence | Separate Bridge and bounded-use claim; optional evidence or publication apparatus only when used | `F.9`, `F.17`; `E.17` for a source-backed reader face, `E.24.PUB` for publication occurrence, form, carrier, and availability |
| Publication | Form, carrier, publication occurrence, and the minimum decision refs | `E.24.PUB`; `E.17` when a source-backed reader face is needed |
| Evidence, safety, regulation, or assurance | Source result and its evidence or assurance relation | `A.10`, `B.3`, or the applicable domain pattern |
| Reuse or replay | Equivalence witness when claiming reuse, cache, or stability over an interval; optional decision log for audit, history, or replay | §4.10; `G.6` when a citable provenance path is needed, `G.11` when currentness or refresh is at issue, and `E.24.PUB` when published |

### A.21:8 - Common mistakes

| Mistake | Why it fails | Repair |
| --- | --- | --- |
| Green cue as pass | No result, profile application, or check set is recoverable. | Recover the A.21 result or leave the cue non-decisional. |
| Merge by check label | Different subjects, criteria, regulators, or cases disappear. | Merge only identical check-application identities. |
| Unknown as `abstain` | A missing required fact becomes neutral and may yield pass. | Preserve `unknown`; apply an explicit profile rule. |
| New slice weakens checks | Locality is mistaken for policy authority. | Cite another applicable policy fact and any required authority. |
| `degrade` with no action | The word sounds precise but gives no usable consequence. | State the permitted restricted action, condition, stop, and recheck. |
| Every gate is a LaunchGate or crossing | Optional branches become universal infrastructure. | Activate only the branch present in the decision subject and selected structure. |
| Every crossing has a Bridge | Structural and semantic relations are collapsed. | Use E.18 for the crossing and F.9 only for a separate semantic relation. |

### A.21:9 - Consequences

The gate result preserves repair information, prevents unknown or unrun required checks from disappearing, and makes profile change auditable without turning a path boundary into authority. Ordinary gates stop after one result and short rationale; publication, replay, crossing, safety, regulation, and assurance add cost only when their claims are current.

The cost is explicit identity. A practitioner must name the decision subject, profile application, and each required check application instead of relying on labels such as “green”, “Core”, or “regulated”.

### A.21:10 - Rationale

A.21 combines policy consequences. The source methods establish the findings. Preserving each finding lets a practitioner revisit the action even when the aggregate stays the same (§4.6).

The join lattice defines the aggregate for the complete effective check set. A partial evaluation can determine that value when the remaining possibilities all yield the same join. Applicability, the source results, and authority for the ensuing action have their own grounds.

### A.21:11 - SoTA echo

| Basis or practice comparison | Move used in A.21 | Limit |
| --- | --- | --- |
| The join-semilattice defined in §4.5 | Use the associative, commutative, idempotent worst-result join after explicit profile mapping. | Algebra does not make unknown or unrun input neutral. |
| [Open Policy Agent: Rego policy evaluation](https://www.openpolicyagent.org/docs/policy-language), including undefined results and explicitly declared defaults | Keep the applicable policy, its inputs and evaluated result recoverable; A.21 separately specifies the mapping to a bounded action. | Rego values and undefined results do not themselves define A.21 decision values or authority. |
| [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) and [SLSA v1.2 provenance](https://slsa.dev/spec/v1.2/provenance) bind typed attestations and production information to identified artifacts | Retain the subject and claim references needed by the declared audit, transfer or reuse. Publication follows the receiving use. | Attestation or provenance information supplies neither the gate decision nor the truth of every source claim; A.21 keeps those judgements separate. |
| Structural-crossing rules supplied by `E.18` | Apply crossing equations to the identified crossing when its rule requires them. | A structural crossing does not imply a semantic Bridge; each applies only when its own relation and use are current. |

### A.21:12 - Relations

- `A.20` supplies internal-constraint results or a complete required-set summary without gate policy.
- `E.18` supplies selected-structure positions, paths, slices, and structural crossing facts; it does not make every work-entry question a gate or crossing.
- `A.15.5` defines full-kit and work-entry readiness and remains the ordinary route when no gate decision is current.
- Source claims remain under the applicable subject patterns named in §4.9; safety and regulatory criteria remain with their domain patterns.
- `F.9` and `F.17` apply only to a separately established semantic correspondence and bounded use.
- `E.17` governs a source-backed reader face and return to source; `E.24.PUB` governs publication occurrence, form, carrier, audience, bounded use, and availability when the result is published.
- `G.6` applies when a citable evidence-provenance path is needed; `G.11` governs source currentness and refresh when changed inputs may make the result stale. Reuse inputs and equivalence remain under §4.10.
- `F.19` keeps the ordinary decision path visible before algebra, publication, and assurance extensions.

### A.21:End
