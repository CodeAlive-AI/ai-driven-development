## B.3.4 - Can Earlier Evidence Still Support This Use? — Evidence Decay and Epistemic Debt

> **Status:** Stable

### B.3.4:1 - Problem Frame

**Use this when.** Decide whether earlier evidence can still support a named use, or design the way a recipient will notice and act on a consequential change. Start with the claim, the use and when the decision must be made. For a question about past reliance, distinguish the conditions that held then from what the decision maker could know at the time.

Trace which part of the earlier argument the intended use still needs. Check for a change in the use, in the assessed object or in a dependency of the argument, even before review falls due (§§4.1, 4.5, 10).

**Practical gain.** Reconsider the affected support in time to change the decision, while retaining useful results whose relevant premises still hold.

**Ordinary boundary.** If the information you have still supports the claim and permits the intended use, keep the result. The age of the report alone calls for no new test or certificate. Check separately whether a review is due, whether an authorization or qualification has ended and whether someone has undertaken to perform another check.

### B.3.4:2 - Problem

How can a team notice obsolete support without treating elapsed time as automatic loss of truth, measured risk growth or loss of every use of an evidence carrier?

Three failures matter: a changed load-bearing premise remains unnoticed; a fresh but irrelevant result creates false reassurance; or repeated checks of unchanged premises displace protective maintenance that could change the outcome.

### B.3.4:3 - Forces

| Force | Tension |
| --- | --- |
| Stable inference and changing premises | A valid derivation remains valid under its premises, while those premises may cease to describe the receiving situation. |
| Needed review and finite capacity | A timely inspection can prevent harm; an unnecessary repeat can displace it. |
| Visible warnings and alert noise | A recipient needs action-changing limits, not a warning for every old carrier. |
| Present force and possible amendment | A reviewer can recommend changing a rule that still governs the work. |

### B.3.4:4 - Solution

*Who still needs this finding, and for what? What could make it cease to apply? What other grounds might still suffice? How would we notice the change while we can still act? What is due even if the finding stands?*

Qualify currentness at the claim and receiving use. Trace changes to the conclusions or grounds they can affect. Carry out reviews that remain due even where the conclusion stands.

#### B.3.4:4.1 - Locate the condition that can change reliance

Identify the claim the recipient wants to rely on. Which assumptions or observations supported it? What could have changed while the report stayed the same? Check the configuration, operating range, measurement qualification or other dependency that could affect the answer for this use.

Use time-based review when a deterioration model or review policy warrants it. Use event-, dependency- or condition-based reconsideration when those define applicability. A newly discovered failure mode may reopen a result before a review date. A calendar reminder may instead find that the result remains applicable without a new experiment.

**When could the old result cease to help?** Start with a decision that could become unsound. Hold the assessed component fixed and vary its use in the assembly. Trace the first premise that could fail to what would reveal the change. A proposed use can already exceed the assessed range. Return that fact [while planning](../09-part-c---kernel-extension-specifications/141-c-41-of---fit-a-checklist-to-its-occasion-of-use.md#c41of41---locate-an-occasion-that-can-change-the-work). For a change during use, work back from when a response could still take effect. Who could distinguish the change in time? Follow [detection through to its effect](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4345---connect-choice-to-an-effect-that-can-occur-in-time). If a change could come and go unnoticed, consider a record made when it occurs or a restriction that remains effective throughout the gap. A dated observation can still settle a question confined to that date.

Distinguish three judgements. Does the evidence apply? Does it suffice for this claim? May the recipient act on it now? Establish separately which review rule applies, when a further check falls due and what the recipient can do pending that check (§4.4, examples in §10).

#### B.3.4:4.2 - State what each date bounds

Use `valid_until: ISO-8601-date | null` when the claim or rule has a calendar boundary to convey. Name what the date bounds. A review date tells the reviewer when to reconsider the result. A rule may also suspend use if the review is overdue. A qualification, a permission or access to a resource may end on its own date. Where dates differ, attach each to what it governs.

An absent or `null` value supplies no date from this field. Look for other limits in the evidence or terms of use, including events that would bring the permission or qualification to an end. No separate explanation is needed merely because that field is empty.

For a retrospective question, locate the change and the time it was discovered separately. A later inspection may show that the condition had already changed by a given date while leaving its first change time open. It can settle a question about the earlier state if that bound suffices. To establish what supported a decision at the time, identify the information then available and, where actual reliance is claimed, what the decision maker used.

**How long can we rely on the claim?** Take one use with a fixed interpretation. Suppose we know all the alternative arguments that could establish it. For each, find when each required premise holds and when the inference applies. Intersect those periods to find when the whole argument works. Take the union across sufficient arguments. At every time in that union at least one whole argument works. Outside it none supplies all the required grounds. If new evidence can defeat an inference, first establish over which times it survives that evidence.

For a finite list of intervals, check each endpoint separately and each stretch between successive endpoints, including the limits of the intended use. Within an open stretch membership cannot change. Does the union cover every time support is required? If relying on the claim from now on, look for the first gap. Support may resume later. A requirement to name one argument valid throughout needs a single argument covering the entire period. If a change of basis requires action, establish who can recognize the need and make the change in time (§4.1, example in §10). For finitely many fixed handover occasions and known conditions, list the arguments you could use up to the first handover. At each handover keep each possible next argument for which some retained predecessor covers the work up to the handover, the change is allowed and the new argument covers its required period. Include continuing with the same argument where allowed. For each surviving argument remember a qualifying predecessor so you can reconstruct one sequence. This finds every reachable argument at that handover when the current argument and occasion determine the future options. If earlier choices matter too, keep their effects with the argument. If later information is still to come, check the choices under A.22.CGUS §4.1.

**When must we start the review?** [Work back from the limit of continuous support](../09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report) by the time required to obtain, interpret and act on the next observation. If the response takes effect just as the earlier support ends, which one covers that instant? When the limit and the time to respond vary together, check them on each possible course of events. An early limit from one course and a long delay from another may never coincide. Until the reviewer can distinguish courses, test a common start against the promised coverage. If even an immediate check could return too late, reconsider the response or restrict the use now. A later observation may still [settle what happened between reviews](../09-part-c---kernel-extension-specifications/53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings). An average rate of change over the whole period can hide an earlier crossing.

For a review period set by rule or agreement, establish which cases it covers and when review falls due. To propose a different interval, compare the resulting protection with the work another check would displace. Apply the current terms until an authorized change takes effect.

#### B.3.4:4.3 - Treat epistemic debt as an optional planning indicator

A team may call its outstanding evidence-review or maintenance obligations **epistemic debt (ED)**. If it needs a number, define the counted entities, dependency treatment, scale and applicable unit, policy purpose, and meaning of any action threshold. An `epistemic_debt_budget` is then a planning-policy limit, not a universal allowance of harm.

For a backlog, count distinct obligations under the terms that created them. Several uses of the same evidence can carry different obligations. To plan the work, group obligations that one examination can discharge together. Check its scope, timing, qualification and permitted reuse against each obligation. Who is qualified and authorised to make each examination? Allocate the work to those who can do it in the available windows. Count each shared performance once. [Check that the assignments fit together](10-b-1-6---work-resource-aggregation.md#b165---aggregation-rules). If they conflict, first look for a qualifying earlier result or another feasible grouping. A changed due date helps once the authorized change takes effect.

Elapsed days may enter a justified priority rule or deterioration model. There is no default decay rate, sum or level downgrade. A backlog count gives no failure probability. Even with every review complete, the evidence may still be insufficient.

#### B.3.4:4.4 - Choose the feasible response to the change

Establish what the evidence supports and what the applicable rule allows. A decision to keep using a result and a decision to schedule a review can both be warranted. Check what each would accomplish.

| Response | When useful | Result for the receiving use |
| --- | --- | --- |
| Continue on applicable support | Existing evidence suffices for the intended use and the applicable terms permit it. | Retain the qualified result. Continued use alone calls for no new experiment, waiver or certificate explaining why no update was made. |
| Narrow or restrict the use | Support remains sufficient for a smaller envelope or less demanding claim. | State the usable boundary and which conclusions or actions the evidence no longer supports. |
| Refresh or inspect | A check can settle a question that matters to the conclusion or decision, or a rule or undertaking calls for that check. | For discretionary work, compare the attainable benefit with cost, delay and displaced work. For a check already due, establish how to complete it in time or which authorized alternative applies. Assess the result when available. |
| Suspend reliance or deprecate the affected result | The necessary support is absent or defeated and no permitted continuation carries the requested use. | Remove or qualify that reliance and communicate the affected reach. A status downgrade does not accept the underlying harm. |
| Apply an exception | The rule directly permits the exception in this case, or a valid grant covers this party, use and period (A.2.8.PER). | Apply the terms of that exception. When a separate grant is needed, establish that it was issued and is in effect. Until then, follow the existing rule. |

Use C.11 and C.19.2 for the value of more evidence. A commission to design a review policy can end with a justified account of what change to detect, how to notice it and how to respond in time. For an agreement, establish who promised to inspect what and when. Compare the inspection performed with those terms. If a record is missing, when could you still secure an opportunity to inspect again in time? If permitted, secure that option while investigating. Evidence of the earlier inspection can save a repeat. A repeat may still leave the earlier event in doubt. If a deadline cannot be met, identify the outstanding duty and available responses (§10).

Close a settled question about present use. Keep independent review commitments. Give later recipients the limits relevant to their use. Issue a `DeprecationNotice` only for an actual deprecation.

#### B.3.4:4.5 - Follow affected dependencies and preserve expiry

Trace a changed premise to the conclusions that use it. Check their subjects, conditions and dates. An alternative argument can survive the loss of one premise. A shared premise can undermine several judgements. For joint use check compatibility even when each result still holds separately. Retain unaffected branches. When several conditions can change together, [apply the changes together at each affected inference](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10144---confirm-direct-reliance-before-following-reach). If an argument survives, identify what it establishes and over which times (§4.2). For a promise covering several possible changes, [check what the recipient will know](17-b-3---is-this-claim-supported-for-this-use-trust-and-assuran.md#b348---preserve-time-currentness-and-designrun-distinctions).

**Will the successor have to run the test again?** Separate the observation, the rule for interpreting it and the right to rely on it. If the rule changed, what performances fit the record? If at least one fits and all give the same revised verdict, the record can settle it now (A.6.0 §4.10.1). For a changed method, establish whether the answer carries over on that input (B.3.5 §4.1). A qualification that has since lapsed may cover the original measurement. Check whether the intended use requires qualification at measurement, at decision or both.

If access will end, can an authorized participant secure the needed records and rights before the supplier leaves? For a new trial, who can specify the input, when will the result reach the chooser, and can the old support expire first (B.1.2 §4.3, B.1.4 §2.1)? If the original configuration is no longer available, work back from the claim to the settings and connections the test must cover. Check whether another configuration reproduces them or supports a bound that settles the question. If the terms require testing the original configuration itself, use §4.4 for that obligation. When the choice of configuration depends on what each participant can distinguish, price access and that information together (C.40 §4.11.3).

Distinguish a review due, a defeated premise and a restricted use. Assess adverse findings now. Establish what a displayed status records before using it to decide any of these questions (B.3 §4.6).

#### B.3.4:4.6 - Worked cases: the same age, different decisions

[Can different assessments cover successive periods, or must one cover the entire use? Which reviews remain due even if support continues?](19-b-3-4---can-earlier-evidence-still-support-this-use-evidence.md#b3410---archetypal-grounding) The crossing in §10 shows what turns on the rule for changing assessments during use.

### B.3.4:10 - Archetypal Grounding

**Example of changing the use of an assessment.** An earlier bridge assessment supports a stated range of loads under a specified inspection regime. For the proposed crossing, the load falls in that range, the bridge still meets the assumptions of the assessment and the inspections are current. The team can use the assessment for this question. Now suppose the proposed traffic exceeds the assessed envelope. The earlier report alone leaves support for that traffic open. Check for another applicable assessment or a sufficient bound. If none decides the question, restrict the supported use or commission an assessment for the proposed load. Evidence that a proposed load is unsafe can settle a refusal.

**Does the support last until the next review?** Keep the proposed load within range. Suppose the rule calls for an applicable assessment at entry. One assessment is valid from the start of the day until, but excluding, noon. A second is valid for the same load and conditions from noon through the rest of the day. Suppose either assessment suffices and the operator already has both. Every entry today is covered, although neither assessment covers the whole day. Now require coverage throughout the crossing. The first assessment expires at noon even for vehicles already on the bridge. May the second assessment take over then? If one assessment must cover the entire crossing, neither suffices for a crossing that spans noon. If the second starts strictly after noon, entry at noon is unsupported. If use of the second requires prior inspection, establish when the inspection actually qualifies the bridge. A later inspection cannot by itself show that the operator was entitled to proceed at noon (§§4.1–2).

**Example of deciding who can change the inspection plan.** The only available team can inspect a suspected load-bearing defect or repeat a check whose findings remain applicable. Which harm might each inspection prevent? What would delay cost, and which inspections do the current rules call for? If the repeat is discretionary, adds no useful evidence and serves no other purpose, keep the team available to investigate the suspected defect.

Suppose the schedule lists both inspections in the same window and the team has time for one. Check whether the rule accepts a recent inspection in place of the repeat. If it does, establish whether the earlier inspection qualifies. If both checks remain due, can one inspection cover both within the available time and satisfy both sets of terms? If one inspection suffices, schedule it. If two are necessary, the team lacks time for both. Where the assignment or duty includes seeking a deferral, take the conflict to the authority empowered to grant it. Rely on a later date once the deferral takes effect. Restrict use wherever the necessary support or permission is missing.

A commission to set the review policy starts a step earlier. Identify which changes in load, structural condition or inspection access could affect each promised use. A change reported after a crossing may help reconstruct that crossing. A policy intended to prevent an unsupported crossing needs an effective response before entry. An existing load limit enforced at entry may already handle excess traffic. If the response depends on an operator, establish that the warning can reach the operator in time for a feasible action. A change in structural condition can require a different signal. At a later review a green dashboard could record completion of an inspection. It would still leave open which loads they covered and what they found (§§4.4–5).

**Example of tracing a change through dependencies.** The verified property of an unchanged library in its qualified configuration remains supported when the relevant assumptions and dependencies still hold. A new vulnerability affecting a dependency used by the security claim reopens that claim even before a review date. An unrelated vulnerability does not. Preserve unaffected functional results and any independently supported restricted service while addressing the security limitation.

A release recipient who would otherwise assume the affected security property needs that limitation in the released result. Return to §4.5 for each further use that depended on the affected claim.

### B.3.4:5 - Conformance Checklist

- **CC-ED.1 (Use-qualified currentness):** A currentness conclusion MUST identify the relied-on claim/use and the conditions or temporal boundary that change it. A carrier's age or absent date SHALL NOT alone establish loss of support.
- **CC-ED.2 (Interpreted planning measure):** A numerical ED or debt budget MUST define its counted entities, dependency treatment, scale, applicable unit, purpose and the meaning of any action threshold. No project has a default obligation to adopt one.
- **CC-ED.3 (Affected reach):** Reconsideration MUST follow the support dependencies relevant to the requested conclusion. Account for retained alternatives, shared premises or joint conditions where they can change the result. A commissioned policy links the relevant changes to observations and responses available in time for its promised uses. Use an interpreted model for any aggregate.
- **CC-ED.4 (Qualified disposition):** A trigger MUST be interpreted for the claim and use. A trigger by itself SHALL NOT lower an assurance level or force a Refresh/Deprecate/Waive choice. Preserve a sufficient current result without a separate renewal or no-refresh certificate. Identify any review still due and what can continue pending that review. Apply qualification, rights and resource-use expiry.
- **CC-ED.5 (Exception authority):** Establish which rule or grant covers the case and when it takes effect. A waiver, when used, MUST have the authority and scope allowed by the applicable rule, a rationale, affected risk bearers and accountability, and an ending or reconsideration condition. Keep the auditable exception with the decision that uses it. Where a separate grant is needed, check it under A.2.8.PER. Authority to waive a procedure may leave the decision to accept risk with someone else.

### B.3.4:6 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure in use | Repair |
| --- | --- | --- |
| Old therefore invalid | An unchanged qualified library result is discarded because its report crossed a generic date. | Trace the result to the library version, use and evidence it covers. Check what changed there and whether a rule or commitment calls for review (§4.4). Retain support that still applies. |
| Unchanged file therefore safe | A newly relevant dependency vulnerability is ignored because the library bytes are unchanged. | Trace the change through the premises of each claim, even if its subject is unchanged. Reopen the affected security judgement and warn recipients of any loss of support. Retain conclusions with independent grounds (§4.5). |
| Green therefore assured | Fresh reports or zero overdue reviews hide an unresolved performance failure. | Assess relevance and adverse results for the target claim; report dashboard meaning. |
| Status as risk acceptance | Lowering a badge or obtaining a senior signature is treated as permission to expose others to harm. | Establish the rule, authority and permitted response; restrict unsupported use where needed. |
| Maintenance by forced experiment | A repeat test consumes the only opportunity for a protective inspection without changing any relevant conclusion. | Compare the benefit of repetition with the work it would displace. Check which work the rules or agreements make binding and for whom. If both jobs are due, check whether one inspection can meet both sets of terms. If they conflict, alert those who can secure another opportunity or change the terms while there is still time. Seek or refer an amendment when that duty is yours. Keep each obligation while it applies and restrict use where support or permission is missing (§§4.4, 10). |

### B.3.4:7 - Consequences

Teams can retain applicable support and direct review towards changed premises, reducing needless repetition without losing maintenance obligations. Later recipients receive the warnings that change their decisions.

This requires judgement about dependency reach and review policy. An optional queue or dashboard helps allocate capacity but cannot replace that judgement. Sparse evidence about a relevant condition may leave the use unresolved even when the carrier itself is unchanged.

### B.3.4:8 - Rationale

An earlier result can remain valid for its earlier claim while no longer supporting a changed use. Conversely, elapsed time need not defeat an unchanged premise. Maintenance therefore follows the assurance argument and its conditions.

B.3's source account and [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) place maintenance with assurance cases. C.27.TA supplies the use-relative temporal qualification. This pattern adapts those distinctions to continued reliance and planning; it attributes no universal decay equation or mandatory expiry date to the standard.

A validated domain deterioration model or an applicable review rule can justify a time-based policy and its reconsideration conditions.

### B.3.4:9 - Relations

- **B.3 and B.3.3:** define the assurance claim, receiving use and any justified local level profile.
- **A.10 and C.27.TA:** supply evidence-use dependencies and qualified temporal claims.
- **G.11:** schedules justified reconsideration or refresh over the affected dependency slice and conveys needed limitations to later recipients.
- Use **C.11.DUA** to appraise an inquiry, **C.19.2** to judge what earlier results still supply and **C.11** for a local choice. **A.11.OP** examines whether to require a check and when to apply it. **A.2.8.PER** supplies the grounds for relying on a permission.
- **B.4:** uses transition conditions; a debt indicator does not constitute its evolution gate.
- **Part D and applicable domain rules:** govern protected interests, authority and exceptions; an assurance status change does not decide them.

### B.3.4:End
