## SYSE.14 - Make a Release Decision for Named Engineering Work or Use

> **Status:** Stable

### SYSE.14:0 - Use This When

Use this pattern to decide whether to release a design, package or system for particular work or use, and how far that release can extend. You may also need it when a workflow calls an engineering change *approved*, *released*, *deployed* or *implemented*, but
the receiving Agent cannot tell which work or use may follow for the release subject and any affected units, who has
authority, what the evidence supports or which conditions apply.

Begin with what the release would let its recipients do. Identify the descriptions, packages or actual Systems, configurations and next uses covered by the decision. A unit may qualify for a trial, several units for separate service, or an assembly for joint operation. Establish which of these the release must authorize. Will the deciding Agent name the units now or leave the recipient a choice later?

The first useful result is a **bounded engineering release decision**. It states the disposition for the named Work or use, the release subject
and its applicable conditions, any units or intended configurations covered, the supporting evidence and authority, any scope withheld, and
what would reopen the decision. The decision is an episteme. Establish the deciding Agent’s authority and any required permission on
their own grounds. An assertion about an observed configuration, completed change Work, resulting transformation or operating result
needs evidence for that assertion.

Use `SYSE.13` when the immediate difficulty is identifying the relevant units, configurations, or effectivity.
Use `SYSE.19` when a changed source may invalidate an earlier decision. Use a governing FPF pattern directly when
one isolated result—such as a choice, permission, gate, Work, transformation, evidence, assurance, status, or
transfer result—already answers the question.

#### SYSE.14:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| trigger | A source event such as a request, criticism, incident, opportunity, or changed source that starts reconsideration. Its problem claim, proposed response, and permission each need their own grounds. |
| change candidate | An episteme describing a possible-future change, affected Systems and descriptions, expected consequences, conditions, and evidence gaps. It is not an actual transformation. |
| technical choice | A `C.11` result comparing stated options. Authority, permission, release, and later realization require separate relations or results. |
| release subject and release kind | The identified description, software package, or actual System being considered, its relevant configuration, and the named next Work or use. Release for realization and release to service are different decisions. |
| authority | A grounded relation that gives an Agent the right to make the named decision within a stated scope. Establish its scope and grounds separately from a title, assignment, signature field, or meeting attendance. |
| permission | A separately governed allowance concerning a named action, holder, subject, scope, and interval. Authority, evidence, assurance, and release retain their own relations and results. |
| implementation or integration Work | A dated Work occurrence performed by an Agent using a Method and relevant Systems. A ticket state or released description is not performed Work. |
| actual change | A world-side transformation of an actual System under stated conditions. It remains distinct from the Work, Method, candidate description, and decision. |
| actual configuration and effectivity | The actual configuration comprises the resulting System's constituents, obtaining relations, and characteristic values over an interval. Effectivity is an episteme stating which identified Systems and conditions a description, change, or release applies to. |
| evidence and assurance | Evidence bears on named claims; assurance evaluates warranted reliance for a use. Neither supplies authority or entails release. |
| description or status update | An episteme used for coordination. Updating it neither changes the System nor proves that the intended change was realized. |
| handover, delivery, deployment, or commissioning Work; acceptance decision | Work and decision results that source vocabularies often call *release*. Name the occurrence or result at issue. |

The deciding, performing, permission-granting, and receiving Agents may differ. Evidence-producing Work may be
performed by another Agent. The release subject, changed System, and other affected Systems retain their own
identities and need not be Agents.

### SYSE.14:1 - Problem Frame

What does *approved* allow next? A release for realization can authorize building to a design before the product exists. A release to service normally concerns a particular configuration of the actual system. A change in interfaces, behaviour, production or servicing can invalidate descriptions and evidence for both decisions.

Check what each approval establishes and for whom. Acceptance for analysis, selection of a design, permission to build, passage of a gate, installation and acceptance for use can appear under the same label. Recover the subject, authority, evidence and consequences of each before relying on it.

### SYSE.14:2 - Problem

The recurring engineering difficulty is to move fast without releasing the wrong change, the wrong unit, or a
change supported by evidence from another configuration. A usable release decision answers the following questions:

1. What identified description, software package, or actual System in which configuration may enter the named
   Work or use?
2. Which units or intended configurations, sites, intervals and operating conditions does the release cover?
3. What configuration basis connects the candidate and descriptions to those Systems or intended configurations for this use?
4. Which affected Systems, interfaces, Work, obligations and downstream consequences bear on the choice or its conditions?
5. Which Agent makes the decision, what gives that Agent authority for this decision, and which separate permissions are required?
6. Which evidence supports each claim for this configuration and use, and is there any material uncertainty?
7. What may happen next, is any scope withheld, and what change or observation would reopen the decision?

Without those answers, a technically sound change can reach an incompatible unit, a valid partial release can
wait behind irrelevant approvals, or a green status can conceal missing implementation and operating evidence.

### SYSE.14:3 - Forces

Recurring tensions include:

- Routine and reversible changes can benefit from fast feedback. Tailor additional scrutiny to the consequences and reversibility of the use. Establish which permissions apply under the governing rules.
- Participants need one connected change case, while the request, choices, permissions, Work, transformations,
  descriptions, and decisions remain different objects.
- A local improvement can shift failure, service burden, cost, or risk to another System.
- Family descriptions support reuse, while release and service decisions can depend on serial units and installed
  configurations.
- Automated checking shortens feedback, while decision authority and any required legal, safety, commercial, or
  organizational permission need their own grounds.
- As change Work continues, the deciding Agent needs an answer to the release question at hand.

### SYSE.14:4 - Solution

What work is waiting for this release? Find out what the recipient needs to use and what, if anything, the parties have agreed to supply. A specified change can be one way to restore a capability or part of the agreed delivery. In the first case, check whether the existing configuration already supports the intended use. In the second, identify who can accept a substitute. The answer determines which configurations it makes sense to examine.

Decide what may enter the named work or use, on what evidence, under whose authority and with which permissions. Trace what the decision would change for the recipient and others affected.

**What can be checked while the change is still open?** Before committing, trace what the proposed change would leave available at the start of manufacture, testing, installation and maintenance. Where a prerequisite or a commitment remains uncertain, check it with those responsible for the work. Which units in production or in service can stay as they are? Which need rework or a retrofit? Include those options and their costs in the decision.

For software, establish which checks the release calls for. Where you rely on repeatable tests and a knowledgeable peer’s review of what they could miss, check their coverage of the proposed combination. Arrange required checks and weigh additional ones as in §4.1, step 7. Who can resolve a conflict between uses or accept the remaining risk? Obtain the decisions and permissions that the next operation needs. It may be possible to start some work on an authorised change before all descriptions have been updated. Check which instructions will govern that work.

Use an existing release decision if it covers this use, configuration, evidence and authority. If a connection is missing, compare checking it now with maintaining it for repeated use. Include the cost of keeping it valid after corrections. Hold the next use and assurance needed constant.

#### SYSE.14:4.1 - Perform the Move

1. **Bound the release question.** Identify the subject, use, effective interval and deciding authority. Try withholding one contribution while keeping the others available. Check whether the recipient can still complete a useful part of the work and meet any conditions that apply jointly. For a smaller release, find out whether the authority may release that subset and what each party still owes under any agreement. The options may include release, trial, withholding, rejection or obtaining a missing result.

   **Who will choose which units to use together?** Check the interfaces, shared support and permissions for any group already specified. If the project may select one group now, it can settle feasibility by identifying one combination that meets all the conditions for the service. For a choice left to the recipient, ask what combinations the proposed release would allow. Check the same dependencies for every combination the recipient could select, including any overlap during changeover. What must already be ready when the recipient chooses? Work back from the start of service for each option. Can the same advance orders and preparations leave enough time and means for whichever combination the recipient selects ([SYSE.23 §4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future))? A common argument can cover many combinations. Use `SYSE.6:4.1` when the design needs to change.

   If a combination fails, trace which interaction, resource or permission limits its use. Can the recipient still obtain the service by choosing among the groups that work? Consider fixing a group, limiting a choice or changing the support. Who can check or enforce the restriction? What will tell them which units would run together before they start one or switch between them? Check that the parties can put the restriction into effect and that the proposed use has the necessary permissions. If the restriction reduces the promised service, check the terms of the agreement. Who can accept the reduction? Obtain any consent needed before counting the narrower service as fulfilment.
2. **Establish the configuration and effectivity.** Use a compatible `SYSE.13` result or qualified direct sources for the descriptions,
   configurations, units, sites, intervals and conditions relevant to this release. When a necessary correspondence
   is missing, identify it and the release decision it prevents.
3. **Separate the trigger from the candidate.** Record the event that prompted reconsideration—for example, a request, criticism,
   incident, opportunity, or source change—with its evidence status. If a proposal is missing, follow the event into the work it affects. What could the recipient no longer do, or what might now be possible? At that step, try changing what the system supplies or how the recipient uses it. Check whether restoring the earlier behaviour would help. Test the alternatives in the proposed use (SYSE.2 §§4.1–4.4). Describe viable change candidates separately.
   Keep the unchanged-System option when viable; treat deferral as a decision to await an event or obtain another
   result.
4. **Trace the consequences that bear on the choice or its conditions.** Identify the affected Systems and relations,
   descriptions, realization or integration Work, provider and receiving Agents, obligations, supporting evidence and reversibility
   that matter to this decision. Use files, team names and links to find the relevant records or Agents, then establish
   the engineering objects and relations affected.
5. **Name the Agents and governing relations.** Identify the deciding and receiving Agents, who grants any required permission, and
   who is assigned to perform later Work when that assignment bears on this decision. State the applicable assignments,
   authority, permissions, conflicts of interest and abstention conditions separately.
6. **Qualify the evidence.** For acceptance into service, go back to [the design for use expressed as acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Which expected behaviours and architectural characteristics have been demonstrated for the configuration and use now proposed? Resolve any change of programme [before carrying a verdict across](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support). Use [SYSE.19](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md) where a source has changed. For each remaining claim, establish which results support it, under what conditions and for which units.
7. **Compare the current options.** Establish which alternatives qualify for this use. Identify the losses each would prevent or cause, the characteristics to protect and the uncertainty the decision maker would accept. Follow any prescribed response and carry out required checks. Where a choice remains, hold the alternatives and grounds of comparison fixed while applying `C.11`. If additional, optional evidence could change the decision or what the recipient can rely on, weigh the value of the next feasible observation against its cost and delay. Preserve the grounds and limits the recipient needs. Where the present evidence suffices, decide on that basis.
8. **State and return the release decision.** Name the selected disposition, subject, effectivity, conditions, evidence, authority and
   any required permissions. State the permitted next Work, any unresolved risks or withheld scope, and what would reopen the decision.
   Apply each acceptance rule to the matter it governs. When a required document or other evidence is missing at the deadline, distinguish the right to return the item from a duty to return it. Establish who may choose, who must act and what the terms require. To judge a claim that the item will perform throughout a stated range, ask whether any operating situation within that range can produce a failure. One attainable failure refutes the guarantee. A gap in coverage can leave it open. To report an actual failure, establish what happened to the item. For a narrower use, check every applicable technical condition and permission and determine who can agree to that use.

   **What could change before the next use?** Which assumption, if false, would change what the recipient could do under this release? Who or what could detect the change? Who could authorize a response and who could carry it out? Work back from when a restriction, extra support or a fresh decision would have to take effect. Allow time to notice the change, pass on the information, check it and act. If the first sign would come too late, look for an earlier one. For each choice, identify the Agent who makes it. Which situations could they distinguish in time? Try a response they could use in all the situations that would still look the same to them. Check the responses together, including any messages they depend on. Can each participant still do the other work that must continue (`C.44:4.4`)?

   **What supported the earlier release?** Recover the terms and permissions in force then. What evidence could the deciding Agent obtain and use in time (`C.27.RTA:4.3`)? What did that Agent actually rely on? Follow the evidence from the source to the decision. A report available at the source may have reached the Agent too late. Receipt in time still leaves the question of use. Look for the reason given at the time or a trace of how the Agent reached the decision.

   Now consider what you have learned since. If the service succeeded, check how the recipient obtained the result (`SYSE.2:4.1`). Which findings change what you would authorize now? Which also tell you what happened earlier?
9. **Connect later realization.** Establish the configuration and properties on which the next use depends. To report implementation or integration Work, establish who did what, when and by what Method (`A.15.1`). State what is known about the resulting configuration. To report a change, establish what happened to the same subject before, during and after the intervention. To credit the change to that Work, show how the Work brought it about (`A.3.4:4.2.4`). Keep any records the agreement or procedure calls for. Update the descriptions and notify affected recipients.

   Work back from the claim you need. Could a different sequence of changes leave the unit in the same state? For a decision that depends on the sequence, [look for traces of the transitions that distinguish it](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse145---worked-case-cold-start-protection-for-ten-pump-controllers).

A release for realization can occur before implementation; release to service can depend on later implementation
and observation; emergency containment Work can precede a full technical choice under its own authority. The case
must state which dependencies and timing apply.

#### SYSE.14:4.2 - Record the Result

| Field | Required content |
| --- | --- |
| release question | Release subject and kind, deciding Agent, receiving Work or use, current options, interval, and conditions. |
| configuration and effectivity | The relevant descriptions, configurations, supporting evidence and the subjects and conditions covered. Where the recipient can select units later, give the permitted combinations or the rule for choosing them. For an existing System, identify the actual units, constituents, obtaining relations and characteristic values on which the decision relies. For release before realization, identify the intended configurations to which the description or package will apply. |
| trigger, candidates, and consequences | Trigger with epistemic status; viable candidates; affected Systems, interfaces, Work, obligations, downstream consequences, reversibility, and retained alternatives. |
| Agents, authority, and permissions | Deciding and receiving Agents and the relation that grants authority for this decision. For any required permission, identify its grantor, holder, subject, scope and interval. State the relevant assignments, including the performer of any assigned later Work, and any conflicts of interest or abstention conditions. |
| evidence and choice | Evidence for each claim, with provenance and limits; comparison basis; selected disposition; accepted losses; any material uncertainty; the judgement or limitation from a live inquiry alternative when needed by this decision or its recipient. |
| decision and continuation | Released, narrowed, trial-only, withheld, rejected or probe-again result; next Work allowed by the governing rules and permissions; any withheld scope or blockers; and the conditions for withdrawal or reconsideration. |
| later realization, when relevant | Observed configuration and properties, affected descriptions, recipients and known gaps. For performed implementation or integration Work, give the performing Agent, dated Work and Method. For a change, identify the actual transformation and its evidence. When attributing it to that Work, include the grounds for the connection. |

The result may be carried, for example, by an issue record, release note, model view, linked engineering
records, or generated report. The decision keeps its identity and grounds across those carriers; authority,
permission, performed Work, and actual configuration remain separately established.

#### SYSE.14:4.3 - What Changes in Practice

Engineers stop treating *approved*, *merged*, *passed*, and *released* as interchangeable completion signals.
They can recommend a supported subset, establish whether it may be released separately and obtain the evidence and permissions applicable to that use. They can also establish which choices the recipient can make within that release later.

The receiving Agent can tell whether to perform the named Work, use the released configuration, obtain a
missing result, or stop. On later implementation or operating evidence, the authorized deciding Agent may narrow
or supersede the release decision; the earlier decision and performed Work retain separate identities.

### SYSE.14:5 - Worked Case: Cold-Start Protection for Ten Pump Controllers

This example shows how the intended use and the terms of release determine which units the board can consider. A pump operator requested monitored service with a cold-start protection change on ten controllers. The operator can use them separately and wants three running the changed package first. The manufacturer's board may release a subset. If the operator had allowed the manufacturer to choose three cold-capable units without specifying the package, the board would first check the independently qualified existing configurations identified in `SYSE.19:5.2`.

Start with the four groups from `SYSE.13`. The preparation in `SYSE.19:5.2–5.3` supplies further evidence about the installed package, calibration and chamber tests for the proposed service interval.

| Installed units | Current finding | Consequence for this release |
| --- | --- | --- |
| S001–S004 | IO-A input board; candidate package supports IO-B. | Outside the candidate's hardware compatibility claim. |
| S005 | IO-B and TS-2. The unit was unavailable during preparation and lacks current calibration evidence. | Withhold. Establish the installed configuration, calibration and cold-start behaviour before reconsidering service. |
| S006–S008 | IO-B and TS-2, current calibration evidence, verified installations of the changed package and chamber-test results. | Eligible for the current service-release comparison. |
| S009–S010 | IO-B and TS-2. The database says *installed*. Installation remains unconfirmed and current calibration and cold-start evidence are absent. | Withhold from the proposed trial and service. |

The board considers withholding all units from service with the new package, releasing S006–S008 to monitored service or extending a trial to S006–S010. The trial procedure calls for current calibration evidence for every unit in the trial. S009 and S010 lack it. That eliminates this trial proposal. Withholding keeps three otherwise eligible units out of service for now.

Here the units serve separate installations. The release procedure authorizes the board to release them individually. A separate permission from the independent safety team covers only S006–S008, the named temperature range and the monitoring interval. A shared dependency between units or a permission covering only joint operation would call for a fresh comparison. Assignment to either team is recorded separately from its authority.

The controller-integration team had already performed the installation Work on S006–S008. The firmware package
description, installation record, software attestation, and physical inspection are separate sources for the
resulting configuration claim. A revised calibration source had reopened only the cold-start claim. Chamber tests
for S006–S008 confirmed cold-start behaviour after unit-specific calibration had restored the low-temperature error bounds. `SYSE.19:5.2–5.3` explains why both results matter. A maintenance observation showed restored pump-train functioning for S006
under one load and temperature interval; it added evidence for S006 only and established neither safety nor the
state of S007–S008.

For this illustrative comparison, assume the chamber tests cover the proposed temperature envelope and support
correction of the observed cold-start failure without loss of the required control response. They support an
expected benefit on S006–S008, with uncertainty about field behaviour remaining. Staff and a practicable way
to detect a recurrence and stop the affected unit are available throughout the monitoring interval.

The board gives priority to restoring needed cold-start-capable service while preserving the required control
response. Its rule prefers monitored service to withholding when that response and the separate permission
are supported and recurrence can be detected and contained. On the same evidence, withholding avoids the
remaining change risk and monitoring work but forgoes that service. The board accepts the monitoring burden
and residual field uncertainty for this bounded interval. If monitoring is unavailable or the required control
response lacks support, this rule favours withholding; permission alone cannot settle the choice.

The board releases S006–S008 to monitored service for that range and interval. The installation is complete. The next work is monitoring the operating units. S005 and S009–S010 remain withheld pending the checks above. S001–S004 would need a different way to obtain the change. If the manufacturer has promised the change for all ten, releasing three leaves seven to address under that agreement. A request alone leaves the extent of that undertaking open. A sensor replacement, firmware change, calibration-source change, cold-start failure or change in operating range reopens the decisions that depend on it.

**Which version ran on S009?** Opening the release archive and checking its contents establishes that the files are available for review. To choose operating instructions, the operator needs the version running on the controller. Suppose S009 reliably reports the old version. That settles which instructions to consult even if the installation record omits the installer’s name. Did someone roll back the change? The installer might have stopped before activating the new version. To establish a rollback, look for evidence that S009 switched to the new version and then back to the old one.

Now vary the terms. Suppose the order permits the board to return an individual unit if it lacks an applicable calibration certificate by noon. S005 still has none at noon. That establishes a right to return S005. To leave it pending, check that the applicable terms also allow the board to wait for the certificate. The board still has no grounds to release S005 for service. To assess the separate claim that S005 meets the protected response throughout the operating range, check the response at temperatures within the range. One reliable observation of a failure there refutes that claim. Neither finding changes the decision on S006–S008 while its grounds hold.

**Example of leaving a choice to the operator.** Vary the monitoring arrangement and the request. The operator will select two of S006–S008 before the shift and run just that pair throughout. Each unit needs its own recorder inputs for the whole shift, five for S006, four for S007 and three for S008. Suppose the provider reports nine free inputs on the shared recorder. Each input can carry one signal from any unit. The two most demanding units need five plus four inputs. On those figures every pair fits. Suppose the board may grant the operator this choice, the separate permission covers any pair and all other service checks hold for each pairing. Under the stated preference for monitored service, the board releases any one pair for the shift and leaves selection to the operator. The board has relied on the capacity of the shared recorder as well as the three unit results. `SYSE.19:5.4` follows that reliance when the provider corrects the figure.

For the original release of S006–S008, the engineer adds the service decision to the existing change account and links the unit evidence and separate
permission. For this single subset release, the team chooses that checked addition over configuring a workflow
to maintain the same connections automatically. It accepts manual revalidation after an affected record changes.
Recurring releases could justify the maintained workflow; either approach needs the same choice, evidence and
permission. Neither approval of the software package nor its installation record answers this service question.

The decision can supply evidence to `SYSE.4` for the claims, units and interval it covers. The assurance judgement can support reliance within that scope,
identify an unsupported claim or return a blocker. It needs grounds beyond the fact that release was granted.

**When the full pattern is unnecessary.** A reversible internal script has one known configuration,
no physical effectivity question, and an established deployment Method that supplies the
needed choice, evidence, permission, Work and rollback results. Use those results for this
deployment.

### SYSE.14:6 - Bias Annotation

A document-control Method can turn every change into a long approval chain. A software workflow can treat a
green pipeline result as universal release authority. Scale scrutiny to consequence and reversibility while keeping
actual Systems, descriptions, evidence, authority, permission, and performed Work distinct.

Official procedures, vendor workflow labels and declared conformance can establish what was recorded or what a procedure requires.
Claims about what participants did, how effective it was or what configuration resulted need evidence for that claim. When broader
field evidence is unavailable, give any expert judgement and its epistemic status.

### SYSE.14:7 - Conformance Checklist

- [ ] The deciding authority covers the proposed use, including any joint operation. The decision accounts for the intended use and any agreed delivery. A narrower decision identifies the authority for it, the work it permits and what remains outstanding. Any substitution has the agreement needed for that use. If recipients can choose later, the evidence and permissions cover the combinations available to them and they can apply any restrictions in time.
- [ ] The configuration basis covers the release subject, its applicable conditions and the same next-use decision, including the actual units when the release concerns them.
- [ ] The decision uses each approval or completion status only for what it establishes. Any required permission,
      claimed installation or resulting configuration has its own support.
- [ ] Consequence tracing reaches affected Systems and direct relations, not only files, departments, or links.
- [ ] Every relied-on authority, permission, and evidence result has the subject, scope, interval, and source
      needed by the decision.
- [ ] The comparison basis, selected disposition, retained alternatives, acceptable losses and any material
      uncertainty are recoverable. Any live inquiry alternative is resolved sufficiently for the choice, with
      the judgement or limitation needed by the decision or its recipient; inactive inquiry adds no entry.
- [ ] A claim about the resulting configuration has evidence for that state. Include the installation records called for by the agreement or procedure. For a report of implementation or integration Work, identify the performing Agent, dated Work and Method. State what is known about the outcome and what remains to be checked. Identify any actual transformation claimed and the evidence for it. If the account credits that Work with the change, explain how the Work brought it about.
- [ ] The disposition identifies its grounds, whether a technical limit was exceeded, a required acceptance condition was unmet, or a narrower use qualifies. It states the permitted next Work and conditions for withdrawal or reconsideration.

### SYSE.14:8 - Common Failures and Repairs

These errors can change which action is permitted next.

| Failure | Repair |
| --- | --- |
| Request equals decision | Keep the request as a trigger and compare viable change options. |
| Signed form supplies authority | Identify who signed and what that act meant. Check the applicable rule or delegation for authority to release these units for this use at that time. |
| Gate pass equals release | Use the gate result as one premise and state the release subject, kind, and effectivity separately. |
| Release equals implementation | Check what Work took place and what changed. Establish the connection where the decision depends on it. Identify what remains to be done. |
| Updated status equals actual configuration | Trace the status to the event that set it. Check the relevant units directly or use installation and operating evidence for that time (§5, S009). |
| Apply one software pipeline to every engineered System | Identify the approvals and assurance the applicable rules call for. For additional review or automation, who could prevent the loss, and when? How much could they still put right later? Work back from each response. What could a reviewer or an automated check use to distinguish failure from acceptable behaviour and report it in time for that response? Weigh the losses they could avert against the cost and delay (§4.1). For acceptance by a creator, assess the consequences and reversibility of the activity or use that creator is accepting. |
| All units inherit one release | Check the specified group, one suitable group if the project may choose now, or every combination left to the recipient, including shared demands. Withhold unsupported uses. Before a partial release, check authority, useful work still possible, timely enforcement, consent to any reduction and what remains due (§4.1, step 1). |
| A changed source reopens everything | Trace the changed claim and reconsider only the affected decisions. |

### SYSE.14:9 - Consequences

Release speed and scrutiny can vary with consequence without losing accountability. Implementation, operation,
maintenance and assurance receive a decision that names configuration, effectivity, evidence, authority and
next Work. Related physical and software changes can share one release case while their Work retains its own cadences
and evidence.

Consequential cases cost additional impact recovery, evidence maintenance, and authority checks. Some decisions
must remain narrowed or blocked. Specialist rules—for example, safety, legal, cybersecurity, medical, aviation,
financial, commercial, or organizational rules—remain with their own patterns and application DPFs.

### SYSE.14:10 - Rationale

The decision concerns one subject entering one named Work or use. This boundary lets contributors see how configuration, consequences, evidence, authority, and permissions
bear on the same current choice while preserving each result's identity.

Effectivity identifies the units covered by the evidence. A partial release also needs authority for that scope and grounds that the subset can serve under the proposed conditions. Explicit reopen conditions
let engineering continue from the current decision and identify which later configuration changes require
reconsideration.

### SYSE.14:11 - SoTA and Source Use

**Working question:** How should an engineer obtain a justified release for named Work or use without adding
approval and record-keeping work that cannot change that decision?

A configuration management process or software delivery system can already supply the release decision. In §4 we use the result as far as the checks and authority extend. [GitHub’s merge queue](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/) tests candidate groups of changes together. This covers interactions absent from isolated tests. It cannot by itself establish which physical units are fit for operation or who may put them into service.

Section 5 compares releasing some units to monitored service with withholding them. The decision still needs an agreed priority and a judgement about the burden of monitoring. Maintaining the connection between evidence and permissions can pay off over repeated releases. The comparison supplies no measured cost advantage.

| Source answer considered | Disposition in this Method | Scope and limit |
| --- | --- | --- |
| Frank B. Watts, *Configuration Management for Senior Managers*, pp. 52–53, 130–134 | Before technical release resolve how to build and test the change and decide on retrofits. Distinguish authorising implementation from incorporating the change. | Watts expects low risk at this point and normally handles a later correction as another change. Retain the distinction without prescribing his division of responsibilities, deadlines or approval rules. |
| [DORA, Streamlining change approval](https://dora.dev/capabilities/streamlining-change-approval/), updated 2025-10-30, especially implementation and improvement guidance | **Adapt** peer review, automated feedback and risk-sensitive scrutiny for the software path admitted by :4 and the direct-use case in :5. Retain recorded authorization and consequential cross-team trade-offs. | The page points to the 2019 research; its maintenance date is not new empirical evidence. Software guidance alone does not qualify physical effectivity or the separate service permission in the controller case. A path that supplies those results can suffice. |
| [Beibl and Krause 2024](https://doi.org/10.1017/pds.2024.253), §§1–5, changes from development, production and customer-owned viewpoints | **Adapt** consequence tracing to the receiving context in :4.1 step 4, including testing windows and downstream work. This limits transfer of a release arrangement between contexts. | The observations come from one manufacturer. They supply a context-sensitive constraint on the comparison, not a complete release Method, universal prevalence or a preferred release frequency. |
| [Zampetti et al. 2022](https://doi.org/10.1145/3571854), mixed cyber-physical delivery practices and challenges | **Adapt** the combination of software feedback, physical qualification and specialist contributions when constructing the alternative release path. Keep their needed results connected while allowing different cadences. | The qualified cases support heterogeneous simulation, hardware-in-the-loop and deployment arrangements. They establish neither one universal pipeline nor equivalence between software feedback and physical release evidence. |

Reopen the affected selection when the release's units or next use change, a relied-on result loses its scope
or permission, or recurring connection work makes a maintained alternative worthwhile. A better source Method
changes the relying step only where it supplies the same required result under applicable conditions.

### SYSE.14:12 - Relations

- `C.11` governs choice among current options. `A.21` governs a gate decision. `A.2.8.PER` governs permission,
  `A.15.1` Work, `A.3.4` actual transformation, `F.10` status, `A.10` evidence, and `B.3` assurance. This pattern
  connects the relevant results for one engineering release.
- `C.2.1`, `E.17`, and `E.24.PUB` keep change descriptions, decision epistemes, publications, forms, and carriers
  distinct from the changed System and performed Work.
- `SYSE.13` can identify configuration and effectivity for this release directly or through a supported correspondence. Permission and release require the applicable governing decisions.
- `SYSE.19` traces the consequences for decisions that depended on the premise under challenge, even when new evidence came from elsewhere. Use it before release
  when the change bears on that choice, or return to an existing release when a later or newly discovered change bears on its grounds.
- An operating or maintenance result can establish restored function for a particular unit. Use it for another configuration or condition when the relied-on property carries across on a stated basis; use `SYSE.14` and the governing authority for release.
- `SYSE.14` can supply bounded evidence to `SYSE.4` for the same release question and evidence window. Use a matching assurance judgement where it already exists; when one is needed,
  obtain it through the applicable assurance work.
- Application moves—such as software deployment, electrical energization, medical-device release, ship
  alteration, building commissioning, or manufacturing release—may specialize the Method because their project
  Systems-of-interest, permissions, evidence, and effectivity differ.

### SYSE.14:End
