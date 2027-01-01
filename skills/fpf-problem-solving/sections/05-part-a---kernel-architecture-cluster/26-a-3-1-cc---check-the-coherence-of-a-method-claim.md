## A.3.1.CC - Check the Coherence of a Method Claim

> **Type:** Method pattern
> **Status:** Stable

### A.3.1.CC:0 - Use This When

Use this pattern when Method construction commitments, a MethodDescription, a selected representation, an enactment-support result, or trial evidence may conflict or leave a common gap in a named use. Try the part of the recipient’s task that each account is supposed to support. Trace any difference to the action, answer or grounds it would change. Compare what that step needs with what each account supplies. Agreement alone can leave a needed step missing (§4).

The first useful result is a bounded coherence finding. It names the claim being checked, its maintained owner and edition, the comparison basis, the observed agreement or defect, and any correction or stop required. If you cannot trace a claim to the result that makes it, return `owner-not-recoverable`. If you know where each claim comes from but lack grounds for comparing them, report `missing-information` and specify the gap (`missing-comparison-basis`).

Here *coherence* is Plain practice wording for checking whether claims relied on for the declared use agree where they should. It is not a new FPF relation, Method admission, fit result, effectiveness result, or universal consistency proof.

Do not use this pattern to decide whether the Method fits another situation, transfers, is worth keeping, caused a result, or is preferable to alternatives. A.3.1.FT owns fit and transfer; C.11.MV owns practical worth. A favourable trial can supply evidence for A.3.1.CC without making its conclusion.

#### A.3.1.CC:0.1 - Working Distinctions

| Item | Working meaning here | Boundary |
| --- | --- | --- |
| construction commitment | A maintained B.1.5.CM claim about what the whole Method must achieve or keep within limits, component decision, operation declaration, or obtaining-relation claim about the Method under construction. | It is not a sentence in a later description merely because the sentence refers to it. |
| MethodDescription claim | A claim in one MethodDescription edition for a named use, including coverage, omission, correspondence, evidence limit, or stop. A.3.2.DE can construct or repair the description when needed. | Description agreement does not admit a Method or establish that Work occurred. |
| Method representation profile | A C.37.MP result for several unlike Method-related actions. It contains one complete C.37-bearing row per action and a separate cross-use result naming the shared Method source, correspondences, conflicting omissions, edition relations, keep-separate decisions, and changes that reopen several rows. | It does not select a representation for an arbitrary entity, make row colocation a composition result, or establish view, mathematical-lens, publication, or structure conformance by itself. |
| support claim | One A.15.8.MS task, configuration, A.22 proposal or selection position, collection, membership, edition, publication, direct-relation, test, or reliance claim. | A repository or successful tool task cannot repair a contradiction in another maintained result by being convenient. |
| trial evidence | A.3.1.WT occurrence-level observations and gaps qualified for a named later use. | An observation can bear on a claim. Any correction belongs in the maintained result that owns that claim. |
| coherence finding | A finding about one claim for a particular use. It reports agreement, contradiction, missing information, failure to meet a declared criterion, an outdated source or an untraceable owner. | “The Method is coherent” is too broad unless every claim relied on and its qualification window are in scope. |
| maintained owner | The maintained result whose claim is being checked and where any warranted correction belongs: B.1.5.CM, A.3.2.DE, C.37.MP, one A.15.8.MS result, or another named governor. | The file that displays a claim is not necessarily its owner. |
| declared conformance | A conformance claim with its named scheme, criteria, represented entity, use, and qualification window. | Passing description-side conformance does not establish Method fit, Work performance, or worth. |

### A.3.1.CC:1 - Problem Frame

A Method can be internally plausible while its description omits a required stop, a representation hides a relation needed by its use, or a support route serves an obsolete edition. Trial Work can expose the mismatch, but the mismatch has to be located. Otherwise every defect is blamed on “the Method”, or every observed failure is pushed into the document that happens to be easiest to edit.

The practical question is narrower: which claim was relied on, what should it agree with, what evidence bears on that agreement, and which maintained result owns the smallest correction?

### A.3.1.CC:2 - Problem

Coherence checks often collapse several questions. Construction conformance is treated as document completeness; description consistency is treated as practical fit; a failed representation is repaired by changing Method semantics; a stale support edition is called a Method defect; or one trial success is taken to verify the whole package.

This makes correction expensive and unsafe. Several maintained results are changed together, the original contradiction becomes unrecoverable, unaffected claims lose their evidence status, and later fit or worth decisions inherit a verdict that A.3.1.CC never established.

### A.3.1.CC:3 - Forces

| Force | Tension |
| --- | --- |
| Local correction | Repairing the claim at its owner preserves unaffected claims, while dependent claims may also need rechecking. |
| Construction and description | They must correspond for relied-on uses, while they remain different results with different tests. |
| Representation | A representation must expose what its use needs, while omission can be deliberate for another use. |
| Trial evidence | Actual Work can reveal contradictions, while failure can also come from situation, capability, support, or another direct relation. |
| Conformance | Named schemes can make checks repeatable, while scheme passage can be mistaken for practical adequacy. |
| Currentness | Editions and sources change, while a once-valid claim may remain syntactically consistent and practically stale. |
| Candidate status | Candidate accounts benefit from correction, while coherence must not launder them into admitted Methods. |

### A.3.1.CC:4 - Solution

This is a claim-to-basis comparison for Methods, descriptions, representations and support. Use A.10 for the relied-on evidence and each subject pattern for its positive claim. The local construction below identifies the consequential contradiction or missing basis and returns it to the maintained explanation that can be corrected.

Check one claim relied on for the named use against its declared basis, classify the result, and return any correction only to the maintained result that owns the defeated claim. Recheck the repaired claim while preserving every unaffected status and open question.

When the parts appear locally consistent but the required whole result still has no adequate explanation, use [B.1.5.EW §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew43---follow-constituent-and-encompassing-work) through §4.5 to work back from that result to the constituent contributions and their connections. For work already done or for a proposal, which required operation or connection would the available accounts leave unexplained? Bring the contribution, dependency and supporting basis into step 1 below. Then distinguish a missing construction, an omitted description and an unsupported claim before choosing a correction owner. Agreement among the available parts alone does not settle the whole-result question.

#### A.3.1.CC:4.1 - Pattern-Use Unfolding

Use steps 4–8 only for the claims and evidence that the named coherence question depends on. Use steps 10–11 only when the finding warrants a correction; agreement or an unresolved gap can be returned at step 12.

1. **Name the use at risk and the suspected gap or conflict.** Identify the reader or decision, the claim needed, its qualification window, and what would count as agreement, contradiction, missing information, or a stop. For a shared gap, check what each account and the combination were meant to supply. If that step lies outside all those uses, name what the proposed use still lacks. Keep that proposal separate from any claim you can check about the existing accounts (§0). Do not begin with “verify the Method”.
2. **Preserve the subject and status branch.** Identify the admitted Method under `A.3.1`, or keep the proposed whole as a candidate account. Keep Work, WorkPlan, description, representation, support, evidence, publication, and structure claims at their current statuses.
3. **Recover the maintained claim and owner.** Record the claim text or predicate, owning result, edition or occurrence, source or construction basis, intended use, and currentness condition. If ownership cannot be recovered, return `owner-not-recoverable` before editing several carriers.
4. **Check construction claims at B.1.5.CM.** Check what the whole must achieve and sustain under the stated rules and limits. Test component decisions, operation declarations and obtaining-relation claims separately. Cite the governing FPF predicate where needed rather than recreating its admission test. A failed construction claim returns to that B.1.5.CM result.
5. **Check the description at A.3.2.DE.** Check the MethodDescription for coverage, consistency, agreement with the admitted Method, navigation, evidence limits, omissions and stops. What must the description include under any agreed rules? Which performances would count as following it? Could someone follow it and still miss the intended result? Check each assertion on its own grounds. A report of one successful run can leave all three questions open (§4.4).
6. **Check representation-use results at the right owner.** At the point of difficulty, try the reader’s task with the actual diagram, table or text and the help promised there. To explain an actual attempt, check what help the reader received and used. Derive the step from the representation, the intended reader’s stated preparation and the help available at that point. If several readings fit, check what each warrants for the task. Compare this with the source account of the work. Trace any discrepancy to the affected representation and the rule that governs it. Recover a C.37 selection account when the claimed use relies on one or needs a cross-kind selection account. When the claim concerns a Method-specific organization of several uses, recover the [complete C.37.MP profile](../09-part-c---kernel-extension-specifications/100-c-37-mp---maintain-a-method-representation-profile.md#c37mp42---record-the-result), including its shared source and separate cross-use result. Test the affected claim group and any profile relation that depends on it. Apply the direct FPF tests for the view, mathematical correspondence, publication or structure at issue. If a test fails or cannot be completed, show where the representation fails that test or what prevents you from completing it. Keep claims that still have grounds. Reopen only the affected use and the connections between uses that depended on that result.
7. **Check support results at A.15.8.MS.** Use A.15.8.MS's result distinctions to identify the support claim being checked and the result that owns it. Test that claim against the evidence and return any needed repair there; one defeated claim is not a verdict on the whole support configuration.
8. **Use trial evidence to check the maintained claim.** From A.3.1.WT, recover the actual Work occurrence, performer, enacted admitted Method, situation, capability and support conditions, direct relations, result, burden, observation source, and evidence reach. Which claim does the observation bear on? How was this trial selected, and which uses, participants or conditions could the selection have missed? A success or failure does not by itself identify the owner. When several reports bear on the same operation, check them together (§4.1.1).
9. **Classify the finding.** Use `agreement-within-window`, `contradicted-claim`, `missing-information`, `failed-declared-conformance`, `stale-source-or-edition` or `owner-not-recoverable`. Name the claim. If the evidence still permits the claim and its opposite, identify the missing information. A conflict can defeat reliance on several reports together while leaving open which individual report needs correction.
10. **Select one correction owner.** Return the smallest correction to the result that makes the defeated claim. This can be a B.1.5.CM construction, an A.3.2.DE description, a direct C.37 use row, a complete C.37.MP Method representation profile, an A.15.8.MS result or the underlying representation result with its own governing pattern. If the trial report wrongly attributes an operation to a participant, correct the inference there (A.3.1.WT) and preserve the observations. Give independent findings from one observation their own correction owners.
11. **Repair and repeat the same check.** Preserve unaffected claims, statuses, evidence, and windows. Recheck the repaired claim against the same criterion under the same conditions. Revisit the evidence on which the comparison relied, including any new evidence supplied to close a gap. Show how the corrected account, with the same preparation and means, now supports the disputed step or justification. Use evidence of performance for a claim about actual use. If the use, subject, source, edition or criteria changed, start a new coherence use instead of calling the old check passed.
12. **Return the bounded result.** State the verified claim, correction or gap, owner, affected downstream uses, preserved claims, material use limits, and reopen condition.

##### A.3.1.CC:4.1.1 - Could all the reports describe the same work?

Start with the operation you need to attribute. Trace its input from whoever prepared it to whoever used it. What had each participant already received, and what changed before the next participant took over? For a choice, trace the alternatives as well. A proposed option may have been the only one left by the time the performer saw it.

Try to reconstruct one occurrence that satisfies all the reports. Where two reports refer to the same input at the same point in the work, use one value for it in both. Distinguish what a participant was supposed to do from what the participant did. One reconstruction establishes compatibility. Before crediting a participant, try to account for the same evidence with someone else performing the operation, with two participants sharing it or with everyone skipping it. Which contributions does the evidence establish across the accounts that remain possible?

If the reports cannot all be true, locate the conflicting claims (B.5.QD.CF:4.2). What would have to change for the reports to agree? Check whether setting aside a disputed claim leaves another conflict. Seek the combinations of corrections that would settle all conflicts relevant to the conclusion. Compare the possible explanations at the first point where they disagree about what someone received or did. Seek independent evidence at that point or in a later consequence that still distinguishes the accounts. Restoring consistency by dropping a claim gives you a question to investigate. Until the evidence settles it, withhold the joint conclusion and preserve any conclusions with independent grounds. See §4.4.1 for a way to find the claims to investigate and §5.3 for a conflict that every pair of reports leaves open.

#### A.3.1.CC:4.2 - Record the Result

| Result position | Required content |
| --- | --- |
| coherence use | Use at risk, reader or decision maker, relied-on claim, qualification window, agreement and stop conditions. |
| subject status | Admitted Method or candidate account, plus separately identified Work, WorkPlan, description, representation, support, and evidence results in scope. |
| maintained claim | Claim or predicate, owner, edition or occurrence, source or construction basis, intended use, and currentness. |
| comparison basis | What the whole must achieve or sustain under the stated rules and limits, description claim, selected representation rule, support premise, trial evidence, or declared conformance criterion used. |
| finding | Agreement, contradiction, missing information, failed declared conformance, stale source or edition, or missing owner; include the evidence reach. |
| repair routing | One maintained result to reconsider, smallest correction, unaffected claims and statuses, and downstream uses that must be rechecked. |
| rerun | Same-check result after repair, or the changed use or basis that requires a new check. |
| return | Verified bounded claim, corrected claim, or named gap; material use limits and reopen condition. |

Use the existing claim and finding records or a concise account that preserves these distinctions; the positions do not require a separate form.

#### A.3.1.CC:4.3 - What Changes in Practice

Even if the accounts agree, a team can find an operation or connection they were meant to explain but leave out (§4). Trace a contested claim to its grounds in the construction, description, representation, support or evidence. A conflict may rule out using several reports together before anyone can tell which is wrong (§4.1.1).

The correction becomes cheaper to review and safer to reuse. Unaffected claims keep their status, and later fit and worth judgments receive a repaired input rather than a package-wide confidence label.

#### A.3.1.CC:4.4 - Which account of the order needs correction?

What must come first for the intended use? Establish the required precedence from the way the result is produced, including the conditions under which either order works. Does the construction provide for that dependence? Which orders does the description permit? What could a participant following the selected representation do with the support actually available? Compare the answers for the same use, edition and conditions.

A claim that a guide ensures the required order fails if a participant can follow it and still reverse a required precedence. Trace the alternative to the first missing or conflicting instruction. If several orders are legitimate, check whether the guide must preserve all of them or may select one. For an account of a completed job, check what actually came first (§4.1.1). Correct execution can coexist with an inadequate guide. The performer may have obtained the missing instruction elsewhere.

Check the claim each source makes. A description that reverses the established order needs correction there. If it is accurate, apply the selected representation’s conventions to derive the order. Check which alternatives they still permit. An omission matters where the action depends on what the representation shows. Reconsider that representation and its selection for this use (§4.1, steps 5–7). After correction try the disputed choice again, including any obligation to stop. See the comparison of a description and a flow diagram in §5.2.

##### A.3.1.CC:4.4.1 - Which reports cannot stand together?

Agreement in pairs may rely on a different history for each pair. For a finite collection, hold the undisputed evidence fixed and try to account for all reports at once (§4.1.1). If even the fixed evidence admits no history, revisit that evidence first. Otherwise, if the reports conflict, set aside a report whenever the rest still conflict. Continue until removing any further report would admit a common history. At least one report in the remaining group must change if the evidence holds. A different removal order may expose another group.

To find all minimal ways to restore consistency by withholding reports, start again with the full collection. Try withholding each member of a conflicting group in turn. On each branch find a remaining conflict and repeat until a common history is possible or a conflict contains nothing you may withhold. If the fixed evidence alone conflicts, revisit its basis. Every successful choice must remove a member of each conflict it encounters, so one branch will reach it or a subset of it. Drop any successful set of removals that contains a smaller successful set.

This identifies alternatives to investigate. It only establishes fault in a particular report if that report cannot be true on the established evidence. Check any proposed correction itself against that evidence and the claims kept. See §5.3 for how an independent observation can settle attribution.

### A.3.1.CC:5 - Archetypal Grounding - Representation Difficulty in SSFD

In the [industrial study in A.3.1.FT §11](27-a-3-1-ft---qualify-method-fit-and-transfer.md#a31ft11---sota-echoing), practitioners in Project 32 found states and functions useful in analysing possible failures. They also had difficulty showing how a controller responds to a sensor. Both reports can stand. The question for correction is what the System State Flow Diagram (SSFD) was supposed to let them recover.

Take the [constructed timing question](27-a-3-1-ft---qualify-method-fit-and-transfer.md#a31ft5---archetypal-grounding---ssfd-situation-boundaries) separately. If the diagram must tell readers when the pulse is due, follow the same change from low to high under two interpretations. In the constructed trial in A.3.1.FT §5, the current reading calls for a pulse on that step and the preceding low reading does not. If the diagram admits both rules, it leaves the timing open. If readers need only know which signal level calls for a pulse, both rules can tell them that it is the high one. Suppose the source description gives the timing and only the diagram omits it. Restore the link in that view and try reading the two steps again (§4.4). If the diagram was offered only to identify possible failures, the same omission need not contradict its claim.

For Project 32, recover the claim and its intended use before locating any defect (§4.1, steps 3 and 6). Check the selection of the representation at C.37 where the use depends on it. If several uses are meant to work together, recover the complete C.37.MP profile. Which use and which connections depend on the disputed representation? The project report leaves that open.

Correct a defeated claim about what the representation reveals where that claim is made. Revisit the links that relied on it. A defect in the construction belongs at B.1.5.CM, one in the description at A.3.2.DE. If the claim cannot be traced, return `owner-not-recoverable`. If the sources are known but the cause remains open, seek the evidence that could locate it.

Project 11 records a different application and many reported results. It is neither the counterfactual for Project 32 nor proof that the same representation claim was coherent there. The 41-report set and its 95 reported benefit instances concern later evidence use; they do not erase the Project 32 difficulty or establish practical worth inside A.3.1.CC.

#### A.3.1.CC:5.1 - EC-417 Early Stop

The [full EC-417 application](../04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference169---choose-the-method-development-result-needed-for-release-ec-417) supplies the receiving problem, alternatives, calculations and the distinct limits used below.

In the B2 proposal the team may integrate using provisional supplier evidence, while safety closure requires reconciliation with the signed edition. Suppose a summary diagram labels the provisional integration bundle “ready for safety closure.” An engineer can correct that label to “eligible as provisional input to integration under B2”. Safety closure still requires the signed comparison. Recheck the release views that used that label. This repairs a claim about the proposed method before its first trial.

#### A.3.1.CC:5.2 - Which account of the review omits an operation?

Apply §4.4 to the constructed [A.3.1.WT §5.4](25-a-3-1-wt---design-and-interpret-a-method-work-trial.md#a31wt54---what-survives-a-change-to-the-calibration-report) trial of admitted `M-Unit-Review-1`. Construction result `CCR-UR-1` states that unit identification and normalization precede tolerance comparison. MethodDescription edition 4 says the same and exposes the unresolved-mismatch stop.

One current action is at issue: `Reviewer-17` must use the flow representation to guide pre-release unit review. The use relies on C.37 selection result `C37-UR-Flow-4`, whose claim about that action is now checked. The result identifies that Method and description edition, requires unit identification, normalization before tolerance comparison, the comparison branch, and the unresolved-mismatch stop, and uses governed representation result `REP-UR-Flow-4`.

The claim is that the representation exposes those operations in order for the named review action. A.2.4 classifies the intended preparation use; A.10 path `P-UR-Flow-4` carries the current-edition premise with `RelianceDisposition=pass` for the review window. Receiving task criterion `UR-PreRelease-Guide-4` permits use only while those claims remain exposed. The row omits unrelated support-edition detail, preserves Method, description, representation, and Work status, is `select` for that action, and returns a missing exposure to the direct representation governor and this use row.

A.15.8.MS supplies the current conversion table used in `W-Disc-1`.

The trial evidence records that `Reviewer-17` compared the readings in common units and stopped release. Inspection of `REP-UR-Flow-4`, however, shows identification followed directly by tolerance comparison. It omits normalization. The construction claim, description claim, support edition, and observed Work agree within this slice. The contradicted claim is the `C37-UR-Flow-4` exposure claim for its action. This one use needs no C.37.MP profile.

Return `CORR-C37-UR-1` to the owner of the flow representation and its use row. For the commissioned pre-release review, restore the normalization step before tolerance comparison and show where an unresolved mismatch stops release. Follow the permitted paths. Each tolerance comparison must come after normalization, and every unresolved mismatch must lead to a stop before release. If the owner retains the view for a smaller task, identify that task in the row. The original reviewer still needs a qualifying guide or an agreed change to the commission. Preserve `M-Unit-Review-1`, MethodDescription edition 4, `W-Disc-1`, its task result and the conversion-table support result. The trial establishes what this reviewer did with the help actually available.

| If the observed defect were instead... | Owner to reconsider | Result not to change automatically |
| --- | --- | --- |
| The problem called for normalization, but the admitted construction omitted it. | The B.1.5.CM account of what the whole must deliver or of how its parts deliver it, wherever the omission occurred. | A.3.2.DE and every affected direct C.37 use row or complete C.37.MP profile until their own action claims and dependent cross-use relations are checked against the changed construction. |
| MethodDescription edition 4 reversed the declared operation order while construction and Work supported the original order. | The affected A.3.2.DE description claim and edition. | Method identity and the Work occurrence. |
| The reviewer retrieved a superseded table with an incorrect conversion offset, while construction, description and representation were correct. | The affected A.15.8.MS edition, retrieval, or named-user task result. | B.1.5.CM construction and every unaffected direct C.37 use row or complete C.37.MP profile. |
| The sources are known but the evidence cannot distinguish these faults. | Return `missing-information` and name the comparison needed. | Keep the sources intact. Suspend conclusions that require the unresolved comparison. |
| The disputed assertion survives only as a quotation with no traceable source. | Return `owner-not-recoverable`. | Preserve maintained results until the source can be identified. |

#### A.3.1.CC:5.3 - Could the reviewer have compared the readings without converting them?

Consider a separate trial. A service receives a pair of readings, one in degrees Celsius and one in kelvins, and sends them to a reviewer. Only the service and the reviewer can convert the readings. Three reports concern one numerical comparison.

1. The reviewer compared two readings in a common unit.
2. The service delivered readings in different units.
3. The reviewer compared the readings exactly as delivered, including their units.

Reports 1 and 2 allow the reviewer to have converted a reading. Reports 1 and 3 allow the service to have converted it. Reports 2 and 3 allow a comparison of the original numbers without conversion. By §4.4.1, accepting all three would require the readings at comparison to have both matching and different units.

Each pair admits a common history, so removing any one report restores consistency. Which report needs correction? Recover the values and units at delivery and at comparison for that run. Suppose independent records show the same correctly converted pair in kelvins at both points. Report 2 is wrong. The service supplied the conversion before the reviewer received the readings. The numerical comparison may still be correct. This run leaves open whether the reviewer can spot a mismatch unaided. If that matters, look first for a record of the reviewer’s response to readings in different units, with the original labels and no hint. Observe another such attempt only if needed (A.3.1.WT:4.1.2).

### A.3.1.CC:6 - Bias-Annotation

| Bias | Likely drift | Repair |
| --- | --- | --- |
| package-coherence bias | One local contradiction becomes a verdict on the whole Method package. | Bound the claim, use, owner, and window before checking. |
| document-owner bias | The document displaying a claim is edited even when construction or support owns it. | Recover the maintained result and direct governor. |
| success-verifies-all bias | One favourable Work occurrence verifies construction, description, representation, and support together. | Ask which named claim the observation bears on. |
| conformance-as-performance bias | Description-side conformance becomes fit or effectiveness. | Keep scheme passage inside the declared description use. |
| repair-fanout bias | The same correction is copied into every upstream carrier. | Route each contradicted claim to one owner; create separate findings only for separate claims. |
| source-authority bias | A published report is treated as direct admission and owner identification. | Preserve the evidence path and return missing occurrence or owner facts. |

### A.3.1.CC:7 - Conformance Checklist

- [ ] The use at risk and one claim relied on for that use are named.
- [ ] The Method is admitted or the proposed whole remains a candidate account.
- [ ] Construction, MethodDescription, representation, support, Work, and evidence results retain separate identities and statuses.
- [ ] The claim owner, edition or occurrence, intended use, source, and currentness window are recoverable, or the missing owner or comparison basis is explicitly returned.
- [ ] Any trial evidence used is qualified for the named claim. When several reports support an attribution, the check covers what they allow together and who else could have done the work.
- [ ] Agreement, contradiction, missing information, failed declared conformance, staleness, and missing owner are not merged.
- [ ] Every correction returns to one maintained result and preserves unaffected claims.
- [ ] A repaired claim is rechecked against the same basis, or a changed basis starts a new use.
- [ ] The conclusion is limited to the claims checked; any stronger receiving claim retains its separate basis.

### A.3.1.CC:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “The trial failed, so rewrite the Method.” | Identify which maintained claim, if any, the trial evidence contradicts, considering the relevant situation, capability, support and direct-relation conditions. |
| “The standard checklist passed, so the Method is coherent.” | State the declared conformance use and its limits relevant to the intended decision. |
| “Fix the diagram and the description together.” | Determine which claims, if any, are contradicted and route each correction to its owner. |
| A reported difficulty with a representation proves the Method inconsistent. | Recover what users had to decide from that representation and what it was meant to show. Test the relevant claim (§4.1, step 6). See §5 for the limits of the Project 32 report on SSFD. |
| “No contradiction was observed, so coherence is proven.” | Return agreement only for the claims, evidence, and window checked. |

### A.3.1.CC:9 - Consequences

A practitioner can locate a shared omission or an incompatibility, identify the conclusions still supported and trace which later decisions are affected. Where a claim is refuted, return the correction to the result that makes it and check the repaired claim in use.

The cost is explicit ownership and comparison recovery. Some checks end with a missing owner or missing basis, and a team may have to preserve several plausible defect locations instead of choosing the easiest file to edit.

### A.3.1.CC:10 - Rationale

Method construction, description, representation, support, and trial evidence are coupled by use but are not interchangeable. Their claims can agree, disagree, or become stale independently. Returning each correction to one maintained owner protects that independence and keeps coherence separate from Method admission and effectiveness assessment.

The same evidence may support several checks, but its use relation is different in each. Treating evidence as a common source rather than a common verdict lets later fit and worth decisions reuse it without inheriting A.3.1.CC's scope.

### A.3.1.CC:11 - SoTA-Echoing

| Source | Contribution | Boundary and practitioner implication |
| --- | --- | --- |
| Ralyté, Koutsopoulos, and Stirna, [verification, validation, and evaluation of modeling methods](https://doi.org/10.1007/s10270-025-01304-2), §§3, 6.1.1 | **Adapt.** One exercise can reveal a defect in how the method was built and a limit on its use. Ask which claim each observation tests (§4.1, steps 4–8). | The authors describe overlap in practice. Assigning one name to the whole exercise can hide a second finding. Trace each finding to its own grounds before making a correction (§5). |
| [ISO/IEC/IEEE 24774:2021](https://www.iso.org/standard/78981.html), scope | **Compare.** Where agreed, use the elements and rules for a process description and its views. Recover separately the criterion for following that process (§4.1, step 5). | The scope leaves performance and output assessment open. A description can meet its rules while a permitted order of work defeats the intended use. Test that order in §4.4. |
| Cash, Daalhuizen, and Hekkert, [method efficacy and effectiveness](https://doi.org/10.1016/j.destud.2023.101204), §4.2, Fig. 3 | **Adopt** the search for the evidence and sample behind each claim (§4.1, step 8). The review found efficacy claims supported by reports that left the sample unclear. | Checking the selection costs more than collecting the verdicts. Where the claim extends beyond the observed work, [test the grounds for extending it](27-a-3-1-ft---qualify-method-fit-and-transfer.md#a31ft41---pattern-use-unfolding) before ascribing a failure to the Method. |

### A.3.1.CC:12 - Relations

- B.1.5.CM supplies construction commitments and obtaining-relation results; A.3.2.DE supplies MethodDescription claims and use coverage; C.37 supplies one-action representation-use results; C.37.MP supplies complete Method representation profiles for several unlike Method-related actions, with their action rows and separate cross-use result; A.15.8.MS supplies task, support, collection, edition, publication, relation, test, and reliance results. Each governs its own claim. Test any claim that the representation qualifies as a view, supports a calculation or has been published under the FPF pattern for that claim (§4.1, step 6).
- A.3.1.WT supplies occurrence-level observations and gaps. It neither identifies the correction owner automatically nor establishes coherence.
- A.3.1.FT consumes coherent-enough claims and situation evidence for fit or transfer. C.11.MV consumes results and evidence limits for practical worth. Neither conclusion is returned by A.3.1.CC.
- `A.3.1` governs Method admission; `A.10` governs claim-bound evidence use; `C.2.1` governs episteme and edition identity; `E.17.0` governs view conformance; `A.22` governs selected structures. Cite the direct governor for every other predicate checked.
- A.3.1.MV receives a variant question only when a proposed repair changes reusable Method semantics; a document, representation, support, or local Work correction alone does not identify a Method variant.

### A.3.1.CC:End
