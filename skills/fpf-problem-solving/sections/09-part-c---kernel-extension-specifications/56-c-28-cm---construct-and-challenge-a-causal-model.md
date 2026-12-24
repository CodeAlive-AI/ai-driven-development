## C.28.CM - Construct and Challenge a Causal Model

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.28.CM:1 - Problem frame

Use this pattern when the mechanism behind an outcome is open or you need to challenge a proposed cause. Start with the contrast, observations and subject knowledge. Trace the work or process that could produce the difference. Where two credible accounts differ, derive a consequence that could distinguish them or name the missing premise. An annotated sketch and a conditional explanation may suffice.

The object here is the causal model or family of models for this question. Separate the proposed mechanisms and conditions from what happened, what was observed and what warrants each relation. Neither a literature review nor a numerical model is always needed.

Reuse a sufficient model directly. Known physical relations may take you straight to B.5.FM or C.28.MR. Comparing consequences for different objectives can inform the choice. Whose objective should govern remains a separate practical or normative question.

### C.28.CM:2 - Problem

“Missing information caused the delay” can conceal several accounts. The information may be needed to perform the work. Both the omission and the delay may arise from overload. The recorded omission may describe a logging failure rather than the information actually available. Studying only reported incidents can introduce a further difference.

These accounts can support different responses while fitting the same initial story. Filling a field, changing the generating process, improving registration and temporarily supplying another route are different actions. A model makes their assumptions and consequences inspectable before one narrative becomes the explanation.

A second difficulty arises when a diagram is mistaken for evidence. Drawing a mediator does not establish that the mechanism operated. Leaving out an arrow makes a substantive assumption. A model can be useful for exposing such a premise before it supports an empirical effect claim.

### C.28.CM:3 - Forces

| Force | Consequence for construction |
| --- | --- |
| A useful first result may be qualitative. | Add equations or probability laws when the needed consequence requires them. |
| Subject knowledge constrains mechanisms, while the first account may be incomplete. | Keep the basis for a relation and a serious alternative recoverable. |
| More variables can expose a missed influence or make construction unaffordable. | Add a distinction when its omission can change the answer. |
| Different models can fit the available observations. | Preserve the resulting uncertainty instead of selecting a graph for its appearance. |
| An action can help before its complete explanation is known. | Return the supported conditional result and let the receiving decision judge whether further inquiry is worthwhile. |

### C.28.CM:4 - Solution

Construct the account around the question, then challenge the relations on which its useful consequence depends. The following moves can return to one another. A discovered measurement error may change the outcome definition; a missing mechanism may change the question.

#### C.28.CM:4.1 - Fix the contrast and the time that matter

State what needs explaining or changing. Name the outcome and the cases it concerns, the relevant time, and any proposed action or comparison. “Why did this queue start?”, “Why does it remain?” and “What will shorten it now?” can require different mechanisms.

Distinguish an observed comparison from an intervention query. Observing X=x supplies information about the mechanisms already operating. Imposing X=x replaces a mechanism. For a question about a past case under another action, use factual observations to constrain the underlying conditions of that case. In the alternative, recompute the quantities that depend on the changed action. An outcome observed in the factual case is evidence about that case and may take a different value under the alternative. C.28.MR develops the calculation and C.28 determines what supports its use.

Choose a contrast that can answer the recipient's question. Two accounts can justify the same immediate protection while explaining the onset or persistence of the trouble differently. The common action can settle today's protection. For a request to explain the trouble, derive what the accounts establish in common and which disputed mechanism still matters. Use C.11.DUA when deciding whether obtaining further evidence warrants its cost.

#### C.28.CM:4.2 - Turn the story into variables with subject meaning

Choose quantities or distinctions that can vary across the relevant cases or times. Give each a meaning, possible values and observation time. A particular late delivery is a case; its lateness is a value of a selected variable. Whether a variable is binary, ordinal or continuous depends on the question and measurement.

Separate the subject quantity from its registration when that difference matters. For example, distinguish an identifier present in the submitted report, a log entry reporting its absence, and inclusion of that report in an incident sample. Recover how the observation is produced through C.16 when needed. A copied ticket is another report of the same event, not another occurrence of it.

When the question concerns a whole, work back from its outcome to the activities, handoffs or physical interactions through which it is produced. Select the constituents whose differences could change the explanation or the consequence being asked about. For example, a publisher adds one reviewer qualified for initial review and final approval. Assigning that reviewer to the first review or to final approval counts as the same staffing increase. If final approval is the only queue limiting completion, the two assignments can yield different publication dates. Keep the assignment and the handoff in the model when the difference matters. If all allowed assignments meet the requested deadline under supported bounds, the coarser description can settle that threshold. A request to explain why a particular issue waited can still require the stage and the history of its handoff.

#### C.28.CM:4.3 - Propose mechanisms and serious alternatives

For each consequential relation, explain how changing a proposed cause could change its effect under the relevant conditions. Use the process arrangement, physical law, subject theory, observations or qualified source that supports that proposal. Mark a conjecture as such. A chronological sequence can suggest a mechanism while leaving common causes unresolved.

Construct another account when it remains materially plausible: for example, another cause, a common influence, a recording difference, or a model in which the proposed direct influence is absent. Causes may coexist. An account of overload need not remove an effect of missing information. Keep the outcome and horizon comparable, and specify the same intervention in each model when that is the question.

A directed arrow X → Y represents a proposed direct causal influence in the chosen model. “Direct” is relative to the variables retained. Explain a consequential omitted influence as carefully as an included one: excluding it may be what makes the answer follow.

For an equation-based model, write the relevant mechanisms in a form such as Y=f(X,U), where U represents inputs left outside that mechanism. Specify shared inputs or their dependence when needed. A graph supplies qualitative restrictions; it does not supply an omitted functional form, effect size or disturbance law. Ask for these only when the receiving calculation needs them.

#### C.28.CM:4.4 - Inspect the whole relevant structure

For a **directed acyclic graph (DAG)**, trace paths between distinct endpoints, allowing travel either way along an edge and no repeated nodes. Include common causes, intermediate mechanisms, measurement and selection. A common cause can coexist with a causal path. Two arrowheads meeting at an internal node make it a collider on that path. Its role may differ on another path.

Given a conditioning set W disjoint from the endpoints, a path is open if every internal noncollider is outside W and every collider is in W or has a descendant in W. With no open path the endpoints are d-separated. Under the graph's Markov property this implies conditional independence. An open path permits dependence. Inferring structure from independences needs adequate data and further assumptions, often faithfulness (no extra independences).

**Check the graph without listing paths.** To check which dependencies the graph permits in a selected sample, include selection in W. Analysing only reports conditions on reporting even if no such column enters the regression. Mark W and all its ancestors by following parent links. Start at each source as if arriving from a child. For each visit remember the node and the direction of arrival. Expand each such pair only once.

| Arrive from | Send the search to |
| --- | --- |
| A child | Outside W, to all parents and children. In W, stop this visit. |
| A parent | To children if outside W. Also to parents whenever marked, including in W. |

Only turning from one incoming arrow to another needs the collider mark. All other passages require staying outside W. Reaching any target establishes an open connection. Exhausting the search without reaching one gives d-separation. With parent and child lists, marking and both visits together take work linear in nodes plus edges.

For example, take the following DAG with no other edges:

~~~text
Z → X → M → Y
Z → Y
X → S ← Y
S → D
~~~

Condition on Z to block X ← Z → Y while retaining X → M → Y. Add M and both routes close. On X → S ← Y the visit from X cannot turn to Y until S is marked. Selecting on S or on its child D marks S and opens the third route.

For a total effect, one sufficient back-door test uses a measured adjustment set excluding descendants of X in the original causal DAG. With that set as W run the separation search after removing arrows **out of X**, to test paths entering X. Separation there permits adjustment under the causal premises with suitable data and overlap. Establish separately whether the sample supports those comparisons and how to recover the target population. Selection on a descendant such as S above can distort them. A failed test leaves other identification methods open (C.28).

For feedback, separate times where justified. An outcome today can affect tomorrow's workload. Check initial conditions and omitted influences. Simultaneous feedback at equilibrium requires an appropriate cyclic model, solution conditions and separation rule.

#### C.28.CM:4.5 - Derive a consequence that can distinguish the accounts

Work the same question through each retained model. Start with a direction, a possible or impossible outcome, a conditional independence, or an observation that one account can explain only by adding another premise. Show which relation makes the consequence follow.

Keep three operations distinct. Conditioning restricts attention using an observed value. Intervention replaces the specified mechanism. Omitting a variable from a report or marginalizing it out leaves its possible influence in the subject model. Treating all three as “fix the variable” can reverse the conclusion.

When the mechanisms are specified, C.28.MR derives an intervention consequence while retaining the relevant other mechanisms and underlying inputs. Use C.29 when expressing or computing the model requires further mathematical construction. If the needed function or input law is missing, return that gap along with any qualitative result that survives.

Two graphs may entail the same observed independences. Two mechanisms may produce the same measurements in the available range. Retain both when the present material does not distinguish them. A causal-discovery procedure can contribute within its declared model class and assumptions; its returned graph does not remove those conditions.

#### C.28.CM:4.6 - Challenge the consequence with available evidence

Compare the consequence with a relevant observation, contrasting case, or argument about the modeled process. Different predictions can suggest a test. To offer it as feasible here, establish who can authorize and perform the intervention, who can observe the response, and whether the necessary access, equipment and time are available. A suitable earlier observation can settle the comparison. A newly commissioned test requires its own result. First check that the observation concerns the modeled variable, cases and time. A contradiction can arise from the mechanism, measurement, implementation of a proposed action, or a changed operating condition.

Distinguish a contradicted implication, an untested implication and compatibility with the inspected material. A graph with no relevant testable implication cannot acquire support merely from an absence of contradiction. Conversely, failure to reject an implied independence does not establish the graph. Deterministic constraints, measurement error, missing cases and sampling uncertainty can all change the interpretation.

Revise only as far as the finding warrants. Preserve a valid observation when its causal interpretation fails. Restore a rival when its rejected premise changes. If an additional study could change the answer, C.28:4.8 helps specify the evidence question and C.11.DUA helps choose whether to obtain it. A useful model may end with an unresolved distinction.

##### C.28.CM:4.6.1 - What can the response still tell us about the past?

*What do I want to change? What do I want to learn about the way things were? If I make that change, what could I still find out?*

**Try the change in the model first.** Consider two accounts that give different answers about the past. In each, work out what the intervention changes, what persists and what the investigator could observe during and after it. Include the evidence the investigator will still have from before it. Could both accounts leave the investigator with exactly this evidence? If so, it cannot decide between those answers with certainty. A result possible in both accounts can still favour one if there are grounds for comparing its likelihood.

Start with a change to one fact about the past. What else would that change? Include records that will arrive later. If a total would give the change away, try varying the contributions together while keeping that total fixed. Check whether each account is possible under the mechanisms and evidence. To establish a definite answer, check that it holds across the whole range of accounts that fit. First establish that at least one does.

**Can a later investigation recover the difference?** If both accounts predict the reading you obtain, that reading alone cannot settle the question. Look for a surviving difference that another observation could reveal. This can be outside the changed system. Someone may have kept a specimen, a record or an independent observation. Check what it establishes about this occasion and who can still get it.

**When can we show that waiting would lose the answer?** Check what each later investigation can reach. Suppose the two histories leave identical records and everything you can still examine in the same state. What tests can you perform? What can each test show, and in what state can it leave the system? Suppose you can establish from the mechanisms that the available tests depend only on the current state. Suppose also that this state and the test determine which readings are possible and, for each reading, which states can follow.

Now choose a test. You can perform it in either history and obtain the same reading with the same resulting state. After that result you face the same problem again. Even choosing each test in light of all the earlier answers cannot guarantee a distinction. This argument needs a reason why the two histories can stay indistinguishable through **any available test**. Identical readings from a single test do not by themselves establish this.

**Go back to the last choice before the loss.** Which observation could you make then? Could you change the order of the work so that the response itself reveals the difference? Try each possible report, including an inconclusive one if that can happen. At each choice, check that one course still works for all the cases the person choosing cannot yet distinguish ([C.27.RTA:4.4](54-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence)). If you have to explain a past event as well as restore a function, follow both questions through to the end. Identifying an earlier state still leaves you to establish how it contributed to the event (§4.7).

##### C.28.CM:4.6.2 - What if asking changes the answer?

*Which decision would be made in ordinary work? What does asking for a decision change? What does the advice add after that? Which of these procedures will we use?*

**Put the question into the model.** Work back to the first point where the alternatives could differ. Knowing that a proposal will be inspected can change how it is prepared. The request can give a clue, require a commitment or delay action. Trace those changes through the action, its outcome and which cases you get to see. Would moving the question help? A later report can reflect what the recipient has learned from the advice. Sorting cases by that report can put different kinds of cases in the groups you intend to compare.

If you need the ordinary proposal, look for evidence produced in ordinary work. How did it come to be recorded? Was the choice still open? What else could have produced the entry? Can the agent who must act on the proposal obtain it in time? An investigator might discover the proposal afterwards. Asking may give you a new proposal instead. You can design a rule for using **that** answer without treating it as the earlier choice (C.28:4.10).

**Which comparison answers the question?** Compare giving advice with the relevant alternative. If you ask first in both, you learn what the advice adds *after asking*, provided the comparison supports a causal inference. To find out what the same advice would add in ordinary work, look for a comparison without the question. Where permitted, one design randomly assigns both asking and giving advice independently before either can affect the work. Use comparable starts, distinguish assignment from receipt and follow the assigned cases, including refusals. Allow for effects on other cases. Repeating the work with the same participant after a hint may leave no unprompted attempt.

**Can the conclusion travel?** Where a difference of means answers the question, take one population, outcome and horizon. Let A and B be the means under the two alternatives without asking. Let A′ and B′ be their counterparts with the same prior question. These are the means the procedures would produce, not necessarily the averages among those who chose them. Establish each contrast you use from the design, the mechanisms and the observations (C.28 §§4.4–4.6). Evidence can bound a difference directly even when you cannot estimate the two means separately. Subtracting the two gains gives

`(A′ − B′) − (A − B) = (A′ − A) − (B′ − B)`.

Asking can shift both results substantially and leave the gain unchanged. What matters here is **how differently asking affects the two alternatives**. A small average effect of asking across them can hide opposite shifts. Which responses to the question could differ between the courses? Follow them to the outcome. A shift common to both cancels on this scale. Bound what remains from the supported range of each differing consequence and their possible combinations. Include estimation uncertainty. If no defensible limits follow, leave the transfer open. Finding little change when the question is moved earlier gives a comparison of timings. Both can differ from never asking. Failure to detect a difference does not establish equality.

**How far could the question reach?** In each alternative trace every way the question could affect the outcome, including anticipation and effects through others. Whose results are beyond its reach? Use the work arrangements and available records to justify upper bounds p and q on the respective shares of the target population it could affect. Use the same population weights as for the means. Count uncertain cases as reachable. A list of respondents can miss effects on others.

Suppose all outcomes lie in a common interval of width W. In the first alternative, asking can shift any one outcome by at most W. At least a fraction 1 − p cannot shift at all. The mean therefore moves by at most pW in either direction. Likewise the other mean moves by at most qW. Even if the two shifts go opposite ways, the gain can change by at most `(p + q)W`. Compare that allowance with the margin that matters to the decision. A wide bound can leave room for a better one.

If the gain after asking lies between L and U and the unequal shift on the right lies between d and e, the gain without asking lies between L − e and U − d. To get the lower limit, subtract the largest plausible extra shift from the smallest plausible measured gain. Reverse the choices for the upper limit. Use bounds that hold together. Shared constraints can narrow this range. If every value in it warrants the same decision on this ground, it suffices. If it straddles a decision boundary, check what values are jointly possible before concluding that the choice is open. For other outcome comparisons derive the required relation on their own terms.

**What if the advice uses the answer?** Without asking, that rule may be impossible to run. Compare asking and tailoring the advice with a feasible course without asking. This answers the question about changing the whole service. To isolate the value of using the reply, compare two courses with the same request, one using the answer and one proceeding without it, if both are permissible. Check when the recipient can anticipate the difference. If that changes the reply, the comparison includes that change too. A result about the whole service can stand when these separate contributions remain unknown.

#### C.28.CM:4.7 - Return the model with the use it can support

Give the recipient the question, the relevant mechanisms and alternatives, their source basis and assumptions, the derived consequence, and the uncertainty that changes its use. A short explanation can carry this result; no universal record form is required.

Recognition can stop at “these two accounts imply different responses”. Consequential reliance requires the corresponding subject and evidential grounds. C.28 qualifies causal support. A causal estimate needs its identification or design basis; a bound needs its derivation and an estimation result only where it relies on estimated quantities. A controlled direct effect is a different query from a total effect. A claim about the cause of one historical outcome or responsibility also needs its chosen concept and subject standard; a population effect does not settle it.

Return the next useful contribution by what it must establish: for example, whether a log reflects an actual omission, whether a controller reads a display, or whether an apparent AI effect survives comparable task selection. Temporary mitigation can remain available under its own evidence, costs and authority while the causal question is open.

### C.28.CM:5 - Archetypal Grounding

The following constructed cases demonstrate reasoning under stated premises. They do not report field effects.

#### C.28.CM:5.1 - Separate an omission, its record and the incident sample

Four incident tickets mention missing order identifiers after a reporting-template change. A planner asks whether supplying the identifier before import would remove manual matching. All four tickets came from problematic reports; the frequency among all reports is unknown.

Choose M for an actually missing identifier and Y for manual matching after import. X denotes template use and L high process load. One account proposes X → M → Y, with load affecting template deployment and identifier omission. A second account proposes that load produces both missing identifiers and an additional wrong join key K; K causes matching work even after the identifier is supplied. The second account has L → M and L → K → Y without an M → Y mechanism.

These accounts make different conditional predictions. If missing identifiers are the operative joining failure and supplying one changes no other input, supplying it removes that modeled obstacle. If K remains wrong, the same correction leaves the K-related work. A report with its identifier restored but the same failed join can challenge the first account's claim of sufficiency. It does not establish the second account merely by eliminating one rival.

Now recover the observing process. Let R be a log saying the identifier is missing. A logging defect can make R=1 while M=0. Inspecting the submitted report and the importer’s actual inputs can therefore resolve a recording question before further causal research is useful.

Let S=1 mean a report entered the incident sample, either because R=1 or because matching work was severe. The structure R → S ← Y means that analyzing only S=1 conditions on a collider. We still need grounds for the number and composition of the reports outside the incident sample, including those without an incident. The four tickets cannot by themselves establish the population association or the effect of correcting identifiers. Obtain the needed comparison cases if they could change the decision; retaining a qualified unresolved answer is also possible.

The first return is specific: determine which joining inputs were actually missing or wrong, then distinguish the two modeled failure mechanisms. If all retained accounts support a cheap temporary manual check under the decision's own conditions, using it does not establish which account caused the incident.

**Onset, persistence and amplification.** A queue first appeared while a specialist was absent. This dates its onset. To decide whether the absence produced the queue, compare the service those arrivals actually received by the time the queue formed with the service they would have received by then under the dispatch rule with the specialist present. If the rule holds requests for a batch, they may have waited even with the specialist on duty. Enough capacity over the whole day could still leave work waiting when several requests arrive together.

After the specialist returns, suppose the backlog is 12 comparable items. Ten items arrive each day. While enough eligible work is waiting, the service uses its capacity of ten completions per day. Under `B(t+1)=max(0,B(t)+A(t)+R(t)−C(t))`, with arrivals A=10, rework R=0 and usable capacity C=10, the backlog stays at 12. Two extra items of rework each day make it grow by two per day under the same conditions. Preventing that rework would stop the growth in this model. To reduce the total backlog to zero, cumulative completions must also cover the initial 12 on top of arrivals and rework. These conclusions about the period after the return can guide action even if the cause of onset is still open.

#### C.28.CM:5.2 - Construct the measurement and device mechanisms separately

An idealized regulated supply has command C=12 volts and a fixed 6-ohm resistive load. Its display reads D=14 volts. The practical question is whether correcting the display can reduce the load current.

Construct separate variables for delivered voltage V, display D and current I. Use the load relation I=V/6. Two accounts fit the displayed value:

| Account | Proposed mechanisms | Current implied by the account |
| --- | --- | --- |
| Display bias | V=C; D=V+2. | V=12 and I=2 amperes. |
| Supply offset | V=C+2; D=V. | V=14 and I=7/3 amperes. |

Setting the displayed number to 12 replaces the display mechanism in either model. It leaves V and I unchanged. Changing C to 6 instead gives V=6, I=1 in the first model and V=8, I=4/3 in the second, if the stated offsets and load relation remain valid. The observation D=14 alone does not choose between the accounts.

A qualified voltage or current observation independent of the display can distinguish the models. If the team has access only to the display, it can still explain what a meter at the load would resolve. Before promising a new reading, establish that someone authorized to measure at the load has a suitable meter and can make the measurement in the relevant operating window.

**Can we learn which offset was present by correcting the display?** Stay with the two accounts in the table. Suppose the display has a reset that removes its bias if present and then shows V faithfully. The command, load and supply behaviour persist. A reading of 12 after that reset singles out display bias. A reading of 14 singles out supply offset. The response identifies the earlier fault within these alternatives. Merely setting the number to 12, as above, would tell us neither.

Suppose instead that one operation resets both devices to the specified behaviour. Both accounts now give 12 on the display and 2 amperes at the load. If this erases the only difference between them and all that survives from before the reset is the reading of 14 at C=12, even a perfect meter used afterwards cannot recover the answer. Before such a reset, an independent observation at the load would be worth securing for an inquiry into the original fault.

These inferences depend on the two alternatives. Admit a third account with a supply offset of 2 volts and a display whose bias was zero at this reading but differs at other voltages. A reading of 14 after the display reset still identifies the delivered voltage under the stated conditions. It no longer tells us that the original display was accurate over its range.

Return to the original two accounts, before either reset. Now suppose an automatic controller uses the displayed value to choose the next command. The earlier absence of a display-to-device path no longer applies over that horizon. Add D(t) → C(t+1) → V(t+1) and obtain the controller law before predicting the later current. The current instant and later controlled behavior are different questions. C.28.MR then performs the chosen replacement in the model constructed.

#### C.28.CM:5.3 - Separate AI assistance from assignment and selection

A team reports more successes on tasks using AI assistance A. Would using A improve success Y for the same eligible tasks? Include prior difficulty D and skill H, each affecting both use and success. Compare the account with A → Y to the one without that arrow. Both can fit the report. Adjusting for D and H needs grounds that they block the common causes, comparable versions and adequate overlap. An unmeasured expectation of difficulty affecting use and predictive of success could defeat the adjustment.

Selection for a showcase S by both use and success opens A → S ← Y. Recover the eligible population and inclusion process. Randomizing an offer while leaving use voluntary addresses the effect of the offer. If the offer itself teaches a technique, it can improve success even without use. That breaks the exclusion needed to use the offer as an instrument for A. More selected cases cannot fix either defect.

**Does asking for the first choice change it?** Look for a draft already produced in ordinary work before advice. Check whether the performer could still revise it, whether the draft governed ordinary action and whether anticipation of review changed its production. The analyst may have a trace that the adviser could never obtain in time. Where feasible, assign advice only after an ordinary choice is available, without advance clues to assignment. Check receipt, use and actual action separately (C.26.2:4.3.1). An on-time message can coincide with a scheduled action. To compare sending early and late, randomize dispatch time where feasible, keep other conditions comparable and follow all assigned tasks. Comparing only messages read in time selects on the response.

If you must ask, compare ordinary work with asking and carrying out the reported choice. To evaluate reversing the **reported** choice, use :4.10.1 of C.28 with that second mean and both fixed-action means under the same request. Hold the request fixed and settle the report before the routing rule can affect it. If routing itself affects performance beyond the action, compare the complete procedures.

For example, suppose there are two repair routes, each uniquely right for half the jobs. Asking prompts reconsideration. In each group the share choosing correctly rises from a quarter to three quarters. The route totals stay equal. Reversing the reported choice now succeeds on a quarter, even with unchanged fixed-action outcomes. Looking only at how often each route was chosen would miss the reversal of the recommendation.

**Which attempts reached the test?** In a search for better methods, work from the same starting tasks. For each rule measure both “tested” and “tested and successful” as shares of all the same starts under that rule. With both rates known and the first positive, their ratio (second over first) gives success among those tested. Restrict both counts to complete reports and the result applies only to those reports. An untried variant has no observed test result. A lost report may conceal an actual test. For a defined yes/no outcome, a known success share s and unresolved share u of all starts give limits s to s + u. For example, if timely advice yielded a recorded success share 0.6 with 0.2 unresolved, and later advice 0.5 with 0.3 unresolved, the difference could range from −0.2 to +0.3 given just those shares. Those are bounds for the assigned groups. A causal inference still needs its design and uncertainty assessment.

Count rejection as zero only for a goal it really precludes, such as delivery through that test. A different generator may offer different variants. Return to the first changed choice and obtain the missing continuations (C.26.1:4.4.1, C.28.MR:4.3).

### C.28.CM:6 - Bias-Annotation

The scope is construction for a bounded causal question. Epistemic discipline separates a mechanism proposal from its evidence; pragmatic discipline stops at a useful conditional result; ontological discipline separates variables, their values, observations and the subject being changed.

Test a fluent story or tidy diagram against credible rivals. Check omitted causes, including unmeasured ones, and how cases and observations were selected. Use subject grounds and the question to limit alternatives.

### C.28.CM:7 - Conformance Checklist

- The outcome, cases, time and required contrast can be recovered.
- Each consequential variable and relation has a subject meaning; registration and selection are explicit when they change the answer.
- Important included and excluded influences have stated grounds or remain assumptions.
- Material alternatives receive comparable questions, including coexisting causes where relevant.
- The graph or equation class supports the rule used; DAG path inspection covers all relevant paths and conditioning, including selection.
- A consequence follows from named premises, or the missing premise is returned.
- Compatibility, contradiction and absent discrimination retain different meanings.
- If the intervention can remove evidence, the investigator can tell what has to be learned before it, what its response can reveal and which earlier question may remain open.
- Where observation can itself change the work, the comparison concerns the intended procedure or explains why its conclusion carries over (§4.6.2).
- The returned use distinguishes recognition, model consequence, evidential support and action choice. A test offered as feasible has an available way to perform it and obtain the discriminating observation under the stated conditions.

### C.28.CM:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| “We drew the intermediate cause, so the mechanism is established.” | Recover what supports the intermediate relation and what the rival predicts. |
| “The common cause explains everything, so there is no direct effect.” | Inspect the proposed direct path separately; both mechanisms may operate. |
| “This variable is always a confounder.” | Name the question and path before deciding its role or adjustment use. |
| “All reports in our incident set show the effect.” | Recover registration and selection, then the comparison needed for the target cases. |
| “The graph fits, so it is the true graph.” | Name the implication tested and retain indistinguishable alternatives. |
| “Remove the original cause and the ongoing problem ends.” | Reconstruct the present persistence mechanism and horizon. |
| “A better model must precede any response.” | Compare the value of further discrimination with an independently justified available response. |

### C.28.CM:9 - Consequences

The practitioner obtains explicit alternatives, a usable conditional consequence and, when a premise is missing, a statement of that premise. This can prevent spending effort on an intervention that changes only a record or on a study that cannot distinguish the live accounts.

The cost is recovering mechanisms, meaningful variables and competing assumptions. Limit that cost to distinctions that can change the question's answer or a consequential use. Some questions remain unidentified or underdetermined; a clearer statement of that limit is a useful result.

### C.28.CM:10 - Rationale

Even a hypothetical model can rule out an inference or expose a decisive experiment. Keep live alternatives and model selection and measurement explicitly. Distinguish what initiated a change from what sustains it. These moves can guide action while the empirical question remains open.

### C.28.CM:11 - SoTA-Echoing

The comparison concerns usable construction and criticism for a bounded causal question. It does not rank causal-discovery algorithms or claim a universally best empirical workflow.

| Practice question and selected move | Alternative, trade-off and concrete use | Source role, limits and reopening |
| --- | --- | --- |
| How can a working account become explicit causal assumptions? **Adapt** extraction, translation and critical integration of subject claims. | Directly drawing the preferred story is cheaper but can hide missing or conflicting premises. :4.2–4.3 recover meanings and alternatives; a full evidence synthesis is reserved for questions that need it. | [Ferguson et al., 2020, Table 1 and Discussion](https://pdfs.semanticscholar.org/cb52/45fd90f7942f734911ebd1492c3d3e5a4e24.pdf) supplies a developed construction comparator. Its integration heuristics do not establish causal truth. Reopen when this extraction loses a subject mechanism or a simpler adequate construction is available. |
| Which conditioning changes the causal question or opens a misleading path? **Adopt** whole-graph path inspection; **reject** deciding from a variable's name or one three-node picture. | Classifying a few familiar motifs is quicker but can miss another open path or conditioning through selection. :4.4 works the entire graph and :5.3 preserves assignment and selection. | [Geiger, Verma and Pearl, 1990](https://ftp.cs.ucla.edu/pub/stat_ser/r116.pdf) gives the formal separation basis; [Cinelli, Forney and Pearl, 2022](https://ftp.cs.ucla.edu/pub/stat_ser/r493-reprint.pdf) supplies a practice comparison for controls. These are conditional graphical results, not tests of omitted subject premises. Change the rule when the graph class or estimand changes. |
| Must we enumerate paths? **Adapt** directional reachability in :4.4. | Tracing by hand explains a small DAG. Marking ancestors and recording directions bounds the work on larger ones. | [Shachter, Bayes-Ball](https://arxiv.org/pdf/1301.7412#page=4) and [van der Zander and Liśkiewicz, §5](https://proceedings.mlr.press/v115/van-der-zander20a/van-der-zander20a.pdf#page=6) inform the search. We test ordinary d-separation, without exploiting deterministic relations. |
| Does a proposal precede assistance? **Adapt** prior commitment as an intervention. | Requesting an initial choice can make it observable but can also change the process. In §4.6.2 look for an ordinary proposal. Check what it would establish before using it (§5.3). | [Buçinca, Malaya and Gajos](https://arxiv.org/pdf/2102.09692#page=7) study an explicit initial decision before advice. Its effect in another task or on another kind of agent requires separate evidence. |
| Will asking first affect the comparison? **Adapt** the Solomon four-group design. | Asking everyone can make answers available but can alter both alternatives. Cross the two choices where feasible, or bound the unequal shifts needed for the decision (§4.6.2). | [El Karkri et al., 2025](https://doi.org/10.1002/rev3.70050) explain the design. [Zwane et al., 2011](https://doi.org/10.1073/pnas.1000776108) found changes in some settings. [Sheagley and Clifford, 2025](https://doi.org/10.1111/ajps.12814) found little evidence of priming across their timings. Check the comparison and its precision for the intended use. |
| Is measuring later a remedy? **Adapt** the comparison of biases before and after exposure. | An earlier question can cue a response. A later answer can misclassify who belonged to an initial group. Check what membership each procedure can establish (§4.6.2). | [Blackwell et al., 2025](https://doi.org/10.1017/pan.2025.3) derive bounds for effects conditional on a moderator under specified designs and assumptions. The subtraction in §4.6.2 concerns population means and cannot recover those initial groups. |
| How can a change reveal or erase evidence about the past? **Adapt** the distinction between identifying the initial state and identifying the state reached by an experiment. | A test of the final state can be enough for restoration. For the earlier state, §4.6.1 follows what can still be observed across the change. A surviving record outside the system can resolve a difference lost inside it. | [Kushik, El-Fakih, Yevtushenko and Cavalli, *On adaptive experiments for nondeterministic finite state machines*, §1](https://doi.org/10.1007/s10009-014-0357-7) distinguish the two experiments. Here we use that question about time. Neither a finite machine nor causal attribution follows from a list of observed states. |
| What if the graph itself is uncertain? **Adapt** comparison of the causal query over admissible structures. | Selecting one convenient graph simplifies calculation but can suppress a result-changing rival. :4.5 retains the remaining family and states its shared or differing consequences. | [Padh et al., 2025, §§2 and 6](https://arxiv.org/html/2502.17030v2) supplies a computational line with explicit structural uncertainty; its procedure assumes no hidden confounding and has optimization limitations. [Peters et al., 2014](https://jmlr.org/papers/volume15/peters14a/peters14a.pdf) shows how additional model assumptions can identify structure. Neither licenses assumption-free discovery. Reopen when a qualified result excludes a live rival or reveals another. |
| How should feedback affect construction? **Adopt** temporal distinction where it answers the query; otherwise request a suitable cyclic model. | Forcing an equilibrium loop into a DAG can delete the operative mechanism. :4.4 and :5.2 retain the horizon and the controller dependency. | [Bongers et al., 2021](https://staff.fnwi.uva.nl/j.m.mooij/articles/21-AOS2064.pdf) supplies existence and interpretation conditions for cyclic structural models. Its theory makes a cyclic alternative available under conditions, not automatically solvable. Reopen when the chosen temporal resolution or equilibrium premise changes. |
| Is specialized construction needed at all? **Retain** direct use of sufficient general modeling or a supplied mechanism model. | B.5.FM can construct the thermal limiting argument without a causal-model family; C.28.MR can transform supplied equations directly. This pattern adds work only when the causal account or a material alternative is missing. | These internal alternatives determine :1 and :4.7. In :5.2 the additional work distinguishes supply, display and feedback before choosing a transformation. The examples establish conditional reasoning, not superior field performance. Prefer the simpler route when it supplies that distinction already. |

### C.28.CM:12 - Relations

- **B.5.FM** constructs a general first model; this method develops the missing causal relations and returns their conditional consequences.
- **B.5.2** generates and compares hypotheses. Causal-model construction can change their plausibility grounds or expose an unresolved rival.
- **C.16** qualifies measurement and registration; **C.27** qualifies temporal claims when those questions are needed.
- **C.28** governs causal-use support, identification and evidence questions; **C.28.MR** derives a consequence of changing specified mechanisms.
- **C.29** supplies needed mathematical representation and computation.
- **C.11.DUA** compares worthwhile inquiry with available action; **A.15.9** obtains a missing contribution from another practice.

### C.28.CM:End
