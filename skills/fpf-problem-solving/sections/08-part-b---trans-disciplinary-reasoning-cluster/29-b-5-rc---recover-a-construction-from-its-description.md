## B.5.RC - Recover a Construction from Its Description

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.RC:1 - Problem frame

Use this pattern when a description points to a result you need, but you cannot recover how to obtain it from what is available. You may be reading a mathematical construction, an assembly method or a way to transform data. The difficulty is in the connection between starting material, allowed operations and the required result.

Here, a **construction** is a way of obtaining an object by applying operations to given objects. In a mathematical construction, those operations form mathematical objects. In an assembly method, they may produce a design or a physical assembly; identify which result the description promises. The relevant practice supplies the operations and their application conditions.

**First useful move.** What must the recipient be able to use? Look for the first step that needs the result. Try that step with what the description has supplied so far. See which inputs or instructions you still lack. If the result is assumed from the start or only its desired properties are stated, compare what the task supplies with what the recipient needs (§4.4). Look for a permitted operation that could supply the difference (§§4.1–4.3).

This method needs access to the description and enough subject knowledge to interpret its objects and rules. Use an adequate known construction. If you must invent a method, start from the first effect the missing operation must supply ([C.39.INV §4](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv4---solution)).

### B.5.RC:2 - Problem

A reader can recognize the name of a result and repeat its desired properties while remaining unable to construct it. The source may compress several operations into one verb, leave a prerequisite implicit or describe a property without giving a procedure that produces an instance.

Execution then fails at the first unprovided intermediate result. Guessing a plausible step can make the example work while changing the method being recovered. Repeating what the result should be leaves the difficulty in place.

The result is a recovered construction that can be performed for the intended case, or a localized missing contribution that makes the next source return, specialist request or method-development move possible.

### B.5.RC:3 - Forces

| Force | Tension |
| --- | --- |
| Required result and available means | Working backward keeps the desired result in view; working forward reveals what the available operations can produce. |
| Source fidelity and useful invention | Filling a gap may solve the task, but the added operation then needs its own justification and must remain distinguishable from what the source supplied. |
| Properties and ways of obtaining an object | A property can guide construction or follow from it. The next use determines whether an existence result suffices or an instance must be obtained. |
| Shared prerequisites and execution order | Several steps may use the same object, and one step may need several results together. A list can hide either relation. |
| Small case and reusable method | A small case exposes missing operations cheaply; broader use depends on which conditions and operations survive the change of case. |

### B.5.RC:4 - Solution

Work backward from the required result to its prerequisites, then forward from the available inputs. Keep the needed property in view. Return to an earlier operation when a missing condition changes the construction.

*What do we need to make? What do we already have? What has to be available together? What does each step leave for the next? Who can choose which result we get? Can we finish with any result they can give us?*

#### B.5.RC:4.1 - Fix the result and starting situation

State what you need to obtain. Where a further use matters, say what the recipient must be able to do with it. Vary the starting material, the way of making the object and the form of the result in turn. Which changes would defeat the construction, violate the commission or prevent an intended use? Keep the corresponding conditions (§§5.1–2).

Identify what the task supplies and what it leaves you to construct. For an exact reproduction, recover which objects, operations or resulting features must be the same. When an equivalent result is allowed, work back from the property its recipient needs. Follow a proposed substitution through every operation that uses the changed object. A substitute can fit one operation and defeat another. If proving existence settles the question, the proof can finish the work. If a particular object is due, locate the operation that can produce it.

Use the actual input when it exposes the missing operation. A smaller case is useful when it retains the troublesome dependency and makes the operation easier to recover.

#### B.5.RC:4.2 - Recover the operations

Read the description for ways of forming, transforming or combining the objects. For each operation needed by the case, recover:

- what it takes as input;
- the conditions under which it can be used;
- what it produces.

This information can appear in a definition, diagram, earlier construction or convention used by the source. A verb such as “combine” is enough only when its operation is recoverable. Otherwise ask which parts are combined and how. In a drawing, follow a mark back to the convention that put it there. Does a crossing mean contact? To build or examine the device, check what actually links the parts, using the design or the assembly as the question requires.

In a mathematical account, include the formation and equality rules that the construction uses. A rule for forming an object and a claim about its properties do different work: the first supplies an object for a later operation, while the second may justify applying that operation. Both can be needed.

Use the rules of the account being recovered. Can you put the inputs together in the form required? If two operations need the same object, what permits the second use? In a mathematical expression, check the rules for using a value in more than one place ([B.5 §5.5](23-b-5---choose-the-next-reasoning-contribution.md#b555---understand-which-composition-a-theory-permits)). For a physical operation, check compatibility and what will remain available (§5.2).

#### B.5.RC:4.3 - Follow prerequisites backward

At the step where the result is needed, recover what is already available. Compare it with the inputs to that step. For each missing object look among the source’s operations for one whose output can fill that role. Match its output to the required object and read the conditions this imposes on its inputs. Repeat for the inputs you still have to produce. Which operation turns a solution of the earlier problem into what we need here? Try going the other way if you need the earlier result back. A construction can establish existence even when the statement of existence gives no way to construct an instance.

Keep **joint prerequisites** together. Supply every input of the same operation under conditions that can hold together. Keep **alternative constructions** separate. One complete construction may suffice even if the others fail. Where several later steps use an intermediate object, retain that shared dependency and check what remains after each use (§5.1). If the object is consumed, can you supply enough for the steps together or change the construction?

Stop tracing a branch when it reaches an available input or an understood subconstruction whose starting inputs are available. The resulting dependency structure may have shared parts and alternatives. Draw it when that helps retain them; the structure does not have to be expressed as a graph.

If tracing returns to a result that it requires, examine the source. It may describe an iterative construction with a starting value and stopping rule, a simultaneous problem with a separate solving method, or an omitted prerequisite. Recover that method or prerequisite before treating the circular description as executable steps.

If the description leaves a gap, ask the source or a specialist how to obtain that intermediate object from the inputs at hand. If you can propose a step, identify it as your contribution and establish its conditions. To develop one, start forward from the available material. Which permitted operation supplies even part of the needed effect? At the point where its output falls short, work back from the receiving operation to what could make the two fit ([C.39.INV §4.3](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv43---where-could-the-two-searches-meet)).

**Which inputs could we add to finish with nothing to spare?** First try the construction with what you have ([B.5 §4.2](23-b-5---choose-the-next-reasoning-contribution.md#b542---perform-the-contribution-that-is-missing)). Suppose that the possible results, operations and additional inputs are finite. Each operation is available whenever its inputs are present. It gives definite outputs and leaves all earlier results available for reuse. Extra inputs can be ignored. Use [the calculation for sufficient premises](31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion) with “we can supply this result” as the claim. An operation gives the rule from all its inputs to its output. Include a final step requiring everything to be delivered together.

For each result keep the alternative sets of additions that would supply it. Begin with the empty set for what you have and the corresponding single addition for each input you could obtain. Give everything else no sets yet. At a step take one set per input and form their union. Try all combinations and all ways to supply the same result. Drop duplicates and strict supersets. Repeat until no list changes. Each change makes at least one more selection of inputs sufficient for some result. There are only finitely many such selections and results. Keep the steps that justify each retained set so you can carry out the construction. Conversely, every finite construction starts from these inputs and at each step uses at least the additions in one retained set. A cycle without a starting contribution supplies none.

One empty set at the finish means you need nothing extra. No sets means even all the listed additions would fail. Otherwise each set tells you what would suffice with nothing to spare. If only certain offers are available, find those that include at least one such set. For the fewest additions, count the items in each sufficient offer. For the least expense, compare their full costs. A larger offer can cost less. For help that might take a choice away from the learner, [check the opportunity to make the choice](../09-part-c---kernel-extension-specifications/135-c-40-jd---develop-a-way-its-holder-and-its-provision-togethe.md#c40jd42---use-present-capabilities-to-develop-the-same-agent) as well as the delivery. If the supplier makes a choice, return to §4.4.1.

#### B.5.RC:4.4 - Carry the construction forward from its inputs

Begin with the available inputs. Apply an operation when its prerequisites and conditions hold, retaining the output needed by later operations. At an unfamiliar transition, write, draw or perform enough of it to see what changes.

If the construction uses a notation you can read but cannot operate with, use A.6.3.RT to prepare a usable expression under its rules. If interpreting the notation remains the difficulty, obtain that missing preparation. A more legible expression helps only when it preserves the relation required by the operation.

If the source guarantees existence, can you obtain a suitable object? For one use an object already at hand may suffice. To recover a repeatable procedure from a worked construction, start with its first choice or, if the steps are fixed, the first step you cannot perform. If only the required property is given, try it as a constraint on the output of a permitted operation. Work back to inputs that could meet it (§4.3), then try the operation and check the result. This gives a choice to examine. Which features of the input direct that choice? Can the performer obtain them before choosing? Follow the proposed rule for an arbitrary permitted input. Establish that each step is available, that it preserves the conditions needed later and that the procedure reaches the promised result. A successful trial can suggest a rule while leaving its generality and the author's actual choice open.

##### B.5.RC:4.4.1 - Who gets to choose the result of an operation?

Substitute another result allowed on the **same input**. Where would the construction first fail? If you can select the result, recover how. If a service can return either, you may be able to reject one without ever getting the other. Every retry could return the same answer.

For a guarantee, start with a request you may make. Establish timely delivery or show how to finish without it. Can you use every permitted answer (C.39.SA §4.3)?

If you can choose how to ask, fix one way to form the request from what the sender will know. For each reply as the recipient will see it, collect the original tasks that could have produced it. Split this group only by other information the recipient will still have. Can you give the recipient a procedure that works for every task left in each group? Test every permitted form of the reply. A failed group rules out that way of asking with those resources. Another way of asking can change which tasks are grouped together (§5.1).

* **Before asking**, what permits an unsuitable answer? Change the request to exclude the whole family that fails for that reason. Check authority, feasibility and every remaining answer against the original task. If the same visible reply can come from tasks that require incompatible continuations and the recipient cannot tell them apart otherwise, look for a feature of the query the sender can vary and whose effect the recipient can recognise in every permitted reply. For two tasks with no common continuation, try making their sets of visible replies disjoint. For a larger group it can suffice to split it into groups that each admit a common continuation. Check that the recipient can still construct the required result from each reply with the information they will have (§5.1).
* **After receiving**, what does even an unsuitable answer give you? Look for an operation that preserves the required properties while changing the choice the service made. Can you reach a suitable result from **each** possible starting point? You can change both the request and the conversion.

**Can we recover all the results from one?** Look for a change that preserves the defining conditions and takes one permitted result to another. Can the recipient perform it with what remains? For two results, retaining the reply and applying a known operation that exchanges them gives both from either. For a finite family of reusable results with decidable equality and a finite list of single-input transformations with decidable applicability and definite outputs, start with the reply. Apply each transformation to each newly obtained result where it applies, retaining only new results. This stops because each result needs processing once. A first missing result along any sequence would have been obtained when we processed its predecessor. The collection therefore contains everything reachable by these transformations. Does it exhaust the required family from every permitted start? Where operations consume their inputs, check that one execution can supply the required collection (§4.3).

**When may we discard a duplicate?** Before discarding one result as a duplicate, check what the recipient must still be able to tell apart, including which objects they must receive. For the finite construction above, if the job requires exact answers and availability after every step, group results by those answers and available operations. For each available operation, separate members that lead to different groups. Repeat until no split is needed. The groups then agree on answers and available steps after any sequence, one step at a time (MATH.2 §4.3.1). Where the objects themselves are due, preserve their identities. Two reports can agree even when only one of the underlying objects allows the next step. In that case keep the objects distinct.

**What must we prepare before the reply?** Suppose one choice of extra inputs has to serve a finite list of possible replies, all distinguishable in time to choose how to finish. The preparation leaves the possible replies unchanged. Under the conditions in §4.3, find the alternative sets of additions for each reply. If one reply has no sets, that reply defeats the guarantee. Otherwise take one set for each reply and form the union, trying every combination. Again drop duplicates and strict supersets. Any preparation that works must contain one sufficient set for each reply, hence one of these unions. Covering a union suffices because the recipient can choose the corresponding construction on receiving the reply (§5.2).

When the recipient must choose a step before distinguishing the replies, group the possible replies by what the recipient will know at that step. For each group find a single action that leaves a way to finish throughout the group. Check the choices together. If later the same agent or a successor cannot tell which earlier path was taken, use one instruction wherever their information is the same. The availability of a different construction for each reply alone leaves this open ([C.39.SA §4.3](../09-part-c---kernel-extension-specifications/115-c-39-sa---choose-which-parts-and-wholes-matter-and-what-the.md#c39sa43---write-a-claim-that-travels-from-a-pattern-to-a-case)).

**Can we count on finishing if we try again?** Suppose the list of situations is finite, the performer knows which situation holds at each step and each situation records everything that affects success, available steps and possible outcomes. Each offered step finishes and has at least one possible outcome. Mark the situations in which the required result is already in hand. In each round add those in which the performer can choose a step whose every allowed outcome was marked before this round. Keep such a step. Where the method dictates the step, test that step with all its possible outcomes.

Following the recorded steps decreases the round number until the job is complete. Count finished situations as round zero. The first round in which we can mark a situation gives the fewest steps we can promise in the worst case. A shorter guarantee would have to start with a step that already qualified in an earlier round. When no new mark is possible, every step from an unmarked situation can leave us in one. We can get stuck or keep missing the result indefinitely if those choices remain possible. Include any limit on repetition or remaining time in the situation before drawing that conclusion (§5.1).

**What do we have to keep before we ask?** Hold the reply and everything else the recipient can use fixed. Which original inputs could have led here? If no single continuation works throughout that group, some earlier distinction must survive or the request must change. To find a useful distinction, try recovering from a completed solution a quantity that would let you perform the missing operation. If the recipient can extract it from any solution, a way to construct a solution would also give a way to obtain that quantity. Now try the converse. Can you obtain that quantity before asking and use it with any reply to finish? For a choice that reverses when the input is reversed, look for a property observable in advance that singles out the required result among the alternatives. To check what to retain when other information will arrive later, [work out the rule each message must convey](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943413---what-can-i-prepare-without-knowing-the-answer).

Separate any operation you devised from what the description supplied. Did the request prescribe this reply or did the supplier select it? Recover the actual request, available alternatives, selection rule and evidence of the choice (A.3.1.MR §4.2.1). Then follow the reply into the operation that used it. If the job permits occasional failure, assess the proposed procedure against that allowance.

#### B.5.RC:4.5 - Establish the property and continue

Recover why the constructed object has the property specified in the task or needed for the next use. If both matter, establish both. An auxiliary construction can make the argument possible; an established property can permit the next construction step. Use B.5.RA when the argument is present but its reasoning remains unclear.

The stopping point can be:

- the required object and a sufficient account of the property being used;
- an answer about existence or impossibility, with the grounds that establish it, when that was the question;
- a conditional construction whose unresolved condition matters to the next decision;
- an identified missing input or operation, with enough context to obtain it.

Select the support needed for that next use under C.11.DUA and the relevant subject method. A design calculation, mathematical proof and trial assembly answer different questions. Use an existing result where it supplies the needed support. Carry out any demonstration or delivery still owed.

An explanation to a collaborator should let them continue from the recovered result or address the localized gap. Use the drawing, expression or conversation when it carries that information.

### B.5.RC:5 - Archetypal Grounding

#### B.5.RC:5.1 - Recovering an equilateral-triangle construction

A reader has two distinct points A and B in the Euclidean plane and needs an equilateral triangle on side AB. The description says to draw two circles, each centred at an endpoint and passing through the other endpoint, and use an intersection as the third vertex.

The reader recovers three operations: draw a circle with the given centre and radius; select a common point of the two circles; join two given points by a segment. Finding the third vertex requires both circles. Joining two points by a segment requires both points at once. Drawing the first segment leaves its endpoints available (§4.3). The final triangle requires that vertex together with A and B. The two circles share the segment length AB as radius.

For a small case, place A at (0,0) and B at (2,0). The circles have equations x²+y²=4 and (x−2)²+y²=4. Subtracting gives x=1, and substitution gives y²=3. Thus the two common points are (1,√3) and (1,−√3). Selecting C=(1,√3) supplies the vertex above AB. Joining A to C and B to C completes the construction.

The property follows from how C was obtained: AC and BC are radii of circles of radius AB, so AC=BC=AB. The coordinate calculation also supplies the intersection in the Euclidean-plane account used for this case. A description formulated under a different set of construction rules must obtain that intersection under those rules.

To see why the same two-circle construction works for any two distinct endpoints in the Euclidean plane, use their midpoint as origin and AB as the horizontal axis. For a side of length d, the circle equations give a horizontal coordinate of zero and a vertical coordinate of either √3 d/2 or −√3 d/2. Both points are at distance d from each endpoint. Either point answers an order for one triangle. An order for every possible third vertex needs both, and the circle equations give only those two. Coincident endpoints cannot be the side of a nondegenerate triangle.

**Who chooses the vertex in this example?** A geometry service receives the two endpoints and returns either third vertex C. We need both. Calling twice can give C twice. Both vertices lie on the perpendicular bisector of AB, equally far from its midpoint M on opposite sides. Continue CM past M by the same length. The other vertex is `2M − C`. One reply and the midpoint suffice.

Suppose the recipient keeps each answer but has no construction operations beyond asking for another vertex. If the service must give different answers on successive calls for this side, having one answer puts us one call from completion. From the start, two calls suffice and one cannot. If the service may keep repeating its answer, having one answer still allows a return to the same situation. No number of calls suffices for a guarantee (§4.4.1).

Restore the geometric operations. What if the recipient gets only the coordinates of C? Compare the side from (0,0) to (2,0) with that from (0,2√3) to (2,2√3). Either can yield (1,√3). The missing vertices are (1,−√3) and (1,3√3) respectively. The recipient cannot always recover the pair. Any information that does suffice with C must also let the recipient recover M, the midpoint of that pair.

Change what the sender may ask (§4.4.1). Both parties know the two possible sides, but only the sender knows which one the order concerns. The service’s reply is the only communication to the recipient. The sender may now ask about a translated side. Leave the first side alone and move the second four units to the right. Either answer for the first has x = 1 and either answer for the second has x = 5. The recipient sees only the reply. For x = 5, shift it back four units. The original side is now known in either case. Use its midpoint to recover the other vertex. This construction relies on knowing the two possibilities and agreeing on the requests in advance.

**Now return to sending the original endpoints.** The recipient now retains the midpoint M and receives C for that original side. Allow any two distinct endpoints and require the vertex on the left going from A to B. Reverse A and B. The service may send the same C, and M stays fixed. The required vertex switches. Even the complete pair loses the direction we now need.

One additional yes or no suffices, even if recorded before calling. With shared oriented axes and exact comparisons, turn the arrow AB a quarter turn to the left. Does it point up, or right if horizontal? Save that answer. The two arrows from M to the possible vertices point in opposite directions. Exactly one matches the saved answer. Use C if MC matches and `2M − C` otherwise.

**Back to the method.** A change that defeats recovery can suggest the operation to add. Here reversing the input shows what must be distinguished. Reversing the arrow from the midpoint constructs the other answer. The service decides which vertex we see. The retained direction lets us choose which vertex we use (§4.4.1).

#### B.5.RC:5.2 - Recovering a display-stand assembly design

A team receives a drawing of a display stand and a base, upright and panel. The organizer wants a stand made to the drawing and asks whether its complete packed kit meets a 10 kg carrying limit. The drawing shows how to join the upright to the base and attach the panel to the mounted upright. Each operation requires matching fittings.

Work back from the mounted panel. It requires a compatible panel and an upright already connected to the base. Work forward on the supplied parts. The base and upright fit, but the supplied panel has a different fitting. That prevents assembly with this set. If the drawing specifies a particular panel, obtain the matching specified part. If the organizer permits alternatives, a compatible panel or an adapter may also be considered. Two panels can fit the same upright yet put different loads on its base. An adapter adds a part and a joint. Check each changed connection. Trace the load from the panel through the proposed joints to the base. Compare the load at each with what it can carry in that arrangement. Check any separate limits in the drawing as well.

Suppose the specified panel arrives and its fittings match. The team can now give the assembly sequence. For the carrying decision, identify everything that must travel together. Suppose the verified upper bounds for the base, upright, replacement panel, fittings and case sum to 9.5 kg and cover the complete kit. This shows before packing that the kit is within the 10 kg limit, even if the exact packed mass is unknown. A request confined to how the parts connect can end with the sequence. Delivery of an assembled stand still requires someone to assemble and deliver it.

**Change the supply agreement.** The organizer now accepts either of two panels. The supplier sends one. The crew must pack the adapters before learning which panel will arrive. Either panel fits with a universal adapter. Each also fits with its own dedicated adapter. These are the only ways to fit the parts. Assume every fitting combination of panel and adapter keeps the loads within the limits at the joints and base, all kits under consideration meet the carrying limit, and the crew can recognize the panel before fitting.

For each panel, either the universal adapter or its own adapter suffices. Combining the lists for both panels gives two ways to pack with nothing to spare. Take the universal adapter alone or both dedicated adapters (§§4.3, 4.4.1). Now suppose the crew must permanently fit exactly one adapter before seeing the panel. Packing both dedicated adapters no longer solves the problem. Only the universal one can be fitted in advance with a guarantee of success.

### B.5.RC:6 - Bias-Annotation

A fluent description can hide an unfamiliar operation behind a familiar verb. Keep attention on what the operation takes, permits and produces. Conversely, a formal description can make an existence claim look like an executable recipe; use the next task to decide whether a witness or construction procedure is needed.

A diagram can hide a prerequisite for the next operation. In §5.1 the reader can trace which property of the circles makes the next construction possible. In §5.2 the reader can check which fittings must work together.

### B.5.RC:7 - Conformance Checklist

For the construction being recovered:

1. The requested object, property or reproduction determines what may vary and whether to work directly on the original or through a smaller case.
2. Starting objects are distinguished from the intermediate objects to be produced.
3. Each operation needed by the case has recoverable inputs, application conditions and output. Where the construction depends on which output occurs, the performer can make the required selection or handle the alternatives to the extent the job requires.
4. Joint prerequisites, shared objects and alternative constructions retain their different effects.
5. The forward construction reaches a useful result or locates the input or operation that prevents it.
6. The property claimed of that result has the support its use requires; a broader claim retains its broader support question.
7. An invented addition is identifiable as an addition, and the next collaborator can use the result or act on the gap.

Apply these questions to the work done. Write a separate account only when its recipient needs one.

### B.5.RC:8 - Common Anti-Patterns and How to Avoid Them

| Failure in the situation | Repair |
| --- | --- |
| Repeating “construct an object with property P” when the obtaining operation is missing | Recover the last producing operation and trace its prerequisites to available inputs. |
| Flattening a construction into a list that loses a shared object or a joint condition | Start a step only with its inputs available together. Check what remains for the other uses. |
| Filling an omitted operation with a plausible guess and attributing it to the source | Name the addition and establish how it works, or return to the source for the missing operation. |
| Relying on the provider to repeat the example’s choice | Substitute another permitted answer. If it would defeat the construction, change the request or develop a way to use that answer. |
| Treating a successful small case as a result for all inputs | Recover which conditions carry the general argument and which belong only to the trial. |
| Continuing source reconstruction after the intended use is possible | Use the recovered construction; reopen only for a further question that requires more. |

### B.5.RC:9 - Consequences

The practitioner can turn a compressed account into an obtainable result and a division of further work. A specialist request can name the missing operation and its inputs rather than ask for a second explanation of the entire source.

Recovery may expose a gap in the source or in the reader's preparation. It also costs more than directly using an understood construction. The stopping rule preserves that cheaper route and allows a useful conditional result.

### B.5.RC:10 - Architectural Rationale

Backward recovery and forward construction answer complementary questions. The backward direction reveals what the desired result requires. The forward direction tests whether the available inputs and operations can supply it. Either direction alone can leave a gap: a plausible plan may lack an executable step, while available operations may produce objects irrelevant to the question.

The method follows the construction's dependency structure. One intermediate object can support several later steps, and several objects can be required jointly. Preserving these relations makes the construction intelligible and helps divide its execution among performers. The receiving operation determines what a collaborator needs to supply.

A construction can supply an object whose properties we need to establish. The argument for a property can in turn justify the next operation or show where the construction must change (§§4.2, 4.5). In §5.1 the radii establish equality of the sides. In §5.2 the fit permits assembly, but the loads and the carrying limit can still call for a different design.

B.5 coordinates these contributions within inquiry. C.39.INV develops a missing operation from the effect needed and the means at hand. C.29.2 develops a computational formulation, and A.6.3.RT prepares an operative expression.

### B.5.RC:11 - SoTA-Echoing

**Constructive and propositional accounts.** Rodin's [One Mathematic(s) or Many? Foundations of Mathematics in Today's Mathematical Practice](https://arxiv.org/html/2301.08131v1), especially its discussion of Euclid's operations and problems, treats object-forming procedures and reasoning about their properties as connected contributions to mathematical practice. This pattern adopts that connection in :4.2–:4.5. It leaves the choice of mathematical foundations to the account being used. A propositional existence result remains sufficient when that is the required result; obtaining an instance calls for the corresponding construction.

**Which problem can we solve by solving another?** Adapt the direction of reduction in Rodin's [*Kolmogorov's Calculus of Problems and Its Legacy*, §2.1, pp. 6–7](https://philomatica.org/wp-content/uploads/2023/07/kolmoeng.pdf) (2023 manuscript). Even if the two existence claims imply one another, the recipient may need an operation to obtain one solution from the other. Recover that operation at each dependency (§4.3).

**One call, several possible replies.** In [*Weihrauch Complexity in Computable Analysis*, Definition 3.1 and Figure 1](https://arxiv.org/pdf/1707.03202#page=8), Vasco Brattka, Guido Gherardi and Arno Pauly distinguish two ways to solve a computational problem with one use of another. The first computation prepares the query. The computation that turns the reply into a solution may have access to the original input. In the strong version it receives only the reply. The construction must work with any function that maps each valid input representation to a representation of a permitted answer (a *realizer*). We adapt the two tests in §4.4.1. A failure with one request can suggest a different one (§5.1). The triangle construction assumes exact comparisons where stated. It makes no general computability claim about arbitrary real coordinates.

**What could go wrong on repetition?** In [*Guarded commands, non-determinacy and formal derivation of programs*, §3](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html), Edsger W. Dijkstra derives requirements for proper termination with the desired result under any enabled choice. Adapt the bound on repetitions in §3.3. In §4.4.1 the performer may also choose the step before the service chooses an outcome. A successful trial can conceal an endless series of failures. Examining the possible outcomes takes additional work when a guarantee matters.

**Recovering a construction.** Suppose we find a way of producing an object and establish that some object of this kind will do. Can the supplier produce one of the suitable ones on request? If we need a guarantee and the supplier can choose, work back from the receiving step to what must hold for **every** reply. Try narrowing the request or converting the reply (§4.4.1). Use a known construction directly when it already meets these conditions.

Reconsider this method when another supplies the missing operation more reliably at comparable effort for the same unfamiliar construction and reader preparation.

### B.5.RC:12 - Relations

- **B.5:** selects construction recovery as one contribution to inquiry and connects its result with further reasoning.
- **B.5.RA:** recovers the argument for a property that construction or later use needs.
- **B.5.MPC:** uses recovered constructions while connecting physical, mathematical and computational reasoning.
- **A.6.3.RT:** helps change the representation when the inspector needs another operation on the recovered construction. A.6.3.RT.OE supports making an expression under an available notation.
- **C.29.1 and C.29.2:** supply mathematical result transfer and computational formulation when those are the missing constructions.
- **C.39 and C.39.INV:** supply search and invention where recovery exposes a missing operation.
- **C.11.DUA:** selects the additional checking or information worth obtaining for the intended use.

### B.5.RC:End
