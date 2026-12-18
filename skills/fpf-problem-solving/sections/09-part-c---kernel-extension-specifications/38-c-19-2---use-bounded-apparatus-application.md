## C.19.2 - Use-Bounded Apparatus Application

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative

### C.19.2:0 - Use this when

Use this pattern when a method, model, formalism, assurance technique, ontology or other apparatus is available and you need to decide how much work to put into configuring and applying it. You may already have selected one method or still have a choice among several.

**First useful move.** What can you already establish for the present use? Identify the result needed, how dependable it must be, which constraints apply and how long or how often you expect to use it. Check what earlier work supplies. Identify any performance agreed in its own right. Estimate the work still needed and what further setup would buy over that period.

**Not this pattern when.** If an adequate way to obtain the result is still unexplained, use `C.39`. If usable material needs feasible variation and examination, use `C.40`. Use `C.18` when the question concerns the generation account or archive/front stewardship. If the live question is a local choice over an existing option set, use `C.11`. If the blocker is an ontology conflation, use `A.7.1`; if it is a material conflict among FPF premises, use `A.7.2`.

The primary reader is an engineer, method or model selector, or technical lead. Use the instructions below to guide bounded application; the problem-facing result remains with the pattern that defines or tests it. Reader position, guidance and performed Work have different meanings. Section 4.1 gives the identity-bearing conditions when a claim about a Method, MethodDescription or dated Work is needed.

### C.19.2:1 - Problem frame

An engineer can have several methods at hand and still be unsure whether to use an earlier result, run a method again or invest in a different configuration. A change in the way a result will be used can settle that question even when the request sounds the same. For example, a relation name that distinguishes two roles for one team may become ambiguous when two teams exchange records. Find out which distinction the new users rely on before choosing what to change.

The concern is one bounded apparatus application for one declared use and horizon. The apparatus retains its direct kind; this pattern does not introduce a generic `U.Apparatus` kind. The application question is distinct from candidate generation, local choice, planning, performed work, and the domain result.

### C.19.2:2 - Problem

Without a use-bounded application method, users make two symmetrical mistakes. They configure an entire rich basis because it is available, or they keep a lightweight path after recurrence, automation, transfer, or consequence would repay a more capable configuration. They may also call candidate generation “choice”, call a choice record a work plan, or treat an application note as the practical result.

The practical loss depends on what the participants need. A working configuration may leave a question unanswered. An answer may leave an agreed test outstanding. Establish which part of the work is complete and which part still needs a performer.

### C.19.2:3 - Forces

| Force | Tension |
|---|---|
| Early value vs richer assurance | A useful result should arrive before exhaustive configuration, but higher consequence may justify deeper setup. |
| One current path vs live alternatives | Inventing rivals creates bureaucracy; ignoring genuine alternatives can lock in avoidable cost or loss. |
| Local economy vs reuse | One-off work favors a small path; repeated work can amortize configuration and improve transfer. |
| Direct kinds vs shared comparison | Unlike candidates must retain their kinds while being compared against one declared use and guarantee. |
| Guidance vs actual work | The instructions guide configuration or application; their description does not perform it. |

### C.19.2:4 - Solution

#### C.19.2:4.1 - Identify the use, apparatus, method, performer and result

Before choosing how to proceed, identify what the application involves.

1. **Declared use:** the practical question, direct result kind, claimed guarantee, non-negotiable constraints, and horizon.
2. **Selected or candidate direct-kind object:** the method description, model, ontology module, formal technique, or other governed object being considered.
3. **Application guidance and Method:** use this pattern’s instructions to guide the application. When identifying a particular Method, apply A.3.1. Treat a claim-bearing episteme as its `U.MethodDescription` only when A.3.2 establishes that the already admitted Method is its EntityOfConcern and it makes substantive claims about that way of doing. Using the guidance does not itself require that classification.
4. **Performer and work:** when a claim identifies particular dated configuration or application `U.Work`, recover the admitted performing `U.System` through A.13 and independently admit the Work under A.15.1, including its enacted Method under A.3.1. Add F.6 afterward only when the present use needs precise assignment-bound attribution. In a short account, expose assignment identity, species, participants, or attribution detail only when the use relies on them, attribution is ambiguous, or source wording must be repaired.
5. **Problem-facing result:** the domain, engineering, assurance, architecture, or other subject-pattern result inspected after the work.

A person or an AI system can read these instructions and also perform the work. To attribute a particular performance, establish who actually carried it out.

#### C.19.2:4.2 - Select the application branch

**One current apparatus.** For a selected model, tool or technique, identify the method of applying it. Identify its operations, the inputs and settings it accepts, the result it supplies and the guarantee it supports. No `OptionSet` or `ChoiceResult` is needed for this path.

**Decide what earlier work can supply.** Identify the result needed now. For a conclusion, trace it back to the quantities, observations or assumptions that support it. Which of them could have changed since the earlier application? Use the method to determine how the change could affect the conclusion. For a decision at a threshold, for example, current bounds may place all the values on the same side of the threshold even when the earlier estimate is out of date. That can settle the decision. A request for a new estimate would still call for a value with the stated precision.

When the earlier result covers only part of the use, keep the part that still holds. Identify what remains to be established. For example, if two plausible input values lead to different decisions, ask which measurement would tell them apart at the precision available. Use the existing configuration where it supports that work. For extra setup, establish what it enables, whether it fits the budget and how often it will help.

**Check what was commissioned.** An agreement can specify a result, an operation or both. An independent repeat, for example, can supply evidence about reproducibility. Use the earlier result for comparison and perform the repeat as agreed. Where a different procedure would serve the purpose, check whether the terms allow it and who can agree to a change (A.11.OP §4.4).

**Candidate generation or reframing.** If no adequate current object is available, use `C.39` to develop a missing explanation of how to obtain the result, or `C.40` to vary usable material and examine the difference. Use `C.18` when generation-account or archive/front claims are needed. The declared use and eligibility basis can guide that work.

**Local choice.** Only when two or more already-available eligible alternatives, or another genuine local-choice question over a live set, are current, use `C.11` for `OptionSet`, `ChoiceRule`, probing, and `ChoiceResult`.

**Post-choice enactment.** For a singular selected direct-kind object, use `A.15.2` to plan its application when a plan is needed and `A.15.1` for the dated application Work. `C.24` is the pattern for sequencing, budgeting, checkpointing, and replanning only when the application involves tool-call work.

#### C.19.2:4.3 - Admit candidates by one use-bounded predicate

`UseBoundedApparatusCandidateEligibilityPredicate@Context` is a local eligibility predicate, not a U-kind, relation kind, or candidate-generation method. A candidate is eligible only when it has a credible adaptation path to the same declared use, direct result kind, claimed guarantee, scope and horizon, and non-negotiable constraints. A candidate that cannot meet one of those values stays outside the current option set rather than becoming a “weaker” member of it.

When a participant questions an existing or proposed guarantee or a restriction on how to obtain it, identify who relies on it and what could go wrong without it. Use `C.11.DUA` to appraise its contribution, burden and current force. Evaluate candidates under the terms in effect for this use. You can estimate the effect of a proposed change now. Use the revised terms for actual selection once the governing parties or authority put them into effect.

Apply `C.11` to the current comparison. If the evidence or the holder’s priorities leave a requested choice open, return the supported comparison, the outstanding question and who can settle it. A completed `ChoiceResult` has one of four forms:

- `choose now` names the selected option or a set the task accepts, distinguishing ties from incomparability;
- `reject current set` returns to a named candidate-generation pattern or closes with no current application;
- `probe again` retains one probe and its epistemic budget because it can still change the choice;
- `reroute` names the neighboring question and its subject pattern.

These four dispositions cover the current `C.11` results. “Configure the rich basis”, “adapt again” and “use a lighter method” describe options or plans. When several ways remain, establish which one to use before relying on a particular application.

#### C.19.2:4.4 - Perform the bounded application

1. State the practical use, direct result kind, claimed guarantee, constraints, horizon, and current apparatus state.
2. For an already selected apparatus, check its configuration and conditions of use (§4.2). Under `A.3.1`, determine whether the original Method admits the proposed inputs, parameters, operations, required participants, result and acceptance conditions. If a defining condition changes, identify the revised way of doing the work or state what remains unresolved. Use the subject method to establish what guarantee the revised procedure supports. If candidates are missing, use `C.39` for an unexplained way to obtain the result or `C.40` for feasible variation and examination of usable material. Add `C.18` when a generation account or archive/front claim is needed.
3. When alternatives are current, identify them by their direct kinds and apply the shared eligibility predicate.
4. For each way of applying the apparatus under consideration, establish what has already been learned, supplied, integrated or checked and what still has to be done to obtain the stated guarantee. Estimate the remaining effort. An existing configuration that suffices needs no further setup.
5. Compare only the dimensions that can change the current path for the declared use and horizon. These may include time and budget, prior exposure, post-threshold efficiency, transfer, retention, interoperability, downside and reversibility; use their subject-pattern values when needed. Do not compress them into an undeclared scalar.
6. Use the current comparison at the strength it supports (§4.3). If the choice remains open, give the holder the supported alternatives and the premise or priority needed to decide. A completed `C.11 ChoiceResult` may identify a worthwhile probe or another decision. A rejected set leaves no selected application. When a set is accepted, distinguish ties from incomparability and establish who may choose a member for use.
7. If the result is already supported, check whether you can deliver it now or have to complete an agreed operation first. Deliver the result on those terms and perform any remaining work, including a separately commissioned application. If you cannot carry it out, identify what is missing and which part remains open. Use A.15.2 when a plan is needed and C.24 for tool-call planning. A precise claim about dated Work uses the performer and admission conditions in §4.1.
8. Inspect the result against the criterion for this use. For another application, check that the accepted method, inputs and assumptions cover its conditions. To establish that the recipient can apply the method with a stated degree of help, examine that recipient’s own performance under those conditions. Keep an application or configuration note when reuse, dispute, automation or consequence makes it useful.

#### C.19.2:4.5 - Stop and reopen

Stop when the result is good enough for the stated use and guarantee, the agreed work is complete and further setup offers too little benefit to justify its cost. Apply any agreed changes to the work, including a waiver, when they take effect. A different use or period of use may justify a different configuration.

Reopen when a consequential counterexample, failed result, changed use or guarantee, changed recurrence horizon, new candidate path, automation need, or changed adaptation cost alters the lawful path. Reopen only the affected application, candidate, choice, plan, or work question under its subject pattern.

### C.19.2:5 - Archetypal Grounding

**Example of deciding when repeated use repays setup.** A fleet operator expects 400 maintenance handoffs in a year. At each handoff the receiving team must be able to tell which decision concerns which occurrence of maintenance, including repeated work on the same asset. It needs an audited record (an episteme) with agreed safety and interoperability guarantees. Two Methods meet those conditions, one based on an ontology and one using local records. Both have descriptions the team can use. A proposed spreadsheet macro merges occurrences that share the asset identifier. It fails the identity check before costs enter the comparison.

For this planning example, both eligible Methods satisfy the same guarantee and other constraints. The team can spend up to 40 hours on setup and chooses the Method with the lowest total expected effort over the handoffs. The estimates include learning, review and integration. The ontology-backed Method takes 40 person-hours initially and 6 minutes per handoff. The lighter local Method takes 2 hours initially and 14 minutes per handoff.

| Horizon | Ontology-backed Method | Lighter Method |
| --- | --- | --- |
| 400 handoffs | 40 + 400 × 6/60 = 80 hours | 2 + 400 × 14/60 = 95 hours 20 minutes |
| 100 handoffs | 40 + 100 × 6/60 = 50 hours | 2 + 100 × 14/60 = 25 hours 20 minutes |

The extra 38 setup hours cost 2,280 minutes. At 8 minutes saved per handoff, both Methods take the same total effort at 285 handoffs. For 400 handoffs the team selects the ontology-backed Method (`choose now` under C.11), saving an estimated 15 hours 20 minutes. For 100 handoffs it would select the lighter Method.

**What can the team reuse from this calculation?** Suppose the planner revises the annual forecast to between 320 and 360 handoffs before either setup starts. If the same guarantees and effort estimates hold, even 320 handoffs repay the setup. The earlier calculation still settles which Method saves effort. For staffing, recompute the workload. The ontology-backed Method would take 72 to 76 hours including setup, down from 80. Now consider a forecast that spans counts both below and above 285. Each Method saves effort for part of that range. Find out whether a better forecast could change the choice enough to justify obtaining it (C.11.DUA). When the same team later considers switching after setup, compare the effort still ahead (C.42 §5.1).

**What work does the cost estimate cover?** In this example a maintenance-information System performs the configuration and application Work. A maintenance-decision System separately performs the decision Work using the selected Method. For each claim about dated Work, assume the performing System has been identified under A.13 and the Work independently admitted under A.15.1. Include the staff time for both kinds of work in each estimate, counting any shared work once. The cost comparison needs no assignment details. For a later question about who acted in a particular assignment, use F.6 with that A.13 assignment.

In the example’s account of the result under A.6.1, the team identifies `MaintenanceDecisionApplication-1` as an application of `DecideMaintenance` declared by `MaintenanceDecisionMechanism-E1`. The application returns `AuditedMaintenanceDecision-1` under `DecisionResult`. Establishing which Work produced a particular record would take evidence of that production. To check the savings forecast, compare the setup and effort per comparable audited handoff with the estimates and verify the promised guarantees. Revisit the choice if the evidence changes the comparison.

**Example of using one method for a local naming decision.** A team already distinguishes the agent that submitted a record from the agent that approved it. A column headed “owner” is used only to look up the submitter. The team verifies that the column identifies the submitting agent, including when another agent approved the record. The team labels the column “submitted by” in that view. This reversible change uses the existing distinction without opening a choice among methods. If another team later needs the approver too, check whether the records identify that agent independently. A new label can expose an existing distinction. Collecting a missing observation is a different job.

**Example of when to stop configuring.** If the method, state kinds and actions are clear and the gap is a missing observation, return to measurement and evidence work. Determine whether the observation can still be obtained and what can be concluded without it.

### C.19.2:6 - Bias-Annotation


The main bias is prestige-by-apparatus: richer form, newer tooling, or familiar terminology is treated as practical superiority. The mitigation is one declared result and guarantee, direct-kind candidates, adaptation/work cost, and a positive one-apparatus path. A second bias is automation optimism; cheaper computation does not erase evidence, human attention, integration, or consequence review.

### C.19.2:7 - Conformance Checklist

| ID | Check |
|---|---|
| `CC-C19.2-1` | Identify the use, result, guarantee, constraints, horizon and any separately agreed performance. What would a different use of the same result change? |
| `CC-C19.2-2` | A current single-apparatus case proceeds without a fabricated `OptionSet` or `ChoiceResult`. |
| `CC-C19.2-3` | Candidate generation, local choice, planning, tool-call planning, dated work, and direct result retain their subject patterns. |
| `CC-C19.2-4` | Every candidate retains its direct kind and satisfies one explicit eligibility predicate for the same use and guarantee. |
| `CC-C19.2-5` | A completed `C.11 ChoiceResult` has one of the four stated dispositions. An unfinished comparison identifies the outstanding premise or decision. |
| `CC-C19.2-6` | The intended-reader position, guidance, any independently identified `U.Method` and qualifying `U.MethodDescription`, performing `U.System`, dated `U.Work` and problem-facing result remain distinct. Every precise performer has an A.13 core, and the Work is independently admitted under A.15.1. F.6 is required only when the receiving use also needs precise assignment-bound attribution. A short projection exposes assignment identity, species, participants, or attribution detail only when that use relies on them, attribution is ambiguous, or source wording must be repaired. |
| `CC-C19.2-7` | What does earlier work still supply? Identify the evidence for that judgement, any outstanding application and when you can stop. What would you do differently for each reason to reopen the work? |
| `CC-C19.2-8` | Candidates retain their direct kinds and comparisons use declared, admissible operations. |

### C.19.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
|---|---|
| Configure everything because the apparatus is available. | Identify the conclusion or performance still needed and the setup that could supply it at worthwhile cost. |
| Invent a rival to make the method look comparative. | Use the one-apparatus path until candidate or choice work is current. |
| Call candidate generation a choice. | Use `C.39` to explain a missing way or `C.40` to vary and examine usable material; let `C.11` operate on the existing eligible set. Add `C.18` when the generation account or archive/front claim matters. |
| Treat the apparatus-choice `ChoiceResult` as an application plan or the problem-facing result. | Keep selected object, plan, dated work, application note, and domain result separate. |
| Let a `U.MethodDescription` episteme, its described Method, a plan, option row, publication, or reader position perform Work. | State in ordinary language that an admitted System performs dated Work using the Method. Recover its A.13 core and independently admit the Work under A.15.1; add F.6 only when the present use needs precise assignment-bound attribution. Expand assignment and attribution detail only when that use needs it, attribution is ambiguous, or the source wording must be repaired. |
| Rank heterogeneous candidates under one hidden “depth” score. | Preserve direct kinds and compare only declared use-bearing dimensions without hidden scalarization. |

### C.19.2:9 - Consequences

An existing result can settle a decision while the cost or value of an additional application remains open. The practitioner can now state what would justify another run or a change in setup and compare that contribution with the work involved. Repeated use or a stronger guarantee can favour a different configuration.

### C.19.2:10 - Rationale

Application is the common job; selection is conditional. Starting from application preserves the frequent case in which a subject pattern is already selected and only the next useful adaptation matters. When alternatives are real, existing generation and choice patterns provide better result semantics than a fifth local decision vocabulary. Direct-kind discipline prevents an umbrella comparison word from becoming a new ontology.

The aphorism is: **make the apparatus earn its setup work.**

### C.19.2:11 - SoTA-Echoing

| Practice question | Current practice and source | FPF alignment | Disposition |
|---|---|---|---|
| How much reasoning effort repays its cost? | Resource-rational analysis ties computation to action value under bounded resources (Lieder & Griffiths 2020, with Russell & Wefald 1991 as lineage). | The useful-result threshold and non-dominated next move govern setup and application work. The repeated-handoff and one-off cases show the practical difference. | **Adapt.** FPF retains multiple separately defined dimensions rather than one universal value-of-computation scalar. |
| Should ontology/formality be complete before use? | Demand-driven incremental formalization starts from useful work and deepens when use repays it (Shipman & McCall 1999 as a historical HCI/knowledge-base precursor). | The one-apparatus path allows value before total configuration, with reopen on recurrence, failure, automation, or stronger guarantee. | **Adopt as continuing lineage.** No HOS tool or single formality ladder is imported. |
| Do different questions warrant different apparatus and outputs? | Current competency-question work distinguishes purposes and expected products rather than imposing one ontology checklist (Keet & Khan 2024). | Eligibility is tied to one declared use/result/guarantee; the pattern does not universalize one method or checklist. | **Adapt.** Question differentiation changes candidate eligibility and return. |
| How should concern and purpose constrain a model or architecture description? | ISO/IEC/IEEE 42010:2022 keeps concerns, stakeholders, viewpoints, and architecture descriptions explicit without prescribing one tool. | Declared use, guarantee, and direct result keep apparatus application purpose-bound while subject patterns retain their kinds. | **Adapt.** Use the purpose/concern discipline without importing architecture-description ontology into every apparatus. |

These sources change the positive method: the user starts from a result, may obtain value before total configuration, opens choice only for a live set, and reopens when use economics or guarantee changes.

### C.19.2:12 - Relations

- **Coordinates with:** `C.39` for a missing explanation of how to obtain the result; `C.40` for feasible variation and examination; `C.18` for the generation account and archive/front stewardship; `C.19` for explore/exploit policy over still-live candidate pools; `C.19.1` for scale-amenable bearer preference; `C.22.1` for adaptation signatures; `E.23` for repeated improvement; and `C.31.ASAP` for architecture-scale preference.
- **Uses conditionally:** `C.11` only when a local-choice question over a live eligible set exists. It consumes, but does not extend, the four `ChoiceResult` dispositions.
- **Hands off enactment to:** `A.15.2` for work plans, `A.15.1` for dated work, and `C.24` only for tool-call enactment planning. The domain pattern contains the defining content for the practical result.
- **Description-level specialization:** `A.7.1` narrows the method claims stated here for consequence-guided ontology analysis. It retains the declared use, problem-facing result, claimed guarantee, horizon, useful threshold, separation among plan, Work, and result, stop, and reopen. It retains the candidate and choice branch only when that branch is triggered. This wording adds no relation occurrence between the described Methods and asserts neither `U.SubkindOf` nor a world relation.

### C.19.2:End
