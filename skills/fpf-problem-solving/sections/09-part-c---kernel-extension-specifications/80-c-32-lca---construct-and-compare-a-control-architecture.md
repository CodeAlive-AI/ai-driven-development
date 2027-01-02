## C.32.LCA - Construct and Compare a Control Architecture

> **Type:** Method pattern in the C.32 architecture-synthesis family
> **Status:** Stable
> **Normativity:** Guidance within the stated applicability

### C.32.LCA:1 - Problem frame

Use this pattern when a result depends on decisions and actions that use different information, take different amounts of time, or belong to participants with different authority, and you need to construct or change how those contributions work together.

For a proposed command, trace what the sender can know, who or what can act and what means, authority and time the action needs (§§4.3–4.8). Sections 5.1–5.2 show how to do this.

**First useful move.** Start with a result someone relies on. Pick a demand on the system, or a disturbance that could make it miss that result. If you have no controller yet, work out what would happen without a new action. Trace a possible loss back to what could still alter it, such as an input to the process or the time when it reaches the process. Try changing that input or timing. Use §§4.1–4.4 to work out which action to take and what the decision would need. Follow the response from the information available at the time, through the decision and permitted action, to the receiving result. Check whether the arrangement supplies the conditions along that path. A missing condition directs construction of an alternative; an adequate path can be retained while examining another consequential case or a justified improvement. Follow each proposed change through the same whole.

**What this buys.** The reader obtains comparable control arrangements, the mechanism by which each could obtain the intended result, their conditions and costs, and a reason to retain, select or revise an arrangement. A result can be a simpler incumbent, a bounded proposal, a qualified technical construction, or a finding that the requested outcome is unavailable under the supplied conditions.

The broad subject is functional organization: how contributions combine to obtain a whole result. This pattern develops its **control-architecture branch**. It constructs the organization of observation, decision and intervention, including coordination needed between controllers or participants. A designer can propose functional layers to distribute control responsibilities or choose an undivided controller. An analyst describing the incumbent can group observation and decision functions in a model for comparison. To establish the division in operation, recover which participants actually supply and use each contribution. Layered and multirate control are important alternatives within this question.

The primary working reader is an architect, engineer or operations practitioner who can explain the relevant work and obtain the subject knowledge needed for its consequential claims. The common method requires reasoning about dependencies, time and conditions. A numerical stability or safety claim additionally requires the appropriate control-engineering competence and model.

**Ordinary boundaries.**

- If an available controller or working arrangement already answers the question, use it. A new architecture exercise needs a consequential reason.
- If the question is what control structure a description represents, use **C.30.LCA**. Its result can supply the present arrangement here.
- If the difficulty is functional construction without a control dependence, use **C.32** for the candidate-configuration question or **C.39** for a missing way to obtain the required contribution. Return here when the observation, decision and intervention dependence is the unresolved part.
- If the task is to establish the purpose or legitimate priority itself, obtain that decision from its governing practice and participants. Here the question is how that decision affects feasible control and when feedback requires its reconsideration.
- If a project needs a controller, estimator or safety proof, construct or obtain that technical result. The common architecture method below identifies and uses its necessary contribution; it does not replace the subject mathematics.

A proposed arrangement and an operating arrangement have different evidence. The explanation can justify a candidate before implementation. Claims about its actual effectiveness require observations of its use under the conditions that matter.

### C.32.LCA:2 - Problem

Separately reasonable choices can be incompatible when connected. A planner assumes immediate execution; an executor receives a stale state; two units allocate the same scarce resource; a requested exception requires authority outside the decision window. Each local description can be correct while the intended result remains unobtainable.

A familiar layered drawing does not resolve these dependencies. Nor does naming “strategy, planning and execution”: the designer still needs to determine which choices belong together, what information crosses a boundary, how long each contribution may take, and what remains possible when a premise fails.

The practical problem is to construct and compare those relations without losing the purpose, physical or organizational constraints, or the costs introduced by separation. The result must explain both how the arrangement can continue and which feedback calls for a different action, goal or architecture.

### C.32.LCA:3 - Forces

| Force | Consequence for the construction |
| --- | --- |
| Rapid correction and costly deliberation | Keep a useful immediate response available while slower reasoning proceeds; account for the delay and information it consumes. |
| Local authority and coupled consequences | Permit decisions where they can be made in time, while preserving shared limits and commitments that local success can violate. |
| Detailed state and obtainable information | Retain distinctions that change the decision, including relevant history or uncertainty, without demanding an exhaustive model. |
| Predictive preparation and changed intentions | Early information can remove waiting but can also reserve capacity, cause rework or mislead another decision. |
| Separate competence and joint performance | Qualified components still need compatible inputs, timing, resources and continuation conditions. |
| Adaptation and preserved reliance | Changing a goal, policy, model or learned component can invalidate a result used elsewhere even when its interface spelling stays the same. |
| Strong assurance and affordable use | A conditional calculation may settle one choice; a stronger claim incurs the evidence and modeling burden appropriate to that claim. |

### C.32.LCA:4 - Solution

Construct the arrangement from the result and its causal dependencies, then compare the complete alternatives. The following sections explain connected operations; they do not prescribe a stack of controllers. Begin at the first missing contribution; retain an adequate model, decision or component result.

**What can we still change in time?** [Can we steer the process with the means we have?](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4349---use-the-control-mantra-to-hold-the-reasoning-together) If a new plan would come too late, [find what the regulator can correct between updates](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43415---control-between-plan-updates-multirate-layers-and-internal-feedback). Check which decisions can stay local and which need agreement beforehand ([C.43 §4.7](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4347---recover-specialized-theories-without-flattening-their-differences)). If the available rules and actions suffice, the arrangement can stand. If information, timing, allocation, means or interaction prevent that response, construct alternatives here. Bring the attainable effects and costs back to the choice of continuation.

**Can we switch to the new arrangement?** When observations change, check whether each participant can still choose in time and the team can still succeed together. Test the jobs promised, or use §§4.4.1–4.4.3 to compare whole families of guarantees and find which combinations of receivers you could adapt. [What starting state does the successor need](148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct43---derive-the-state-the-successor-needs) if it cannot tell which update just ran? [Follow the commands still on the way](148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct44---fit-the-last-and-first-interventions-together). If the decision to let go must precede confirmation, [what works on both acceptance and refusal](148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct45---decide-who-can-release-even-without-an-answer)? Where the transfer fails, what must the design provide before the switch?

**The control architect’s long mantra.** What must still be possible, and until when? → Work back to when an intervention could still have its effect. → Who could tell in time which action to take? Who can carry it out? → What can we settle in advance? Which choices can we leave to those doing the work? → Follow the choices forward together, starting with what the proposal itself sets in motion. → Which limit or commitment could the combined actions violate? → What would moving the decision, the signal or the means change? → Which arrangement can we put into use while meeting our existing commitments?

#### C.32.LCA:4.1 - Recover the controlled situation and the consequence that matters

From the purpose or commitment, identify what has to happen, for whom and by when. Follow the work to the event or period that matters to the recipient, even if someone can report success earlier. Use the operating limits and commitments to find what must hold throughout, what matters only on particular occasions and who can revise each commitment or operating rule (§§4.2, 5.4). Check separately which physical limits a proposed design could change.

Identify the acting participants, the subject affected, the available interventions, and the observations that can inform their selection. Recover what an existing arrangement does from an actual consequential episode or an adequate model. For a proposed arrangement, explain the intended dependence without describing it as already operating.

For a proposed feedback arrangement, specify which later intervention can depend on an observation returned from the controlled system, and how the intervention can affect that system. For an operating arrangement, establish when that dependence was in use. **B.2.5** develops the supervisor–subholon claim when an acting system supervises identified holons. It recovers the observation, the influence returned to each holon and the facts coupling that return to its observation. A dashboard can supply a useful reading before anyone has decided how to act on it.

Keep the selected structure and its representation distinct. **C.30.LCA** helps recover the observation, command, reference, feedback and timing relations represented in a view. Use those relations as inputs, then examine their consequences below. An organizational chart may omit an external supplier who controls a needed release; including that relationship does not make the supplier part of the enterprise.

#### C.32.LCA:4.2 - Separate the goal, its realization and the right to revise it

Distinguish the intended outcome, the constraints that remain binding, and the choices available within them. A destination, an allowed operating region, a customer commitment and a preferred cost are different inputs to a decision. Some are negotiable by the present participant; others must be retained or returned to someone with the relevant authority.

Three changes often require different treatment:

- **Change the immediate action while preserving the goal.** Correct a disturbance, choose another route, reschedule an available resource or use an already qualified fallback.
- **Change an operational goal within the current mandate.** Select the next job, change a waypoint or choose among already authorized service priorities. Recompute the consequences for the work that depends on the earlier choice.
- **Change the mandate, promised result or architecture.** Renegotiate the deadline, remove a required output, obtain a new allocation right or change the available means. Include the time and conditions needed to make that change effective.

These are choices, not necessarily three organizational levels or three people. One actor can perform several of them; different actors can participate in one choice.

Construct the return from infeasibility to goal revision. Identify the observation or forecast that makes the present goal doubtful, the alternative outcomes still available, and who can select among them. Include the receiving work affected by that revision. A planner's failure to find a plan is evidence about that search under its conditions; it is not, by itself, proof that no feasible plan exists. A physical bound or an exhaustive argument can establish a stronger impossibility result.

While the revised decision is unavailable, specify the continuation that remains permitted. Continuing, holding a command, reducing demand, switching to another qualified method or stopping can each be right under different subject conditions. Stopping is not automatically safe. Follow what continues to change during the stop and which commitments still apply.

#### C.32.LCA:4.3 - Construct the information that makes the decision possible

Try one available action. Follow it through to the result. Find what could make the action fail and ask whether the person or system choosing it could tell in time. For a forecast, look for what could alter the predicted result even if the same action would still do. To decide whether work can finish today, a count of unfinished jobs may be insufficient if their remaining effort differs. To constrain a moving system, the last reported position may be insufficient if motion since that observation is unknown.

Specify the state, transition account and future input assumptions used by the prediction. Retain pending actions, occupied resources or accepted commitments when their differences change the continuation. Separate the subject's state from the information available about it.

Use **A.3.3.PI** when the retained information needs construction or repair. Compare two admissible situations that the proposed description merges, under the same future inputs and change rule. If their decision-relevant continuations differ, preserve the missing distinction, use sufficient history, or propagate a set or distribution of possibilities. A bound can settle the decision without identifying the exact state.

A forecast and a choice can need different information. If two possible states give the same record and lead to different outcomes under the same input and change rule, that record alone cannot determine the outcome. A single action might still secure the intended result in both states. To establish a guarantee, find an action that works across the entire group of states the decision maker still has to allow for (C.43:4.2).

Date an observation by when it describes the subject, not only when its message arrived. Bring it to the decision time using the known intervening actions and dynamics, or retain the uncertainty those missing facts create. If a model requires information that cannot arrive in time, compare a different observation arrangement, a more conservative action, another model or a different decision allocation.

Construct the forecast for the use. A one-step predictor repeatedly applied, a direct longer-horizon predictor and an upper bound can support different conclusions. The model used for planning may differ from the model needed to qualify rapid correction, but the correspondence between their inputs, outputs and retained distinctions must be explained.

Internal simulation and actual intervention supply different returns. A simulated failure can change the proposed action before execution. An observed result after execution updates the state estimate and may challenge the model. Do not count repeated replanning as progress in the controlled subject.

#### C.32.LCA:4.4 - Derive a division of decisions from the whole dependence

Start from a working arrangement or the whole control problem. Which observations, actions, resources and time does each decision require? Consider grouping decisions when strong interactions make separate choices costly or unreliable. Separate them when one computation or authorization cannot meet their different information or response needs. Can the proposed participants carry out the division?

**Distinguish the systems from the control layers** (C.43:4.1.1). Follow each available action to the quantities it can affect in the part and in the whole. Then ask which estimates, targets and corrections those effects require, how often, and where the necessary observations are available. One system may require several layers of control. One decision can govern several systems. Compare the information, interfaces and response time needed to issue the actions together with those needed to give local regulators targets they can attain together. Check the separate demands on the regulator and planner (§5.4).

**Which dependence would a local decision miss?** Hold one participant’s information fixed and vary the other demands that could accompany it. Could the same local promise now break a limit? For a shared supply, add distinct draws that can coincide at the time of use. If the simultaneous peak exceeds capacity, find the commitments responsible. If they are all compulsory, the supply, demands or timing must change. If only some combinations fail, compare allocation, reservations, requests and grants, or staggered use. Which combinations would each prevent before participants rely on them, at what cost in waiting and unused capacity? Adding separate peaks gives an upper bound. It establishes overload only if that much demand can actually coincide.

**How far can we delegate the choice of demand?** At each shared limit, fix what participants can know and which uses can coincide. With independent choices of nonnegative draws from finite lists, add each participant’s largest permitted draw. This bounds every combination and the participants can choose those maxima together. The total must fit. If one participant’s maximum is still open, the capacity left after the others’ maxima bounds that choice. For linked choices use the greatest jointly possible total. Telling everyone the capacity changes these conclusions only if it changes what they may or will take (§5.4).

Work back from tracking error, actuator effort and delay to [what the planner can ask of the tracker](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference118---how-much-can-each-side-change-on-its-own). Follow the intended motion forward to the commands actually received. If infeasible, reconsider the command, tracking method or motion. Shortening the update interval can raise peak input at fixed change per command and lower it at fixed target velocity (Library.Reference:6.3, [CAD.4:5.1](../../dpfs/engineering-dpf-suite/cad/14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad451---compare-rates-at-the-same-requested-progression)).

**Can the participants decide separately?** Which decisions can the design settle? Which options must remain open to each participant? For each situation, include all the combinations of free choices the guarantee must cover. Find the responses that together secure the result, including actual delivery when promised. Can each participant choose their part from what they know in time? Include agreements, past actions and messages. Each local rule must prescribe the same response on the same evidence, even when a colleague can tell the situations apart. Could the rule have removed a choice? Start from the options promised to each participant. Can they still exercise each one (§4.6)?

**Who can spot a conflict while the plan can still change?** Which plans require a warning? On which is even sending one forbidden? Where is either choice allowed? Suppose each participant can decide once, before hearing from the others. Fix an occasion each can recognise for their own decision. A single timely warning suffices to reopen the plan. Where warnings are allowed, extra warnings do no harm and cannot delay one another.

For each plan consider the observations and delays that can occur together. Work back from when the plan can still change (§4.7). In that combination, whose warning would get through in time? Each participant must stay silent whenever their own observation fits even one plan on which warning is forbidden. They can be thinking of different plans. Have everyone else warn. If some combination requires a warning and nobody free to warn could reach the recipient in time, no rule for those occasions can work. Otherwise the rule covers every required warning. If extra warnings could give away a choice or occupy someone needed to respond, [check the combined work](89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp473---can-several-teams-rely-on-the-same-help). Apply [the test for acting on silence](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4442---work-out-what-a-cue-needs-to-tell-you) to what actually reaches whoever can change the plan.

Would pooling the observations help? Consider **all** the observations together. If no plan consistent with them requires a warning, silence suffices. If some such plan requires a warning, could the same observations also fit a plan on which warning is forbidden? If so, even the combined evidence cannot settle the choice. Otherwise it justifies warning. Could enough of that evidence reach someone who can still act? Work out which facts have to meet where. Start with one participant’s evidence. For each remaining combination that would make warning wrong, find a local observation on which it differs. Can the participant obtain enough of those distinctions, revise the estimate and warn in time? Check that the same reporting rules work across the possible combinations. A sender cannot choose what to report using facts available only to the recipient. If that would take too long, try a prior agreement that prevents the conflict or permits a precautionary pause.

For a finite decision, try one workable combination for each situation and set of reports. Where identical information calls for different actions, seek [one assignment resolving all conflicts](../../dpfs/foundational-thinking-dpf-suite/mmp/14-mmp-8---formulate-information-dependent-choices-mathematical.md#mmp844---construct-or-refute-a-usable-choice). A conflict defeats that assignment. To rule out the division, find an obstruction common to all assignments or exclude them in groups or individually. If the job itself becomes known only later, include all jobs still possible at each choice (§4.4.2).

**Can I derive the rules together?** For two participants deciding once, make one point per distinguishable signal for each participant. Link signals that can occur together. For each link, keep just the pairs of actions that work in every situation giving those signals. Suppose each action at either end has exactly one partner at the other end among these pairs. This is a bijection. With finitely many signals and actions, pick an action at one point. Follow a link from a point you have reached to a new point and assign the only compatible action there. Repeat until you can reach no new points. The links used to reach new points in that component form a tree. Start again in any component still untouched. Each link fixes the action at the other end in either direction, so a start forces the whole assignment on the tree. Check every remaining link against those choices. A complete match supplies local rules for every possible pair in that component. If a check fails, try another action at the starting point of that component and propagate again ([MATH.9:4.4](../../dpfs/foundational-thinking-dpf-suite/math/27-math-9---determine-whether-and-how-a-choice-rule-can-respect.md#math944---cover-the-requested-input-range)). Following the unique partners round a loop must bring you back to the starting action. In mathematical terms, that action must be a fixed point of every permutation induced by a return to that point. With two actions, label them 0 and 1 at each point. Mark each link that pairs 0 at one end with 1 at the other. An odd number of marked links round a loop rules out both starts. With larger sets look for a common fixed point among the actions left by all the returns. Giving someone an earlier observation can split a point and break the loop. See what conflicts remain. Where links leave a choice, keep the compatible alternatives.

**How much choice can remain local?** A planner might prescribe the tracker's response. What decisions could it leave to the tracker? Put the first participant's options in rows and the second's in columns. Mark pairs known to work. Every possible pairing between two independently offered lists must work. Distinguish a failed pair from an untested one. A failed pair rules out a promise to leave both choices independent. Either choice may still work with another partner.

**Where do the marks come from?** Follow a preparation forward. What state, time and means might it leave? Work back from successful completion. Where could the next participant start and finish the job using the observations available along the way? Mark the pair when the preparation meets its own commitments and the continuation can handle everything it can leave under the same circumstances. If the two parts interact, derive the states for the pair. An outer estimate of reachable states fitting inside proven capability suffices. A gap between estimates alone cannot establish failure ([from rhythmic preparation to tracking](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference118---how-much-can-each-side-change-on-its-own)).

**Does a column name a result or a way of obtaining it?** Two marks for the same result may rely on different ways of continuing. Can the participant tell the preparations apart by the time those ways diverge? Where the distinction comes too late, give each way of securing the result its own column. Specify what to do on each observation available in time. To keep the result on offer, find one such rule that works across all the retained rows. When adding rows, look again for a rule covering the enlarged set for each result. You may change all those rules while the choice is still open. A maximal set of rows for the old rules can leave out another preparation that a different rule would accommodate. Use these more detailed columns when participants want to choose freely among the ways themselves.

* **Keep a late choice open.** Preparations with the same immediate effect may need separate rows. Before the cue find a row covering the required continuations still possible. If preparation is also left free, check all permitted rows. If the cue only narrows the choice, keep one course of action for the possibilities still open until you can distinguish them (§4.4.2).

* **Agree, then choose independently.** Start with one or more choices the first participant insists on keeping. Take their rows. Take the columns marked across them all. Check that the columns include any the other side requires. If none remain or a required one is missing, the marks cannot justify the offer. Otherwise restore all rows marked across those columns. Within the established marks neither side can now extend its list alone. A missing column lacks a mark on an original row, a missing row on a retained column. These nonempty lists form a [maximal rectangle](https://iccl.inf.tu-dresden.de/w/images/4/49/IntroFCA-RW2019.pdf#page=9) in formal concept analysis (Lemma 2). Starting with required columns can give a different agreement. To [cover specified marks](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39434---devise-and-revise-families-of-methods-of-thought-and-action) in a finite table, pick an uncovered one. Start with its row and require its column, along with any rows and columns compulsory in every agreement. If this fails, no agreement within the marks can cover that pair. Otherwise repeat until all are covered. How will both participants know which agreement applies?
* **Report a row and let the other side choose.** Suppose the sender knows the row and the recipient has only the message and their agreement. For rows sharing a message, use the agreement to collect every action the recipient must remain free to choose on any of them. Check that each action offered is permitted on every row sharing the message. For each action, establish that it works on every row where the agreement promises success for that action. A missing mark may leave success unsettled without removing a right. If the recipient needs exactly the list for their row, different lists need different messages. A common message would lose or wrongly offer an action. One message per distinct list suffices to identify it. For one workable action, find a permitted column marked throughout the group. What if the recipient needs exactly the results on offer for that row but can settle for one way of obtaining each? Group only rows offering the same results. For each result check for a common way across the group. This suffices when the recipient chooses the result before having to act and can then use the agreed way. If any result lacks one, split the group or provide the missing capability.

**Does the recipient know more?** Hold any information shared before transmission fixed. Apply the preceding test to the rows still possible given both the message and the recipient’s reading. To recover the exact list of actions, treat the entire list as the answer in [§4.4.1](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca441---can-the-team-still-do-every-job-it-could-guarantee-before). If the two readings together leave different lists possible, reporting the sender’s reading in full still fails. Otherwise separate two sender readings whenever the same recipient reading can occur with both and the lists differ. Group readings so that no group contains such a pair. The recipient’s reading and the group then identify one list. The sender must be able to choose the group from its own reading. Any set of pairwise conflicting readings gives a lower bound, any working grouping an upper bound. Minimising messages separately for each recipient reading can yield incompatible instructions to the sender. For just one response, look instead for a common column among the rows still possible given both the message and the recipient’s reading. To offer exactly the promised choice of results before acting, apply both tests at each recipient reading. The rows still possible on the message must agree on the results and allow a common way of obtaining each. [How many signs would each promise take?](153-c-45---design-how-signs-guide-thought-and-action.md#c4553---how-many-signs-does-a-choice-need)

**Can several teams use the same yes-or-no signal?** A shared service can report one distinction to teams that have different local evidence. Each team decides once and needs one workable response. Suppose there are at most two responses for each local reading. Consider a finite set of possible combinations of circumstances and observations. Assume one report that always arrives in time and freedom to assign either signal to each reading at the source. Neither sending nor receiving changes what would work. Assume each team can succeed independently of the others' choices. If they compete for capacity, settle the allocation or use the joint test above.

* Take one team and hold its local evidence fixed. Which responses would work in each possible situation? If neither would, fix that problem first. If one situation forces one response and another forces the other, mark the two **source readings** as needing opposite signals. With the same signal the team would have to make the same choice. If they are the same reading, no report from this source alone can resolve that conflict.
* Collect the marks for all local readings and all teams. Try yes at one source reading and alternate along the marked pairs. Start again on any unconnected part. A contradiction means a return through an odd number of reversals. Changing the starting answer cannot help ([B.5.QD §5.1](../08-part-b---trans-disciplinary-reasoning-cluster/36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd51---from-a-false-graph-claim-to-a-construction-or-obstruction)).
* Otherwise ask whether the source reading belongs to the yes group. For each team, given its own evidence and the reply, use the response required in any remaining situation that forces a choice. If none forces one, either response works. Opposite requirements cannot remain together because we marked every such pair.

When several teams’ requirements conflict, could the source first learn which distinction matters (§5.5)? With a fixed menu of questions, test what can actually be asked.

**What changes with more than two responses?** Keep the same conditions of independent action and reliable reporting. Allow any finite nonempty list of responses per team and local reading. Which sets of source readings must the report split? For a fixed team and local reading, collect the possible situations. For each response choose one situation in this collection that would defeat it. If some response has no such situation, it works throughout. Otherwise mark the set of source readings in the situations you chose. Try all such choices of defeating situations. Do this for every team and local reading.

A message covering an entire marked set leaves the team with no response. Conversely, whenever a message leaves no response, each response fails somewhere behind it. Choosing those failures gives a marked set covered by the message. Thus a report works exactly when **no message covers an entire marked set**. A set with just one reading defeats every report based on that source alone. A larger set may need only one split even if none of its pairs requires separation ([C.43 §5.8](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4358---which-production-decision-needs-a-better-report)).

With a free choice of messages, divide the source readings into groups, one per message. Start with one group. Reject a proposed grouping as soon as any group contains a marked set. Try all other assignments with that number of groups before increasing it. Every possible source reading must belong to a group. Stop at one group per reading if even that fails. The first success gives the minimum for one common report. Check separately whether the action itself must remain [open to the recipient](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) and whether the decisions can be served by [one contact](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4445---establish-what-controls-the-timing). What does the sign lead the recipient [to examine or overlook](153-c-45---design-how-signs-guide-thought-and-action.md#c4545---design-what-to-show-and-what-to-leave-to-the-receiver)? If they may choose freely, [what must the next participant still be able to do](153-c-45---design-how-signs-guide-thought-and-action.md#c4542---work-back-from-a-choice-that-can-still-help) without knowing which response they chose?

**Different local signals?** Give each participant a list for the signal it actually gets. Reuse that list wherever the signal recurs. To build the lists, give a move a separate row or column for each signal at which it is available. Mark a pair when it works throughout the circumstances that can give those two signals. Signals that cannot coincide impose no restriction, so mark their pairs too. Keep all required rows. For each first signal still unrepresented try one available row. Apply the rectangle construction. If a required column disappears or a second signal loses all options, try another start. Failure rules out offers containing that start within these marks. Every workable offer contains some such start. On success both sides can choose freely within their lists. A clue to one side can allow it to adapt and leave the other more freedom. This assumes fixed signals before choice with no further links between local decisions. For sequential decisions compare response rules or analyse the sequence.

**Can a finite set of agreements suffice?** Look for marked pairs such that taking one participant’s choice from one pair and the other’s from a different pair fails in at least one direction, for any two pairs in the set. No rectangle of working combinations can contain two of these marks. A finite set of such marks gives a lower bound on the number of agreements needed to cover them. Arbitrarily large such sets rule out a finite cover. For a minimum cover of a finite table with unrestricted agreements, pick any uncovered required mark. Try each maximal rectangle containing it and repeat until covered. To list such rectangles, apply the construction above to every nonempty subset of rows and discard empty results and duplicates. Every maximal rectangle reappears on its own rows. Any smaller working rectangle can be extended to a maximal one without losing coverage. Thus some branch uses no more rectangles than a smallest cover. Compare completed branches.

If agreements have costs or restrictions, an extension may no longer help. To show that a proposed cover suffices, account for every required pair and for how the participants could reach the right agreement in time (§5.5).

**When changing a target**, which tracking errors must the planner allow for? [For each error find the shifts that keep the new error within bounds, then intersect the lists](../../dpfs/engineering-dpf-suite/cad/12-cad-2---construct-the-planning-and-feedback-interface.md#cad243---add-the-clock-held-values-and-reset-events). Any common command works for the reset. If the available shifts leave no common command, seek better information or reconsider the plan. To keep **every** command allowed by the actual error, fix what both sides already know. Count distinct lists if the tracker knows the list and the planner has no further information. Otherwise [compare their readings together](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca441---can-the-team-still-do-every-job-it-could-guarantee-before). Check motion between updates too. [Can new partners use the agreement?](98-c-36---cultural-evolution-and-cultural-evolution-engineering.md#c364---solution)

**What would restore a workable division?** Could whoever distinguishes the cases decide or send word in time? Compare the delay and cost with reallocating work so the local choice can stay the same. For a joint decision allow for both incoming information and outgoing instructions. Follow what each action changes in the system and what participants can learn (§§4.6–4.8).

**Who can supply each contribution?** Take each task in turn, from estimating state and choosing goals through planning, correction and handling exceptions. Start with the effect required of the task and what each participant relying on it needs, including any limits on the combined effect. Work back to the information, means and starting conditions the task requires. Check the limits on the way to that result too. A regulator might reach the target pressure only by drawing power already promised to another pump. To find such a conflict, follow each shared supply to the other users who might need it at the same time. One bearer can supply several contributions. Several bearers can cooperate in one. Distinguish existence, capability, access and proposed allocation. Where performance or support remains open, use **C.32.MWA.PP:4.3–4.7** for Method, Work, performer, means, allocation and their joint demands.

For an observation layer, establish who supplies the readings, who combines them into estimates and who uses each estimate. Trace the production and use of the actual estimates where the claim concerns past work. Which settings must each regulator respect? How do they arrive? A shared supervisor gives neither regulator precedence over the other. Where permitted, compare central settings with coordination by exchange.

**Follow the control both ways.** From each required intervention work back to the permission, decision, reference, evidence and means. Who could supply what is missing? Then follow a demand from initial conditions and observations to actions and their combined effect. Where must contributions coincide, wait or persist between updates? An estimate expiring before authorization or a command nobody can execute breaks the arrangement. Trace how a limiting condition returns to the previous participant and, for feedback, how observing the subject affects the next decision. Repair any missing link.

##### C.32.LCA:4.4.1 - Can the team still do every job it could guarantee before?

A new instrument, reporting rule or division of access may work for today's job. You may also be choosing equipment on which the team will take jobs you cannot yet list. What can you promise about the whole range?

**Find which guarantees the change must honour. Start from what users may still ask of the team under the agreement.** If you know the jobs, use §4.4 on each. Include their combined demands if the team must do several at once. Use the comparison below when you want to keep the ability to meet *every* guarantee of the following kind.

* Keep the participants and possible situations fixed. For each job, specify what each participant can choose and which combinations of their actions succeed in each situation. Compare the old and new ways of observing on the same job. A job can have several successful combinations in a situation.
* The team knows the job when agreeing on its rules. Each participant then makes one choice using only their own information. Call everything they can distinguish in time their **reading** here. Include what they can recall and infer, and any messages already received. Within each arrangement keep the possible readings in each situation fixed across jobs. A rule may use the agreed job, but choosing a rule cannot change which readings arrive. Participants cannot confer after these readings arrive.
* Consider finite sets. Allow any local rule assigning one action to each reading. A guarantee means success for every possible combination of readings in every situation. When comparing across jobs, allow the sets of actions and the combinations that count as success to vary.

**Work backwards from a rule that used to succeed.** What could we give it in place of its former inputs? We need only inputs on which the rule was guaranteed to work in the actual situation. If we can design the conversion before we know which rule we will be using, we can serve a whole class of jobs.

1. For each situation, follow the observations and messages through to what each participant could tell at the time of choosing. List the combinations of readings that could occur together under the old arrangement. Keep a common input, such as a value measured once and used by both, consistent across the team. Do the same for the new one. Include every possibility, including a missing report if that can happen. Check that both arrangements cover every situation in the comparison.
2. Make a row for each situation and possible new combination in it. Give each participant a column. For each distinct new reading in a column, leave a blank to fill with an old reading. Link all occurrences of the **same blank** for that participant across the rows, even across situations. The other participants might see something different there.
3. In each row allow just the old combinations for that situation. Try filling a row with one of them. Follow each filled blank to the other rows that use it. Cross out combinations there that disagree. If a row runs out of combinations, undo that trial and try another. A complete filling gives a conversion each participant can make locally. To establish impossibility, rule out all fillings. Stopping a search early may leave the question open.

**Why does this settle so many jobs?** If the blanks can be filled, give each participant their conversion and their former rule for the job. Whatever happens, together they will use a combination of inputs on which the old rules succeeded in that situation. They need never know which situation it is. The converted inputs are for choosing actions. To establish what the old instruments actually reported, you would need evidence of the past.

**What could we lose if the blanks cannot be filled?** Construct one job. Each participant must output a value from their old set of readings. In each situation accept just the combinations the old instruments could have produced together there. Under the old arrangement everyone could simply repeat their own reading. Under the new one, any successful rules would fill the blanks. Thus this very job is lost. If the work you care about excludes that job, you may still be able to keep every guarantee you need. Return to the actual jobs before rejecting the change.

**Why compare the whole team in both directions?** If the old combination of readings could vary even in a fixed situation, local conversions that each supply a possible old reading may together supply an impossible combination. A single observer with access to every reading may also be able to convert when the participants cannot. For each local choice check where that same reading could recur alongside different readings elsewhere. To establish strict improvement in the family of guarantees, show that one conversion works and exclude all conversions in the other direction. Failure in both directions means each arrangement loses at least one job the other can do (§5.6).

**Back to the architecture.** When a conversion fails, use the repeated readings that forced a conflict to locate a choice worth moving or a difference worth communicating. Try the revised arrangement across all rows. If the old arrangement gave just one combination of readings per situation, each participant need only recover their own old reading. With several possible combinations, the dependence between them can decide the result.

If everyone retains access to their actual old readings in time and only gains further information, one way to keep the guarantee is to use just the old readings. This establishes that a suitable rule exists. To retain a particular controller, check what its existing rule does with newly possible inputs. It may act on the arrival of a message whose content the proposed rule would ignore (B.1.5.RS §4.3 and [B.1.5.RS §5.4](../08-part-b---trans-disciplinary-reasoning-cluster/08-b-1-5-rs---evaluate-a-method-replacement-in-its-encompassing.md#b15rs54---can-a-faster-report-spoil-a-correct-decision)). When new readings replace old ones, establish which earlier distinctions the participants can still recover. Reversing the comparison asks whether the earlier readings can also supply what the new ones reveal. With the same participants and situations, conversions can be composed. Mutual conversion groups arrangements that support the same guarantees in this class ([C.39:4.3.5](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning)). Recheck actual time, authority, equipment and load before relying on the proposed rules. For expected performance, recover the frequencies as well. If a participant can change what another will observe next, follow the possible histories through the later choices ([C.43:4.3](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)).

**Could one message restore the guarantee?** Choose a sender and a recipient. Suppose a single reliable message can arrive before the recipient chooses. Allow only the sender's reading to determine the message. First suppose the recipient can also see the sender's reading in full. Keep every other participant's information unchanged. Repeat the test with the recipient given one blank for each distinct pair of readings. If even that fails, no message computed solely from the sender's reading can do better under the same conditions.

If it works, how much does the recipient need to hear? Take one successful filling. Compare two sender readings. Could both occur with the same recipient reading yet call for different entries in the recipient's column? If so, give them different messages. Group sender readings so that no such pair shares a message. This suffices because for each possible message and recipient reading the entry is now unambiguous. The same calculation works for a specific job with actions in place of old readings.

Compare alternative fillings too. Permitting another suitable response may let the sender combine groups. For a small problem, try grouping the sender's readings first. Allow the recipient to use the group and their own reading. Repeat the original test, starting with one group and trying every grouping of that size before increasing the number. The first success gives the minimum number of distinct messages in one reliable transmission. A single group needs no transmission. Check the time, cost and permission to send each proposed message.

**Can the sender still choose freely?** If the sender can choose an action before sending, include that choice in what the sender can report. Require success for every allowed choice. When the recipient needs a definite response, compare any two combinations of sender reading and action that can occur with the same recipient reading. They need different messages if the responses differ. If every recipient reading is possible with every sender combination and the combined evidence determines the response, send the row of responses indexed by the recipient’s possible readings. The number of distinct rows is then necessary and sufficient. For a message sent before a free choice, require the same message for all later choices still open. A conflict within that group can defeat even an unlimited message sent then (§5.6).

**Back to design.** Decide whose options you intend to keep and until when. Then compare paying for an earlier agreement, changing the channel and moving the decision. If a channel closes before a choice is made, sending faster still cannot convey that choice. Could a different assignment of signals leave more capacity for action? If the sender must also act, [find the reserve both participants need](51-c-26-3---viability-envelope-boundary-regulation.md#c263451---can-we-afford-to-find-out) with each possible message, including any deliberate silence.

##### C.32.LCA:4.4.2 - Can we still make the earlier choices in time?

A team may have to commit to a course of action before the last report arrives. With the completed records in hand you might be able to tell how the old instruments could have guided each decision. Could you have supplied those readings as the work unfolded?

**For a particular job**, start before the first commitment that could affect success. Which possibilities could the participant still be facing at that point? Try a choice they could make in all of them. Use that same choice wherever the participant has the same information at that decision. Link those choices even across paths that others can tell apart. Work out what they can learn before their next decision and which responses are still possible given what they have already done. Check the participants’ actions together. If no compatible continuation protects the guarantee, revisit earlier choices. Use C.43 §4.3 when the choices themselves change the reports that can arrive. To keep a particular control rule in service, check the choices it actually prescribes (B.1.5.RS §4.3).

**Can we postpone part of the decision?** For each early choice ask what later question it commits the participant to answering. Check that the participants can honour that commitment together using the information each will have. Try assigning a response at each distinguishable later observation and reuse it wherever that participant would face the same choice on the same evidence (§4.4). If the responses conflict, try revising the earlier choice too. If the earlier choice could instead be made at the end, several different commitments might serve on different final records. Test whether one commitment works across those records while it must still be made. When none works, could we bring evidence forward or let the early choice determine what the instrument will report? Deferring a required commitment changes the job (§5.7).

**For a family of jobs**, extend the test in §4.4.1 when the possible sequences of readings in each situation are fixed independently of the job and the actions. Keep the same participants and decision times. Allow a finite sequence of choices, finite possibilities, memory of earlier local readings and choices, and any local rule using them in time. Include missing reports as possibilities. Each job specifies which joint sequences of actions succeed in each situation. The participants know the job before starting and cannot exchange further information.

* For a small explicit problem write down the possible sequences of readings under each arrangement for each situation. Include which readings arrive together across the team.
* For each participant fill in one old reading at each decision time using only the new readings that participant has received so far. Wherever that participant has the same history up to that time, enter the same value, even when the later reports differ.
* Require the entries along each possible new sequence to form one possible old sequence for that situation, across all participants and times. Try alternatives for an earlier entry if it leaves no way to finish. A search cut short can leave the answer open.

A consistent conversion lets each participant feed the converted readings to the old rule at the right times. The resulting actions will follow one of the old possibilities in the actual situation, so every former guarantee carries over. Conversely, include the job of announcing each local reading as it arrives. Accept just the joint sequences the old instruments could produce in that situation. The old arrangement can do this job. Any new rules that succeed at it supply the required conversion, since their earlier announcements are themselves determined by their local histories. This proves necessity when the family includes that job. For a narrower promise, test the jobs it actually covers.

**When the histories are too numerous**, propose a conversion the participants can actually carry out. Try to find one attainable history on which it violates the old constraints. To build a proof, start with what the converted readings must mean at each stage. For the actual situation, the whole team’s converted readings so far must be a possible beginning of an old record. For example, if two participants formerly heard the same announcement, their conversions must agree on it every time it occurs. Include any facts about remaining reports or the converters’ memory that you need for the next step. Such a statement, shown to hold initially and again after every permitted update, is an invariant. Prove it by taking any allowed next combination of readings and applying each local rule with only its own information. Check that the resulting record still meets the statement, including the old timing and ordering requirements. At the end it must be a possible complete old record for that situation. If you need only one job, try preserving its required result directly. Failure of a particular conversion does not exclude that simpler option.

**Return to the installation.** If the conversion fails, look for a commitment that would have to change in light of later news. What distinction would have to reach which participant before that commitment? Recheck the changed arrangement, including the time and resources for making the conversion. A possible old reading used to select an action cannot attest to what any instrument actually measured.

##### C.32.LCA:4.4.3 - Where will we need to adapt the new readings?

Several receivers rely on the equipment you plan to replace. Even if you can preserve every guarantee with access to all the receivers, which ones do you actually need to reach? Name the receivers you would like to leave untouched. Can you make the whole arrangement work with the new readings going straight to those receivers?

**For the job at hand**, start with each receiver you plan to leave untouched. For each possible reading, enter the action its installed rule prescribes. Include the response to a missing report where relevant. At the other receivers, what can you actually change? If you can only adapt an input, choose what to send and follow it through the installed rule (B.1.5.RS §4.3). If several rules fit the observations, a guarantee requires one repair that works for every combination of rules still possible when you commit to it. Check the decisions together under §4.4, with the information, time and authority available to each participant.

**To keep every working set of old rules** for the family of jobs in §4.4.1, suppose we can fit a local adapter before each receiver we are allowed to change. Each receiver still runs its old rule. At a receiver we leave alone, the new reading uses the old set of input values and passes straight through. At the others we may use any conversion allowed in §4.4.1.

In the table of possible readings, fill each entry for a receiver you leave alone with the new reading itself. Can you fill the remaining columns so that the team always gets a possible old combination for that situation? A filling gives you the adapters. They work even if you do not know which of the successful old rules the team will use. Conversely, consider the old rules that simply passed on each reading for the test job in §4.4.1. The untouched receivers must now pass on their new readings. Success with these rules supplies exactly such a filling. This last argument needs the promise to include those rules on that job.

**How to choose where to intervene.** First make sure a repair exists when you can use every permitted change. Then try leaving a group of the modifiable receivers untouched. Allow all permitted changes elsewhere. If you can prove that no repair works on those terms, every repair must change at least one member of that group.

To narrow the conflict, allow a change at one more receiver in the group. If a repair is still impossible, keep that permission. Otherwise restore the restriction. Try each member in turn. Look for a set of receivers that includes at least one member of each conflict you have found. Try the whole design again with changes allowed only at the selected receivers. Another conflict may emerge. B.5.QD.CF:4.3 shows how to use each failure to reconsider where to intervene. This works while granting permission leaves all former options available.

**Which receivers must we be able to reach?** If even allowing changes everywhere else cannot suffice, a receiver is indispensable. Yet every receiver may be dispensable on its own while the team still needs access to some of them together. For a finite set of receivers try all selections that meet the conflicts found so far, adding conflicts from unsuccessful trials. Requiring a change somewhere in a group we proved impossible to leave untouched can never exclude a repair. Each new conflict rules out at least the failed selection. To compare costs include what each working combination takes to install and keep usable.

Look at how the outputs are used. Can the receivers operate together as long as their settings agree or differ as required, or does someone need the very setting each would have produced on this occasion? Other jobs can require a different relation among the outputs. For exact reproduction match each possible new combination to the old outputs required on that same occasion. If the same new local reading would require two different outputs there, no conversion of that reading alone suffices. If the old rule stays in place, look among the inputs the converter can supply for one that gives the required output. Several old readings can give that same output. If the job requires only a relation between outputs, such as agreement, try to obtain that relation directly (§5.8).

**Return to the installation.** Arrange access for a combination you have shown will work. Verify the timing, authority and resources for fitting and using the adapters. Keep the reason each group of restrictions prevented a repair. If the only change is losing access to a receiver, those conflicts still constrain the choice among the remaining repairs. If a new option lets you change the signals at their source, which arguments for adapting inputs at the receivers still hold? When a change affects what others can observe, rebuild the table or follow the resulting histories (§4.4.2 and C.43:4.3).

#### C.32.LCA:4.5 - Compare architectural alternatives

Retain alternatives that change the mechanism, not just the labels. The following are recurring choices, not an exhaustive classification.

**Could we keep the controller and change what we ask it to do?** A command or reference governor adjusts the target given to an existing control loop. Establish where the loop can already be relied on. To design the adjustment, work back through the controller’s response from the limits on the actuator and the process. For each state still possible, which targets would give an allowed command and keep the process within limits until the next opportunity to act? Include commands already on their way. Keep the targets that work throughout those possibilities (§4.4). For continued use retain a target only if on every possible return we can choose again on the information then available and continue to meet the constraints (§4.8). Try the requested target if it qualifies. If adjustment is allowed, try the closest qualifying target under the agreed measure if there is one. Check separately how far the resulting motion advances the job and whether it can arrive in time. If a target misses that deadline, try another permissible adjustment. If none works, reconsider the information, the controller or the plan.

| Alternative | When it can answer the question | Cost or limit to examine |
| --- | --- | --- |
| One controller or one timely decision point | The needed information and action rights are available together, and the computation or decision fits the useful window. | Information collection, scarce attention, computation and response delay can become limiting. |
| An already qualified loop with a command or reference governor | The loop's response is adequate, but requested commands can violate its qualified conditions. | The governor can delay or alter the requested outcome; it needs an applicable model and admissible initial situation. |
| Layered planning and correction | Different decisions need different horizons, representations or response times, and an interface can preserve their dependence. | Model mismatch, stale information, repeated computation, interface constraints and delay must be included. |
| Local decisions with coordination of shared conditions | Participants can act independently within allocations or agreements, while specified interactions need reconciliation. | Negotiation, conflicting commands, duplicated reservations and unavailable authority can defeat apparent autonomy. |
| Change the work or the physical arrangement | Removing a dependency, changing a capability or changing the demanded result costs less than coordinating the existing arrangement. | Transition cost, lost flexibility, changed commitments and consequences for other users remain part of the comparison. |

Use **C.32** to develop the candidate palette when several structures change together. For an identified conflict across scopes, **C.32.MLAO** helps generate alternatives that reduce it while exposing the burden moved elsewhere. Bring those candidates back to the information, timing and joint-condition construction here.

For a planner supplying targets and a regulator tracking them, assess prediction error where it affects the target and tracking accuracy where it affects the resulting motion. Other functions may call for semantic understanding, search quality or adaptability. Compare the required characteristics under the resource conditions. A rule such as “strategy is slow” is a possible arrangement, not a substitute for that comparison.

#### C.32.LCA:4.6 - Construct the exchange that makes the parts work together

For each consequential connection, explain what the sender supplies, how the receiver interprets it, which action it can change, and which limitation or result returns. Specify the semantics before choosing a message format or transport.

A target value, a trajectory segment and an instruction to achieve an outcome impose different work on the receiver. A target may be held until replaced; a segment can specify its evolution; an outcome request can leave the means open. Determine which interpretation the receiver can realize and which uncertainty remains with the sender. In a technical realization, hold, reset, interpolation and delay rules can change the closed-loop dynamics.

Keep the following meanings distinct when the receiving action depends on them:

- an observation or estimate of what is the case;
- a prediction of what could or is expected to happen under stated inputs;
- a decision selecting a continuation;
- a command or request addressed to a participant;
- an accepted commitment to supply a result under conditions;
- a report of the action or result that occurred.

A decision does not necessarily authorize its recipient, and a request does not establish acceptance. An organization may require an explicit commitment; a technical protocol may instead have a specified execution rule. Construct the connection that governs the case.

**Who is relying on the proposal already?** Trace the first estimate or request to any action it can start, including a reservation, a refusal of other work or a promise passed on. Follow each of those changes in turn. Compare the time gained with the cost of undoing them and the opportunities that could be lost for good. Return those consequences to [the choice of plan](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality).

When the proposal changes, start with the first decision that would differ. What has already taken effect? What remains binding? For each dependent choice, find who can still revise it and when the revision must reach them. Use the commitments made and resources held to find those affected, including parties who never received the original message. From the instructions each participant can have in time and the rules for using them, work out which actions they allow or require. If more than one response remains possible, check whether the plan works across them. Where it matters which instruction someone understood or acted on, use available records or seek confirmation in time. If reliance remains uncertain, find a continuation that works either way or leave the affected result open. Recalculate with the actions and releases that can actually take effect.

Connect the proposed exchange to effective action. Identify who can request the result, who can commit the affected means, who can perform the work, and who can accept or return its result. For the needed contribution, state the supplied result, usable inputs, scope, time window, acceptance conditions and response to refusal or failure. A participant's right to choose an action and another participant's commitment to carry it out are distinct conditions; either can be missing.

**How much can we allow in advance?** A fresh decision from elsewhere would come too late. Which commands can a local controller issue, or which choices can a team make, under one standing limit? The answer depends on whether **any** choice left open must work or a rule will select one.

For a single decision with a finite set of situations and actions, group situations by what the local participant can tell in time. For each group list the actions open to them before this restriction, including inaction if available. Which particular actions must stay open on each list? If a promised action is already missing, no further restriction can restore it. For a promise to offer results by any suitable means, first compare ways of securing each result under §4.4. Here we test limits on actions. Mark the actions that secure the result throughout the group (§4.3). For each rejection establish a possible failure. Keep unresolved entries distinct. Use complete lists and suppose the restriction changes only what may be chosen.

* **Leave the choice free.** Take the lists that must share one limit. If you can exclude actions individually, exclude from all these lists any action that can fail on even one of them. If every list retains a choice and all remaining entries are marked, any remaining choice works. If a list empties or loses a required action, no common restriction of this kind works. Restoring an excluded action would also allow it where it could fail.
* **Find what the limit must distinguish.** To restore a lost marked action, separate its list from **all** lists where that action could fail. What condition could the instruction use that the participant can check in time? Try other lost actions and check the resulting groups. If every action on the original list could fail, changing permission alone cannot help.
* **Only a common ceiling can be set?** Suppose each entry has a known amount and the ceiling admits exactly those at or below it. If a list has only actions that can fail, no ceiling works. Once every list has a marked action, find the least amount needed for a marked action on each list. List those minima together with the amounts of all actions that must remain open. Set the ceiling at the largest number on this combined list. Any lower ceiling loses a required action or leaves at least one list without a proven option. Does this ceiling admit only marked actions? Then it works. If it admits a possible failure, every higher ceiling admits it too. With every entry settled, this gives either the least workable ceiling or a reason none works. If an action at a lower amount is still in doubt, establishing that it works could lower a minimum. Resolve the entries that could change the decision.
* **Rely on a selection rule.** If success is promised only for actions chosen by an agreed rule, a broader limit can work. Does that rule select a marked action on every list? Can the participant recognise and apply it in time? Does the limit still admit every action the terms require? What secures that selection? Changing the rule can invalidate the guarantee while leaving the permission intact.

If deciding locally changes what gets requested, provided or observed, rebuild the lists under each proposal. Check simultaneous decisions together (§4.4). In an organization establish [who can confer the authority and when it takes effect](../05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per44---declare-the-strong-granted-permission-relation).

Use **C.32.MWA.PP:4.7–4.9** to construct and compare the joint workload, commitments and transition. Reuse existing effective arrangements whose scope and conditions fit. When a new permission, reservation or agreement is needed, use the applicable rules and the proposed allocation to find who can grant access, reserve the means or make the agreement. Allow time for each necessary act, including any joint approval. Keep the candidate conditional until that act and its conditions are established. A design specification explains the intended relation; the actual authorization, acceptance or provision supplies a different fact. Return those effective conditions, or their unresolved remainder, to the timing analysis and continuation choice.

#### C.32.LCA:4.7 - Derive timing from the action window

**Will faster decisions help?** [When can the action still have its effect](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4347---recover-specialized-theories-without-flattening-their-differences)? Work back through execution, decision, communication and detection. Include waits for a processor, participant, permission or resource. If even an immediate decision would come too late, change another contribution.

Suppose an effect at the deadline still counts. For a serial path with applicable upper duration bounds, a sufficient timing condition is

$$
t_{\mathrm{change}}+
L_{\mathrm{detect}}+
L_{\mathrm{deliver}}+
L_{\mathrm{decide}}+
L_{\mathrm{execute}}
\leq t_{\mathrm{needed}}.
$$

If the effect must come **before** that time, a sum strictly below the deadline suffices. At equality, could any one course of events take that long? If so, it misses the strict deadline. A bound that can only be approached from below can still give a guarantee ([time between checks](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4445---establish-what-controls-the-timing)). There need be no latest instant to intervene.

Each bound must cover its whole contribution under the compared conditions. Periodic observation contributes the worst wait until the next observation as well as the observation work. A computation bound must include the resource arrangement under which it can be achieved. A decision bound must include the availability of a participant with the required authority.

This sum applies to the stated serial path. For work that overlaps or returns to the same resource, follow the actual occupations. Reconcile different names for the same participant, device or capacity before assigning intervals. Locate each release separately. Which means stay occupied after the operator is free to begin other work (§5.4)?

**When can you release a resource still in use?** Work back from when it has to be ready for the new job. Allow time to reach a stopping point, preserve the unfinished work, transfer the resource and prepare it for use. Check when the interrupted job can resume and what it can still deliver ([OPS.8.2:4.2](../../dpfs/management-dpf-suite/ops/38-ops-8-2---use-protective-capacity-while-keeping-it-available.md#ops8242---choose-a-unit-that-can-yield-the-required-resources)–4.5).

**Which part of the work needs to wait?** For each input and permission, find the first operation that depends on it. Is it needed to begin, to continue past a particular point or to release the result? At a join that needs all the outputs, allow time for the joining operation itself after the last of those outputs becomes available. Earlier work can proceed if the participants are free to do it and can still complete the job. [OPS.10.2:4.2](../../dpfs/management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10242---construct-precedence-occupation-and-calendar-conditions) shows how the answer changes the schedule.

Place the operations in intervals when the participants and means they need are available together. Preserve any uninterrupted duration, overlap, synchronization and recurring demand the work depends on. Use **C.32.MWA.PP:4.7** to check the combined workload and commitments.

A failed placement rejects that schedule; it does not prove that a different order or allocation is impossible. A necessary bound can establish a stronger rejection: required occupation exceeding the available qualified capacity in the same window cannot be repaired by rescheduling within that window.

When all the work requires the same exclusive resource, all operations are ready together, and they run in any order with no gaps or extra costs, their durations add to the shortest possible completion time. Exclusivity gives the lower bound. Placing the operations one after another attains it with continuous availability. What would a second qualified participant or a change to the work release (§5.4)?

Retain a timing summary only when the receiving answer follows from what it keeps. Total free time can conceal incompatible windows; an average rate can conceal a late individual response. Derive the response time or useful bound from the retained dependencies, availability and occupation conditions. If two allowed arrangements share the proposed summary but give different answers, retain the distinguishing condition, derive a bound that covers both, or restrict the claim.

An incomplete search that finds no such pair leaves its sufficiency open. The timing-summary test specializes the information question in :4.3 to the time and capacity needed by the control decision. An average duration does not establish a worst-case deadline.

Identify the end event the recipient relies on. Completion of an intervention and receipt of its confirmation may have different deadlines. If the receiving decision needs confirmation, establish how completion is detected and when the signal or report reaches the controller, team or individual responsible for acting on it. Where a particular person must acknowledge it, establish that acknowledgement. If only the physical completion has a deadline, later evidence can establish that the intervention met it.

Choose an observation or decision rhythm from how rapidly a consequential difference can develop and how long a useful response takes. Periodic checking, event-triggered messages and prediction of an approaching limit are alternatives. An event trigger needs an obtainable detector and a response route; otherwise “notify on exception” supplies no timing result.

For each layer, distinguish how far ahead a plan reaches from how often the layer revises it. Measure the age of the observation at use and the time from the triggering event to the required effect. These can differ even when the observation is used at once. [Derive the delay from the actual sequence of opportunities](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4345---connect-choice-to-an-effect-that-can-occur-in-time). Changing one interval can change model error, computation, communication load or available responses. Recompute the affected dependence before choosing a faster update (§5.4).

Before the next update, specify what the current action may do and why that continuation remains acceptable. If a premise can fail sooner than a response can arrive, obtain a local protective action, shorten the exposure, change the observation or reduce the promised operating region. Detection protects the process only if a response can still take effect in time.

#### C.32.LCA:4.8 - Establish joint conditions and a usable continuation

For each relied-on component or participant result, state its inputs, operating conditions, output and limits. Then check the connection in both directions: does the supplier's result satisfy what the receiver needs, and can the rest of the arrangement keep supplying the conditions on which that result depends?

Find a way to start. For each contribution, trace what the others would already have to supply. Suppose no one is ready and every way to begin requires someone else in the group to finish first. Try providing one input in advance, allocating a shared resource initially to one participant or arranging a joint start if the operations permit it. Check what supplies that first input or authorises the allocation, then follow the start through all the other demands (§5.4). If none works, reconsider the arrangement.

Next follow a consequential action or change through the whole. For each resource and commitment the next operation relies on, work out what the action consumes, releases or changes. Recompute affected estimates. Check whether existing permissions still apply and who could renew them if necessary. For a promise about recurring work, check the next job from every situation in which the preceding job can leave the shared means. Where the next performer cannot tell those situations apart, check one response rule across them (§4.4.2). A rule or bound can establish continued feasibility if the work can start under its stated conditions and every permitted transition leaves the next job with what it needs. A record of one execution can settle what happened on that occasion.

For a modeled controller interconnection, derive or obtain the joint dynamics rather than combining separate stability labels. Include reference changes, state estimation, hold rules, actuator limits and computational delay. A technical result can establish an admissible region, an error bound, recursive feasibility, stability or goal attainment; retain the property established. These results are not interchangeable.

An invariant error bound can justify a margin in a planner constraint while leaving the question of reaching its goal unresolved. A continuous inequality proved only in a region applies until the first exit unless remaining in that region is established separately. Under mode switching, one invariant set respected by every allowed transition is a sufficient condition for remaining in it from an initial state in it. Different invariant sets for individual modes do not establish safe transitions between them.

**Can the team rely on a promise?** In an organization, identify who undertook to supply the result and who would actually perform the work. Can the performer do the work with the means available and within their authority (§4.6)? What other commitments could this work jeopardize? A promise can still stand when the means to keep it have been lost.

**Now take the performer's place.** What will you know when you have to decide? Try an action you could take then. Could you have exactly that information and yet lack permission to act, miss a deadline or prevent the team from delivering? If so, try another action or find out what would let you tell the cases apart in time. A standing rule may let you decide as soon as you recognize the case. If someone else must grant permission, work back through their decision and the time to learn its outcome (§4.7). For separate decisions, test everyone's rules together against the promised result (§4.4).

Establish how the team will handle a missing input, a refusal, a changed priority or a missed opportunity. To guarantee a deadline, justify the bounds on duration and the availability of the performers and means. Otherwise say when the plan can work and what remains uncertain.

Choose the fallback for the protected result. Rely on the previous qualification only while its assumptions hold. Otherwise establish what holding the command would do now. Can the recipient of an escalation still decide in time? Does the substitute have the competence, access and capacity to take over? Compare what each continuation would achieve.

If the joint conditions cannot be established, return the unresolved or conflicting dependence. It may justify a different interface, smaller demand, different allocation, additional observation or a revised goal. Keep independently usable component results.

#### C.32.LCA:4.9 - Qualify learned contributions by their function

Learning is one way to obtain a contribution to the arrangement. Identify which contribution it supplies. A learned state estimate, forecast, action policy, representation or optimization surrogate has different inputs, outputs and failure consequences.

For a predictor, qualify the output, horizon, available observations, future-action assumptions and error relevant to the receiving decision. For a policy, qualify the actions it can select, the states and instructions it can receive, and the constraints of the actual subject. Agreement with recorded demonstrations and a useful closed-loop result are different tests.

Keep training, inference and online adaptation separate. A policy trained slowly can execute rapidly. An online update can change the policy while its input and output formats remain unchanged. Determine whether the relied-on error, timing or constraint result continues to apply to the updated component.

Compare the learned contribution with the alternatives for the same use (§4.10). Include a qualified conventional controller where available. Include data acquisition, training or calibration, inference resources, monitoring and recovery in the whole cost. Prefer the learned option when its supported capability changes the result enough to justify those burdens, not because the architecture contains a neural network.

If a separate filter or supervisor modifies a learned command, qualify the resulting combination. The modified command can preserve one constraint while changing a tracking or progress result. A human fallback also needs detection, sufficient time, usable information and authority.

The output of this operation is a qualified component use or a named missing result. It is not a general method for training every controller. When the application needs a bound that the learned supplier has not established, compare a narrower operating region, an applicable protective construction, a different supplier or a weaker warranted claim. Do not silently replace the missing bound with average benchmark performance.

#### C.32.LCA:4.10 - Compare the whole arrangements and the work of changing them

Compare candidates for the same required outcome, external demand and disturbances over comparable horizons. Hold baseline resources and information conditions comparable. Where a candidate changes sensing, provision, authority or timing, include the work of obtaining that change and the conditions under which it can operate.

Separate an unavailable candidate from a costly feasible one, and both from a candidate whose consequential premise remains unknown. Compare the coordinates that can change the decision: useful result, delay, constraint exposure, effort, computation, scarce capacity, participant burden, flexibility and recovery. A mathematical optimum remains relative to its model and objective; a project choice also has to respect its obligations.

Include the transition. A new controller needs initialization and an admissible switch. A new organizational allocation needs effective authority, informed participants and preserved obligations. Existing work and performed history do not disappear when the new arrangement is selected.

**C.11** supplies a reasoned local choice among the explained alternatives. The right to commit resources or direct action remains separately established under the permission and agreement relations. Use **C.11.DUA** when the value of another observation, calculation or trial is itself unresolved.

Derive the conditions for the proposal and justify its assumptions for the intended use. For effectiveness there, use adequate evidence covering that use. A demonstration alone cannot establish actual operation. Assess any operating record it contains on its own grounds. A sufficient existing result can settle the question.

Return the chosen alternative, accepted trade-off and conditions of use to the receiving engineering or organizational decision. If only a candidate comparison was requested, it can finish here without authorizing implementation.

#### C.32.LCA:4.11 - Make the result usable and revise the affected dependence

Explain the result in the ordinary form needed by its users. It must make recoverable:

- the intended outcome and protected conditions;
- the participants, decisions and available interventions;
- the information, exchange and timing that connect them;
- the jointly feasible conditions, continuation and exception response;
- the alternative, accepted cost and grounds of the choice when a choice was requested and made;
- the changed observation or condition that requires a different decision.

These are content requirements, not a mandatory record or a demand to model every relationship in the enterprise.

On new evidence, trace which estimates, explanations or commitments rely on the earlier information. Check whether their grounds still hold, even when you would take the same action. If the evidence supports them, a change may be unnecessary. A fresh observation may only require a new state estimate. A different response can challenge the dynamics or capability. A blocked authorization can require a different allocation or commitment. A changed use can require a revised goal. Alter the architecture when the needed continuation cannot be obtained adequately within the existing arrangement.

Carry the change through its direct consumers. A new estimate can change the admissible command; that command can change arrival time; the changed arrival can defeat an organizational promise. Preserve unaffected results, and requalify the connections that changed.

### C.32.LCA:5 - Archetypal Grounding

#### C.32.LCA:5.1 - Retain a qualified loop and change how it receives targets

**Example of deciding what the planner can ask of a tracker.** For one axis of a robot, suppose the sampled position $x_k$ and the applied displacement $u_k$ obey the following simplified model in normalized units.

$$
x_{k+1}=x_k+u_k,\qquad
u_k=\tfrac12(r_k-x_k).
$$

The actuator condition is $|u_k|\leq0.06$, and the state must remain in $[-1,1]$. The state is available without delay or error in this first case. The controller computation fits each update. These are premises of the example, not claims about a physical device.

For a fixed target, the error contracts by one half per update. Nevertheless, if $x_0=0.5$ and a planner immediately applies $r_0=0.7$, the commanded input is $0.1$, outside the actuator limit. The separate tracking result did not qualify that reference change.

One alternative is to redesign the controller and planner together. To keep the controller, work back from the actuator limit $0.06$ through the gain of one half. The applied target must lie within $0.12$ of the measured position. Choose the admissible target closest to the desired goal $g_k\in[-1,1]$.

$$
r_k=x_k+\operatorname{clip}(g_k-x_k,-0.12,0.12).
$$

Here $\operatorname{clip}(a,l,h)=\min(\max(a,l),h)$. Substitution gives
$$
u_k=\tfrac12\operatorname{clip}(g_k-x_k,-0.12,0.12).
$$
Thus the actuator condition holds. The next state lies between $x_k$ and $g_k$, so an initial state in $[-1,1]$ stays there. This establishes the stated discrete constraints for this model. It does not establish intersample physical safety or a prescribed arrival time.

For the constant goal $0.7$, the first three applied targets are $0.62,0.68,0.7$. The corresponding inputs are $0.06,0.06,0.04$, and the resulting states are $0.56,0.62,0.66$. The planner can predict this progress from the starting state, the two rules and the model of motion. If it relies on the tracker to report progress, specify what the tracker returns and when.

Could the tracker make the same adjustment itself? With the same state, goal and timing, limiting the computed displacement $0.5(g_k-x_k)$ to $[-0.06,0.06]$ before issuing the command gives exactly the input above. The two computations produce the same sampled motion. A separate governor lets a designer keep an existing tracker unchanged. Combining the operations in the tracker can save an exchange if the tracker can use the goal directly. The equivalence depends on what each operation knows and when it acts.

Now request $x_2\geq0.68$ from $x_0=0.5$. Under the actuator bound, even an arbitrary control law can increase the state by at most $2(0.06)=0.12$, giving $x_2\leq0.62$. That requirement is impossible under the stated model and limit. The next choice concerns the deadline, attained position or available actuation; faster planning alone cannot obtain it. The participant authorized to change the demanded result must receive this bound.

Change the governor's observation condition instead. Suppose the governor receives only $\hat x_k$, with a qualified current bound $|x_k-\hat x_k|\leq0.02$, while the local tracker retains the original state-based feedback law. Limiting $|r_k-\hat x_k|$ to $0.12$ would allow $|r_k-x_k|=0.14$ and input $0.07$. A sufficient repair is to limit $|r_k-\hat x_k|\leq0.10$ and require $r_k\in[-1,1]$. Then $|r_k-x_k|\leq0.12$, while the original convex update preserves the state interval.

Can the governor always issue such a target? The actual position is in both intervals, though the governor may not know it. To pick a target using only the estimate, bring $\hat x_k$ to the nearest point of $[-1,1]$ if it lies outside. This moves it by at most $0.02$, within the $0.10$ allowance. For the target closest to the goal, clip the goal to the intersection of $[-1,1]$ and $[\hat x_k-0.10,\hat x_k+0.10]$.

The error bound must describe the current state. A bound for a stale measurement cannot be reused without accounting for intervening motion. If the tracker also loses its state measurement, its response equation and the convexity argument need reconsideration. Replacing it with a learned policy likewise reopens the calculation: the old response equation no longer supplies its proof.

A choice between the governor and joint redesign also needs the response, cost and changeover conditions of the redesigned arrangement.

#### C.32.LCA:5.2 - Obtain a timely organizational decision

**Example of deciding where authority and information are needed to meet a deadline.** An exhibition panel must be installed by 16:00. Under a constructed operating arrangement, the following bounds are available:

| Contribution | Upper duration and its conditions |
| --- | --- |
| Detect a material content change | 20 minutes, including the wait for the scheduled check and the checking work |
| Dispatch and deliver the complete change to the editor | 5 minutes through an available channel |
| Decide and send the approved file | 10 minutes, including waiting; the editor is available and the change is within the editor's authority |
| Receive the approved file, print and install | 25 minutes from dispatch, including transfer and all waits. The channel, material, access and installer are available. |

These contributions are serial. For a change at 15:00, the full bounds put detection by 15:20, receipt by 15:25, approval and dispatch for installation by 15:35, and physical installation by 16:00. A later change can still succeed when some operations finish earlier. The hour-long bound alone leaves that case open.

The useful state includes the current content, its approval status, the required materials and the availability of the people and means. “The file was sent” does not distinguish an approved file from an unapproved proposal, or a delivered message from one awaiting a decision.

Compare three changes to the arrangement.

1. **Shorten detection to five minutes.** If every other premise remains true, the bound becomes 45 minutes. This helps changes that occur by 15:15. It adds observation effort and does not repair a missing decision right.
2. **Authorize a defined local exception in advance.** If the change requires spending beyond the editor’s authority, the ten-minute decision bound loses its basis. Which purchases could still be made under the proposed limit? If one could use up the reserve needed for another panel, can the editor tell which funds are committed? Try the smallest spending ceiling that leaves a timely purchase protecting both panels for each change the editor can distinguish (§4.6). Does it also admit that competing purchase? The bound needs effective authority, available funds and a competent decision maker.
3. **Retain central authority and change the commitment or work.** Obtain an available central decision window, agree to freeze content earlier, use an already accepted substitute panel, or omit the affected panel where the receiving commitment permits it. Compare the changed result, delay and cost; these are not equivalent ways to meet the unchanged promise.

**Which event has to occur in time?** Consider the editor's authority in the second alternative. Suppose it covers extra expenditure on changes the editor receives by 15:30. A change received at 15:25 qualifies even if the editor sends the approved file at 15:35. Now suppose instead that the authority covers expenditure approved by 15:30 and the editor approves it on sending the file. To allow the full ten minutes, the editor needs the change by 15:20. With the same detection and delivery bounds, that moves the latest change covered by these bounds from 15:00 to 14:55. A particular change received at 15:25 could still qualify if the editor can approve and send the file in five minutes.

A forecast of a likely change can allow reversible preparation before approval. Establish which materials or capacity may be reserved, what another job loses, and how the reservation is released if the forecast changes. Printing an unapproved final panel is a different action with different consequences.

The installer checks the panel in place and reports completion or a problem to the coordinator. The table bounds physical installation. If the venue also needs confirmation by 16:00, include time for this check and report or establish that the approved release already covers them. If the report is missing, examine any other evidence of installation. Receipt of a confirmation is a separate result when the venue has commissioned it. One person may perform several contributions when the demands still fit. Their number does not determine a management hierarchy.

The timing implication is mathematical under its premises. Check any grant of authority against the act that made it effective and the event it covers. For a claim about actual work, use evidence of who acted, with what means and how long it took. A guarantee needs grounds for the bounds throughout the promised range (§§4.6–4.8). In actual use, distinguish a committed service bound, an empirical estimate and a planning assumption.

The same hour-long bound can cover another panel presented on its own if the path from the content change to physical installation includes all its work and waiting, with the same upper bounds, authority and available capacity. An added wait for material to set can break the bound even if the four operations take the same time. A promise to confirm completion needs a bound through confirmation. To promise two installations with overlapping windows, account for the shared editor and printer across both. One approval can serve both panels only when it covers both and arrives in time for each. Place the shared work and the remaining work on the joint schedule.

**Example of testing a proposed division of decisions.** Replace the last stage for one panel. Dispatch early enough for two authorized shops to receive the file and decide by 15:35. Exactly one must accept by then and install the panel by 16:00. A ready shop can print and install within 25 minutes of acceptance. An unavailable shop cannot meet the 16:00 deadline. At least one will be ready. Either may be the only one ready, or both may be ready. They decide simultaneously, each knowing only its own readiness.

If the only aim were a single acceptance, the first shop could always accept and the second always decline. To guarantee installation as well, each shop has to accept when it alone is ready. When both are ready, each sees exactly what it would see if it alone were ready. Both would accept. No pair of rules based only on these separate observations can ensure that exactly one shop accepts and can deliver on time. An authorized coordinator who learns both shops’ readiness and can assign the work in time could choose one ready shop.

Try giving the first shop priority. It accepts if ready, declines otherwise and sends its binding decision to the second. The second accepts if and only if it receives an explicit refusal in time. In that case the second must be ready because at least one shop is ready. This works if readiness holds and the second can act on the message by 15:35. Silence could conceal an acceptance. If delivery to both shops and this exchange through the second decision take up to five minutes after dispatch, allow 65 minutes in all. The latest content change covered by the new bound moves from 15:00 to 14:55.

To secure the deadline the shops need to coordinate their choices. In this arrangement the first shop’s binding decision gives the second shop all the extra information it needs. Compare the cost and timing of that exchange with sending both reports to a coordinator and waiting for an assignment.

#### C.32.LCA:5.3 - The smaller sufficient result

A machine already has an applicable controller, command range, state estimate, timing qualification and recovery procedure. The proposed change only redraws their representation for a maintenance team. Use C.30.LCA to make the obtaining relations and limits recoverable. Do not repeat architecture synthesis unless that reading exposes a consequential missing or changed relation.

Similarly, a team can retain an adequate allocation when a new report does not change any action, deadline or protected condition. More communication is not a required improvement.

#### C.32.LCA:5.4 - Which deadline belongs to which decision?

“Make the system faster” leaves the decision unresolved. “Reach the receiving position within two updates without exceeding the actuator limit” identifies a result and a constraint. “Have the approved panel installed by 16:00 without spending an unauthorized budget” identifies a different result and different conditions. To check the position requirement, follow the motion to the receiving position. For the panel, follow the budget authority and actual installation through to acceptance if that too is required.

**A pumping station.** Changing one pump’s speed can affect its discharge pressure and the station’s total delivery. Which of these can its regulator secure alone, and which depends on when another pump starts? Suppose each of two controllers may request 8 kW from a 10 kW supply. If they may request power independently and at the same time, both can ask for 8 kW even if both know the limit. Their requests then total 16 kW. Trace each request to what actually limits the draw. If either pump may take 8 kW without waiting for permission, check what keeps the other at or below 2 kW then. Both cannot have that freedom at once. If the job allows them to wait, try granting the larger share to one at a time and check both deadlines. Suppose neither may start until the other confirms it has released the supply, and neither can do that before running. Neither can start. Try a prior grant to one pump and check how long the other can wait (§§4.4, 4.8).

A station planner that revises its target every five minutes for the next hour has a five-minute update period and a one-hour planning horizon. For the pump regulator, measure the age of the pressure reading when the command is applied. For the station response deadline, identify the triggering event and the required physical response. [C.43 §5.7](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4357---what-does-the-station-control) works through a pressure crossing and drive deceleration with specified sampling and command-update intervals. Even though the regulator and planner use different periods, shortening the planning period cannot by itself move a command slot. When can a change to the target still affect the command (§4.7)?

**Which resource is occupied?** A machine may continue a cycle after its operator is free. Reserve the machine for the whole cycle and the operator for the time they attend it. Conversely, two otherwise parallel branches each require ten minutes from the same editor before their outputs can be used together. Both editing jobs become ready at once. With a single continuously available editor and no other required work, they take twenty minutes. A deadline fifteen minutes later is impossible, although either branch alone fits. A second qualified and authorized editor, a changed operation or a later deadline changes a different premise of the calculation (§4.7).

#### C.32.LCA:5.5 - Can the planner choose any suitable shift?

**Which distinctions can share a signal?** Suppose one team needs to tell source readings A and B apart, another B and C, and a third C and A. Each distinction alone fits one yes-or-no question. With two possible replies the first two distinctions force A and C to get the same answer. The third rules that out. Each pair of readings needs separating, so three different replies are necessary and sufficient. Compare the [single operator with three lines](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4358---which-production-decision-needs-a-better-report). Could the source learn which team will use the reply before choosing the signal (§4.4)?

**Example of choosing the signal.** [At a change of target](../../dpfs/engineering-dpf-suite/cad/12-cad-2---construct-the-planning-and-feedback-interface.md#cad243---add-the-clock-held-values-and-reset-events) let a row be the possible error `e` immediately before the change and a column the target shift `d`. Both range over `[−E,E]` with `E > 0`. Hold the state fixed during the jump. For the reset alone, mark `|e − d| ≤ E` because the new error is `e − d`.

* **One response.** Both extremes of error are possible. Only zero shift works for both. It works throughout.
* **Prior agreement.** For nonnegative errors all nonnegative shifts work. Error `E` excludes negative shifts, and shift `E` excludes negative errors. Reverse signs for another maximal rectangle. If both quantities take only the two extremes and zero, these two agreements cover every mark. A single rectangle containing both extreme matches would allow opposite extremes too. For advance agreement the tracker must be able to keep the error on the agreed side of zero. Otherwise the planner must allow for either sign or get a timely signal.
* **Full choice.** Suppose the tracker observes the error and the planner relies on its report alone. Reporting only whether `e ≥ 0` loses negative options at zero. The list for `e` is `[e − E,e + E]` clipped to the shift range. The three discrete values require and admit three reports because the lists differ. For continuous errors and shifts consider the marked pairs `(e,e − E)` with `0 ≤ e ≤ E`. No two can share a rectangle. The larger error fails with the smaller shift. So no finite collection of agreements covers all marks and no finite set of reports recovers every list.

Return to §4.4. Is it sufficient to move to one feasible target? If the planner must retain a choice of targets, what can the tracker agree to guarantee before anyone knows the error? Which shift could undo that guarantee at the next update?

#### C.32.LCA:5.6 - Which connections can the technicians guarantee?

**Example of a loss that neither local checks nor a central check reveal.** Two technicians set the ends of a connection. Each chooses 0 or 1. A straight connection needs matching settings, a crossed one needs different settings. Each technician sees just the bit at their end. The first bit in a pair is what the first technician sees.

| Connection | Possible old pairs | Possible new pairs |
| --- | --- | --- |
| Straight | 00, 11 | 00, 01, 10 |
| Crossed | 01, 10 | 11 |

Previously each technician could copy the local bit. With either system someone seeing both bits could tell which connection was in place. Each technician alone sometimes knows more now. Seeing 0 establishes a straight connection, whereas neither old bit alone ever settled the question.

Try to keep the settings equal on 00, 01 and 10. From 00 to 01 the first technician sees no change, so the second must choose the same setting for both readings. From 00 to 10 the same argument fixes the first technician's choice. They must therefore match on 11 too. This job is the test job itself.

**Does either arrangement cover everything the other can do?** Try the reverse comparison in this example. Suppose both technicians must choose 1 on a crossed connection, and at least one must choose 0 on a straight one. With the new instruments they can copy their bits. With the old instruments each might see either bit on a crossed connection. Both would have to choose 1 whatever they saw. Each arrangement supports a job the other cannot guarantee.

Return to the job of matching or differing. If the second bit can reach the first technician in time, have the second always choose 0 and the first choose 1 only on 11. The resulting settings 00 and 10 also serve as possible old inputs. This one change restores the guarantee for the whole class. It settles the second technician's setting for this job in advance.

**Example of the cost of leaving a choice open.** Return to the two technicians with the new instruments. One message can go from the second to the first. For the original job, send the second bit. This takes just two possible messages. The failure without communication showed why one would not suffice.

Now let the second technician freely choose either setting after seeing the local bit. The message can follow that choice, in time for the first technician to respond. The sender can now use both the local bit and the chosen setting. What must the message convey? Write the first technician's required response for each of the two bits they might see.

| Second bit | Setting freely chosen at the second end | First must choose on seeing 0 | First must choose on seeing 1 |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

No two rows can share a message. Pick a column in which they differ. On that reading, the first technician would need different settings on identical information. Four messages suffice by sending the row. If the second technician sends the message before making a free choice, even a longer message cannot reveal that later choice.

If the second technician may choose either setting, four possible messages suffice. The second technician must have chosen by the time of sending and the message must reach the first technician in time to set the other end. If the technicians can agree in advance that the second will always use 0, two possible messages reporting just the reading suffice. Section 4.4.1 gives both comparisons.

#### C.32.LCA:5.7 - Can the laboratory commit before the reading?

**Example of a commitment that a complete record hides.** A laboratory must name one of two thresholds before a reading arrives. It must then say correctly whether the sample reaches the named threshold. The sample stays unchanged. Either threshold is acceptable, but the laboratory cannot change its selection after seeing the result. The old meter announces which threshold it will test and later gives the answer. It can select either one. The laboratory names the threshold announced and passes on the result.

A proposed meter will choose a threshold independently of the laboratory's declaration and report only yes or no after the declaration. The laboratory has no other evidence of that selection or of the sample value. Each meter can use either threshold in each range.

| Sample value | Answer for the lower threshold | Answer for the higher threshold | What the new meter may report |
|---|---|---|---|
| Below both | No | No | No |
| Reaches only the lower one | Yes | No | Yes or no |
| Reaches both | Yes | Yes | Yes |

After a yes, the laboratory knows the sample reaches the lower threshold. After a no, it knows the sample falls short of the higher one. So it can always produce a possible old record after the test. Either threshold alone would also be a possible first announcement in every range.

Try committing to the lower threshold first. A no then leaves both the first and second rows possible. They require opposite answers for the lower threshold. Commit to the higher one instead and a yes leaves the second and third rows in conflict. The laboratory has run out of choices. A later reconstruction silently changes which threshold it named earlier.

**What can we change?** Let the meter announce its selection in time, let the laboratory specify which threshold the meter tests, or obtain agreement to name a threshold only when reporting the result. The last change alters the job. For a job that only asks the laboratory to state one true threshold comparison after the reading, the proposed meter already suffices.

When would each answer have been available? Apply §4.4.2 to the declaration as well as to the final report.

#### C.32.LCA:5.8 - Which switches need adapters?

**Example of two repairs that involve different receivers.** Three receivers A, B and C each copy an incoming bit to a switch. In one operating mode all switches must agree. In the other, A and C must agree and B must differ. No receiver sees the mode. Before the replacement, the incoming bits always give a permitted setting. Either permitted combination can arrive in each mode. A replacement reverses the bit sent to B. The only permitted changes are local adapters, one per receiver, each able to map its incoming bit to either value.

Leaving A and B alone fails in both modes, whatever C does. Leaving B and C alone fails for the same reason. If you can reach B, reverse its bit again. If B is sealed, you must change both A and C. Reversing both bits works. All three switches then take the complements of their old settings. In each mode that combination was possible before.

Why just these two behaviours? A and C must produce the same output on the same input. After reversal, equal bits arriving at A and B mean that the mode requires different outputs. Different inputs mean it requires equal outputs. Hence A must give opposite outputs on its two possible inputs. It can copy or reverse. Its choice fixes both other conversions.

When both repairs are available, each receiver can stay as it is in some repair. The two repairs preserve the required agreement and disagreement. A record of which switches agree cannot distinguish the repairs. For the same transmission, compare the bit sent towards A, before any local adapter, with A’s switch setting. A match identifies the repair at B. A mismatch identifies the repair at A and C.

Now suppose we must reproduce the particular bits sent before reversal. Treat the two original triples in each mode as different situations. Each now allows just its original setting. Reversing A and C fails this test. If each switch must now repeat its original bit, the installer needs access to B. When only agreement or disagreement mattered, access to A and C together was another way to do the job (§4.4.3).

### C.32.LCA:6 - Bias-Annotation

The method can overfavor engineered, measurable interactions. Participants can have grounds to contest the goal or decline a request. For example, a person may have interests the model omitted, and a supplier may already be committed elsewhere. Trace who would have to act, wait or give up an alternative. Check the consequences with those affected where possible. Establish what is already promised, what they may decline and whether the arrangement could still work if they did.

A layered picture can overfavor hierarchy. Shared resources, peers, external suppliers and overlapping authority may require coordination without one superior controller. Examine the actual influence and decision rights.

A successful demonstration can overfavor its observed conditions. Keep the operating region, information quality, available support and receiving criterion with the result. Compare the whole arrangement, including work displaced elsewhere.

### C.32.LCA:7 - Conformance Checklist

- [ ] The intended result, protected conditions and authority to revise them are recoverable.
- [ ] The candidate explains observation, decision and intervention dependencies, including the consequential return.
- [ ] The retained information supports the needed prediction or bound at the decision time.
- [ ] The proposed separation preserves shared constraints through a constructed interaction or allocation.
- [ ] For a guarantee when participants choose separately, each can make its own choice from the information available to it in time, and the choices together secure the promised result. If a choice belongs to a participant, check which options that participant still has after the others act. Does the guarantee cover every choice left open or depend on a particular rule for choosing?
- [ ] When earlier choices bind later ones, the proposed rules work without revising a past choice after a later report arrives.
- [ ] Alternatives include retaining an adequate arrangement or changing the dependency itself.
- [ ] The timing calculation includes work, waiting, communication and access to resources through the required effect and, where required, its confirmation. When authority depends on an event, the performer can tell in time whether the action is permitted.
- [ ] Initial conditions and continuation are jointly possible; component claims are not silently promoted to whole guarantees.
- [ ] A learned contribution is qualified for its function and its changed use is followed through the arrangement.
- [ ] Compare on the same demand or distinguish the changed commitment as a separate alternative. Include transition costs and burdens moved elsewhere.
- [ ] The result distinguishes a proposal, a conditional derivation and evidence of actual operation, and names its relevant return condition.

### C.32.LCA:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Why it fails in this use | Repair |
| --- | --- | --- |
| Draw strategy, planning and execution and call the architecture complete | The drawing leaves the connecting information, authority and feasible actions unspecified. | Derive the division from the needed decisions and construct each consequential exchange. |
| Give every local unit the whole resource limit | Simultaneously valid local choices can exceed the shared capacity. | Establish a joint allocation or coordination rule and its timing. |
| Forward every update immediately | Irrelevant changes consume attention; premature preparation can waste or reserve scarce resources. | Identify the receiving action and compare early preparation with waiting. |
| Escalate every exception | A decision can reach someone who lacks the means or the time to act on it. | Bound the response path or construct a qualified local continuation. |
| Call separate controller stability a whole-system guarantee | Reference changes, delay, estimation and interactions can violate the individual premises. | Derive or obtain the joint behavior under the interface. |
| Treat a promise or benchmark average as a hard bound | The required availability, tail behavior or operating condition may be unsupported. | Use the warranted bound, uncertainty or conditional claim and change the reliance accordingly. |
| Improve the local rate while weakening the demanded outcome | The comparison changes the task and manufactures a gain. | Hold the receiving demand fixed or make the changed commitment an explicit alternative. |

### C.32.LCA:9 - Consequences

The reader can change the relation that prevents a result: the available information, allocation of a decision, command semantics, timing, shared capacity or the demanded outcome. An adequate incumbent can survive the comparison.

The method makes the price of separation visible. Layers can reduce immediate computation or authorization demand while adding models, interfaces and coordination. Delegation can remove waiting while adding qualification, communication and exposure. A simpler arrangement can be preferable.

Construction itself has a cost. Stop when the finding or choice has sufficient grounds and any separate obligations have been met. If in doubt, vary an uncertain condition. Could the preferred arrangement, its feasibility or the grounds for relying on it change? Weigh what further work could settle in time against its cost and delay (C.11.DUA).

### C.32.LCA:10 - Architectural Rationale

The arrangement is constructed from joint use because the consequence belongs to the connected system or work. To rely on a local result for the whole, check that the receiver can use it and that the rest of the arrangement can supply the conditions it needs. Keep any independent use of the result (§4.8).

Different time demands justify considering a division, not prescribing one. Compare the computation, waiting or coordination saved by separating decisions with what it takes to keep the necessary connections, including timely measurements, commands, authority and responses. Check that the resulting choices still work together. Limiting the applied target lets a designer keep the qualified controller (§5.1). Faster messaging alone cannot give the editor authority to approve a change (§5.2).

Goal revision belongs in the architecture because feedback can make the selected outcome unattainable or no longer useful. Its authority remains distinct from the ability to compute another plan. This prevents a fast local optimization from silently changing the promise made to another participant.

Model-based guarantees and organizational commitments remain different contributions. Both can constrain a design, but their grounds and failure responses differ. That distinction makes the common method transferable without importing a control theorem into an enterprise through matching labels.

The current arrangement can itself become the subject of a slower development activity. That does not identify every operational goal revision with architecture development: choosing another authorized destination can preserve the arrangement, whereas moving decision rights or changing the available interventions changes it.

### C.32.LCA:11 - SoTA-Echoing

**Which line answers the working question?** For constructing joint control under different information, timing and authority, this pattern selects a synthesis of whole-arrangement comparison, explicit dynamic and temporal connections, and domain-specific qualification. A fixed three-layer template is cheaper to draw but leaves those connections to the reader.

The additional work here is justified when a consequential dependency remains unresolved; :5 shows a changed command interface and an authority-dependent deadline. These are conditional constructions, not measured enterprise benefits. Retain a sufficient incumbent. Reconsider it when the demands on it or the grounds for relying on it change. Stop optional analysis when it can no longer affect the finding, its grounds or the choice (§9).

**Adopt joint design rather than independent layer tuning.** Matni, Ames and Doyle's [2024 treatment, §§2–3 and 4.5](https://arxiv.org/html/2401.15185) supports reasoning from a whole control problem to interacting layers. This changes :4.4 and :4.8: a removed consistency condition becomes an obligation to construct the connection. The source develops a research programme, not a universal optimal layer count. The common method adapts that question beyond its technical constructions; a claimed transfer still needs the receiving dynamics, conditions and evidence. Reopen when the proposed separation has no supported interface or a simpler controller answers the same demand.

**Check what each participant can know when choosing.** [Dave, Venkatesh and Malikopoulos, *On Decentralized Minimax Control with Nested Subsystems*, §II, equations (2)–(3)](https://arxiv.org/pdf/2109.06328) construct each agent’s action from its observations and memory and assess the resulting strategy by a shared worst-case cost. Section 4.4 uses the information restriction to test a proposed division of decisions. The finite test in §4.4 derives from the local choices in MMP.8:4.4 and allows other arrangements for communication. For a comparison by expected loss, [Moeller and Krishnamachari, *Too Late to Coordinate*, §II and Table I](https://anrgusc.github.io/TINA/lcss-letter/paper.pdf) distinguish fresh local measurements, delayed shared information and their combination. Use those alternatives when the cost of waiting matters. Their Gaussian tracking model leaves future observations unaffected by actions. Recompute what the participants will learn when an intervention changes that process (C.43:4.3).

**When must two messages differ?** [Dürr, Rapaport and Theyssier, *Cellular automata and communication complexity*, Fact 1, proof in the first direction of communication](https://theyssier.perso.math.cnrs.fr/data/tcs04.pdf#page=6) use identical rows to group inputs. In §4.4 the question for each possible response is whether it works. Distinguishing all answers recovers the entire list. Count distinguishable messages here. Their encoding, delay and reliability depend on the means of communication.

**A common signal for different decisions.** [Charpenay, Le Treust and Roumy, Definition 4](https://doi.org/10.3390/e26040338) relate a distinction at the sender to different required values with the same information at the receiver. [C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer) uses this for an exact answer. In §4.4 a team may accept either response. With two options, lack of a common one always has witnesses forcing opposite choices. Take the union of these conflicts when the sender has to apply one rule across teams. This settles feasibility under the stated assumptions, leaving cost and performance with unreliable delivery open.

**Compare what the team can guarantee.** [Lehrer, Rosenberg and Shmaya, *Signaling and mediation in games with common interests*, Theorem 3.5 and Example 3.6](https://www.math.tau.ac.il/~lehrer/Papers/signaling%20common.pdf#page=5) compare information structures across games by considering how participants could transform their signals. Their result concerns expected payoffs and coordinated randomization. Section 4.4.1 asks which joint actions can be guaranteed using local rules, given only which readings can occur together. The construction uses the constraint satisfaction formulation in [Krokhin and Opršal, *An Invitation to the Promise Constraint Satisfaction Problem*, §2.1](https://arxiv.org/pdf/2208.13538#page=4). Label each reading with the participant who gets it. For each situation, one relation lists the combinations of readings that can reach the team together. Build these lists for both installations. A conversion must take each combination possible at the new installation to one possible at the old installation in that same situation, with each participant using only their own reading. This is a homomorphism from the new structure to the old one (Definition 2.2). The job guarantees travel the other way. Once the team can make that conversion, it can apply its old rules to the converted readings. The example of two technicians uses the signal combinations in Lehrer and colleagues’ Example 3.6, grouping the four inputs by the agreement they call for. The response rule is the one in the classical version of the CHSH game as described by [Baruah, Teli and Kulkarni, *Nonlocal Teams and Information Structures*, §2.1](https://arxiv.org/pdf/2606.08645#page=3). Only the four possible pairs and the required agreement or disagreement enter the example.

**Locate changes that can be made together.** Gamba, Bogaerts and Guns, [*Efficiently Explaining CSPs with Unsatisfiable Subset Optimization*, Proposition 1](https://arxiv.org/pdf/2303.11712#page=5), relate minimal conflicts to minimal sets of constraints whose removal restores feasibility. In §4.4.3 the optional constraint for one receiver requires it to use every reading as received. It can take several such constraints together to block the conversion. The test with the old rules that report their inputs establishes when the conversion is necessary. Which installations may change and what an adapter can actually do are engineering premises.

**When choices bind later decisions.** [Whitmeyer and Williams, *Comparisons of Sequential Experiments for Additively Separable Problems*, pp. 1–2](https://arxiv.org/pdf/2405.13709#page=2) explain how restricting what matters across periods changes a comparison of information. Their period-by-period result concerns expected payoffs that add across periods. In §4.4.2 the first choice can determine what counts as success later. The construction there extends the preceding finite test by requiring agreement on each participant’s shared past. It compares guarantees over possible histories. A comparison of probabilities or expected returns needs a separate argument.

**What can the sender leave out?** [Charpenay, le Treust and Roumy, *Optimal Zero-Error Coding for Computing under Pairwise Shared Side Information*, Definition III.1](https://arxiv.org/pdf/2211.03649#page=2) connect two inputs when the same information at the receiver could require different outputs. Section 4.4.1 uses the single transmission case with no side information about the recipient at the sender. The conflict test applies once the output rule is fixed. Choosing among several acceptable outputs can change which inputs conflict. The comparison counts distinguishable messages, without a probability model.

**Adapt quantitative architectural co-design within its class.** [Verhoek et al., 2026, §§2, 5 and 7](https://arxiv.org/html/2610.20900v1) make model order, sampling ratio and controller parameters joint design variables for a two-layer LTI construction with compute constraints. Compared with fixed rate heuristics, this supports the whole comparison in :4.7–:4.10. The accepted cost is a demanding optimization and qualification problem. This is a bounded preprint result; general composition and several extensions remain open. Use a simpler qualified design when sufficient, and reopen on a changed plant, observation regime or implementation premise.

**Retain a governor as an alternative.** The [Garone, Di Cairano and Kolmanovsky survey, §§2 and 6](https://merl.com/publications/docs/TR2016-102.pdf) supplies the established alternative of managing commands over a pre-stabilized system. [Castroviejo-Fernandez and colleagues, 2024](https://arxiv.org/html/2401.02054v1), develop a disturbance-observer-based continuation. Their conditions motivate :4.5 and the observation change in :5.1. Adopt the architecture when its qualified loop and admissible-set construction answer the demand; reject treating it as automatic mission achievement. Its price is altered progress and model-dependent qualification. Reopen if those costs or assumptions defeat the receiving use.

**Adapt organizational design and commitment-based coordination.** [Joseph and Sengul's 2025 review](https://journals.sagepub.com/doi/10.1177/01492063241271242) compares organizational-design approaches rather than making decentralization a universal answer. [Guerreiro and Dietz, 2024](https://arxiv.org/pdf/2410.08215), preserve request, promise, declaration, acceptance and exceptional continuations in business-process descriptions. These lines change :4.2, :4.6 and :4.8: the organization must supply decision rights and workable commitments, not merely fast commands. Their use can add negotiation and coordination cost. Reopen when the decisive dependency is an unavailable capability, resource or conflicting interest rather than the proposed information or authority arrangement.

**Use safety analysis for its distinct result.** The [STPA Handbook, Chapters 2–3](https://psas.scripts.mit.edu/home/get_file.php?name=STPA_handbook.pdf), is an established approach to unsafe control actions and inadequate process models. Adapt its attention to timing, missing feedback and conflicting control in :4.3, :4.7 and :4.8. It is an alternative to checking only nominal performance when harmful loss is possible; it does not replace performance synthesis or prove absence of loss. Reopen the relevant safety analysis when a control action, model, responsibility or operating condition changes.

**Learned execution does not settle architecture qualification.** Figure's [Helix 02 description](https://www.figure.ai/news/helix-02) gives a comparator: semantic reasoning, 200 Hz joint targets and 1 kHz whole-body execution with a learned lower component. It supports considering different functional and timing demands, not the superiority of that allocation in every system. Use the distinction in :4.9. Keep a qualified programmed component in the comparison when available. Reopen on a changed policy, observation distribution, latency or relied-on constraint. The vendor demonstration supplies no general enterprise or closed-loop safety theorem.

### C.32.LCA:12 - Relations

- **C.30.LCA** recovers the obtaining or proposed control structure represented in a view and its claim limits. This method consumes that account and returns constructed alternatives whose descriptions can be examined there.
- **B.2.5** establishes the observation, returned influence and coupling needed for a feedback claim. A new architecture proposal still needs evidence of those relations when put into use.
- **A.3.3, A.3.3.TR and A.3.3.PI** supply the dynamics, transition rule and predictive information. Their results enter the decisions and timing here; a changed input policy can reopen them.
- **C.32 and C.32.MLAO** supply candidate generation and changes that address a recovered cross-scope residual. This pattern adds the control-specific construction of information, intervention, timing and continuation.
- **C.32.MWA.PP:4.3–4.9** supplies construction and comparison of joint performance and provision, including shared means, workload, commitments and transition conditions. This pattern connects those conditions to the observation, decision and intervention that must occur in time. A proposed relation remains prospective until its obtaining conditions are met; changed authority or resource demand returns to the affected comparison.
- **C.11 and C.11.DUA** supply the local choice and the worth of further inquiry. The architecture explanation is their input; neither that explanation nor the choice establishes permission to act. **C.43** returns the selected arrangement to the connected continuation it must make possible.
- **C.28** governs reliance on a causal result when an empirical effect is used to justify the change. A conditional calculation retains its model premises.
- **C.39 and B.1.5.RS** support construction of a missing contribution and preservation of receiving uses when one contribution is replaced. A replacement that changes observations, timing or actions returns to the affected joint-condition analysis here.

### C.32.LCA:End
