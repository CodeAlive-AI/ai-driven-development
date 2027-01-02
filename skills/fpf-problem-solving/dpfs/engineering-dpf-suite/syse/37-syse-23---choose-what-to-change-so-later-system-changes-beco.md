## SYSE.23 - Choose What to Change So Later System Changes Become Easier

> **Status:** Stable

### SYSE.23:0 - Use This When

Use this when a change to a product or family would take too long, cost too much, put safety or continued service at risk or be hard to justify in use. Where should the project invest now? Would the change still be hard if the product were easy to modify? What if its builders could already make and check the new variant? Compare what remains to be done. Can we keep adding functions or improving other characteristics incrementally, without having to start over? This is the architectural question of *evolvability*.

The **builder arrangement** includes the systems that make, change, test, release or support the product. Follow the agents who do that work, the methods and services they use and the configurations they can handle together. A limit can lie in the product, in one of its builders or in the way they work together.

**First move.** Take one change already needed or promised. If none is named, try varying a supply, use or interface the project relies on (§4.1.1). Find the work the new arrangement would have to keep possible. Trace what it would take to build, test and support the modified product, even if it should behave exactly as before in use. If the behaviour should change, what should become possible? Where would work stop, have to be repeated or lose the evidence needed to proceed? Which missing contribution would remove that obstacle? Where could you get it? For several changes, test the sequences and combinations already promised. Include other plausible ones that could change the choice, especially where several changes would need the same equipment, expertise or support at once.

A useful first finding identifies what limits the change, where and on what grounds. Use the comparison below to decide where to invest.

Who [can make the change](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/12-a-13---the-agential-role-agency-spectrum.md#a134---solution) under these conditions? Who can authorise it? Establish each separately, even when one agent can do both. An assignment does not establish the capability or show who did the work. In [C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c11424---closure-rule-over-the-current-optionset), the `DecisionSubject` is the one to whom we attribute this choice.

Use `C.25` when the immediate task is to repair one composite quality claim. Use `C.30` and `C.32` when the
immediate task is to characterize or choose one architecture independently of the relation between the project system-of-interest and builder arrangement. Use
`SYSE.6` when the current option set concerns only the engineered-System architecture. Use `SYSE.12` when the
practical result needed is one engineering-platform service. When the needed change is primarily organizational
or concerns human capability, use the relevant Organization Change Engineering or Human Capability Development
DPF result when available; otherwise name the specialist help needed and use a qualified source. Use `SYSE.21`
when cultural continuation is the current question.

#### SYSE.23:0.1 - Short Practitioner Use

Read the commitments for each recipient over the period in question. Start with the changes already promised or needed. To find other changes that could affect the investment, vary a dependency of the product or its builders (§4.1.1). Compare continuing as planned with changing the product, its builders or both. Follow each proposal through to the next change in use. Identify the first limit that matters in each case. What can the project demonstrate now and what would it still have to build and test?

[What would it cost to keep those options open](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future)? Keep the choices actually promised. What would we save by giving up one that is optional? Compare the [whole cost](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23415---judge-future-benefit-against-commitment-and-continuing-burden) of the remaining proposals, including work shifted to others. Which proposals protect what must continue? How does the party entitled to decide weigh the gains against those costs? What can be settled now, and who may act? What finding could change the decision? If the project acts, check [what became possible](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23416---make-the-choice-usable-and-learn-from-its-actual-consequences).

### SYSE.23:1 - Problem Frame

Whether a redesign helps depends on what those who build, maintain and operate the product can do. An improvement in production can make servicing harder. Follow the work all the way to the intended use before attributing the difficulty to the design. Changing access to equipment, evidence, skills or permissions can sometimes remove the constraint while preserving the design.

What is hard to change? Two installations of the same design can take different times to modify. The difference might come from access, the means of testing the change or the work that crews or services must keep doing meanwhile. Before treating *evolvability* as a quality of the design, establish which [claim](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2341---perform-the-move) the observations support.

The product and a builder can each have constructive parts. Family membership identifies which products share a family rule. It does not show that they constitute one larger System. A local change can affect the functioning of a containing System, apply across variants through their common design, or shift work to an external provider. Establish the particular connection used in the investment argument. A builder may supply the product without being part of it. Build-the-builder Work may precede a test without being a constituent of that test.

### SYSE.23:2 - Problem

Where would the next change fail? An estimate from one modification can become a promise about a whole family, a team or a factory. The team's work may even be mistaken for evidence of a lasting change in engineering culture. Or the estimate may assume that a proposed platform already works. In either case the project may count a gain before it has the means to obtain it.

Without identifying the constraint, the team may add interfaces or automation that speed one change but increase latency, dependence on suppliers, exposure to faults or security risks, testing and maintenance for others.

Generating more variants can consume the very resources the project will need to try them. Which changes could the team now make that were out of reach? Could it discover another limitation, try a different arrangement and revise its methods again? Bound today’s investment and time for choice while preserving that capacity.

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

**Local mantra.** Take a change we want to make later. Who will choose it, when and on what terms? What would the product need from its builders? What could they supply? Try changing each side and the connection between them. What can we still make, test and put into use after the first change? Whose next choice would we lose? What would keeping it cost now and later? Compare with continuing as planned.

Before crediting an improvement, establish which claim you are making. What have you observed about the parts and their interaction, the ability of a builder or the work on a past change? What do you expect from a proposed arrangement, and what would let you tell? Keep these grounds with the comparison and any resulting investment decision. When the change is carried out, check its consequences against that expectation.

#### SYSE.23:4.1 - Perform the Move

1. **What does the investment have to make possible?** Identify the product, the decision or plan designating it and the [system of interest](20-syse-1---choose-and-reopen-the-project-system-of-interest.md#syse14---solution) if it exists. Until then use the description of the intended system. For a family, say which installations and proposed variants count and when. Specify the changes, configurations, use, environment, affected systems, horizon, frequency or scale, protected characteristics and resources. Who decides at what level, on whose behalf and with what authority? Make it possible to tell completion from failure and both from a request outside the undertaking ([§4.1.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23411---make-the-future-change-concrete-enough-to-diagnose)).
2. **Separate the claims before testing them.** Identify the subjects themselves. A description, role label, organization chart, Method account or dashboard entry can tell you about a subject. Which claims can the evidence support?
   - **Architecture characteristic or `C.25` quality bundle.** Establish the bearer, selected structure, change family, scale, reference scheme, window, constraints and mechanism.
   - **Capability.** Who can do which Work under what conditions?
   - **Change result or resource use.** Identify the occurrence or class of comparable Work, enacted Method, result, resource coordinates, configuration and conditions.
   - **Joint arrangement.** What can the project system-of-interest and its builders support together? Identify the participating Systems, Methods, Agents and direct relations.
   - **Cause or contribution.** How could the change in structure or capability affect the outcome? Establish a comparison or intervention basis. Order, co-occurrence and correspondence alone leave causation open.
3. **Qualify each claim.** State the evidence, uncertainty and limits on use. To compare across subjects, change families, scales or horizons, establish the comparison relation.
4. **Identify the structures that could change the investment.** For each needed view, state its `EntityOfConcern`, relation, scale, horizon and decision use.
   - For a **part–whole question**, identify the product or builder, its relevant parts and the interactions that change the investment. For a **family question**, establish membership and the variation the family admits. Several members may reuse one design without being parts of one System. At each needed extent, ask whether the same reported local effort or capability could accompany different work or a different supported result for the whole. Retain that distinction in the model, or show why the same decision still follows.
   - In the **system-of-interest–builder relation view**, identify the direct dependencies, correspondences,
     provider, service, interface, or enabling relations used by this decision. Do not infer part–whole from dependence.
   - In the **Method and Work views**, identify operations that must belong to the change Method, results it can receive from outside and the performances that actually made up a particular change. Record order, overlap, recurrence and resource conflicts where they matter. Must this performer carry out the operation or may the project obtain an acceptable result elsewhere? Either arrangement can impose the same order. Only one requires the performer to have the means to perform that operation ([§5.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2351---follow-the-mixed-proposal-through-its-constraining-relations)).
   Leave a view unused when it cannot affect this decision.
5. **What has yet to be built?** Contrast each proposed architecture with the structures in place. Include changes in methods and services. What work would realize each change, what would we expect from it and how could we tell what we obtained?
6. **Find the constraining relation** ([§4.1.2](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23412---trace-what-has-to-change-and-why)). Which change to the product would its builders find impossible, too slow, costly, hard to assure or hard to reverse? Trace the affected result to the selected product structure, the builder structure or service and their connection. Establish the evidence, uncertainty and burden moved to others.
7. **Develop alternatives** ([§4.1.3](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23413---construct-mechanisms-on-both-sides-of-the-constraint)). Keep the planned continuation. Try changing the product, its builders or both. Which constraint could each change remove and which would remain? For product families include production process and production System reconfiguration where these limit changes across generations.
8. **Compare transitions and future use** ([§§4.1.4–5](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future)). Select optimization indicators and monitored guardrails with their subjects and scales (`C.32.ACS`). Compare each realizable finite change with continuing as planned (`C.11.CRC`). Preserve result and resource vectors, implementation Work, interactions, uncertainty, reversibility and displaced burdens. Value future options separately from results already achieved.
9. **What can the project decide now?** Fix the set of alternatives for this decision (`OptionSet`). For that set, identify the estimates and uncertainties (`BeliefState`), how each proposal would affect the project (`OutcomeModel`) and how the deciding agent compares those consequences. Use the same basis and `ChoiceRule` for all proposals. Consider the cost, value and remaining budget for any further investigation (§4.1.5). Record a `ChoiceResult` when `C.11:4.2.4` supports one.
   - **Choose now.** Name the preferred proposal, which can be continuing as planned. If the project accepts a set as the answer, identify which retained alternatives tie and which the rule leaves incomparable.
   - **Reject the current set.** Say why each proposal fails.
   - **Probe again.** Name the inquiry, the question it could settle and why the expected gain warrants its cost.
   - **Reroute.** If the question has changed, identify what now needs to be done, who can do it and by what method.

   If the same investment choice belongs to someone else, send them the comparison. When a single choice remains open, say which alternatives qualify, what information or priority is missing and who can supply it. State which losses are unacceptable, the budget, dependencies, grounds for reconsideration and any request to implement a choice. Check what the decision itself authorizes.
10. **Who will act?** Establish the assignment, method and any missing authority before acting. Identify the work that actually changed the product, builder, platform, method or organization. Work on these systems can overlap or recur. Observe representative changes: what became possible, elapsed time, rework, defects, reuse of evidence, reversibility, effects in service, provider burdens and new constraints. Revisit the claims and decisions those observations bear on ([§4.1.6](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23416---make-the-choice-usable-and-learn-from-its-actual-consequences)).

##### SYSE.23:4.1.1 - Make the future change concrete enough to diagnose

Start with a need or difficulty in use or in past change Work, an expected supplier or operating change, or a finding about a family option from `SYSE.22`. If someone proposes an investment, ask which subsequent change it would help the project make. Which changes has the project promised to support, for whom and by when? Which are still possibilities? Identify the terms of support, who can change them and the evidence needed before a variant can enter service.

**What if the owner has yet to select a product?** Which options must the investment leave open? Would they all need the change? Which orders would bind the project before the owner chooses? A cheaper solution for each product may depend on knowing the choice sooner. [Compare the preparations](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future), including what waiting would rule out and what the project still pays if the owner chooses differently. If none works, compare earlier selection, a reservation and a change of supply. If the investment changes which products are feasible, return the combinations and their costs to the product decision while both choices are open.

**How will we know the change works?** For each affected configuration, express [the intended use as tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd): conditions and expected behaviour. Start from the configuration in service or on offer. What can stay in use unchanged, including during the transition? A replacement built from scratch can pass the same final tests. To test for incremental change, specify what must be retained and check that the change can be made on that basis.

Which change must the builder make, from what starting configuration and within what limits on time, effort and interruption? When we alter the builder itself, ask the same of its builders. What will the receiving system need the product to do? What must the receiving system then do with it in place? Include [tests of the architectural characteristics](../../../sections/09-part-c---kernel-extension-specifications/84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) wherever the choice depends on them ([§5](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse235---archetypal-grounding)).

Select scenarios that could distinguish the investment alternatives. A near-term change can expose present
burden; a consequential different change can reveal whether the proposed mechanism generalizes; a protected
operating or recovery condition can expose its unacceptable loss. Give projected frequency or scale only when
there is a basis for it. When future demand is uncertain, compare the investment under several plausible
demands and say where the preference changes.

Which results have already been established for the affected configurations? Reuse them within their coverage. For a change outside that coverage, identify which premises of the original argument it could affect and establish what carries over. Do this for the proposed product and the means of checking it.

##### SYSE.23:4.1.2 - Trace what has to change and why

What would change in the receiving operation? Check which effects must be preserved even when nobody notices a difference. Start with the proposed change in function, configuration or interface. Trace what has to be revised, made, obtained, checked and supported across product parts, descriptions, production, release and service for the changed system to become usable. Use `SYSE.3:4.2–SYSE.3:4.4` for the work of creating the necessary means. Stop a branch where an available result already suffices.

At a connection between two transformation flows, trace the result from the Work that produces it to the Work that uses it (`E.18.NET:4.7`). Who makes or changes which System? Which Method does each participant use and what does the receiving operation need? Try keeping the Method and changing the performer. Then try changing the Method with the same performer. This can reveal a missing capability, a restriction on access or an operation the current Method omits.

**What can we still check?** Which conditions must the test equipment reproduce and which differences must it reveal? Where there is an acceptance limit, try cases on both sides. Could two behaviours that call for different decisions give the same reading? Before comparing values, [find which results should have appeared](23-syse-2---develop-linked-use-and-system-concepts.md#syse241---start-with-one-decision-changing-use-situation). Check for omissions separately. For calculated results, match each output to the inputs its calculation included. Where timing matters, distinguish when an event occurred, when the input arrived and when each calculation took it into account. Align the comparison to the question in use. Do the comparisons include the conditions on which the decision turns? If coverage falls short, try to construct a failure consistent with all the results and the established limits on the unobserved behaviour. If the limits exclude every failure, explain why. Otherwise, what additional comparison could settle the question in time? Observing longer helps only if the missing condition could be reached and recognised. Leave the affected judgement open where the evidence runs out.

A supplier change could still work in service yet fall outside the reach of the test. Change the test means, [justify transfer of earlier results](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation) or obtain other evidence ([§5.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2351---follow-the-mixed-proposal-through-its-constraining-relations)). If the team changes the test itself, what would the old and new tests have said of the **same** behaviour? Resolve which expectation applies before comparing pass rates.

**Which change travels through the connection?** In *change propagation*, modifying one description, interface or implementation calls for changes elsewhere before the new configuration can be used. In *operational propagation*, a disturbance or failure in one part affects another in service.

Trace the reach of each separately. What limits the work needed to make a change? What prevents a disturbance in service from reaching other operations or people? Localising the former need not contain the latter. A shared means can reduce repeated work and also interrupt several operations at once when it fails.

For every apparent bottleneck, compare the required contribution with what the current arrangement supplies.
A slow task can result from intrinsic technical work, repeatable setup, waiting for a shared resource,
missing capability, unresolved authority or unavailable evidence. Each suggests a different intervention.
For comparable versions, find which parts stayed or were replaced, which connections changed without a new function and which parts were added. Trace the work each change entailed, including work on the builders. The count of affected parts and the elapsed time alone do not explain the cause.
Use the five claim kinds in §4.1 to keep the supported constraint distinct from the suspected explanation.

The useful intermediate result is a small set of constraining relations and their effects on the chosen
scenarios. It can be written directly on the existing architecture or realization account: what change demands
what contribution, why, from which System or performer, under which condition, and with what support or gap.
Limit the account of the organization to the relations that can affect the decision.

##### SYSE.23:4.1.3 - Construct mechanisms on both sides of the constraint

For each limiting relation, ask which premise an intervention could change. Use planned continuation of the incumbent as the common
basis. For each constraint that applies, derive a response and test which burden the response moves elsewhere.

| Limiting relation | Change to consider | Why it could help and what it can worsen |
| --- | --- | --- |
| A supplier difference propagates into several target parts | Stabilize a boundary and place the varying behaviour behind an adapter | Localizes some later changes; adds translation, interface qualification and possible run-time cost |
| Target differences are manageable, but every variant needs a new setup | Reconfigure or parameterize the production or test means | Reuses setup and description-to-configuration relations; creates parameter validation and provider maintenance Work |
| A common asset forces unrelated members to change together | Separate a justified branch or accept bounded duplication | Reduces coordinated change; increases maintenance, stock, evidence and eventual reconciliation burden |
| Configuration differences repeatedly invalidate evidence | Change the family rule and the evidence argument together | Can make qualified reuse explicit; no identifier or automation by itself establishes that the earlier evidence applies |
| Suitable technical means exist but practitioners cannot obtain a usable result | Change access, service provision, Method, support or assignment under its proper authority | Can remove waiting or missing support; may move burden to another provider or demand capability development |
| The next change is singular and the retained architecture remains adequate | Make a local adaptation, defer generalization, or retain the incumbent | Avoids speculative investment; can leave later changes expensive or foreclose options if the commitment is irreversible |

Try each change through to the result in use. What could the receiving operation achieve if the builders stayed as they are? What could the builders deliver if the product stayed as it is? Now try both changes together. If only the combination works, locate the contribution that one side can now supply and the other can now use. If one change works alone, compare the extra benefit of adding the other with its transition and continuing costs. Where several changes have to be supported together, repeat the comparison with their joint demands.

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

**Which generations must work together?** Start with the deliveries, changes and repairs still owed. For each, when could it be called for? Which product configuration, operation, equipment, service and test would have to work together then? Include support after production ends. Find the combinations the transition would actually need, including those forced by a delay or a return to an earlier method. If several combinations would do, choose among them jointly: two jobs can be relying on the same window. Can those selecting or setting up the equipment identify and use the right configuration in time? [Check the overlap](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20411---derive-the-dependencies-from-the-result-that-must-become-usable) and the [coverage of the evidence](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse134---solution).

At each proposed increment, try the changed arrangement against the [behaviour and architectural characteristics](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd) it must preserve. Repeat the relevant fitness checks alongside the functional tests while there is still time to revise the change. Which test exercises the means of change itself? Which calls for using its output in the enclosing system? What earlier results no longer cover the combination? Before retiring equipment, check what the project can recover, adapt or use again and who can still test it ([§5.2](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2352---a-manufacturing-boundary-that-changes-the-method)).

For a staged investment, ask what the first expenditure will buy if the project stops there. Which existing means will the team use to build and check their replacements? Keep support for the old configuration available as long as needed. If the new arrangement later reduces work, count that saving once. Where service must continue during the change, use [SYSE.55](41-syse-55---plan-a-change-to-a-system-in-service.md#syse554---solution) to find a feasible transition. Bring its preparation and continuing commitments back into the comparison ([§5.2](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2352---a-manufacturing-boundary-that-changes-the-method)).

**Does the constraint move?** Compare what the project can deliver before and after removing it. If the benefit depends on changes on both sides, credit the gain to the combination. What becomes possible after just the first stage? Compare stopping there with proceeding to the next. Check whether another constraint still prevents a usable gain and what the work on this stage would displace.

**What choice would we buy?** Start from one configuration. List the changes it permits in one step. For each destination, distinguish the ways of getting there by mechanism and by the agent bringing about the change. Which changes can the system itself bring about? Which need action from outside the boundary? Keep the ways that meet the deciding party's limits, observing whether equality is allowed. Count the remaining ways for a question about mechanisms. For a question about different results, count each result once. We can gain a way by developing a new mechanism or by bringing the cost of an existing one within reach.

**Which modifications will still be possible?** For each preparation, find the changes you could make from it. If you can choose any one suitable change now, a single feasible combination suffices. To keep a choice open, ask which alternatives each early decision must preserve, whether for your own use or by agreement. One preparation must cover them all. You can prepare for a single change once the choice is settled and the others need no longer remain possible.

Suppose the choice will be known in time to decide how to make the change. Keep earlier commitments fixed. For finite lists and one cost limit, take each available preparation in turn. For each alternative that must remain open find the least total cost including preparation, subject to the other conditions. Discard preparations that rule out any alternative you must retain. If none remain, you cannot keep the full choice. For each remaining preparation take the highest of its minimum costs. Then take the lowest such figure over preparations.

For any preparation, a change with the highest minimum cost defeats any smaller budget. When the methods for the alternatives can be chosen independently, use a least expensive one once you know which **one** change is needed. That attains the bound. If a shared setting or agreement still ties those choices together and has not been fixed as part of the preparation, the calculation so far gives only a lower bound. For each preparation try assigning methods to all the alternatives together. Keep the assignments the team could carry out on the information and means available in time. Each feasible plan supplies such an assignment. For each one find the largest total cost, counting what must be secured before the choice and what the selected change then requires. Take the least such figure across feasible assignments and preparations. An assignment attaining it shows how to deliver for that much. With none, the full offer cannot stand. Apply this comparison across later findings too if the terms link the preparations you may make for different findings. A strict cap must exceed the bound. If you can learn more before preparing, repeat for each outcome you can distinguish by then. Include an inconclusive result or no reply if either can occur. Include the cost and time of obtaining it in the same plan. Check that a feasible preparation remains for each finding, keeping every alternative still required on that finding. A common limit must allow the highest of these minimum costs. That suffices if you can choose a feasible preparation for each distinguishable finding independently of your response to any other finding. A strict limit must exceed this amount. [Try the comparison on a choice of test equipment](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2354---which-fixture-keeps-the-next-order-open).

**Could we keep doing this?** Follow each change forward with the configuration, means of making and testing the next change, access, remaining resources and obligations it leaves. Equal products may leave different choices. For a bounded sequence with observable outcomes, work back from the final configuration. Keep a way only if its result still permits the remaining changes. If we control the sequence, one workable sequence suffices. If the next change depends on an outside choice or on what you discover, retain a response for **each** possibility. A way can guarantee delivery only if every outcome it allows has a suitable continuation. This works back one decision at a time because each retained response already includes its continuation. For concurrent changes check their combined load. Where agents cannot tell cases apart in time, do not pick different responses for them. Instead, [check one course of action on what each can know](../../management-dpf-suite/ops/45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11243---decide-what-to-settle-before-the-next-report), including earlier commitments.

##### SYSE.23:4.1.5 - Judge future benefit against commitment and continuing burden

What work would the project do over this period if it continued as planned? Include changes already arranged and the support still due on earlier deliveries. Compare each proposal with that baseline for the same future changes and period. Include implementation, transition, operation and maintenance, the work on later changes, and protective work that would fall to someone else or go undone. Add quantities only when they measure the same thing. Assess safety, comfort, strength of evidence and the range of changes still open to the project separately from cost and effort.

**How often must the change recur?** For each occurrence, subtract what would still have to be done from the work that would otherwise be necessary. Count a saving only once. Where another use still requires the work, ask which part, if any, would actually cease. Compare what can be accomplished with the released time, at the place and dates it becomes available, with what the project could otherwise accomplish.

Deduct the extra burden of switching and ongoing support over the same period (SYSE.39 §4.3). If a change saves the same positive amount each time and the extra cost is fixed, multiplying that saving by the number of changes gives the amount available to recover the cost. Equality pays for the change of arrangement. The first strict gain is at the first attainable count above cost divided by saving. With commitment in batches or changing costs, compare the attainable totals instead.

**Which uncertainty matters?** Check each protected limit over the entire promised range. A single permitted overrun can rule an investment out. Where there is no binding limit on the comparison quantity, or after all limits have been met, apply the authorized preference rule. Can the order between proposals change with demand? What can be settled without knowing how likely the changes are?

When the rule favours the lower expected burden and probabilities are justified, weight the net savings by their probabilities and add them. For two possible differences, a gain of `G` and a loss of `L`, both positive in magnitude, the expected saving is `pG − (1 − p)L` if the gain has probability `p`. It changes sign at `p = L/(L + G)`. Above that point the proposal saves effort on average. If the supported range crosses the threshold, find what could resolve the choice or return the conditional result ([§5.3](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2353---would-another-change-pay-for-new-equipment)). An expected saving cannot cure a violation of a protected limit.

When the benefit is preserving an option rather than saving repeated effort, name the future change that
would otherwise become impossible or costly, the mechanism keeping it available, its carrying burden, and the
event that makes it worth exercising. A reversible first commitment can be preferable under uncertainty.
An unused option is not a realized operating gain, and preserving every imaginable option is not free.

Before commissioning an optional inquiry, take a finding it might return. Which proposal would it exclude, qualify or make preferable? Would it change what the project could responsibly undertake? A small test can reveal an incompatibility even when its success would settle only one part of the case. Check the time and budget available and compare the expected gain with the test’s cost, delay and displaced work. Distinguish the means available for investigation from those needed to carry out the proposed change. Establish the ability to perform the work under the conditions that would apply. Use `SYSE.10` for what the result supports and `C.11.DUA` for whether to obtain it. Account separately for checks already due. The project can keep the present arrangement when the comparison warrants it.

##### SYSE.23:4.1.6 - Make the choice usable and learn from its actual consequences

If the investment result selects a change, identify it and the later change it is meant to enable. Give the
receiving architect, platform provider or realization performer the selected constraint, intended result,
accepted loss, unchanged protections, any unresolved input, and the condition for reconsideration. Use `SYSE.24` if a
needed fixture, service or other result can be obtained in materially different ways. Use `SYSE.12` for the
platform's supported readiness and later observed-use account. Neither replaces this investment comparison.

In the resulting Work, observe the connection the investment was intended to improve. Did a change in
one contributor reduce the work elsewhere? Preserve the actual contributions, including unplanned help.
Establish what can still be credited to the investment when the help changes ([§5.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2351---follow-the-mixed-proposal-through-its-constraining-relations)). Qualify any
claim about new capability accordingly. Compare later change occurrences only to the extent their configurations, demands
and support are comparable. A small observation can justify local correction without establishing the
cause of a profession-wide trend.

Return a changed feasibility or burden premise to `SYSE.22:4.1.6` only for the problem–option correspondences
it affects. Return an architecture constraint to `SYSE.6`, a failed realization dependency to `SYSE.3`, or
a platform-use failure to `SYSE.12` when that is the precise receiver. If the intended future changes no
longer matter, reconsider the investment's purpose before optimizing the builder further. If the arrangement
is being copied and retained beyond the project, use `SYSE.21` for that different cultural question.

If the aim is [further development](../../../sections/09-part-c---kernel-extension-specifications/134-c-40-od---construct-and-continue-open-ended-development.md#c40od48---make-the-way-reconstructible-in-further-use), compare what the investment lets the next engineers notice, vary and test for themselves. Could they [formulate a new problem](../../../sections/09-part-c---kernel-extension-specifications/134-c-40-od---construct-and-continue-open-ended-development.md#c40od49---qualify-continuation-without-promising-infinity) or change how the builders generate or select variants? Which [means of trying a different change](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5546---what-must-this-change-leave-for-the-next-one) would the project have to keep? Trace a possible shortfall back to what the team could observe, change and check with those means. Remove any diagnosis or choice supplied only for the demonstration. To judge whether engineers actually find and pursue new problems unaided, look first at their own earlier work under comparable conditions. If that question still matters enough to investigate, observe how they tackle an unfamiliar problem before prompting. Include the work of keeping those means in the comparison.

#### SYSE.23:4.2 - Record the Result

Keep the grounds of the investment together. Link the results of [steps 1–10](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2341---perform-the-move), using only the views needed for this decision. Follow the links from what the next engineer will have. Check that they supply the grounds for the choice and show which comparisons to revisit after a change.

- From a commitment to a future change, trace the configurations and interactions it needs to the parts, builders and work responsible. What is known, what is proposed and which claim still lacks support?
- From a revised premise, find which alternatives, protected limits and comparisons depend on it. Would the same choice still follow? Retain enough to reconsider a rejected option as well as the chosen one.
- From work actually done, trace back to the decision, plan and authority. Which expected effect can the evidence test? Who needs the result before committing to the next change?

#### SYSE.23:4.3 - What Changes in Practice

The architect can show which later changes a redesign would make possible and when improving the means of production or test would achieve more. Those deciding can compare the investment and continuing work on both sides, see whose choices each proposal preserves and decide what still needs investigating.

### SYSE.23:5 - Archetypal Grounding

**Where to Invest for the Next Heat-Pump Controller Variants.** This example illustrates how to compare changing a product, changing its builders and changing both when a future change calls for new evidence. In `SYSE.22:5.1` the trial supported local fallback in two heat-pump controller configurations. The product-family owner can now compare keeping the compressor and adding fallback with changing to a variable-speed compressor. A different question remains. Even if the manufacturer keeps the present compressor type, it wants to be able to use a second supplier.

For this example, the manufacturer plans to qualify the next supplier within two years and has undertaken to keep supporting six released controller configurations. The investment council wants to shorten the lead time for the next supplier replacement and improve evidence reuse across configurations. It leaves adoption of local fallback to the product-family owner. The owner asks the council to keep both product options available. A supplier change, loss of network access and a change of service environment could all be called “add a variant”. Only the first is the investment target here. Reuse the earlier fallback result only where the supplier assumptions still hold ([§4.1.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23411---make-the-future-change-concrete-enough-to-diagnose)).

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

**Which builders matter?** For comparison with the rig, suppose a simulation team proposes a replaceable module. A factory can fit it with a new fixture, but the service team cannot get it out in the field. Providing the fixture lets the factory install the module. If field replacement is required, the council still needs a way to gain access in use or a change to the module ([§4.1.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23411---make-the-future-change-concrete-enough-to-diagnose)).

Returning to the next compressor supplier, the team examines the controller and its builders through three views.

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

For the stated 67% case, assume one set of early reservations and orders allows the rig team, RT2 and the specialist to complete the work for whichever product the owner selects, after reserving capacity for earlier commitments, including support for all six configurations. For each product the projected savings in time and evidence work and the ranking by cancellation cost are as follows. The estimates support a development decision. The team will check the timing and actual evidence reuse as described in §5.1.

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
| probe decision value | A model of available hours can settle whether another test fits. It cannot show whether service staff can perform a new procedure. That question would need evidence of their work under the relevant conditions. Before allocating the funds the council can spend up to four weeks and one rig outage on an additional supplier simulation or a mock-up. The simulation would rerun the same command cases on the same model already checked. The mock-up would repeat the connector check already done on R4. Timing under load and RT2’s comparison of evidence lie outside both tests. On these assumptions the council expects both repeats to leave the choice and the grounds for acting on it unchanged. Both would displace scheduled rig or engineering work. |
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

Which differences could one interface absorb? Take the command meanings, response times and failure behaviour the four components rely on. For each, specify what the new interface will provide and how the matching rig adapter will reproduce the supplier’s behaviour. Check the response under load. Two suppliers can use the same connector and return the same data at different times. Even if the controller tolerates a longer delay, an emulator reproducing the old response may miss the new condition. Localising a change to one adapter does not prevent a faulty reading reaching every client. Sharing one test service can also leave several projects waiting for it ([§4.1.2](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23412---trace-what-has-to-change-and-why)).

**What has the team promised to perform?** Suppose release requires calibration. Under one agreement the team may accept the supplier’s result. Under another, it must calibrate each unit in its own acceptance trial. Calibration precedes release in both. Only the second requires a place for this operation in the team’s own trial and the means to perform it ([§4.1](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2341---perform-the-move), step 4). Could the team have secured release under the same rule without performing the calibration itself? [Check what the release decision establishes](../../../sections/12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/16-f-10---apply-and-interpret-evidence-standard-and-clause-stat.md#f1047---design-run-discipline).

How would the council test for [incremental change](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23411---make-the-future-change-concrete-enough-to-diagnose)? Start with the released controller after the first redesign. Hold the four firmware components fixed. Follow the new supplier’s commands, timing and fault responses through the proposed interface and rig changes (§4.1.2). Where a substitution is due or needed to settle the claim, have the engineers make just those changes. Check the release against the prior configuration: did the four firmware components stay unchanged? Does the new interface preserve the command meanings, timing and failure behaviour the rest relies on? Check that the controller still works in the heat pump under the specified conditions. Meeting that last test with all four components rewritten would leave the claim about changing just the interface untested.

For each earlier test, RT2 and the specialist identify the behaviour it established and the configurations it covered. If the new interface changes the timing on which that result depended, show that the earlier finding applies at the new timing or repeat the affected check. The specialist agreement covers the first replacement. For later changes, the council needs a way to retain that help or develop the judgement within RT2.

During the transition, engineers continue supporting the installed controllers with the old interface and qualified test setup. Reserve rig time for this support before estimating when the team could prepare and qualify the new setup. Check how service staff will identify which configuration is installed. The rig, service procedure and trial results must all cover that variant. Do the controller and test adapter use the same signal meanings and timing?

Suppose the adapter confines the change but the rig still needs a full rebuild to check it. The test saving has not materialised. If both changes together let the team check only the adapter, count the avoided checks once. Does this still help if review capacity limits commissioning? If unplanned specialist help cut the time instead, retain the observed time with that help. What could RT2 do next time without it? Return to [§4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future) for the joint plan and [§4.1.6](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23416---make-the-choice-usable-and-learn-from-its-actual-consequences) for what the observed saving supports.

The council’s request covers the one interface, its test setup, the evidence for the next supplier and continued support for the installed controllers. Controller, rig and release teams work from the same interface assumptions. Reopen the investment decision if the teams find that they cannot meet them together. Obtain the authorizations for implementation and release from the responsible parties.

**Example of a changed investment horizon.** Suppose the supplier announces its final component revision. The product owner confirms one last replacement and a retirement date. Support for the installed variants continues until retirement. The existing rig can support them. The council now has to decide how to obtain that final replacement. There is no further programme over which to recover the cost of preparing for repeated change.

For the final replacement the council can fund either a local adaptation or the mixed change, and these are the only proposals it has received. It wants to minimize total effort through retirement.
Both options meet the safety, rollback, comfort and effectivity conditions and support all installed variants. They are equally acceptable on the other grounds the council considers.
The supplier-specific adaptation takes less effort to implement, test and maintain over the remaining life of the family. Choose it for this replacement.
Keep the mixed design for possible reuse. Both the alternatives and the rule have changed. The shorter horizon matters because it removes the future savings that might have justified building for repeated change.
If the local adaptation instead prevents rollback or leaves an installed variant without support, it fails the council’s conditions.
With the other premises unchanged, the mixed change remains the only qualifying proposal.

The change does not invalidate the observations about four-component coupling or manual rig work. It changes the horizon and
the value of reducing that work. Return the narrower family of expected changes, its horizon and the resulting comparison
of acquisition burdens to `SYSE.22`; preserve its earlier comfort and network-loss evidence where applicable. A future programme
that again requires multiple supplier variants would reopen the investment's purpose and comparison.

#### SYSE.23:5.2 - A manufacturing boundary that changes the method

This example illustrates why a choice can hinge on maintaining supply during a transition. A new closure improves the leak performance of a reusable container, but the present die cannot form the proposed rim. Installing a new die would stop the only press supplying replacement containers to packing plants.

The engineers trace the closure change through rim geometry, tooling, press setup, leak evidence and service stock.
They compare retaining the old closure, redesigning the closure to fit the existing rim, obtaining a compatible
temporary production service, and changing the die while building adequate stock. Use qualified forming and capacity
results from the production practice. Obtain any missing result from a production specialist.

Suppose the manufacturer has agreed to a new leak limit on the new production run and has promised uninterrupted supply of the existing replacements during the changeover. The old closure fails the new limit. The quoted price of temporary production exceeds the budget. So does the estimated cost of making enough stock ahead of the stoppage. Without either provision, the press outage interrupts supply. To compare the cost of a transition that would meet the supply commitment, work through [SYSE.55 §4.3](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5543---can-we-get-there-from-here) and return to [§4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future).

Production specialists confirm that a redesigned closure for the existing rim meets the new limit and can be made within budget while replacements continue. Among the proposals considered, only this one meets all three conditions. If a later closure needs a geometry the rim cannot support, use `SYSE.24` to compare ways of obtaining production capacity. Include time for physical changeover and restoration.

Consider that later change. Who will supply old rims for repairs? Running it empty can establish that the press completes its stroke. A good new rim establishes neither a good old rim nor a leak-tight assembly. Before giving up the old die, try the replacement tooling on the old geometry and check the closure in use. If adequate tested stock covers all remaining calls instead, the new die may never need that capability. Reopen [§4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future) if the repair obligation is extended.

In both industries the investment depends on the changes to be served and what must continue while the team prepares for them. Trace that work before deciding whether to alter the product, its builders or both.

#### SYSE.23:5.3 - Would another change pay for new equipment?

Apply [§4.1.5](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23415---judge-future-benefit-against-commitment-and-continuing-burden) to a separate investment. Suppose each change takes 60 engineering hours today. New equipment takes 240 hours to put into service and reduces each change to 16 hours. Assume the two ways meet the same operating and transition criteria and these terms include all differences in effort. Each change saves 44 hours. Five save 220, short of the initial 240. Six save 264, leaving a net saving of 24. With these estimates, `240 + 16n < 60n` holds for six or more changes. At five the totals are 320 and 300 hours.

If the project may need five changes or six, either arrangement could take less work. Find out whether the sixth change is already promised, likely or only possible. If the new equipment also takes 30 more hours to maintain over this period, six changes would leave the project six hours worse off. Include qualification and adaptation costs on the same basis. Compare calendar feasibility separately.

With five or six changes and no extra maintenance, the equipment costs 20 extra hours in one case and saves 24 in the other. If the project can accept at most ten extra hours over the period in any case, the five-change possibility rules the equipment out. If the team can afford either outcome and wants to minimize expected effort, how likely is the sixth change? A sixth change would save a further 44 hours. To recover the 20 hours on average, the chance of the sixth change has to reach 20/44 (about 45%). Above that point the equipment saves work on average. A hard limit on extra effort and a preference for lower average effort can lead to different investments. Return to [§4.1.5](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23415---judge-future-benefit-against-commitment-and-continuing-burden) if maintenance effort, the number of replacements or the rule for accepting a loss changes.

#### SYSE.23:5.4 - Which fixture keeps the next order open?

A laboratory must commit to one base for a test rig. The buyer will then name **one** of two sensors, A or B, for qualification. All the ways listed below meet the deadline and accuracy criteria. Prices in thousands of euros include the base and the test.

A dedicated base costs 2 in total for its sensor and cannot take the other. On a common base the lab can qualify A for 3 with its own fitting or for 4 with a hired fixture. It can qualify B only with a timing unit, for 6. A rule admitting totals **below** 6 leaves two ways on the common base, both for A. A reduction of the B total to 5 would give the buyer a second choice.

At the stated prices, a lab free to pick either sensor now could spend 2. The same budget suffices if the buyer settles the choice before the lab commits. Suppose instead the buyer expects to choose A but can still switch to B. Both dedicated bases fail. Only the common base works and the limit must allow 6. The two routes to A cannot help when B is named.

Now suppose the lab must qualify both, once each, with enough money and time for either sequence. The lab’s fitting for A requires boring out the hole the timing unit needs. It cannot be restored in time. The hired fixture leaves it intact. Testing B leaves both ways to test A open. If the lab can set the sequence it can start with B and use its own fitting later. If the buyer can insist on A first, the lab must secure the hired fixture in time for that case. Return to [§4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future) if the buyer retains the right to order another B test.

### SYSE.23:6 - Bias Annotation



| Bias | Likely drift | Repair |
| --- | --- | --- |
| claim-kind collapse | Architecture characteristics, holder capability, change-Work results, joint arrangements, and causal contribution are all assigned to one *evolvability bearer*. | Classify the claim first; identify the subject and evidence required by that claim kind. |
| system-of-interest-only bias | All change difficulty is attributed to the architecture of the project system-of-interest. | Inspect family, builder, platform, Method, Agent, Work, and cross-structure constraints for the named change family. |
| single-score bias | Lead time, option reach, evidence reuse, rollback, defects, and cost collapse into one evolvability number. | Use one characteristic where sufficient or a `C.25` quality bundle with visible coordinates and windows; keep Work results and resources under their own subjects. |
| modularity dogma | More modules and interfaces are assumed to mean easier evolution. | Name the change family, the coupling affected, the interface cost, any performance loss and the evidence needed. What becomes impracticable when the interface changes, and why? |
| software-transfer bias | Feature flags, CI/CD, fitness functions, or microservices are copied into physical engineering unchanged. | Try the same change on the physical product. Trace installation and recovery, including any irreversible step. Check the configuration, manufacturing, integration, specialist, safety, assurance, release and service conditions there (§5.2). |
| platform halo | A new engineering platform is assumed to improve product outcomes. | Compare its finite contribution to representative changes of the project system-of-interest and displaced provider burden. |
| automation and AI bias | Variant generation or code change is treated as autonomous whole-project evolution. | Identify the performing Agents, assignments, Work, review, authority, evidence, and release decisions. |
| Confusing composition, dependence and order | An arrangement for supplying a result is read as a chain of parts or a prescribed sequence of work. | Identify constituents at each relevant composition scale. Establish family membership, the work of each builder and any dependencies between operations. Check where the demands conflict and how this affects the choice. |
| success-story bias | One fast change is treated as establishing a durable characteristic or cultural improvement. | Describe the change. How often were comparable changes needed over the period in question? Which involved the team or equipment under study, and what did you observe? Trace who did the work and what else in the task or support could explain the speed (§4.1.6). State the limits on transfer and which later observations could distinguish the explanations. For uptake and retention of a practice see SYSE.21. |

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
| `CC-SYSE23-7` | compares the incumbent and materially different changes to the project system-of-interest, builder arrangement, or both relative to continuation as planned, preserving result and resource vectors and guardrails. If the investment precedes a product choice, establishes which early commitments are compatible with keeping the choice open, which alternatives would remain feasible and who may give up any that would be lost. |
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
| More variants equals improvement | Candidate count rises while admissibility, integration, evidence, and selection degrade. | Within the resource and protection limits, count ways to make, check and deploy changes separately from distinct results. Which promised choices can the recipient retain from one preparation and after each change (§4.1.4)? Account for the archive’s value and compare the Front on the same basis. |
| Platform metric chooses product investment | Deployment or test speed improves locally, but consequences for the project system-of-interest and provider burden are absent. | Compare changes to the project system-of-interest and builder arrangement on one shared basis and expose displaced burden. |
| Project choice equals cultural selection | A local change is called a new engineering culture. | Use `SYSE.21` and later population evidence for transmission, recognition, selection, retention, and loss. |

### SYSE.23:9 - Consequences

The investment can change which later orders the project can accept, who can still choose and how soon a new variant can enter service. Changing the product, its family architecture, its platform or the way it is built may shift work onto another participant. Compare what the product and its builders can now do together with what the project could already do ([§5](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse235---archetypal-grounding)).

The cost is a more disciplined claim and architecture account. There may be no single evolvability number, and
the best first decision may improve only one change family. Some constraints require a neighboring DPF or
specialist source; a bounded project cannot establish profession-wide cultural continuation or unlimited
open-endedness.

### SYSE.23:10 - Rationale

Work back from a change in use to the contribution that would make it possible. This can expose an opportunity in the product’s structure, a limitation of its builders or a mismatch between them. The remedy differs. A shared design can spread one change across a family of products. Sharing a builder can delay unrelated changes to several products. The [views in step 4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse2341---perform-the-move) distinguish these effects. When relying on several views, show how they describe the same change and how a result in one bears on another. Neither the count of variants nor the speed of one operation settles where to invest.

### SYSE.23:11 - SoTA and Source Use

**Can we change the product without changing how we make it?** Adopt the joint comparison when either side limits the other. [May et al. (2023), §§3–5](https://publikationen.bibliothek.kit.edu/1000160496/151016640) trace successive generations of product and production equipment, including reuse. Pairing each product with one generation of equipment would miss both the cost of overlap and the opportunity to keep a builder. [§4.1.4](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23414---compare-the-transition-as-well-as-the-possible-future) asks which combinations are still needed. [BMW Munich’s common function test](https://www.press.bmwgroup.com/global/article/detail/T0454539EN/warm-up-for-neue-klasse-at-bmw-group-plant-munich-functional-checks-of-new-production-equipment) exercised the new equipment without parts. It illustrates how early a team can try the builder, and what evidence it still lacks about the product.

**Can we keep the test?** Adopt the distinction between incremental change and starting over in R8, ch. 5. In §4.1.1 we test it by specifying what the team has to retain. Adapt the [evolutionary architecture approach](https://evolutionaryarchitecture.com/precis.html) to the means of change too. [Meta’s parallel migration, “Checking Correctness Without an Exact Match”](https://engineering.fb.com/2026/12/14/data-infrastructure/from-batch-to-streaming-reusing-a-migration-methodology-at-meta-scale/) retained a parallel run but changed which outputs could be compared, allowing for different update times. They distinguished clock time from logical time, checked for omissions separately and withheld a verdict when too few values could be compared. Hence the question in [§4.1.2](37-syse-23---choose-what-to-change-so-later-system-changes-beco.md#syse23412---trace-what-has-to-change-and-why) about which differences the test can reveal. [Governing data products using fitness functions (2024)](https://martinfowler.com/articles/fitness-functions-data-products.html) also limits what shared checks establish. Running them centrally leaves the product team responsible for deciding what else its domain calls for.

| Source line | Use here | Epistemic boundary |
| --- | --- | --- |
| Bryan et al. (2007), [*Co-Evolution of Product Families and Assembly Systems*](https://doi.org/10.1016/j.cirp.2007.05.012); Tolio et al. (2010), [*SPECIES—Co-evolution of products, processes and production systems*](https://doi.org/10.1016/j.cirp.2010.05.008); and Albers et al. (2022), [*Product-Production-CoDesign*](https://doi.org/10.1016/j.procir.2022.05.231) | Supplies joint product-family and assembly/production-system design, product–process–production-system coevolution, coupling across generations, future-characteristic treatment, and production reconfiguration. This pattern adopts joint alternative development, adapts it into the system-of-interest–builder relation and the manufacturing branch in steps 4, 6, and 7, and rejects the idea that product architecture can be optimized independently of the production arrangement. | Transfer beyond those manufacturing settings to software, Methods, organizations, human capability or other builder arrangements needs its own engineering grounds. Reopen the synthesis when a transfer failure changes the decision. |
| Ross, Rhodes, and Hastings (2008), [*Defining changeability*](https://doi.org/10.1002/sys.20098) | Adopt [figures 8–9 and discussion](https://web.mit.edu/adamross/Desktop/adamross/www/Ross_JSE07_preprint.pdf#page=11): count paths costing strictly less than the chooser’s threshold (*filtered outdegree*). Distinguish external agents of change (flexibility) from internal ones (adaptability). In §4.1.4 add a path or bring one within reach. | Two paths can give the same result. Our additional test asks whether one preparation covers the promised choices and what remains after each change (§5.4). Recompute if the conditions or the right to choose change. |
| Ford, Parsons, Kua, and Sadalage (2022), [*Building Evolutionary Architectures*, second edition](https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/) | Adopt incremental change with fitness functions for the affected architectural characteristics. Adapt the software deployment pipeline’s repeated checks to the feasible trials of §§4.1.1 and 4.1.4. Compare coupling, reversibility and ongoing cost. | A test supplies evidence within its scope. Reconsider the means and timing of the check when the physical change is irreversible or the configuration or available evidence differs. |
| MacCormack, Rusnak, and Baldwin (2008), [*The Impact of Component Modularity on Design Evolution*](https://doi.org/10.2139/SSRN.1071720) | Adapt their [longitudinal comparison](https://www.hbs.edu/ris/Publication%20Files/08-038_187f1243-7d1e-464a-bddd-bf7c09873284.pdf#page=4): track survival, changes to coupling without added functions and new components separately (§4.1.2). One count of modified parts hides this distinction. | Their software results neither establish causation here nor favour more modules in general. Revisit the comparison if the unit of change differs. |
| Castle, Stock, and Gorochowski (2024), [*Engineering is evolution*](https://doi.org/10.1038/s41467-024-48000-1), and Zhang et al. (2025), [*Darwin Gödel Machine*](https://arxiv.org/abs/2505.22954) | Adapt the question in §4.1.6: can the engineers change variation-and-selection arrangements or a lineage-bearing builder that generates later variants? | Bioengineering perspective and coding-agent benchmarks do not establish one universal OEE Method, unrestricted self-improvement, transfer to every system-of-interest–builder arrangement, or cultural selection. |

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
  cultural work. For cultural selection use `C.36`. A project choice or successful change establishes no transmission, selection or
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
