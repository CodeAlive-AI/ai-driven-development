## SYSE.22 - Coevolve Engineering Problems and System-Family Options

> **Status:** Stable

### SYSE.22:0 - Use This When

Use this pattern when an engineering decision concerns alternatives for an actual or proposed product family and a changed condition calls the problem or the options into question. An observation on one unit can change the choice for the family when its shared design, admissible differences or effectivity matter. If the decision concerns only how one system can provide the intended result under its operating conditions, use SYSE.2.

A new operating condition, an effect on another System, a supplier limit, a technology or new evidence can invalidate the old problem–solution pair even while its backlog closes.

Begin with an observation or claim that could matter to the family. If the problem or the option is missing, trace what the new condition could change in use and try varying the contribution at that point (§§4.1.1–4.1.2). Put the selected problem
record beside the System option it constrains, where both are available. Identify any missing connection. State the receiving decision and the claim within it that
would change—for example, an admission rule, comparison coordinate, affected-System consequence, evidence need,
or choice. If none changes, keep the observation without reopening this decision.

The first useful result contains these four parts:

1. the problem records selected for current attention and a separately retained problem archive;
2. actual Systems in current configurations and possible-future System-family specifications with their
   architecture, membership, and effectivity bases;
3. supported problem–option correspondences and unresolved mismatches; and
4. what the comparison establishes for the project. If a choice is due, give the `ChoiceResult` that `C.11` supports or show which options qualify, what the comparison leaves open and who can settle it.

An Agent makes the bounded choice under authority. A `DecisionSubject` states whose choice is represented.
Identify the performer and applicable authorization for any later experiment or implementation Work separately;
the deciding Agent may also perform that Work.

When project focus, the operating environment or the affected Systems are unclear, use an applicable result from
`SYSE.1`, `SYSE.16` or `SYSE.17`, respectively, or obtain the result you need. Use `SYSE.2` when the immediate question is a linked use-and-System concept, and `SYSE.6` when the problem
and option set are stable and only an architecture choice remains. Use `C.18` when the question concerns only an
archive or Front. A contested problem formulation may require a Decision Design Method;
a changed Method may require Method Engineering.


#### SYSE.22:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| problem situation | The world-side condition or relation that can frustrate an interest or intended use. |
| problem record | A `ProblemCard` episteme describing a problem situation or unresolved claim for one decision and period. |
| problem archive | Retained problem records, weak signals, alternative formulations, and stepping stones kept for possible later inquiry under a stated retention rule. This is an open content set governed by that rule. |
| selected problem portfolio | The finite set of problem records receiving attention, resources, or experiments in the current decision horizon. |
| actual System configuration | A world-side System and its obtaining configuration during a stated interval. |
| possible-future System-family option | A specification of a candidate member, variant, or configuration under a named family architecture, membership rule, and effectivity basis. |
| System family | A family relation among member Systems or possible-future specifications under explicit membership and effectivity rules. The family is identified through that relation rather than reclassified as another System. |
| exploration archive | Retained candidate descriptions and lineage kept under a stated exploration-value rule. |
| Front | A non-dominated set identified for one candidate set, admission rule, comparator or dominance relation, characteristic set, and date. |
| decision OptionSet | The finite set eligible for consideration in one current `C.11` choice under that decision's inclusion rule. Inclusion for a development or probe decision does not establish admission for operational use. Membership in an archive or Front supplies no automatic membership here. |
| problem–option correspondence | A supported claim stating how one option changes admission, comparison, consequence, evidence need, or next action for one selected problem. |
| experiment proposal | Possible-future content describing a bounded change and distinguishing observation whose expected decision value can be compared with its cost. |

### SYSE.22:1 - Problem Frame

Design work can change the engineering problem itself. What did the proposed architecture reveal about manufacture? Which uses became conceivable after trying a prototype? What did a failure in service reveal about systems left out of the design? Which earlier designs could serve a changed use? Could a new component bring a previously unaffordable design within reach?

Five recurring confusions make that mutual development hard to manage:

1. a problem situation is confused with its `ProblemCard`;
2. a problem archive is confused with the finite portfolio receiving attention now;
3. an actual System is confused with a possible-future specification;
4. an exploration archive or Front is confused with the current decision's `OptionSet`; and
5. an experiment proposal is confused with authorized and performed experiment Work.

Keeping these distinctions lets the project preserve lineage while changing only the claims affected by a new
observation.

### SYSE.22:2 - Problem

The usual failure is a frozen pair: one backlog becomes *the problem* and one baseline becomes *the solution*.
Local optimization continues after a relevant condition changes—for example, intended use, environment, a
protected characteristic, a supplier condition, or the reachable System family.

Another failure retains many alternatives without their identities and rules. A single *portfolio* mixes records
of unlike kinds—for example, signals, problem formulations, architectures, configurations, experiment proposals,
and decisions. A moving Pareto Front then hides changes in its candidate set or comparator and appears to
demonstrate improvement across incomparable questions.

Reopening everything after every signal can add work without changing the decision. The project needs dependencies
and currentness conditions for individual claims so it can revise a problem without restarting unrelated Work.

### SYSE.22:3 - Forces

- Stable identities preserve evidence and decisions, while stale problem or family boundaries make that
  continuity misleading.
- Retained variants preserve stepping stones, while a project needs finite current commitments.
- Shared family architectures reduce repeated Work, while one environment or affected System can require a
  distinct branch.
- Several options can remain non-dominated. For the next project move, decide whether to retain the set, choose a member or select a worthwhile probe.
- Novelty can open a useful region, while admission, safety, evidence, integration, and service constraints remain.
- Dependencies support selective reopening, while records that change no decision add maintenance cost.
- A local gain can move cost, risk, Work, or failure exposure to another affected System.

### SYSE.22:4 - Solution

What have you learned about the use that would change the design? What have you learned about a design that would change your account of the problem? Start with the answer you have. Trace the proposed behaviour to its effect on the user and on other affected Systems. Ask which alternatives could change that effect and which would still qualify for the decision at hand.

**How far does a finding on one member carry?** Follow the effect back through the tested configuration. Try varying a component, connection or operating condition that could explain it. Use the mechanism, a contrasting trial or a bound to establish how far the finding depends on it. Where else does the family use it, with which loads, interfaces and operating arrangements? A failure can rule out every variant that needs that feature to do the same job under the circumstances that cause the failure. A successful test can settle that part of the case for variants whose loads, interfaces and operation the test covers. Check what else each variant needs before extending the conclusion to its use as a whole.

Keep the problems that merit attention now in a finite portfolio and the System-family options under consideration in a separate set. Show how each finding connects a problem to an option and how it bears on the choice. Preserve earlier alternatives, their origins and the grounds for revisiting them. A supported comparison can still settle the choice after its source document ages. When uncertainty matters, decide whether it is worth investigating before choosing.

#### SYSE.22:4.1 - Pattern-Use Unfolding

The Method uses eight recurring moves. They organize production of the account; problem-development, System-development,
research, realization, integration, operation, and decision Work can overlap.

1. **Decision boundary.** The Agent identifies the actual System or intended System referent selected for engineering, or the System family with its membership and effectivity rules. For a creator, retain the products or classes of future use whose demands and shared resources its options must serve. Current use, environment, affected Systems, configuration, horizon, resources, `DecisionSubject` and authority complete the boundary. Local realization and acceptance do not require calling the creator a new SoI.
2. **Situation and problem records.** The Agent separates the world-side occurrence or condition from assertions,
   observations, and evidence about it. Each selected `ProblemCard` states detection, problematic relation or
   unresolved claim, improvement check, constraints, affected Systems, evidence, receiving use, and the premises
   that make that evidence applicable. Include an expiry only where a qualification, right, resource or
   promised-use window ends; a review date alone does not invalidate the claim.
3. **Archive and portfolio.** Alternative formulations and weak signals remain in the archive under retention
   rules. The selected portfolio is finite and states why each record receives current attention or resources and
   what removes or reopens it.
4. **System-family options.** Actual Systems and configurations, candidate architectures, family membership and
   effectivity rules, and possible-future specifications are identified separately. For each option, state what is
   realizable now and any builder or platform change it requires.
5. **Problem–option correspondences.** For each relied-on pair, work out what its evidence does to admission, comparison, a protected characteristic, an affected System or the next action. For example, if both controllers’ rated ranges cover all the loads in the proposed use, both pass that check. If the estimate extends beyond one rating, find out whether the use can actually impose such a load. Where admission calls for evidence that the rating will be respected, uncertainty alone can hold up admission. A confirmed overload can rule the option out for that use. Identify the particular conclusion still open.
6. **Compare eligible options.** First establish that at least one combination of operating conditions and performance values fits all the evidence. Resolve conflicts at their source. Apply the guards for the same use and conditions. Compare only jointly possible values. Compare the eligible options on the declared result and resource characteristics, including protected losses and consequences for affected Systems. An eligible rival that is at least as good on every chosen characteristic and better on one excludes the option from a Pareto Front. To place an option on that Front, rule out domination by each eligible rival. A known advantage or a bound can settle a comparison even with another measurement missing. If every admissible combination gives a proposal a dominating eligible rival, exclude it from each such Front. If commitment precedes clarification, compare choices available then. Later rivals may differ (`C.18:4.4`). Identify any comparison that could change front membership. If the decision uses the order of a particular pair, report any uncertainty in that order even when membership is settled. An archive, a Front and the decision `OptionSet` each retain their own membership rule.
7. **What can the project decide?** Fix the set of alternatives for this comparison (`OptionSet`). Use `C.11.CRC` to compare the contribution of each proposed change with continuing as planned when that comparison matters. Apply `C.11:4.2.4`. Where the rule supports a decision, record one result. Choose an option or a set the project accepts, reject the current set, select a worthwhile inquiry or refer a changed question to another practice. For several retained options, distinguish equal preference from a trade-off the rule leaves unsettled. If the project needs a single choice, identify what would settle any remaining trade-off and who can decide.

   Compare the expected benefit of an optional inquiry with its full cost. Include direct expenses, participants’ time, delay, opportunities lost and protective work displaced. Check who can carry it out, with what resources, access and authority, and whether the findings would arrive in time. Use a sufficient existing result directly.
8. **Later Work and selective reopening.** Assigned Agents plan, authorize, perform, and interpret later Work
   through the applicable relations. New observations reopen only the problem records, correspondences, options,
   Fronts, configurations, or decisions that relied on the changed claim. A new eligible rival can change an earlier front even if every earlier measurement stands. If a service team asks us to include the time needed to replace a part, is this an additional comparison or a limit every design must meet? A new limit can remove the only design blocking another. If we add only a Pareto criterion in step 6, keeping eligibility, candidates and all earlier comparisons fixed for one possible set of values, an old front member can be displaced only by a design tied with it on every old characteristic. A strict advantage on any old characteristic and no disadvantage on the others would already have displaced it. Check the old ties and reconsider designs that were excluded. A design excluded before may beat all its former dominators on replacement time. With unresolved values, repeat that reasoning for every jointly possible comparison that matters to the choice. See PSDA.8 §4.5 for which comparisons to repeat.

##### SYSE.22:4.1.1 - Recover the changed engineering question

Use the eight moves above as a reminder. When a problem formulation or alternatives are missing,
the following sections explain how the project can develop them. The intended practitioner can interpret the project's
operating and configuration records and obtain the needed domain, production, service, and assurance judgements.
For a needed compressor model, safety limit or manufacturing process, use the result from the practice that establishes it.

Start with what you learned about the use, the design or the means of building it. Recover any earlier use claim and the System concept
that was supposed to support it. For one consequential operating situation, follow what happens from the
triggering event through the proposed behaviour to the effect on the user or another affected System. Use
`SYSE.2:4.3–4.6` for that linked construction; use an adequate existing result directly. The return needed here
is a use–concept pair, its conditions, any material uncertainty and what the evidence establishes, rules out or leaves open about the connection. Include any commitments that limit which changes the team can make.


Which prediction, if any, does this finding challenge? [Test the proposed contribution and the effect in use](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). A failed design can leave the purpose intact. A change in what the recipient values can make a working design less useful. When a new means becomes available, what could the family now do, for whom and under which conditions? Keep the possibility in the archive until there is reason to develop it. In both directions ask what outcome to improve, which outcomes would rule out an option and which means you can replace. Apply [C.40.CD](../../../sections/09-part-c---kernel-extension-specifications/123-c-40-cd---develop-problems-and-ways-of-solving-them-together.md#c40cd41---recover-what-is-being-sought-and-what-can-already-be-done) to this use, the configurations that could support it and the means of producing them (§5.1).

For each revision, say what changed and on whose evidence. Correct a mistaken account of use when the observations warrant it. If the parties have stipulated a particular means or result, establish who can agree to a substitution. A trial with a relaxed limit can help locate a difficulty. To rely on its result for the original use, show how the original limit would be met. Take disputed aims or authority to the participants entitled to settle them before scoring the designs.

The result of this inquiry is a revised problem record and a reasoned relation to its predecessor: retained
need with corrected conditions, a distinct new need, a superseded premise, or an unresolved disagreement.
That relation tells later engineers which earlier evidence still applies.

##### SYSE.22:4.1.2 - Construct family alternatives with a feasible common basis

Develop alternatives around the connection the new question turns on. Change the allocation of behaviour, the physical or
computational means, the interface, or the operating arrangement when that could answer the revised question.
An alternative can retain the incumbent, vary a current member, add a family branch, change the shared
architecture, replace a previously assumed means, or stop pursuing this use. Creativity need not come from
one assigned role: production, service and domain practitioners can expose a better candidate through their
own constraints and available means.

For each promising alternative, recover what remains common and what must vary. State the retained
architectural commitments, permitted differences and dependencies between differences. Use `SYSE.13:4.1`
for variant, unit, configuration and effectivity identity. It supplies the distinctions and supported mappings;
the engineering work here determines which proposed combinations can meet this problem.

**Where do the feasible designs overlap?** If you still need combinations, ask what each design discipline and the means of manufacture allow. Keep dependencies within each answer. Express the limits on the same parts and interfaces. Try a choice for a shared part. Keep each discipline’s allowable completions for that choice, then match them on the next shared interface. Repeat until you can describe and check a whole configuration or must revisit an earlier choice. To exclude the design, rule out every allowed completion. If no choice fits, hold the use fixed and ask which restriction you would have to relax to obtain a completion. If removing one does not suffice, try changes together. Restore a restriction whenever the design still works with it. At each remaining conflict, which side could provide what the other needs, or change the interaction that makes it necessary? Return each relaxation to its source. Could we achieve the intended effect by changing the design or the means of production? Before offering the result, establish that we can make it and that it will still serve the user. Where the obstacle is a promise, identify who can agree to revise it. Trace what each party would still owe. Changing the agreement leaves any physical obstacle to be overcome. Check the grounds for each exclusion. A combination that lacks a test result may be worth testing. Before fixing a shared design, establish that the variations you intend to offer are still possible. Tell the designers and builders which limits their subsequent choices must respect.

Retain more than one alternative when they answer materially different conditions or preserve a useful future
choice. Ask which differences change admission, value, burden or later reuse; do not expand every possible
parameter. The family boundary can also change. If an option requires different functioning, support and
evidence assumptions from the shared architecture, compare a separate branch or family with extending the
common basis. Forced commonality can move repeated adaptation and service burden into every member.

This produces candidate specifications with explicit variation and compatibility rules. It does not produce
new actual Systems or establish that current installed units realize the specifications.

##### SYSE.22:4.1.3 - Test the join between use, variant and means of realization

Start from the choice. To eliminate a variant, one established failure of an applicable admission rule can suffice. To include it, check how it would meet each applicable rule in the configurations for which you propose it. For a comparison of benefits or burdens, take each difference that could change the choice and follow it through the alternatives it affects. Look for a common cause when several claims rely on the same means. A result for that means can settle several comparisons together.

For each such problem–option pair, connect the intended effect to the proposed behaviour, the configuration that could supply it and the means of obtaining that configuration. Identify what the existing evidence establishes about this connection. Use the applicable results from `SYSE.3:4.2–4.4` for realization, `SYSE.12:4.1` for a platform contribution and `SYSE.10` for the evidence. Check what evidence or test work is due. For additional inquiry, consider what could change the choice or the grounds required for it (§4.1.5).

Can the proposed configuration meet the conditions of all the claims together? If it relies on evidence or a service procedure from another variant, justify each transfer. When several proposals rely on one resource, compare the capacity and timing each needs with what is available to them together. Use `SYSE.20` for the feasibility of concurrent work or the acceptance of a partial result.

Before booking a shared test, ask which results would apply to every proposed configuration and which depend on a particular combination of parts. Then check what each recipient is owed. Would one run provide the agreed evidence for every recipient? Has the provider promised a separate run for each configuration or for a particular recipient? Allow for changing and checking the configuration between runs. Compare what the alternative tests could settle in the time available. A decisive result can save a further investigation. A promised test remains due unless the terms allow a substitute or the parties authorized to change them agree otherwise (`C.11.DUA:4.2`).

An experiment can be worth doing precisely because the variant's suitability for service is in doubt. Establish what permits the experiment and what the findings could settle about development or service. An observation that disqualifies one option can settle the choice before a planned experiment on its other merits. If a narrower use remains open, ask which observations still matter for it.

Use a failed join constructively. If a variant cannot be tested within the existing arrangement, the result
may be a precise builder investment question for `SYSE.23`. If the proposed behaviour cannot supply the
required outside effect, return to the use–concept pair. If every candidate fails a protected condition,
reject the set or seek an authorized reformulation; ranking failed options cannot supply a successful one.

##### SYSE.22:4.1.4 - Let one side revise the other without losing the original need

Follow the proposed design into use. What would it make possible? Where, if anywhere, would it fall short? A model, an existing comparable
case, a supplier answer or a performed trial can supply that result at its own evidential strength. Relate it
back to the problem before generating another variant.

The examples below show how the same inquiry can lead to a different design, a revised account of the problem or a change in how to obtain the System.

| Result that changes the inquiry | Engineering revision | What remains to be established |
| --- | --- | --- |
| A candidate delivers its stated output but leaves an occupant or service System worse off | If the design violates an existing limit, change or exclude the design. If the team overlooked a consequence, find out who bears the loss and how it affects the use | Whether the loss rules out a variant, changes a preference or calls for an agreed change in the terms |
| A new means makes a previously unattainable use plausible | Add a use–concept pair and compare its worth with the selected portfolio | Actual demand, feasibility and admission; technical possibility alone supplies none of them |
| Different family members require incompatible assumptions | Separate their applicable conditions, introduce a justified branch, or change the family basis | Shared resources and cross-member consequences under the proposed arrangement |
| The target variant is plausible but its construction, evidence or support cannot be obtained | State what delivery would depend on. Use `SYSE.23` for a change to the builders or `SYSE.24` for another way of obtaining the result | Evidence that the proposed means would work. If an existing commitment is at risk, how to meet it or who could agree to revise it |
| A candidate disproves one interpretation of the problem but leaves another useful | Revise or retire the defeated claim and preserve the supported branch | What the evidence supports about the remaining branch and any question still open |

A better means may change which problem is worth current attention. Conversely, a revised problem may change which retained design is useful. Preserve the reason for that movement. A previously rejected design can become useful when its grounds change.

**Can you return to a design you set aside?** Start with the use that made it worth reconsidering. Look for the decision and the test, resource limit or earlier preference it relied on. Trace a failed check to the member, combination or means of supply it ruled out. If the reason cannot be recovered, assess the available design against the present need and leave the historical judgement open. Compare the configuration and operating conditions behind each observation with those proposed now. Establish what it still tells you about the effect in use. Apply the current admission rules and compare preferences separately (§4.1.3). If a test is needed, [work it out from the intended use](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd) or use an existing test that covers it. To change the design, [recover the version you can modify and the means to test the change](../../../sections/09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4042---continue-without-losing-the-question-or-the-material). Before giving up a trial slot or discarding observations, ask when you or a successor must commit to a particular build or test. What must still be known by then to choose it? A missing distinction can call for an earlier finding, a different test or preparation that leaves several tests possible. If the old rule stopped development of the entire family, test its grounds against the options you are considering now. Distinguish what you can offer unchanged, what remains excluded and what you still need to establish. To rule out the family, show why the exclusion covers every member. If the original reason for stopping no longer applies, try constructing a design it previously ruled out.

**Can the family serve the proposed range of uses?** For each use, find which variants could serve it. Then work back to the point when someone must select or configure a variant. What can that participant tell about the use by then? If the available information still fits several uses, look for one variant that would work whichever use arises or a design that leaves the choice open long enough. For each later choice, [apply the evidence that covers the selected configuration](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1341---perform-the-move). What remains to be checked once the choice is known? Allow time, means and authority to configure, check and put the result into use. Earlier evidence can settle the technical question even when a separate run is still owed. If others can choose independently, cover [the combinations they can produce](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse641---perform-the-move). If the selection depends on knowing something that only operation will reveal, consider earlier observation or a different division between what is common and what can vary.

##### SYSE.22:4.1.5 - Compare complete alternatives and stop at a useful decision

Compare complete candidates under the same conditions in each operating profile that could change the family decision. A shared interface rule or bound can cover several profiles. Show why it holds even for their consequential differences. Inspect individual cases when the common basis leaves an outcome open. Include any failure that reopened the decision. Keep admission constraints separate from preferences. If a benefit depends on a builder change, include that change and its burden or keep the benefit conditional.

When profiles favor different members, the useful result can be a family rule assigning different variants to
different conditions, rather than one universal winner. Examine the shared consequence: supporting two members
may require extra configuration, spare parts, qualification or service Work. The cost of the portfolio is not
necessarily the sum of isolated variant estimates; common tools can save work while common scarce resources
can create conflicts. Do not claim family superiority from two separate local wins.

Identify the chooser and the alternatives that party can decide between. For a team allocating an experiment, a trial can itself be the selected option. For a product owner comparing designs, the same trial can supply grounds for a later choice.
For a discretionary probe, ask what you would do on the present evidence. Which obtainable finding would change the choice or settle a question on which the recipient needs assurance? Consider the chance of obtaining that finding in time, the difference it would make and the full cost of finding out. A cheaper observation may settle the question, or a first failure may make the rest of the trial unnecessary. A commissioned test or explanation has its own terms of completion. Stop with the comparison if that answers the question. State where a narrower finding applies.
Use `C.11` when the chooser needs to compare available options. Before acting on a choice, establish who may authorize the work and whether the performers, means and permissions are available together. If a condition fails, reconsider the affected options.

##### SYSE.22:4.1.6 - Pass the unresolved engineering question at its actual scope

The receiving work determines the next use of the joint account. A compatible use–concept pair can go directly
to architecture Work through `SYSE.6`; a supported member can proceed through its existing realization
arrangement. Use `SYSE.23` when the unresolved question is which change in the target or its builders is
worth making to enable later changes. Send the expected change family, blocked correspondence, current configuration and realization basis, protected conditions, horizon and relevant uncertainty. If the choice of product is open, ask which later changes the project would need under each option. The team can compare investments for a change common to the surviving options while leaving the product choice open. If the need depends on that choice, show how the case for investing would change with it. If a product would qualify only after the investment, compare it together with that investment against alternatives the project could also deliver. Use `SYSE.23` for the investment choice.

Use `SYSE.24` when the needed contribution is clear and the remaining comparison is how to obtain it. Use `SYSE.14` when a party needs to decide which actual units or proposed configurations may enter a particular use or stage of work. Supply the intended use, applicable limits, evidence and any permissions or undertakings that bear on release.
If the question instead concerns wider agreement about the problem, return that question to the relevant
problem-structuring or strategy practice.


A builder improvement from `SYSE.23` returns as a changed feasibility premise only for the family options it
affects. An investment decision can support an expectation of improved feasibility. Stronger reliance needs evidence of the capability
or a realization result that demonstrates the improvement. Reconsider the comparison to the extent that the new result warrants.


#### SYSE.22:4.2 - Record the Result

The joint problem–System-family account records these eight items:

| Result position | Required content |
| --- | --- |
| decision boundary | Project System or System family, membership and effectivity basis, current use, environment, affected Systems, configuration, horizon, resources, chooser, authority, and receiving decision. |
| situation and claim basis | World-side occurrence, condition, or unresolved possibility; separate assertions, observations, evidence, source, interval, and uncertainty. |
| problem archive and portfolio | Retained and selected problem records, their different membership rules, lineage, resources, applicable premises, stops and reopen conditions; actual expiry where a qualification, right, resource or promised-use window ends. |
| System-family options | Actual Systems and configurations, family identity, architecture, variant and effectivity rules, possible-future specifications, realizability, and builder dependencies. |
| plural-search results | Exploration archive and each Front with its candidate set, retention or admission rule, comparator, characteristics, date, and currentness. |
| correspondences | Each relied-on relation between problem and option, the conclusion it changes or preserves, the evidence for the relation, which variants that evidence covers and what uncertainty remains. When the option changes provision, identify the commitments it would meet and any work or agreement still needed. For a choice that depends on the use, state how to select a suitable variant in time or what still prevents that choice. |
| comparison and any choice or probe | Fixed `OptionSet`, common basis and rule, probe budget and value when relevant, grounds for the result and what would change it. For an open choice, give the eligible options and the decision or information still needed. |
| continuation | Retained alternatives, planned and performed later Work when it occurs, receiving results, and selective reopen relations. |

#### SYSE.22:4.3 - What Changes in Practice

The project stops treating backlog items and design variants as two fixed columns. It can say which world-side
change reopened which problem–option pair, why a candidate remains in an archive but not the current decision,
and how far the comparison takes the project. It can show what depends on the remaining choice and which work can proceed independently.

### SYSE.22:5 - Worked Case: Heat-Pump Controller Family

This example shows how to choose an experiment when a change in use has reopened the design of a System family. A manufacturer maintains heat-pump controllers for occupied apartment buildings. The installed controllers and a laboratory unit are actual Systems. The alternatives are proposed specifications for family members. The manufacturer has one window for a reversible building pilot.

The building owner wants to reduce peak electrical demand on cold mornings. The earlier design used a schedule optimizer and cloud forecasts. Three findings reopen the comparison.

1. Several buildings lose network service during the coldest periods. In the proposed cloud-only design, the controller returns to ordinary heating when the forecast is lost.
2. In one installed configuration, frequent compressor cycling increases service calls.
3. A new tariff rewards short demand reductions and penalizes slow recovery. In a slow recovery, occupants may also be left cold.

Three questions now matter. How far could the controller reduce the peak and still restore normal heating promptly? Could it sustain the reduction during an outage? How would it affect cycling? The engineers trace the effects as in §5.1. To keep reducing demand during outages they propose local fallback. To reduce cycling they propose variable-speed control with the incumbent local controller. Both alternatives call for a fresh estimate of peak power and recovery time. They keep the cloud-only proposal for comparison. The following examples of problem–option correspondences identify where an investigation could change the choice.

| Problem record | System-family option | Decision-bearing correspondence |
| --- | --- | --- |
| Peak demand and recovery in occupied rooms | Cloud-only scheduling | With a connection, reducing the peak for longer can delay recovery. Estimate peak power and recovery time for the same cold morning. |
| Continuity during network loss | Local fallback | Cloud-only scheduling abandons the reduction when the link fails. A local forecast could sustain it. Check processor load, room temperatures and recovery. |
| Compressor cycling for the affected configuration | Variable-speed compressor with incumbent local control | Variable speed can change cycling and energy use while increasing calibration and service burden. |
| Voice-control request in the archive | Voice gateway in the option archive | The team identified no current use that would justify spending the pilot window on voice control. |

The first three rows identify three problems worth investigating. The voice-control request stays outside the current decision. To judge either new design, check its effect on all three problems. For example, does local fallback increase cycling? Can the incumbent local control keep the reduction in effect with the variable-speed compressor? A promising answer to one problem can expose a failure on another.

The earlier Front compared seasonal energy use and peak power. Suppose independent estimates put every candidate within the agreed seasonal energy budget and the product-family owner regards the remaining differences in seasonal use as immaterial for this development choice. Keep that budget as an admission condition. Reopen the estimates if operating schedules change. Compare the eligible options on continuity, recovery time, occupied-zone temperature, peak power, compressor cycling, processor load, calibration effort and service burden. With new options and new grounds for comparison, establish the Front again.

For the product-family owner, three development options are under consideration.

1. continue developing the cloud-schedule specification;
2. develop the local-fallback specification; or
3. develop the variable-speed-control specification.

Suppose the manufacturer and building owner agree on these rules for the development comparison. For each configuration the product-family owner checks whether the design meets the safety limits, keeps occupied rooms within the range the operator has promised and sustains the specified demand reduction through the outage. The safety and temperature limits apply throughout the exercise. To qualify, the rooms have to return to the narrower normal temperature band in less than 20 minutes after the reduction ends. Peak processor load has to stay below 70% throughout. The product-family owner compares eligible options by the partial order in §4.1, using the agreed directions of improvement for the eight characteristics.

The cloud-only option fails on continuity. Assume the existing evidence supports variable-speed control under all these conditions where the matching output board is fitted. For local fallback, the product-family owner lacks evidence about processor load and recovery under network loss in the two proposed configurations. Assume the other admission checks are supported, including continuity in the specified outage. A failure during the trial would reopen any affected finding.

The **controller-family council** is the deciding Agent. Its current assignment authorizes it to choose the next
engineering probe, or decline new probing on the present basis, and allocate no more than 160 engineering hours.
The building operations manager decides whether to permit an occupied-building trial. The product-family owner decides on later development and adoption. Selecting a probe settles neither question.

The council uses one shared comparison basis:

- The council's `OptionSet` consists of the two trials below and proceeding without one. Which result could change the owner's development decision in time?
- The council's `BeliefState` includes the three findings, the owner's admission rules, the failure of cloud-only scheduling, the evidence for variable-speed control and the remaining uncertainty about local fallback.
- The `OutcomeModel` links findings to eligibility. The local-fallback proposal covers two configurations. The owner needs grounds for both to commit to that proposal. A failure in either or a demonstrated incompatibility across the two excludes the joint proposal. A supported pass in one can still matter for that configuration. If a necessary check remains unresolved and no failure is established, eligibility remains open. The calibration trial can refine the expected burden of variable-speed control.

| Candidate next probe | Bounded burden | Distinguishing observations | Effect on the current decision |
| --- | --- | --- | --- |
| Scripted network-loss and cold-recovery trial | Up to 96 engineering hours, two hardware-in-the-loop bench days, one three-day reversible building-pilot window and about one week of delay. | For each configuration check continuity, safety and occupied temperatures. Establish recovery time from the end of the reduction by measurement or by showing how a measurement on the other configuration bounds it. Measure peak processor load over the exercise for each configuration. A recovery time of 20 minutes or longer fails the timing check. A peak load at or above 70% fails the load check. A range of possible values that includes both passing and failing values leaves that check open. | If the configurations are compatible and both pass all applicable checks, admit the joint proposal to the owner's development comparison. Compare the two options wherever both qualify. Preserve any narrower result. If a bench failure already settles the decision, reconsider the need for the pilot before spending the window. |
| Variable-speed calibration trial | 128 engineering hours, four calibration-rig days, the same single building-pilot window and about two weeks of delay. | Calibration effort and service burden may fall or rise within the supported range. | Either result refines the comparison of burdens for variable-speed control. The processor load and recovery of the local-fallback controller remain open. |
| No probe | Preserve the pilot window and engineering capacity. Proceed without trial delay. | No new observation. | The owner can consider variable-speed control where supported. Cloud-only scheduling fails the continuity check. Local fallback remains open for the two configurations. |

The council's `ChoiceRule` weighs the difference each trial could make against its full burden. Suppose the next investment will fix the controller hardware for several years. The two proposed configurations have the larger processor for local fallback and the matching output board for variable-speed control. Local fallback could spare the manufacturer a costly compressor change. Suppose the investment in that change would outweigh any saving the calibration trial could establish. Without new evidence the owner would have to set local fallback aside for this investment.

In this case the product-family owner can wait one week. Suppose the owner's comparison allows the engineers to use the single building pilot to estimate recovery for both configurations. They plan to run one in the building and check control behaviour and processor load for each on the bench. Independent evidence for the same plant and operating profile bounds the difference in recovery time between configurations by one minute. This bound covers the effect of differing control responses over the specified outage and recovery. The week includes both bench runs, the pilot, interpretation and reporting to the owner. The council judges the chance of avoiding the compressor change worth up to 96 engineering hours, the scarce pilot window and the delay. Assume the team and facilities are available, the operations manager can consider and authorize the pilot in time and the allocation would displace no more valuable work. The calibration trial would take longer than the owner can wait and would leave the decisive uncertainty open. Both trials separately fit the 160-hour budget. Reserving the full 96 hours for the first and 128 for the second would exceed the budget. The trials also compete for the one pilot window.

Under `C.11` the council records `ChoiceResult-HPF-1` with `choiceDisposition = choose_now` and the network-loss and cold-recovery trial as its `selectedOption`. It allocates 96 hours. For the owner deciding which specification to develop, waiting for that trial can warrant `probe_again`.

Now suppose the pilot would displace more valuable protective maintenance, or the team could only start after the investment decision. The council can decline the probe. The product-family owner can still proceed with the qualified option where it applies. Eligibility of local fallback remains open.

Before starting the occupied-building trial, establish that the plan is suitable, the operations manager has granted permission and qualified performers can conduct and interpret the trial. If the manager refuses or withdraws permission, retain the record of the council's choice. Ask what the bench trial alone could settle. The council may select a different trial within its remit or proceed without one. Direct any request for an exception to the party entitled to grant it. The owner retains the separate decision on adoption.

**What could a single pilot settle?** Return to the case in which the operations manager authorizes the pilot. Suppose the manufacturer has promised the building owner a separate run of each configuration in the occupied building. With a result for the first configuration and the one-minute bound, the product-family owner may already have enough evidence to compare the designs for development (§5.1). The first run fulfils only one part of the agreement. If only one run fits in the window, when could the second take place? The council can allocate trial time. Who could agree on behalf of each party to accept an estimate in place of the second run?

**Example of a return to development after a failed bench trial.** Consider a different outcome of the two bench runs. One configuration reached 72% processor load and the other peaked at 68%. The joint proposal fails the load check. Suppose the council has authorized one further bench test. There is time for a revised build for just one configuration. They want to rerun the workload that exposed the excess. The two configurations need different builds. The bench team reports the joint verdict at noon. The developers must select the build by 14:00.

The old reporting service identified the configuration and the workload at noon. Its replacement delivers the same verdict at noon and the breakdown at 15:00. Assume the development team has no other evidence of which configuration exceeded the limit. Interchanging the two peaks preserves the verdict and changes which build to prepare. The product-family owner still has grounds to exclude the joint proposal. The developers can no longer be sure of testing the affected configuration in this slot.

What has to arrive earlier? The bench team could send the identifier of the failing run first. Do the developers receive it in time to match the run to its configuration and workload and choose the build by 14:00? If so, the full analysis can follow. If the run cannot be matched to the build and workload, the identifier alone will not do. Check that the developers can prepare the build in time and reproduce the relevant load. A peak reading locates the failed check. Establishing the cause and checking a proposed correction require further work.

**A change in the offer.** Return to the two original runs and consider a different use of the one remaining test. Suppose the owner would now consider either configuration on its own. The 68% result can settle the load check for that member if it still applies. Check whether the evidence for that member also covers continuity, safety, occupied temperatures and recovery under the proposed use. Apply the owner’s other admission rules as well. The earlier verdict on the pair stands.

Now suppose the owner will consider a configuration only if it records network outages locally. Neither build records them. The old build script skips both configurations once the pair has failed. The new team can change the script to build either member separately. They have both source versions, a recorder they can add to either and time to build and test one variant. With those same means and permissions, what difference would the earlier findings make?

Before choosing, suppose the engineers know that under the same workload the recorder can increase peak load by at most one percentage point and cannot reduce it. With the joint verdict alone and no other load evidence they cannot tell which modified build will stay below 70%. If they can match the peaks to the configurations by 14:00, the ranges are 68–69% for one and 72–73% for the other. Choose the first. If the breakdown arrives at 15:00, it can guide a later trial.

Now add the recorder to the selected configuration, build it and replay the network loss and recovery on the bench. Check the record against the events introduced and measure peak load again. If the peak falls outside 68–69%, revisit the estimate and check whether the workloads really matched. Before accepting the modified design, check which earlier findings still apply with the recorder fitted. Trace any new effects to the operations they could disrupt. Check what remains open under the admission rules, including any new checks the change calls for. A separately promised trial is still due.

Changing the script lets the team generate a variant that the old procedure skipped. Restoring the individual findings guides the use of the one test. To find out what the team actually tried, look at the builds and runs it made. The earlier records contain no test of the recorder.

**Return to the full family comparison.** For any later observation, revisit each correspondence and family decision that depends on it. In this example the controller results leave the archived voice-control request unchanged.

For currentness, first keep the same configurations, relied-on observations, calibration, rights and supported
use while only the source export date changes: the comparison remains usable. Now change a controller
configuration so that the relied-on processor-load evidence no longer covers it, or let a calibration or
pilot permission window end. Reopen or suspend the uses that relied on the changed condition. Keep the needed
qualification with the comparison for later users. The project adopted its own timing and processor limits. A proposed amendment goes to the parties with the engineering grounds and authority to change them.

#### SYSE.22:5.1 - Construct the family account behind the probe and use its return

How did the engineers obtain the alternatives in §5? Following `SYSE.2:4.3`, they trace the forecast through the connection, controller and compressor to the occupied rooms. Losing the forecast breaks the proposed means of reducing demand. They retain the peak-reduction objective and the operator's undertaking to protect occupied rooms. They add the outage to the situations to be covered and establish with the owner how quickly normal heating is to resume. In the other direction, the availability of a new local controller suggests coordinating short reductions where only fixed schedules had been affordable. That is a reason to investigate the peak and recovery together, even in buildings that have never lost a forecast.

They then vary the means at the failed connection. One proposal adds an independently functioning local mode;
another changes compressor control while retaining the existing local protection. The cloud-only proposal is
kept in the comparison long enough to show why it fails the revised condition. Voice control does not repair
that connection and stays outside the selected portfolio.

For this constructed account, assume the larger processor is available only in two controller configurations,
and that the variable-speed compressor needs its matching output board. The option descriptions therefore
name those combinations and the effectivity proposal; they do not offer every feature on every installed unit.
The larger processor makes local fallback plausible. Apply the one-minute bound from §5 to see what the pilot could settle. If the evidence puts recovery for the tested configuration between 17 and 18 minutes, the other takes at most 19 minutes. Both pass the timing check. If the evidence instead puts recovery between 18 and 19 minutes inclusive, the bound for the other configuration reaches 20 minutes. Exactly 20 minutes would fail. The tested configuration passes. The bound alone leaves the other result open. An established failure of either excludes the joint proposal. Retain any result that still applies to a narrower offer.

Suppose the installer can choose either configuration tomorrow but cannot run another pilot by then. With all other checks satisfied, the first result lets the installer choose either configuration on timing grounds. The second supports only the tested one. To keep both options, the engineers need a tighter bound or a further result before the choice takes effect. If obtaining it would delay the choice, could they still fit and check the selected controller in time?

Take the first timing result. Suppose the authorized trial also settles the outstanding load checks in favour of both configurations with the larger processor and the earlier findings still hold. Local fallback now qualifies for the development comparison there. Both also have the output board for variable-speed control.

**Which alternatives should stay under consideration?** In this example, separate estimates for the same building and operating profile show that local fallback reduces the peak further, while variable-speed control calls for less service work. Each has an advantage on one of the eight agreed characteristics. Neither can dominate the other on the eight characteristics. Both remain on the Front for this two-option comparison. The trial settled eligibility. The estimates supplied the two advantages.

**Is keeping the compressor worth the extra service work?** To answer the product-family owner, estimate the cost of replacing the compressor and the extra cost of servicing the existing type over the same period. Who would pay each cost? Suppose the manufacturer bears both costs, all other costs are equal and the parties agree to choose between the two eligible options on total cost, accepting the other performance differences, including the difference in peak reduction. If the manufacturer can supply the extra service, the owner can favour local fallback when the avoided replacement cost exceeds the extra service cost. If service work would fall to the building operator, ask what the operator can undertake and on what terms. The manufacturer’s saving alone would leave that choice open.

Before releasing any unit to service, apply `SYSE.14` to its configuration and intended use. The portfolio still contains three selected problems.

A separate supplier-change inquiry reveals that producing and assuring more combinations with rig `R4` calls for repeated interface work. Which changes to the controller, rig and evidence would reduce that work while preserving the comfort and configuration limits? In the investment example in `SYSE.23:5`, the manufacturer expects to qualify a second supplier even if it keeps the current type of compressor. The fallback trial can inform claims about the two configurations tested. Identify which of those claims depend on the interface before extending them to the new supplier.

**A different installation.** Suppose the team is assessing local fallback at a later site with the smaller processor already in place. On that processor the fallback algorithm
would exceed the same load limit. The passed trial remains valid for its two configurations. The revised family
account keeps the supported larger-processor member where applicable. The same fallback specification fails
the load limit on the smaller processor. This rules it out for that use.
Incumbent local control can retain its previously supported use while a different algorithm or board is
considered for the unmet demand. The owner compares a separate branch's supply, configuration and service
burden with replacing the small board. Reclassifying the small-board building as “not a customer” would change
the problem scope and require its own grounds and authority; it would not demonstrate that the fallback solves
the original use.

With `SYSE.22`, engineers can reconsider which problem–variant pairs to pursue. With `SYSE.23`, they can decide whether to invest now in changes to the controller or the test rig that would make later variants easier to build and qualify. What would each investment take, and what other work would it displace? Either decision may have sufficient grounds while the other remains open.

### SYSE.22:6 - Bias Annotation

Watch for these six recurring biases:

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| treating the backlog as fixed | The approved backlog becomes the permanently current problem. | Recover the world-side situation and the receiving claim's applicable premises, including real time limits; reopen only decisions affected by their change. |
| solution-fixation bias | Every observation becomes a modification of the incumbent design. | Reopen both problem formulations and family alternatives; admit a branch, replacement, or stop when supported. |
| archive-as-portfolio bias | Everything worth remembering receives current attention and budget. | Keep retention membership separate from current portfolio membership. |
| one-Front bias | Points from changed candidates or comparators are plotted as one improvement curve. | Identify each Front and its basis; make any cross-basis comparison separately. |
| novelty bias | A distant or AI-generated option is treated as useful or admissible by novelty alone. | State the reference set, admission rules, consequences, and evidence. |
| measurement maximalism | The project waits for field-wide prevalence or conclusive causal attribution before a reversible probe. | Use proportionate evidence with explicit uncertainty and limits. |

### SYSE.22:7 - Conformance Checklist

- [ ] The decision boundary identifies the actual System or intended System referent selected for engineering, or the System family; current use, environment, affected Systems, configuration, horizon, chooser and authority. For a creator, it retains the product-use grounds and bounded acceptance.
- [ ] World-side problem situations and `ProblemCard` epistemes remain separate.
- [ ] The problem archive and finite selected problem portfolio have separate membership rules.
- [ ] Actual Systems and configurations remain separate from possible-future specifications.
- [ ] Every option identifies its family architecture, membership or variant rule, and effectivity basis.
- [ ] Exploration archive, Fronts, and current `OptionSet` retain their own candidate and admission rules.
- [ ] Each relied-on correspondence identifies the effect on the decision or the question still open. The grounds cover every applicable admission rule for each option claimed to qualify. A failure is applied to the use and configurations it rules out. A result transferred between variants identifies the shared basis and the differences that could change the conclusion. Where a test result serves several variants, identify any test work still due under the agreed terms.
- [ ] The comparison identifies eligible options, the evidence for each claimed Front membership and any open comparison that could change it. It preserves protected losses and consequences for affected Systems. For a choice among variants, what can the chooser tell by the time they have to commit? Can they commit to a variant that serves every use still possible, or to an arrangement that lets them select, check and supply the right variant in time (§4.1.4)? The account gives the grounds for the choice or identifies the remaining gap. If later work relies on this comparison, which conclusions can it use while the choice remains open?
- [ ] Where a choice or probe is proposed, the account states its basis, rule, full burden and value when relevant, the means and authority to carry it out, and what would warrant reconsideration. Reuse sufficient findings for the comparison. Check separately which runs or reports are still owed.
- [ ] Proposal, planning, authorization, performed Work, observation, and later adoption retain separate results.

### SYSE.22:8 - Common Failures and Repairs


| Recurring failure | Repair |
| --- | --- |
| Backlog equals problem portfolio | Repair the selected `ProblemCard` values and state why each receives current attention. |
| Candidate specification equals future System | Keep the specification possible-future; state realization and later-test Work. |
| *Addresses problem* fills every correspondence cell | Show which admission, comparison or action changes, why it holds in the new conditions, or what consequential question the evidence leaves open. |
| Archive equals Front | Preserve archive membership under its retention rule and Front membership under its comparator. |
| A changed Front is presented as improvement on the old Front | For a claim about better designs, apply one justified set of admission and comparison rules to the old and new candidates under the same use conditions. Check which differences persist and limit the conclusion to the evidence available. Report any change in the question separately. |
| A probe choice is presented as family adoption | Identify later planning, authorization, Work, evidence, and adoption decision. |
| Every new source restarts the project | Find which assumptions or alternatives changed and reopen dependent results, including earlier selections. |

### SYSE.22:9 - Consequences

The project can change both what it is solving and what Systems it considers without discarding lineage. Useful
stepping stones remain recoverable, stale comparisons become visible, and one bounded probe can be chosen while
the problem and System family remain revisable.

The cost is maintenance of identities and decision-bearing correspondences. Some correspondences may remain unresolved.
The best current result may be a probe, rejection, or referral to another decision.

### SYSE.22:10 - Rationale

FPF supplies problem records, plural search, archives, Fronts, currentness, comparison, and choice.
Systems Engineering adds the action-changing specialization: selected problem formulations must be compared with
architecture- and configuration-identified System-family options under project use, operational environment,
affected-System consequences, realization limits, and engineering evidence.

The terms *problem factory* and *solution factory* describe different but corresponding Work and Method structures. The described Work can take place concurrently. Identify the Systems involved separately; use SYSE.20 when overlap or required order becomes the engineering problem.

### SYSE.22:11 - SoTA and Source Use

Engineering can revise problem formulations and System-family options together, including the Work and Methods used to develop them. Problem archives and portfolios retain material for later choices; comparison and acceptance use their stated bases. When the way of developing a System becomes the obstacle, the same inquiry can extend to its builders.


NASA's [Design Solution Definition
guidance, §4.4.1.2](https://www.nasa.gov/reference/4-4-design-solution-definition/) connects iterative
concept development, operating concepts, stakeholder expectations, technology maturity and enabling products.
Use a sufficient result from that practice directly. This pattern's additional work is the engineering
connection between a changing problem portfolio and configuration-qualified family alternatives: explaining
which combination is reachable, which use it can answer, and which changed premise reopens the comparison.

A competent product-line practice can provide a variability model and a way of producing its members.
For example, the SEI [production-plan guidance](https://www.sei.cmu.edu/library/guidelines-for-developing-a-product-line-production-plan/)
describes how core assets are used to build a particular product. Retain that supported basis rather than
rebuilding it here. The remaining question in this pattern is whether changed use and realization conditions
require a different family option, problem formulation or current commitment.



| Source | Retained contribution | Use boundary |
| --- | --- | --- |
| Dorst and Cross (2001), [*Creativity in the design process: co-evolution of problem–solution*](https://doi.org/10.1016/S0142-694X(01)00009-6) | Mutual development of problem and solution spaces in protocol studies of experienced industrial designers. | Use as bounded design-process evidence; establish the current System family and configuration separately. |
| Liker et al. (1996) and [Sobek, Ward and Liker (1999)](https://shop.sloanreview.mit.edu/store/toyotas-principles-of-set-based-concurrent-engineering) on set-based concurrent engineering | §§4.1.2–4.1.4 combine the limits from design and manufacturing before committing to family features. | The automotive studies support the search for feasible sets. How late a choice can stay open also depends on which checks will still be possible (§5.1). |
| Castle, Stock, and Gorochowski (2024), [*Engineering is evolution*](https://doi.org/10.1038/s41467-024-48000-1) | Variation, expression, evaluation, selection, exploration, and exploitation as an engineering perspective. | Use the evolutionary analogy as a hypothesis source; ground the current engineering Method and cultural claims separately. |
| Zhang et al. (2025), [*Darwin Gödel Machine*](https://arxiv.org/abs/2505.22954) | In §4.1.4 recover an earlier design, its evaluation and a way to branch from it. The authors select earlier coding agents and use their trial logs in making a further variant. | Treat coding benchmarks as one application case; test transfer to physical Systems and causal claims separately. |

Reconsider how you use a source when changed evidence alters its practical contribution or the scope of the conclusions you can draw from it.

### SYSE.22:12 - Relations

- `SYSE.1`, `SYSE.16`, and `SYSE.17` supply project focus, operational environment, and affected-System
  consequences for compatible uses.
- `SYSE.2`, `SYSE.6`, `SYSE.7`, `SYSE.10`, and `SYSE.13` supply linked concepts, architecture decisions,
  descriptions, evidence, and family/configuration/effectivity identity.
- `SYSE.15` can supply a compatible engineering-Method repertoire. `SYSE.21` can supply bounded observations of
  an enacted variant and its population; each claim keeps its own evidence and transfer boundary.
- `C.40.CD:4.1–4.6` supplies the general reciprocal development of a question and a way; `SYSE.22:4.1.1–4.1.6` binds its use here to family compatibility, realization and receiving decisions. `SYSE.2:4.3–4.6` supplies the linked use–concept construction, and `SYSE.3:4.2–4.4` the realization branch.
- `C.22.2` governs `ProblemCard` epistemes and `C.22.PFR` any world-side `ProblematicForRelation`. `C.17`, `C.18`,
  `C.19`, `G.5`, and `G.11` govern characterization, archives and Fronts, live pools, selected sets, and
  use-qualified currentness. `SYSE.19` and `SYSE.23` retain changed-premise and claim-specific receiving rules.
- `C.11.CRC` governs finite configuration-relative contribution comparisons and `C.11` the bounded choice.
- Supply the project focus, selected problem portfolio, System-family options, correspondences, unresolved mismatches and any `ChoiceResult` to the Agent using `SYSE.23`. Identify what depends on a choice still to be made.
- Feedback reopens `SYSE.2`, `SYSE.6`, or `SYSE.13` when it calls a premise of the affected decision into question or meets a stated review
  condition.
- Decision Design, Strategy, Method Engineering, and Operations Management retain their
  domain Methods even when their Work uses the same archives or decisions.

### SYSE.22:End
