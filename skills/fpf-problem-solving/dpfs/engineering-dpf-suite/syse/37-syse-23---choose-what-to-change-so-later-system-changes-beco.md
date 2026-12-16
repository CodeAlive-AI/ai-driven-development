## SYSE.23 - Choose What to Change So Later System Changes Become Easier

> **Status:** Stable

### SYSE.23:0 - Use This When

Use this pattern when an expected change to a product or family is slow, expensive, unsafe or hard to justify for use, and the project needs to decide where to invest. Engineers may call this a question of *evolvability*. What would still make the change hard if the product itself were easy to modify? What if its builders could already make and check the proposed variant? Compare the work left in each case. A constraint can lie in the project system-of-interest, its family architecture, a builder or enabling System, a platform, a Method, a performer’s capability, the arrangement of the Work or the way these contributions fit together.

Here, the **builder arrangement** comprises the named Systems, Agents, Methods, Work, services, configurations,
and direct relations used to make, change, verify, release, or support the project system-of-interest for the
selected future-change family. An account of that arrangement identifies each participant and relation.

**First move.** Pick a change the investment is meant to support. Identify what should change for users and what they should still be able to do. Follow the consequences through the product, the work of its builders and the support that users will need. Where would progress stop, work have to be repeated or an earlier check cease to apply? Identify the result needed there and who or what could supply it. If several changes are expected, consider each difference that could affect the choice, including demand for the same equipment, expertise and support at the same time.

A useful first finding identifies what limits the change, where and on what grounds. To decide where to invest, develop three parts of the answer.

1. Establish what is known today. A characteristic of a structure, a capability of a named agent, work and resources spent on a change, what the product and its builders permit together, and what caused a delay are five different claims. Identify what observations, models or estimates support each relevant claim and what remains open.
2. Describe the proposed changes to the system and its builders. Identify parts and wholes within each System at the scales that affect the decision. Trace what one supplies to another and how the work would be arranged.
3. Show what the comparison lets the project decide. What would justify keeping the present arrangement? What still depends on the priorities of those who can commit the funds? State the grounds for any decision and what could change it.

Here an **Agent** is an admitted System considered in an agent role, with enough agency for the named
decision or Work, scope, and period; `A.13` supplies the underlying agency result. System identity, local
system-role classification, capability, assignment, authority, and actual performance remain separate
claims. `C.11` uses `DecisionSubject` for whoever or whatever carries the choice, at the level to which
it is attributed, such as a person, team or organization.

Use `C.25` when the immediate task is to repair one composite quality claim. Use `C.30` and `C.32` when the
immediate task is to characterize or choose one architecture independently of the relation between the project system-of-interest and builder arrangement. Use
`SYSE.6` when the current option set concerns only the engineered-System architecture. Use `SYSE.12` when the
practical result needed is one engineering-platform service. When the needed change is primarily organizational
or concerns human capability, use the relevant Organization Change Engineering or Human Capability Development
DPF result when available; otherwise name the specialist help needed and use a qualified source. Use `SYSE.21`
when cultural continuation is the current question.

#### SYSE.23:0.1 - Short Practitioner Use

Begin with the investment decision and horizon. One expected change may settle it. Where the undertaking includes several change families, follow the distinctions and connections that affect the same investment, including a shared builder that can support each change separately but cannot serve the permitted combination.

1. State the change to be made, the project system-of-interest when it already exists or the intended-system
   claim when it does not, the configurations affected, the horizon, protected consequences, resources,
   `DecisionSubject`, chooser granularity, and authority.
2. Classify each current claim before assigning a quality bearer. Separate architecture characteristics, holder
   capabilities, change-Work results and resources, joint-arrangement claims, and causal or contribution claims.
3. Identify parts of each System and the members of a product family separately. Trace what its builders supply and how the project uses each contribution. Which operations belong to the chosen Method, and which results can come from elsewhere? For a past change, establish which performances made up that Work. Check order or overlap where it matters.
4. Keep obtaining architecture relations and current observations separate from specifications and expected
   characteristics of possible-future structures.
5. Compare continuing as planned with changes to the product, its builders or both. Which later changes could the project carry through in each case? Check cost, assurance, rollback and who would take on additional work. Include support for existing users during the transition.
6. Compare each proposed change with continuing as planned (`C.11.CRC`). For the options under consideration (`OptionSet`), state the common basis and the rule for choosing (`ChoiceRule`). What could further investigation change, and at what cost? Apply `C.11:4.2.4`. Give the `ChoiceResult` the rule supports or show those who decide which proposals qualify and what remains unsettled.
7. For a chosen change, establish what authorization and implementation it needs, using any applicable plan, authority or work already in place. Obtain missing authority before carrying out the work. Use observations of its
   effects to test the earlier claims when those effects are at issue. The decision can request implementation before the change occurs.

The order of the questions above need not match the order of the work. Development of the project system-of-interest
and its builders, platform service, Method change, evidence Work and capability development can
overlap, recur or remain separate Work wholes.

### SYSE.23:1 - Problem Frame

Whether a redesign helps depends on what the product’s builders and operators can do. For example, a factory may need a new fixture to fit a replaceable module. A simulation team may produce a design that the factory can build but the service team cannot maintain. Follow the work all the way to the intended use before attributing the difficulty to the design. Changing access to equipment, evidence, skills or permissions can sometimes remove the constraint while preserving the design.

*Evolvability* is therefore an entry word, not a ready-made scalar or one universal quality bearer. An
architecture-characteristic claim concerns an identified selected structure of a System, family relation,
platform, or Method. A capability claim concerns a named holder and target Work under stated conditions. Lead
time, rework, defects, and consumed effort may be results or resources of bounded change Work. A claim about the joint arrangement of the project system-of-interest and builders identifies its participating Systems, Methods, Agents, and relations. A claim
that one architecture change caused or contributed to a Work result needs its own support. These claims may be
compared, but they do not become the same kind.

The product and a builder can each have constructive parts. Family membership identifies which products share a family rule. It does not show that they constitute one larger System. A local change can affect the functioning of a containing System, apply across variants through their common design, or shift work to an external provider. Establish the particular connection used in the investment argument. A builder may supply the product without being part of it. Build-the-builder Work may precede a test without being a constituent of that test.

### SYSE.23:2 - Problem

The first failure assigns every evolvability quantity to an unnamed *system*. Evidence from one software
module, prototype, team, or change occurrence is then reported as a characteristic of the product family,
factory, engineering platform, Method repertoire, organization, and culture. No one can tell whether the claim
concerns architecture, capability, Work performance, a joint arrangement, or causal contribution.

The second failure chooses a familiar mechanism before the claim subject is known. Mechanisms such as modularity, standard interfaces, automation, digital twins, feature flags, AI coding,
continuous delivery, or reusable tests are treated as universal answers. Each can help one change family and damage another through latency, coupling,
option loss, verification load, supplier dependence, configuration growth, security exposure, or maintenance
burden.

The third failure describes a desired architecture as if it already obtained. A roadmap contains a configurable
platform and automatic evidence reuse, so current lead-time claims are calculated from those possible-future
features. The investment decision then uses benefits that only the investment could create.

The fourth failure treats growth in the number of variants as continuing development. Without a time limit or a stopping rule for today’s decision, the team can keep generating options after it has enough to choose. Each variant can add integration, assurance and support work. What can the project now change that used to be beyond its reach? What would let practitioners discover another limitation, try a different arrangement and revise their methods again? A project can bound today's investment and keep that capacity for later development.

### SYSE.23:3 - Forces

These tensions recur when choosing how to support future changes.

- **Reachability and control.** More admissible variants can preserve future options, while uncontrolled variation
  increases configuration, integration, safety, and service burden.
- **Modularity and system performance.** Looser coupling can localize change, while added interfaces, indirection,
  mass, latency, or duplicated capability can damage current performance.
- **Gain in the project system-of-interest and builder debt.** A shortcut in the project system-of-interest can deliver one increment quickly while making later
  manufacturing, integration, evidence, or maintenance Work harder. To estimate this architectural debt, [trace a later change through the builder arrangement](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23412---trace-what-has-to-change-and-why). Establish which extra work that dependency causes and who bears it. When choosing an investment, include what it would cost to change the arrangement and keep it in service.
- **Platform reuse and local difference.** A shared platform can reduce repeated Work, while forcing unlike
  profiles through one service can erase constraints that matter.
- **Change speed and evidence continuity.** Small reversible changes shorten feedback, while assurance and
  configuration evidence must still refer to the changed System and use.
- **Automation and authority.** AI and robotic Agents can generate, implement, or test more variants, while
  assignment, review, permission, release, and responsibility remain separate.
- **Exploration and exploitation.** A project needs alternatives and stepping stones, while a current decision
  needs a finite budget, protected losses, and a stop condition.
- **Project intervention and cultural continuation.** One successful reconfiguration can justify local use, while
  it does not establish discipline-wide selection, prevalence, or retention.

### SYSE.23:4 - Solution

**Local mantra.** Take a change the project wants to make later. Follow the work through to use. Where would it stall, put users at risk or take enough effort to warrant a change? Try changing what the product needs from its builders, then what the builders can supply. What remains difficult in each case? When the two sides have to change together, identify what connects them and check that it will work during the transition. Compare the result for users and the work for everyone involved with continuing as planned.

Before crediting an improvement, establish which claim you are making. What have you observed about the parts and their interaction, the ability of a builder or the work on a past change? What do you expect from a proposed arrangement, and what would let you tell? Keep these grounds with the comparison and any resulting investment decision. When the change is carried out, check its consequences against that expectation.

#### SYSE.23:4.1 - Perform the Move

1. **Bind the future-change question.** Name what the decision concerns. When the designated project
   system-of-interest already exists, cite a compatible `SYSE.1` result and the plan or decision that designates
   it. When the System is still intended, keep its designator and expected change or use in a WorkPlan, decision,
   System description, or other claim episteme until identity inception. When a System family is in scope,
   identify the family, its actual member Systems, possible-future specifications, membership relation, and
   effectivity basis without calling the family another System. Add current configurations, expected change
   family, use, environment, affected Systems, horizon, frequency or scale of change, protected characteristics,
   resource limits, receiving decision, `DecisionSubject`, chooser granularity, and authority. The expected
   changes must be concrete enough that an engineer can tell what counts as admitted, completed, failed, or out
   of scope.
2. **Ask what the evidence would have to establish.** Are you describing how something is organized, what its holder can do, what happened during a change, what several contributions permit together, or why an outcome changed? A single statement may contain several of these claims. Separate them before testing each on its own grounds.
   - an architecture-characteristic claim about an identified selected structure and its bearer;
   - a capability claim about a named holder, target Work, conditions, and evidence;
   - a result or resource claim about a bounded change-Work occurrence or a declared class of comparable Work;
   - a claim about a joint arrangement with the named project system-of-interest, builder Systems, Methods, Agents, and direct relations; or
   - a causal or contribution claim that connects a changed structure or capability to a later result.
   Identify the world-side subject independently. Treat descriptions, role labels, organization charts, Method
   accounts, and dashboard rows as epistemes or presentation elements used by Work.
3. **Qualify each claim on its own basis.** For an architecture characteristic or `C.25` quality bundle, state
   the bearer, selected structure, change family, scale, reference scheme, window, constraints, mechanism,
   evidence, uncertainty, and material limits on use. For capability, state holder and target Work. For
   change Work, state the Work occurrence, enacted Method, result and resource coordinates, configuration, and
   conditions. For a joint arrangement, state participants and relations. Keep causal contribution separate
   from co-occurrence, sequence, and correspondence. Do not compare claims that use different subjects, change
   families, scales, or horizons without a declared comparison relation.
4. **Identify the structures that could change the investment.** For each needed view, state its `EntityOfConcern`, relation, scale, horizon and decision use.
   - For a **part–whole question**, identify the product or builder, its relevant parts and the interactions that change the investment. For a **family question**, establish membership and the variation the family admits. Several members may reuse one design without being parts of one System. At each needed extent, ask whether the same reported local effort or capability could accompany different work or a different supported result for the whole. Retain that distinction in the model, or show why the same decision still follows.
   - In the **system-of-interest–builder relation view**, identify the direct dependencies, correspondences,
     provider, service, interface, or enabling relations used by this decision. Do not infer part–whole from dependence.
   - In the **Method and Work views**, identify operations that must belong to the change Method, results it can receive from outside and the performances that actually made up a particular change. Record order, overlap, recurrence and resource conflicts where they matter. For example, a release procedure may accept a supplier’s calibration result. If the project has undertaken to calibrate each unit in its own acceptance trial, identify the performer and means for that operation. The same order, calibration before release, can call for quite different investments.
   Leave a view unused when it cannot affect this decision.
5. **Separate current facts from possible-future specifications.** For every proposed change—for example, a
   module boundary, interface, product-family rule, fixture, test service, automation, Method change, or provider
   arrangement—write a possible-future architecture specification and the later Work and observation needed to establish it.
   Keep expected characteristics separate from current readings.
6. **Find the constraining relation and its evidence.** Ask which proposed change to the project system-of-interest is unreachable, too costly, too slow, too hard to
   assure, or too hard to roll back under the current builder arrangement. State the selected structure of the
   project system-of-interest, the builder structure or service, their direct relation, the affected result,
   evidence, uncertainty, and moved burden. When a causal contribution is needed, state the mechanism and the comparison or intervention basis;
   do not promote co-occurrence or earlier order into causation.
7. **Develop alternatives on both sides.** Include the incumbent and materially different changes such as a
   boundary or interface of the project system-of-interest, family configuration rule, builder fixture or manufacturing cell, test
   and evidence platform, release Method, supplier arrangement, or a change spanning both sides. In product–production cases,
   include production-process and production-System reconfiguration when they constrain product-family change
   across generations. State which selected structure each alternative changes and which constraints it leaves
   untouched.
8. **Compare finite changes.** Use `C.32.ACS` to choose a few optimization indicators and monitored guardrails
   with their claim subjects and scales. Apply `C.11.CRC` to each realizable finite change relative to the
   current configuration of the project system-of-interest and builder arrangement. Preserve result and resource vectors, implementation Work,
   interactions, uncertainty, reversibility, future-option effects, and displaced burdens. Do not score possible
   option reach as an already realized operating result.
9. **What can the project decide now?** Fix the set of alternatives for this decision (`OptionSet`). For that set, identify the estimates and uncertainties (`BeliefState`), how each proposal would affect the project (`OutcomeModel`) and how the deciding agent compares those consequences. Use the same basis and `ChoiceRule` for all proposals. Consider the cost, value and remaining budget for any further investigation (§4.1.5). Record a `ChoiceResult` when `C.11:4.2.4` supports one.
   - **Choose now.** Name the preferred proposal, which can be continuing as planned. If the project accepts a set as the answer, identify which retained alternatives tie and which the rule leaves incomparable.
   - **Reject the current set.** Say why each proposal fails.
   - **Probe again.** Name the inquiry, the question it could settle and why the expected gain warrants its cost.
   - **Reroute.** If the question has changed, identify what now needs to be done, who can do it and by what method.

   If the same investment choice belongs to someone else, send them the comparison. When a single choice remains open, say which alternatives qualify, what information or priority is missing and who can supply it. State which losses are unacceptable, the budget, dependencies, grounds for reconsideration and any request to implement a choice. Check what the decision itself authorizes.
10. **Realize and observe separately.** If a change goes ahead, identify the assigned Agents and the Work that changes the project system-of-interest, a builder System, platform, Method or organizational
    arrangement. Establish the authority under which they act and the Method they use. When assessing an effect in use, examine observations of representative changes
    or obtain any missing observations the decision needs. Use relevant measures—for example, reachability, lead time,
    rework, defect introduction, evidence reuse, rollback, consequences for the project system-of-interest, provider burden, or newly exposed
    constraints. Revise only the claims and architecture decisions that the observations support or defeat. Send a human capability
    demand to Human Capability Development if one arises. When cultural continuation is in question, send `SYSE.21` the bounded Method
    or arrangement variant and observations relevant to its transmission, retention or loss.

##### SYSE.23:4.1.1 - Make the future change concrete enough to diagnose

Start with a need or difficulty in use or in past change Work, an expected supplier or operating change, or a finding about a family option from `SYSE.22`. If someone proposes an investment, ask which subsequent change it would help the project make. Which changes has the project promised to support, for whom and by when? Which are still possibilities? Identify the terms of support, who can change them and the evidence needed before a variant can enter service.

**What can the project decide before it selects a product?** Try each product still under consideration. Would it need the same future change? Would the same investment still be worthwhile? If the answers differ, find out when the product choice will be known and when the project would have to commit funds. What would waiting cost or put out of reach? What would the project still have to pay if it chose another product? Consider starting only the work useful across the options. If the investment itself determines which products are feasible, compare each product with the means needed to deliver it. Return the cost and feasibility of each combination to the product decision before either party commits.

Describe a representative change as a difference between two usable configurations under stated conditions.
Name the changed behaviour or interface, the members or installations affected, the result needed from the
changed System, and how successful completion would be recognized. Include the configuration that must continue
to operate during transition. A supplier replacement, a network-loss mode and a different service environment
are different scenarios even when all are called “add a variant.”

Select scenarios that could distinguish the investment alternatives. A near-term change can expose present
burden; a consequential different change can reveal whether the proposed mechanism generalizes; a protected
operating or recovery condition can expose its unacceptable loss. Give projected frequency or scale only when
there is a basis for it. When future demand is uncertain, compare the investment under several plausible
demands and say where the preference changes.

For example, the investment may concern just the next supplier replacement while six released configurations remain in service. A local adaptation can suffice. If a trial under `SYSE.22` already supports local fallback in two configurations, retain that result. To reuse the trial evidence for another supplier, identify which parts of the argument depend on supplier behaviour and establish whether they still hold.

##### SYSE.23:4.1.2 - Trace what has to change and why

What would users or operators notice? If the change should make no difference to them, identify the behaviour to preserve. Start with the proposed change in function, configuration or interface. Trace what has to be revised, made, obtained, checked and supported across product parts, descriptions, production, release and service for the changed system to become usable. Use `SYSE.3:4.2–SYSE.3:4.4` for the work of creating the necessary means. Stop a branch where an available result already suffices.

At a connection between two transformation flows, trace the result from the Work that produces it to the Work that uses it (`E.18.NET:4.7`). Who makes or changes which System? Which Method does each participant use and what does the receiving operation need? Try keeping the Method and changing the performer. Then try changing the Method with the same performer. This can reveal a missing capability, a restriction on access or an operation the current Method omits.

For example, a supplier changes the response time of an interface while retaining its name. The controller may depend on the earlier timing. The emulator used to test it may still reproduce that timing. Follow both dependencies. Even if the controller tolerates the new delay, the team needs grounds for applying the old trial result or a way to reproduce the new response. Check failure behaviour and service support in the same way.

**Which change travels through the connection?** In *change propagation*, modifying one description, interface or implementation calls for changes elsewhere before the new configuration can be used. In *operational propagation*, a disturbance or failure in one part affects another in service.

For example, an adapter can confine later software changes to one component and still deliver a faulty reading to every client in operation. A shared test service can save repeated setup and make several projects dependent on its availability. Compare both consequences for the use in question.

For every apparent bottleneck, compare the required contribution with what the current arrangement supplies.
A slow task can result from intrinsic technical work, repeatable setup, waiting for a shared resource,
missing capability, unresolved authority or unavailable evidence. Each suggests a different intervention.
The number of touched modules and elapsed time of one change are observations, not a causal decomposition.
Use the five claim kinds in §4.1 to keep the supported constraint distinct from the suspected explanation.

The useful intermediate result is a small set of constraining relations and their effects on the chosen
scenarios. It can be written directly on the existing architecture or realization account: what change demands
what contribution, why, from which System or performer, under which condition, and with what support or gap.
Do not model an entire organization when one interface and rig correspondence decides the question.

##### SYSE.23:4.1.3 - Construct mechanisms on both sides of the constraint

For each limiting relation, ask which premise an intervention could change. Keep the incumbent as the common
basis and construct materially different responses. The following alternatives illustrate how to reason.

| Limiting relation | Change to consider | Why it could help and what it can worsen |
| --- | --- | --- |
| A supplier difference propagates into several target parts | Stabilize a boundary and place the varying behaviour behind an adapter | Localizes some later changes; adds translation, interface qualification and possible run-time cost |
| Target differences are manageable, but every variant needs a new setup | Reconfigure or parameterize the production or test means | Reuses setup and description-to-configuration relations; creates parameter validation and provider maintenance Work |
| A common asset forces unrelated members to change together | Separate a justified branch or accept bounded duplication | Reduces coordinated change; increases maintenance, stock, evidence and eventual reconciliation burden |
| Configuration differences repeatedly invalidate evidence | Change the family rule and the evidence argument together | Can make qualified reuse explicit; no identifier or automation by itself establishes that the earlier evidence applies |
| Suitable technical means exist but practitioners cannot obtain a usable result | Change access, service provision, Method, support or assignment under its proper authority | Can remove waiting or missing support; may move burden to another provider or demand capability development |
| The next change is singular and the retained architecture remains adequate | Make a local adaptation, defer generalization, or retain the incumbent | Avoids speculative investment; can leave later changes expensive or foreclose options if the commitment is irreversible |

Try each change through to the result in use. What would users get if the builders stayed as they are? What could the builders deliver if the product stayed as it is? Now try both changes together. If only the combination works, locate the contribution that one side can now supply and the other can now use. If one change works alone, compare the extra benefit of adding the other with its transition and continuing costs. Where several changes have to be supported together, repeat the comparison with their joint demands.

A builder can itself need a new fixture, Method, service or qualified performer. Apply `SYSE.3:4.4` to that
specific unresolved branch. Recursion ends when a compatible supported means is available, an attainable
next inquiry is selected, or the investment is rejected or narrowed. It does not require developing every
builder anew.

When architecture and team responsibilities must change together, involve the affected practitioners in the
same technical reasoning. Explain the constraint that supports or limits the proposal, the proposed boundary, which
later decisions are fixed or open, and what evidence would overturn the proposal. Ask the production, test and service
contributors to carry the scenario through their work and report any incompatibility they can substantiate.
Organization redesign, assignments and authority need their own decisions and Methods.
`SYSE.6:4.1` supplies the architecture decision's fixed/open constraints and receiving uses.

##### SYSE.23:4.1.4 - Compare the transition as well as the possible future

An investment is useful only if the proposed arrangement can be reached and then used. For each serious option,
identify a viable transition from the current configuration through any necessary coexistence to the intended
arrangement. State which current service or production must continue, what can be taken out of use, what must
be qualified before reliance, and what can be restored if the change fails. A physical change may require
rework or replacement rather than an instantaneous rollback.

Test whether all the contributions can be available together. For example, a controller interface, its test adapter, the evidence and the service procedure have to cover the same variant. Check that the engineers use the same signal meanings and timing and that service staff can identify the installed variant. If several operations need the same specialist or facility, check their combined demand during the available window. Use `SYSE.20` to examine the overlap and `SYSE.13` to establish which configurations and times each result covers.

For a staged investment, ask what the first expenditure will buy if the project stops there. Which existing means will the team use to build and check their replacements? Keep support for the old configuration available as long as needed. If the new arrangement later reduces work, count that saving once.

For example, a controller adapter might leave the release team repeating every check because the rig cannot isolate the changed behaviour. Altering the rig alone might leave that behaviour spread across the controller. If changing both lets the engineers confine some checks to the adapter, identify which earlier results the team can still use. Count the avoided checks once for the joint change. Qualify the adapter and its matching test setup first if they would be useful even without wider adoption. Check whether review capacity or commissioning time still limits what users can obtain.

##### SYSE.23:4.1.5 - Judge future benefit against commitment and continuing burden

What work would the project do over this period if it continued as planned? Include changes already arranged and the support due to existing users. Compare each proposal with that baseline for the same future changes and period. Include implementation, transition, operation and maintenance, the work on later changes, and protective work that would fall to someone else or go undone. Add quantities only when they measure the same thing. Assess safety, comfort, strength of evidence and the range of changes still open to the project separately from cost and effort.

For example, to find how much repeated work would justify an investment, compare two ways to carry out the same changes. Suppose each change takes 60 engineering hours today. New equipment takes 240 hours to put into service and reduces each change to 16 hours. Assume the two ways meet the same operating and transition criteria and these terms include all differences in effort. Each change saves 44 hours. Five save 220, short of the initial 240. Six save 264, leaving a net saving of 24. With these estimates, `240 + 16n < 60n` holds for six or more changes. At five the totals are 320 and 300 hours.

If the project may need five changes or six, either arrangement could take less work. Find out whether the sixth change is already promised, likely or only possible. If the new equipment also takes 30 more hours to maintain over this period, six changes would leave the project six hours worse off. Include qualification and adaptation costs on the same basis. Compare calendar feasibility separately.

**Which uncertainty matters to the investment?** Vary how often the project will need the change and how much of the saving it can actually use. Where the preferred arrangement changes, ask those who decide how to weigh a possible saving against the work committed now. For example, with five or six changes and no extra maintenance, the equipment costs 20 extra hours in one case and saves 24 in the other. If the project can accept at most ten extra hours over the period in any case, the five-change possibility rules the equipment out. If the team can afford either outcome and wants to minimize expected effort, how likely is the sixth change? A sixth change would save a further 44 hours. To recover the 20 hours on average, the chance of the sixth change has to reach 20/44 (about 45%). Above that point the equipment saves work on average. A hard limit on extra effort and a preference for lower average effort can lead to different investments.

When the benefit is preserving an option rather than saving repeated effort, name the future change that
would otherwise become impossible or costly, the mechanism keeping it available, its carrying burden, and the
event that makes it worth exercising. A reversible first commitment can be preferable under uncertainty.
An unused option is not a realized operating gain, and preserving every imaginable option is not free.

Before commissioning an optional inquiry, take a finding it might return. Which proposal would it exclude, qualify or make preferable? Would it change what the project could responsibly undertake? A small test can reveal an incompatibility even when its success would settle only one part of the case. Check the time and budget available and compare the expected gain with the test’s cost, delay and displaced work. For example, a model of the available hours can establish whether the team has time for another test. To judge whether the service team can carry out a new procedure, observe it working under the relevant conditions. Use `SYSE.10` for what the result supports and `C.11.DUA` for whether to obtain it. Account separately for checks already due. The project can keep the present arrangement when the comparison warrants it.

##### SYSE.23:4.1.6 - Make the choice usable and learn from its actual consequences

If the investment result selects a change, identify it and the later change it is meant to enable. Give the
receiving architect, platform provider or realization performer the selected constraint, intended result,
accepted loss, unchanged protections, any unresolved input, and the condition for reconsideration. Use `SYSE.24` if a
needed fixture, service or other result can be obtained in materially different ways. Use `SYSE.12` for the
platform's supported readiness and later observed-use account. Neither replaces this investment comparison.

In the resulting Work, observe the connection the investment was intended to improve. If the boundary localized
the target change but the rig still required a full rebuild, one expected benefit failed. If change effort
fell because an expert supplied unplanned help, retain the observed effort and help while qualifying the
claim about the new means. Compare later change occurrences only to the extent their configurations, demands
and support are comparable. A small observation can justify local correction without establishing the
cause of a profession-wide trend.

Return a changed feasibility or burden premise to `SYSE.22:4.1.6` only for the problem–option correspondences
it affects. Return an architecture constraint to `SYSE.6`, a failed realization dependency to `SYSE.3`, or
a platform-use failure to `SYSE.12` when that is the precise receiver. If the intended future changes no
longer matter, reconsider the investment's purpose before optimizing the builder further. If the arrangement
is being copied and retained beyond the project, use `SYSE.21` for that different cultural question.

#### SYSE.23:4.2 - Record the Result

Record the following content for the stated decision using linked descriptions. Keep the different claim kinds,
decisions and observations distinguishable; each claim keeps its own subject and scope. Include view-specific
content only for views used in this decision.

| Account content | What to record |
| --- | --- |
| decision boundary | Project system-of-interest when it already exists, or the intended-system claim when it does not; any System family with its membership and effectivity basis; configurations, expected change families, any undertakings to support them, use, environment, affected Systems, horizon, scale, protected characteristics, resources, `DecisionSubject`, chooser granularity, authority, and receiving decision. |
| current claim inventory | Claim kind; identified subject; architecture bearer and selected structure, capability holder and target Work, change-Work occurrence and its result/resource coordinates, joint-arrangement participants and relations, or the link between a changed structure or capability and an attributed outcome, with its mechanism and the comparison or intervention that supports the attribution; scale, window, evidence, uncertainty, and material limits on use. |
| composition and family membership | The constituent parts and interactions relevant to each System or Work whole. Separately, the membership and variation rules covering the family. State which local or shared consequence changes the investment and how it follows across the specified range. |
| system-of-interest–builder relation view | `EntityOfConcern`; selected structures of the project system-of-interest and builder arrangement; the direct dependency, correspondence, provider, service, interface, or enabling relations used by this decision; consequence, moved burden, evidence, uncertainty, and any causal claim that lacks support. |
| Method and Work views | Required constituent operations or results supplied externally; actual performances belonging to this change, performing Agents and enacted Methods; any required order, overlap, recurrence, assignment and authority. |
| possible-future specifications | Proposed selected structures and mechanisms, expected characteristic changes, required realization and evaluation Work, assumptions, and failure conditions. |
| alternatives and comparison | Incumbent and materially different changes to the project system-of-interest, builder arrangement, or both; current and candidate configurations; result and resource vectors; guardrails; interactions; uncertainty; reversibility; future-option effects; and displaced burdens. |
| investment comparison and any `ChoiceResult` | `DecisionSubject` and granularity, stable `OptionSet`, common basis and `ChoiceRule`, cost and value of further inquiry where relevant. Explain the grounds for choosing now, rejecting the current set, investigating further or referring a changed question elsewhere. For a retained set, distinguish ties from incomparable options. For an open choice, identify the missing basis and who can supply it. Include protected limits, losses, budget, any request to implement the decision and grounds for reconsideration. |
| later Work and observation | Identify a WorkPlan or authorization when it exists. For an implemented change, identify the Work and the structures it changed. When representative future changes are observed, record the cases, consequences for affected Systems, which claims the observations support or defeat, the separate grounds for any attribution and feedback to the work that uses it. |

#### SYSE.23:4.3 - What Changes in Practice

Managers can tie an evolvability investment to a named future-change family. Engineers can say what kind of claim matters and whether it holds,
which current structure or Work result it concerns, which part–whole, membership or
system-of-interest–builder relation matters, what burden each alternative moves, and why the `ChoiceRule` permits the present result. They
compare platform investment and redesign of the project system-of-interest on one declared basis.

### SYSE.23:5 - Worked Case: Where to Invest for the Next Heat-Pump Controller Variants

This example illustrates how to compare changing a product, changing its builders and changing both when a future change calls for new evidence. In `SYSE.22:5.1` the trial supported local fallback in two heat-pump controller configurations. The product-family owner can now compare keeping the compressor and adding fallback with changing to a variable-speed compressor. A different question remains. Even if the manufacturer keeps the present compressor type, it wants to be able to use a second supplier.

For this example, the manufacturer plans to qualify the next supplier within two years and has undertaken to keep supporting six released controller configurations. The investment council wants to shorten the lead time for the next supplier replacement and improve evidence reuse across configurations. It leaves adoption of local fallback to the product-family owner. The owner asks the council to keep both product options available.

As a variation, suppose only the variable-speed product would need the new supplier. Could the manufacturer wait for the owner’s decision before ordering rig changes? If waiting would miss the qualification date, compare reserving the rig now, including the cost of cancellation, with deciding on the compressor and its test provision together while there is still time.

Return to the investment that is due now. Either product would need a second supplier. What can the council fund while leaving the choice between them to the owner?

The table gives the complete set of baseline claims about the controller and its builders for this comparison, and the causal contribution proposed for the mixed change. The option estimates follow below.

| Claim kind and subject | Current claim | Evidence and limit |
| --- | --- | --- |
| architecture characteristic of the selected compressor-control and network-interface structure in the current configuration of controller `C17` | the current coupling exposes four firmware components to one compressor replacement | the engineers trace the supplier’s command and response conventions to four components that encode them directly. The recent replacement changed those four. Other members can have different dependencies. |
| membership and effectivity of `ControllerFamily-F7` | six released configurations are supported by the current interface, configuration and assurance rules | One controller in each configuration is in service in this example. Two proposed supplier and network combinations still lack evidence and a decision about which units could use them. |
| result and resource claim for `RigChangeWork-41` on the hardware-in-the-loop rig | representing another compressor interface required eleven hours of manual rewiring and produced coverage for only two interface variants | this is a result and resource use of one Work occurrence under one rig configuration, not a quality of every platform or future test. |
| result and resource claim for the 2026 commissioning and recovery Work sample | records of manual parameterization show repeated field errors and slow restoration | the service records bound the sample; they do not establish platform automation as the only cause or repair. |
| capability of release team `RT2` | the team can review the current configuration, evidence and rollback package. Its ability to judge reuse across variants is open. | observed reviews cover the existing package. The proposed comparison would also have to establish which assumptions are preserved when the supplier changes. |
| joint-arrangement claim for `C17`, rig `R4`, release Method `M2`, and team `RT2` | the compressor-interface coupling, rig adapter correspondence, test-service relation, and release-evidence dependency constrain the currently reachable supplier-change cases | the named participants and relations support the bounded arrangement claim; they do not establish how much each participant causes the observed Work result. |
| proposed causal-contribution claim about changing the compressor boundary and rig adapter | the mixed change is expected to reduce supplier-change lead time and improve evidence reuse | this is a possible-future contribution claim. Later comparable change Work supplies observations with which to test the expected contribution. |

To find where a change could help, the team looks at the same proposal through three views.

| View and `EntityOfConcern` | Relations used and their status | Decision use |
| --- | --- | --- |
| holonic and membership view of controller `C17`, rig `R4`, and family `F7` | The controller has a processor board, I/O assembly, and network module as constructive parts. `R4` has a host, I/O rack, compressor emulator, and network-fault injector as constructive parts. Six actual controllers belong to `F7`, one for each released configuration. One is `C17`. | A versioned compressor boundary can localize component replacement while adding load to the processor in that controller. A claim about an affected F7 member may need evidence for its particular configuration. Parameterizing R4 can reduce rewiring while increasing the cost of maintaining and qualifying the rig. These burdens can arise together. |
| relations between the test team, controller `C17`, rig `R4` and release team | The rig team configures the adapter to reproduce the compressor interface. The test team uses the rig to exercise the controller and records the response. RT2 uses those results to judge what the evidence covers. | Check which interface behaviour the rig represents and which configuration produced the observations. A change on either side can alter the evidence RT2 can use. The rig is outside the controller. |
| Work proposed for the next supplier change | Test engineers set up the adapter before closed-loop testing. RT2 can review earlier observations during later tests. The release decision uses the completed evidence and rollback assessment. | Check when reviewers and equipment are available. If another project has reserved the reviewers, arrange other times or compare a schedule with serial review. Work records can later establish the actual overlap. |

Where is the repeated work coming from? In `C17`, four components interpret supplier commands. Suppose the engineers verify the same dependency for the other configurations in the supplier comparison. Even with a test rig ready for the new supplier, the team would have to check what each component does with those commands. Conversely, suppose only one component handles the differences. The team still needs a rig that can reproduce them, and RT2 needs a way to judge which earlier checks remain applicable. This leaves three proposals to compare with continuing as planned.

1. **Redesign the controller:** isolate compressor and network dependencies behind versioned interfaces. This can
   localize later changes but adds interface translation, processor load, and an immediate verification burden.
2. **Change the builder arrangement.** Adapt the rig and the way the team records evidence to cover the known supplier and network-loss variants. The four components still depend on supplier behaviour, so engineers would adapt them when the supplier changes. The team expects to save time in testing and review.
3. **Mixed bounded change.** Adapt the controller now so that one interface handles the differences expected from the next supplier. Modify the rig and the way the team records evidence just for that interface. Include the initial changes to all four components and their verification in the investment. This prepares for fewer variants than the broader redesign.

The investment council applies `C.11.CRC`. With the current arrangement the team would adapt the four components, rewire the rig and repeat the affected checks for the new supplier. Compare each proposal with that work over the same two years. Track the admitted supplier and network variants, change lead time, recurring defects, evidence reuse, rollback time, comfort, energy, safety and service errors. Include engineering time, rig outage, supplier work, review effort, capital and maintenance.

Assume the teams have estimated these alternatives from their change plans. All three proposals fit the architecture budget and have credible ways to preserve safety, comfort, rollback and support for the six configurations. A qualified specialist has agreed to help RT2 assess reuse during the first supplier change if the council funds either of the two proposals that change testing. Both estimates include that help, continued support for the existing installations and the rig time left after servicing them. Product release has its own decision.

**Would the investment still let the owner choose either product?** The engineers estimate the effect of each proposal with local fallback and with variable-speed control, in both configurations from `SYSE.22:5.1`. For this example, suppose the same interface design can handle the commands for either product. For planning, the council accepts the engineers’ estimates of response times under load. The engineers trace the local commands and compressor response during a network outage and through recovery. For each product in both configurations the response stays within the range and timing covered by the earlier analysis. The team can still count on sustaining the specified peak reduction during the outage and restoring normal room temperatures in less than 20 minutes after the reduction ends. Peak processor load before adding the interface is at most 67% in these uses. The interface adds at most two percentage points, so the combined load stays at or below 69%, within the agreed limit of less than 70%. The estimates for the wider rig change also preserve both designs.

What if the earlier upper bound for local fallback had been 69%? Adding two points would give an upper bound of 71%. The council would need better grounds for the combined load or a change to the design before counting on that interface for both products. A measured peak of 71% in the specified use would rule out that combination. An upper bound of 71% still allows lower loads.

For the stated 67% case, assume the schedules allow the rig team, RT2 and the specialist to complete the work for whichever product the owner selects, after reserving capacity for existing users. For each product the projected savings in time and evidence work and the ranking by cancellation cost are as follows. The estimates support a development decision. The team will check the timing and actual evidence reuse as described in §5.1.

| Option | Lead time for the next supplier replacement and reuse of evidence | Work or expenditure the manufacturer commits to when placing the orders |
| --- | --- | --- |
| Retain the incumbent | Neither improves. | No new investment. The manufacturer still has to support the six configurations. |
| Redesign the controller | The team would adapt fewer parts. With the existing rig and review procedure, it would still repeat checks for each configuration. | The wider redesign commits more controller and verification work than the mixed option. |
| Change the builder arrangement | Reduces replacement time and permits reuse. The rig team would model and qualify the interactions of all four coupled components and RT2 would check the evidence for those interactions. | The extra cost of qualifying the wider rig changes exceeds the initial controller cost of the mixed proposal. |
| Mixed bounded change | Reduces replacement time and permits reuse for the next supplier. The controller confines the supplier difference to one interface. The rig team adapts and qualifies the corresponding test setup. | Less expenditure committed than for the wider rig changes and less controller work than for the full redesign. The council would decide later whether to extend the design to other variants. |

Why does the mixed proposal commit less expenditure? Compare what the manufacturer would still have to pay if it cancelled just after issuing the orders. Suppose common setup, support and other cancellation costs are the same for both proposals. Count these once in each estimate. With the wider rig changes, the rig supplier also charges a non-refundable fee to qualify the additional interactions. It exceeds the entire cost of the controller changes and verification the manufacturer would commit to under the mixed proposal.

The eleven hours are the time spent rewiring the rig during an earlier replacement. How many of those hours could the team have saved? That depends on how much work an alternative available at the time would have taken to prepare and check the same usable test configuration. This comparison is missing. The council can still use the forward estimates for its investment decision. Without the estimates of evidence reuse and commitment, the observations of four affected components and eleven hours of rewiring would still fit either proposal. The council would need grounds for preferring one.

The council makes the following decision.

| `C.11` content | Filled result |
| --- | --- |
| `DecisionSubject` and granularity | The `ControllerFamily-F7` investment council at team level may allocate the approved two-year architecture budget. Safety and product-release authorities remain separately identified. |
| current `OptionSet` | Retain the incumbent arrangement; redesign the controller; change the builder arrangement; or make the mixed bounded change. |
| shared comparison basis | The `BeliefState` includes the component dependencies, recorded rewiring and service errors, family membership and the limits on transferring evidence. The `OutcomeModel` uses the two-year estimates above. For this decision the council considers the estimated improvements of both qualifying proposals sufficient and their other performance differences immaterial. |
| probe decision value | Before allocating the funds the council can spend up to four weeks and one rig outage on an additional supplier simulation or a mock-up. The simulation would rerun the same command cases on the same model already checked. The mock-up would repeat the connector check already done on R4. Timing under load and RT2’s comparison of evidence lie outside both tests. On these assumptions the council expects both repeats to leave the choice and the grounds for acting on it unchanged. Both would displace scheduled rig or engineering work. |
| `ChoiceRule` | Keep both product options feasible. Preserve safety, comfort, rollback and support for all six released configurations under the current rules. Stay within budget. For the present objective, choose only proposals that shorten the next supplier replacement and let the team reuse more evidence. Among the non-dominated proposals that meet these conditions, prefer the one with the lowest cost of cancelling immediately after the orders are placed. Check whether a further probe is worthwhile under §4.1.5 before selecting a proposal or rejecting the set if none qualifies. |
| `ChoiceResult` | `choose_now`. Fund the mixed change. For either product, both this and the wider rig changes improve replacement time and evidence reuse. Cancelling the mixed change just after placing the orders would cost the manufacturer less. The council requests development of one interface and its corresponding test and evidence changes. |

What would change the decision? Suppose the supplier offered an emulator that could reproduce the new response timing under load before funds are committed. If the interface cannot absorb the delay and the team would have to adapt all four components again at replacement, reconsider the expected savings from the mixed proposal. If the test fits the inquiry budget and the council judges the chance to avoid that commitment worth the delay, outage and displaced work, choose `probe_again` and run the timing test. Even a successful timing check would still leave RT2’s comparison to perform. If the manufacturer has already promised a demonstration before release, fulfil that promise under the agreement.

Reconsider a controller redesign if the rig and release team can already support reuse. Reconsider the builder-only proposal if changing the supplier affects fewer components than expected. Compare the burdens again. If no proposal meets the protected limits and further investigation is unwarranted, return `reject_current_set`. If another council controls the budget, pass it the comparison and check whether its priorities match. Continue work that can proceed independently.

For example, suppose that council wants to shorten the replacement time and limit cancellation costs. The wider rig change would save more time, the mixed change would cost less to cancel, and both still meet the other criteria. If the council has yet to say how much more it would risk on cancellation to save that time, give it the two estimates and leave the single choice open. If it asks the engineers to devise another way to obtain both advantages, the new task is to develop alternatives (`reroute` to `C.40`).

To check the investment later, establish who had the authority to carry out each change to the controller, rig, tests and release procedure, what each participant did and what resulted. For example, if two comparable supplier changes take place, compare which components changed, how much rig time was used, which evidence RT2 reused and how much support was needed. If the team had to repeat a check, return to the reason for expecting reuse. Revise the claims and decisions that relied on it. Preserve unrelated findings about released configurations.

The manufacturing coevolution studies used below support joint product-family and production-system work across
generations. Applying that line to this test, release, and service arrangement is a bounded engineering
synthesis. The case must be reopened if the transfer hides a software, Method, organization, or capability
difference that changes the decision.

#### SYSE.23:5.1 - Follow the mixed proposal through its constraining relations

To design the mixed proposal, start with the four firmware components that interpret the supplier’s commands and responses. The current rig reproduces those differences through manual wiring and supplier-specific scripts. The release team uses the controller, interface, rig and test configurations to establish where each observation applies.

Which differences could one interface absorb? Take the command meanings, response times and failure behaviour the four components rely on. For each, specify what the new interface will provide and how the matching rig adapter will reproduce the supplier’s behaviour. Check the response under load. Two suppliers can use the same connector and return the same data at different times.

After the initial redesign, the engineers can confine the next supplier change to the interface if it preserves the behaviour the rest of the controller relies on. For each earlier test, RT2 and the specialist identify the behaviour it established and the configurations it covered. If the new interface changes the timing on which that result depended, show that the earlier finding applies at the new timing or repeat the affected check. The specialist agreement covers the first replacement. For later changes, the council needs a way to retain that help or develop the judgement within RT2.

During the transition, engineers continue supporting the installed controllers with the old interface and qualified test setup. Reserve rig time for this support before estimating when the team could prepare and qualify the new setup. Check how service staff will identify which configuration is installed.

The council’s request covers the one interface, its test setup, the evidence for the next supplier and continued support for the installed controllers. Controller, rig and release teams work from the same interface assumptions. Reopen the investment decision if the teams find that they cannot meet them together. Obtain the authorizations for implementation and release from the responsible parties.

**Example of a changed investment horizon.** Suppose the supplier announces its final component revision. The product owner confirms one last replacement and a retirement date. Support for the installed variants continues until retirement. The existing rig can support them. The council now has to decide how to obtain that final replacement. There is no further programme over which to recover the cost of preparing for repeated change.

For the final replacement the council can fund either a local adaptation or the mixed change, and these are the only proposals it has received. It wants to minimize total effort through retirement.
Both options meet the safety, rollback, comfort and effectivity conditions and support all installed variants. They are equally acceptable on the other grounds the council considers.
The supplier-specific adaptation takes less effort to implement, test and maintain over the remaining life of the family. Choose it for this replacement.
Keep the mixed design for possible reuse. The shorter horizon matters because it removes the future savings that might have justified building for repeated change.
If the local adaptation instead prevents rollback or leaves an installed variant without support, it fails the council’s conditions.
With the other premises unchanged, the mixed change remains the only qualifying proposal.

The change does not invalidate the observations about four-component coupling or manual rig work. It changes the horizon and
the value of reducing that work. Return the narrower family of expected changes, its horizon and the resulting comparison
of acquisition burdens to `SYSE.22`; preserve its earlier comfort and network-loss evidence where applicable. A future programme
that again requires multiple supplier variants would reopen the investment's purpose and comparison.

#### SYSE.23:5.2 - A manufacturing boundary that changes the method

This example illustrates why a choice can hinge on maintaining supply during a transition. A new closure improves the leak performance of a reusable container, but the present die cannot form the proposed rim. Installing a new die would stop the only press supplying replacement containers to current users.

The engineers trace the closure change through rim geometry, tooling, press setup, leak evidence and service stock.
They compare retaining the old closure, redesigning the closure to fit the existing rim, obtaining a compatible
temporary production service, and changing the die while building adequate stock. Use qualified forming and capacity
results from the production practice. Obtain any missing result from a production specialist.

Suppose the manufacturer has agreed to a new leak limit on the new production run and has promised uninterrupted supply of the existing replacements during the changeover. The old closure fails the new limit. The quoted price of temporary production exceeds the budget. So does the estimated cost of making enough stock ahead of the stoppage. Without either provision, the press outage interrupts supply.

Production specialists confirm that a redesigned closure for the existing rim meets the new limit and can be made within budget while replacements continue. Among the proposals considered, only this one meets all three conditions. If a later closure needs a geometry the rim cannot support, use `SYSE.24` to compare ways of obtaining production capacity. Include time for physical changeover and restoration.

In both examples the investment depends on the changes to be served and what must continue while the team prepares for them. Trace that work before deciding whether to alter the product, its builders or both.

### SYSE.23:6 - Bias Annotation



| Bias | Likely drift | Repair |
| --- | --- | --- |
| claim-kind collapse | Architecture characteristics, holder capability, change-Work results, joint arrangements, and causal contribution are all assigned to one *evolvability bearer*. | Classify the claim first; identify the subject and evidence required by that claim kind. |
| system-of-interest-only bias | All change difficulty is attributed to the architecture of the project system-of-interest. | Inspect family, builder, platform, Method, Agent, Work, and cross-structure constraints for the named change family. |
| single-score bias | Lead time, option reach, evidence reuse, rollback, defects, and cost collapse into one evolvability number. | Use one characteristic where sufficient or a `C.25` quality bundle with visible coordinates and windows; keep Work results and resources under their own subjects. |
| modularity dogma | More modules and interfaces are assumed to mean easier evolution. | Name the change family, the coupling affected, the interface cost, any performance loss and the evidence needed. What becomes impracticable when the interface changes, and why? |
| software-transfer bias | Feature flags, CI/CD, fitness functions, or microservices are copied into physical engineering unchanged. | Preserve material configuration, manufacturing, integration, specialist, safety, assurance, release, and service constraints. |
| platform halo | A new engineering platform is assumed to improve product outcomes. | Compare its finite contribution to representative changes of the project system-of-interest and displaced provider burden. |
| automation and AI bias | Variant generation or code change is treated as autonomous whole-project evolution. | Identify the performing Agents, assignments, Work, review, authority, evidence, and release decisions. |
| Confusing composition, dependence and order | An arrangement for supplying a result is read as a chain of parts or a prescribed sequence of work. | Identify constituents at each relevant composition scale. Establish family membership, the work of each builder and any dependencies between operations. Check where the demands conflict and how this affects the choice. |
| success-story bias | One fast change is treated as establishing a durable characteristic or cultural improvement. | State the case, exposure, horizon, competing explanations, transfer limit, and later observations required. |

### SYSE.23:7 - Conformance Checklist

Apply all ten conditions, within the scope each one states.

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE23-1` | names the expected change or range of change families covered by the investment decision, project system-of-interest when it already exists or intended-system claim when it does not, configurations, use, environment, affected Systems, horizon, scale, protected characteristics, resources, `DecisionSubject`, chooser granularity, and receiving decision. |
| `CC-SYSE23-2` | separates claims about architecture, capabilities, change work, joint provision and causal contribution wherever they call for different grounds. |
| `CC-SYSE23-3` | gives each claim its required subject, scale, window, constraints, evidence, uncertainty, and material limits on use; one description or common word does not merge them. |
| `CC-SYSE23-4` | distinguishes current obtaining architecture relations and selected structures from possible-future architecture specifications. |
| `CC-SYSE23-5` | establishes the consequential parts, membership, cross-scale and builder relations and the operations or external results a change requires. A claim about completed work identifies which performances belonged to it. Distinguish observed timing from any dependency that would impose an order on future work. |
| `CC-SYSE23-6` | states a supported dependency, correspondence, provider, service, interface, or enabling relation between the project system-of-interest and builder arrangement that changes option reachability, cost, assurance, rollback, or another decision coordinate; causal contribution has separate support. |
| `CC-SYSE23-7` | compares the incumbent and materially different changes to the project system-of-interest, builder arrangement, or both relative to one current arrangement, preserving result and resource vectors and guardrails. If the investment precedes a product choice, identifies which alternatives would remain feasible and who may give up any that would be lost. |
| `CC-SYSE23-8` | gives AI, robot, person, team, supplier, or organization Agents only the Work and authority supported for the named scope and window. |
| `CC-SYSE23-9` | identifies the stable set of options, common basis and rule, what a proposed inquiry could change and at what cost. Gives the grounds for any `ChoiceResult` and for reconsidering it. If a requested choice remains open, identifies the eligible alternatives, the unresolved comparison and who can settle it. Distinguishes a change of decision maker from a change of question. Implementation and observation remain separate. |
| `CC-SYSE23-10` | states the transfer limit when relying on product–production coevolution evidence. Send a human capability demand to HCD when that result is needed; send relevant Method or arrangement evidence to `SYSE.21` when cultural continuation is in question. |

### SYSE.23:8 - Common Failures and Repairs


| Failure | Symptom | Repair |
| --- | --- | --- |
| *The system is evolvable* | No claim kind, subject, change family, scale, horizon, or evidence is named. | Classify the claim, identify its subject, and use `C.25` only when several typed quality coordinates are required. |
| Work result becomes System quality | One change duration or defect count is assigned to a platform, family, Method, or team. | Keep the Work occurrence, enacted Method, result/resource coordinate, configuration, and conditions visible; make a separate architecture or capability claim only with its own evidence. |
| Mechanism equals characteristic | The presence of modules, APIs, tests, a digital twin, or AI establishes evolvability. | Assess the declared architecture characteristic or Work result and preserve the mechanism as an explanatory input. |
| Builder mistaken for a system-of-interest part | A factory, test rig, platform, or team is drawn below the project system-of-interest as though it were a constituent. | Recover the builder, service, dependency, assignment, or Work relation separately; also retain the relevant scales of composition within both the project system-of-interest and the builder Systems when they matter. |
| Possible future equals current architecture | Roadmap benefits enter the baseline. | Keep current relations, candidate specifications, implementation Work, and later readings separate. |
| More variants equals improvement | Candidate count rises while admissibility, integration, evidence, and selection degrade. | Preserve archive value, Front basis, guardrails, and finite resource constraints. |
| Platform metric chooses product investment | Deployment or test speed improves locally, but consequences for the project system-of-interest and provider burden are absent. | Compare changes to the project system-of-interest and builder arrangement on one shared basis and expose displaced burden. |
| Project choice equals cultural selection | A local change is called a new engineering culture. | Use `SYSE.21` and later population evidence for transmission, recognition, selection, retention, and loss. |

### SYSE.23:9 - Consequences

The project gains a practical answer to *where should we invest so that the named later changes become reachable
and affordable?* Redesign of the project system-of-interest, family architecture, builder reconfiguration,
platform Work, Method change, and separately justified capability or organization work can be compared while
keeping their subjects and relation types distinct. For example, can the processor board, as part of controller `C17`, handle the extra interface load while the controller still responds in time? Can the test team use rig `R4` both to support installed controllers and to qualify the change in time? An investment in either system depends on what the two can do together. Compare that prospect with what the project can already do.

The cost is a more disciplined claim and architecture account. There may be no single evolvability number, and
the best first decision may improve only one change family. Some constraints require a neighboring DPF or
specialist source; a bounded project cannot establish profession-wide cultural continuation or unlimited
open-endedness.

### SYSE.23:10 - Rationale

`C.25`, `C.30`, `C.32.ACS`, `C.32.HCS`, `C.32.MWA`, and `C.36` govern quality bundles, architecture relations, project
criteria, holon-family starter material, several practice structures, and cultural evolution. For this engineering decision,
relate the project system-of-interest and family to builder and enabling Systems, platform, Methods, Work, configuration,
evidence, and consequences for named affected Systems. Use those relations to decide whether to retain the present arrangement
or change a selected structure for that family of future changes.

The pattern distinguishes work on the product from work that creates or develops its builders. When a decision needs more than one scale, name the part and whole within each system involved.
It can use a constructive part–whole view of either System, a family-membership view, a builder-dependency view, the composition of a Method, and the composition and timing of the Work because these answer different concerns. Each view
states its `EntityOfConcern` and relations. Correspondences and contribution claims among views need their own
basis.

### SYSE.23:11 - SoTA and Source Use

Continued engineering can require changes in a project system-of-interest, its builder platform or both. Relate those alternatives to product and problem portfolios, characterize the changes they make possible, and examine reversibility and the observations that would reopen a choice. Apply the builder question recursively when changing a builder requires changing its own means of construction.



A developed alternative may already connect the work this pattern needs. The [evolutionary-architecture
authors' account](https://evolutionaryarchitecture.com/precis.html) combines incremental change, engineering
support and protection of architectural concerns; the [second edition](https://www.thoughtworks.com/en-us/insights/books/building-evolutionaryarchitectures-second-edition)
extends its applied treatment. Its lesson here is to compare a complete change arrangement. The local
investment question still needs the selected future changes, actual configurations and burden on the builders.

Likewise, May et al.'s (2023) [Product-Production-CoDesign account, §§3–5](https://publikationen.bibliothek.kit.edu/1000160496/151016640)
addresses product and production change across generations without requiring
synchronized one-to-one lifecycles. This manufacturing approach already treats both sides
of that investment together. Use its compatible result where it answers the question.

The current practice example [Governing data products using fitness functions (2024)](https://martinfowler.com/articles/fitness-functions-data-products.html)
also combines platform-supported checks with domain-team responsibility and explicitly limits what basic
checks establish. For this pattern, the receiving question is whether an observed or expected change
supports the named investment, including transition and continuing burden. A check result remains evidence
for its particular claim rather than a general evolvability verdict.

| Source line | Use here | Epistemic boundary |
| --- | --- | --- |
| Bryan et al. (2007), [*Co-Evolution of Product Families and Assembly Systems*](https://doi.org/10.1016/j.cirp.2007.05.012); Tolio et al. (2010), [*SPECIES—Co-evolution of products, processes and production systems*](https://doi.org/10.1016/j.cirp.2010.05.008); and Albers et al. (2022), [*Product-Production-CoDesign*](https://doi.org/10.1016/j.procir.2022.05.231) | Supplies joint product-family and assembly/production-system design, product–process–production-system coevolution, coupling across generations, future-characteristic treatment, and production reconfiguration. This pattern adopts joint alternative development, adapts it into the system-of-interest–builder relation and the manufacturing branch in steps 4, 6, and 7, and rejects the idea that product architecture can be optimized independently of the production arrangement. | Transfer beyond those manufacturing settings to software, Methods, organizations, human capability or other builder arrangements needs its own engineering grounds. Reopen the synthesis when a transfer failure changes the decision. |
| Ross, Rhodes, and Hastings (2008), [*Defining changeability*](https://doi.org/10.1002/sys.20098) | Supplies explicit change agents, change effects, change mechanisms, context change, and tradespace-based changeability distinctions. | Its filtered-outdegree measure answers a declared tradespace question; it is not a universal evolvability scalar and does not include every builder, Method, capability, culture, or evidence relation used here. |
| Ford, Parsons, Kua, and Sadalage (2022), [*Building Evolutionary Architectures*, second edition](https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/) | Supplies practical software-architecture mechanisms for guided incremental change, several architectural dimensions, fitness functions, deployment pipelines, reversibility, and appropriate coupling. | Software examples do not transfer automatically to physical configuration, manufacturing, integration, safety, assurance, specialist authority, or product-family effectivity. A fitness function is evidence input, not the architecture characteristic itself. |
| MacCormack, Rusnak, and Baldwin (2008), [*The Impact of Component Modularity on Design Evolution*](https://doi.org/10.2139/SSRN.1071720) | Supplies empirical motivation and cautions for relating component modularity to later software-design evolution, including the need for repeatable measures and longitudinal evidence. | Software source structure and one modularity construction do not make more modules better or establish causality for another engineering profile. |
| Castle, Stock, and Gorochowski (2024), [*Engineering is evolution*](https://doi.org/10.1038/s41467-024-48000-1), and Zhang et al. (2025), [*Darwin Gödel Machine*](https://arxiv.org/abs/2505.22954) | Supplies bounded examples in which engineers change variation-and-selection arrangements or a lineage-bearing builder that generates later variants. | Bioengineering perspective and coding-agent benchmarks do not establish one universal OEE Method, unrestricted self-improvement, transfer to every system-of-interest–builder arrangement, or cultural selection. |

Assess currentness for each relied-on claim. Reopen a source row only when changed evidence alters the claim kind or subject,
change family, architecture relation, transfer limit, decision, or observation used here. Recency alone does not
make a Method or mechanism preferable.

### SYSE.23:12 - Relations


- When `SYSE.22` supplies the change question, use its project focus, selected problems, System-family options, supported correspondences and unresolved mismatches. Check what any `ChoiceResult` settled. If a family choice is still open, use §4.1.1 to identify which investment estimates depend on it. State what any missing input prevents the project from deciding. Choose the investment on its own grounds.
- Use `SYSE.3` for the recursive realization arrangement; `SYSE.6` for the current engineered-System architecture;
  `SYSE.7` for descriptions and provenance; `SYSE.10` for evidence; `SYSE.12` for engineering-platform
  capabilities; `SYSE.13` for configuration and effectivity; `SYSE.15` for the Method repertoire; and `SYSE.20`
  for Method-and-Work structures. Each result keeps its own subject and use boundary.
- `SYSE.23:4.1.1–SYSE.23:4.1.6` explains how to turn a future-change scenario into a target–builder investment comparison, including propagation, transition, joint conditions and continuing burden. `SYSE.22:4.1.6` receives a changed feasibility or burden premise only at the strength established by the investment or later Work.
- Use `C.25` when composition among quality contributors matters: recover the bearer and those contributors
  through its construction, retaining a single Characteristic when that suffices. Use `C.30` for obtaining
  architecture relations and selected structures, `C.32.ACS` for a small project criteria set, `C.32.HCS` for
  family-specific starter material, and `C.32.MWA` for several non-isomorphic Method, Work, subject, dependency,
  and cultural structures. The engineering comparison in this pattern uses their results to assess changes to the project
  system-of-interest and builder arrangement.
- Use `C.18` for archive and Front claims, `C.11.CRC` for finite configuration-relative contribution
  comparisons, and `C.11` for the later choice. Keep generation, selection, architecture, capability, Work
  result, implementation, observation, and causal attribution distinct.
- Supply revision feedback to `SYSE.3`, `SYSE.6`, `SYSE.11`, `SYSE.12`, `SYSE.15`, or `SYSE.20` only when later
  evidence crosses a stated limit or changes an assumption of the receiving result. Feedback is an input to
  another decision, not an automatic stage.
- Supply `SYSE.23 → SYSE.21` only with a bounded Method or arrangement variant and observations relevant to later
  cultural work. A project choice or successful change establishes no transmission, cultural selection, or
  retention.
- Send a human capability demand to Human Capability Development only for a named human holder population,
  target Work, support arrangement, capability evidence, and horizon. Do not treat an AI or robot as a human
  holder, or turn a platform, Method, assignment, organization, or authority relation into a capability of that
  human population. Use `A.13` for the actual performer and `A.15.1` for independent Work admission; use `F.6`
  when precise assignment-bound attribution is needed. Use the pattern that defines the named assignment or authority relation.
- For organization or assignment reconfiguration, continuing flow and capacity, Method construction, or service
  intervention and restored use, use the relevant DPF result when available. Otherwise name the specialist help
  that is missing and use a qualified source. Similar change language does not merge Organization Change
  Engineering, Operations Management, Method Engineering, and Maintenance Engineering.

### SYSE.23:End
