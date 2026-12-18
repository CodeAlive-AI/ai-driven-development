## B.5.RC - Recover a Construction from Its Description

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.RC:1 - Problem frame

Use this pattern when a description points to a result you need, but you cannot recover how to obtain it from what is available. You may be reading a mathematical construction, an assembly method or a way to transform data. The difficulty is in the connection between starting material, allowed operations and the required result.

Here, a **construction** is a way of obtaining an object by applying operations to given objects. In a mathematical construction, those operations form mathematical objects. In an assembly method, they may produce a design or a physical assembly; identify which result the description promises. The relevant practice supplies the operations and their application conditions.

**First useful move.** Name the result needed for the next use. Find an operation that could produce it and follow its prerequisites back to available starting material. Work forward on the actual inputs or on a smaller case that preserves the missing connection.

This method needs access to the description and enough subject knowledge to interpret its objects and rules. Use an adequate known construction. If the task is to invent a method where no usable account is available, use C.39 for that development; a missing operation discovered here can become its input.

### B.5.RC:2 - Problem

A reader can recognize the name of a result and repeat its desired properties while remaining unable to construct it. The source may compress several operations into one verb, leave a prerequisite implicit or describe a property without giving a procedure that produces an instance.

Execution then fails at the first unprovided intermediate result. Guessing a plausible step can make the example work while changing the method being recovered. Repeating the requirement leaves the difficulty in place.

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

Recover the construction in two connected directions: from the required result toward its prerequisites, then from the available inputs toward a result. Keep the needed property in view throughout. The following actions form an order; return to an earlier action when a missing condition changes the construction.

#### B.5.RC:4.1 - Fix the result and starting situation

Say what the next user needs to obtain and what they will do with it. Recover the conditions that distinguish a usable result: for example, a triangle on a supplied side, a display design that uses the supplied fittings, or data in the format required by a calculation.

Identify what the task supplies and what it leaves you to construct. For an exact reproduction, recover which objects, operations or resulting features must be the same. When an equivalent result is allowed, work back from the property its recipient needs. For a display stand, two panels that fit the same upright may put different loads on its base. Follow that difference as far as it affects the requested design. If proving existence settles the question, the proof can finish the work. If a particular object is due, locate the operation that can produce it.

Use the actual input when it exposes the missing operation. A smaller case is useful when it retains the troublesome dependency and makes the operation easier to recover.

#### B.5.RC:4.2 - Recover the operations

Read the description for ways of forming, transforming or combining the objects. For each operation needed by the case, recover:

- what it takes as input;
- the conditions under which it can be used;
- what it produces.

This information can appear in a definition, diagram, earlier construction or convention used by the source. A verb such as “combine” is enough only when its operation is recoverable. Otherwise ask which parts are combined and how.

In a mathematical account, include the formation and equality rules that the construction uses. A rule for forming an object and a claim about its properties do different work: the first supplies an object for a later operation, while the second may justify applying that operation. Both can be needed.

Use the rules of the account being recovered. For a physical assembly, a joining operation may require compatible fittings and available components. For a mathematical expression, using one value at two places depends on the rules of that expression. Recover the relevant condition where the construction relies on it.

#### B.5.RC:4.3 - Follow prerequisites backward

Start with an operation that produces the required result. Ask what must be available just before it can be applied. Repeat for any prerequisite not supplied.

Keep **joint prerequisites** together: drawing a segment between two points requires both points. Keep **alternative constructions** separate: either one complete construction or another may produce an acceptable result. Where several later steps use an intermediate object, retain that shared dependency instead of creating several unrelated objects.

Stop tracing a branch when it reaches an available input or an understood subconstruction whose starting inputs are available. The resulting dependency structure may have shared parts and alternatives. Draw it when that helps retain them; the structure does not have to be expressed as a graph.

If tracing returns to a result that it requires, examine the source. It may describe an iterative construction with a starting value and stopping rule, a simultaneous problem with a separate solving method, or an omitted prerequisite. Recover that method or prerequisite before treating the circular description as executable steps.

A missing operation gives a focused question: “How is this intermediate object obtained under these conditions?” Return to the relevant source passage or specialist with that question. When you propose an operation yourself, treat it as a contribution to the construction and establish the conditions for using it.

#### B.5.RC:4.4 - Carry the construction forward from its inputs

Begin with the available inputs. Apply an operation when its prerequisites and conditions hold, retaining the output needed by later operations. At an unfamiliar transition, write, draw or perform enough of it to see what changes.

If the construction uses a notation you can read but cannot operate with, use A.6.3.RT to prepare a usable expression under its rules. If interpreting the notation remains the difficulty, obtain that missing preparation. A more legible expression helps only when it preserves the relation required by the operation.

If the source guarantees that a suitable object exists, does it also give you a way to obtain one? If you already have a result that meets the present need, use it. When you must be able to repeat the construction, look for a choice hidden in the example. Could the operation have produced something else?

Retain the difference between the construction being described and the trial. One successful trial can reveal the method and expose a gap. A claim about a whole class of inputs additionally needs the argument or other subject support appropriate to that claim.

##### B.5.RC:4.4.1 - Who gets to choose the result of an operation?

Try replacing the result in the example with another one the operation allows on the same input. Where would your construction first fail? If the performer can select the result, recover how to make that selection. If a service can return either result, the performer may be able to reject the unsuitable one and still have no way to get the other. Could every retry return the same answer?

**When you need a guarantee**, start with a request you can actually make. Establish that the service will answer in time or show how to finish even if it does not. Can you use every answer it may give to that request (C.39.SA §4.3)? If one would defeat the construction, work back from that answer in two directions.

* **Before asking**, what makes that answer permissible? Find the part of your request that lets the supplier offer it. How would you have to change that part to rule out this answer and others that fail for the same reason? Check that you may make the new request, that it still has a solution and that every remaining answer works for the original task.
* **After receiving the answer**, what property does it still have? What operation could use that property to produce what you need? Try the operation on the other answers too. If you would act differently, how would you tell when to do so? Try using just what reaches the performer. To find what to keep from the original input, imagine you have finished. What could you recover from the required result that the performer could have lost along the way? Can you put that information back, and would it suffice together with the reply?

You can change both the request and how you use the reply. To find a gap, look for different jobs that could reach the performer with the same information. A procedure using only that information must work for the whole group. If it cannot, ask where someone can still distinguish the jobs and use that distinction in time (C.39 §4.3.4). If you devised the request or conversion yourself, distinguish it from what the source supplied. Establish why it works under the allowed operations. If the job permits occasional failure, assess the proposed procedure against that allowance.

#### B.5.RC:4.5 - Establish the property and continue

Recover why the constructed object has the property the next use requires. An auxiliary construction can make the argument possible; an established property can permit the next construction step. Use B.5.RA when the argument is present but its reasoning remains unclear.

The stopping point can be:

- the required object and a sufficient account of the property being used;
- an answer about existence or impossibility, with the grounds that establish it, when that was the question;
- a conditional construction whose unresolved condition matters to the next decision;
- an identified missing input or operation, with enough context to obtain it.

Select the support needed for that next use under C.11.DUA and the relevant subject method. A design calculation, mathematical proof and trial assembly answer different questions. If an existing result supplies the needed support, use it.

An explanation to a collaborator should let them continue from the recovered result or address the localized gap. Use the drawing, expression or conversation when it carries that information.

### B.5.RC:5 - Archetypal Grounding

#### B.5.RC:5.1 - Recovering an equilateral-triangle construction

A reader has two distinct points A and B in the Euclidean plane and needs an equilateral triangle on side AB. The description says to draw two circles, each centred at an endpoint and passing through the other endpoint, and use an intersection as the third vertex.

The reader recovers three operations: draw a circle with the given centre and radius; select a common point of the two circles; join two given points by a segment. The third vertex requires both circles. The final triangle requires that vertex together with A and B. The two circles share the segment length AB as radius.

For a small case, place A at (0,0) and B at (2,0). The circles have equations x²+y²=4 and (x−2)²+y²=4. Subtracting gives x=1, and substitution gives y²=3. Thus the two common points are (1,√3) and (1,−√3). Selecting C=(1,√3) supplies the vertex above AB. Joining A to C and B to C completes the construction.

The property follows from how C was obtained: AC and BC are radii of circles of radius AB, so AC=BC=AB. The coordinate calculation also supplies the intersection in the Euclidean-plane account used for this case. A description formulated under a different set of construction rules must obtain that intersection under those rules.

To see why the same two-circle construction works for any two distinct endpoints in the Euclidean plane, use their midpoint as origin and AB as the horizontal axis. For a side of length d, the circle equations give a horizontal coordinate of zero and a vertical coordinate of either √3 d/2 or −√3 d/2. Both points are at distance d from each endpoint. Either point answers an order for one triangle. An order for every possible third vertex needs both, and the circle equations give only those two. Coincident endpoints cannot be the side of a nondegenerate triangle.

The Euclidean account supplies the circle and segment operations and their justification.

**Variation on the triangle example. Who chooses the vertex?** Suppose a geometry service takes the two endpoints and returns either possible third vertex C. We now want both vertices. Calling twice can give us C twice. What does C tell us about the other point? Both points lie on the perpendicular bisector of AB, equally far from the midpoint M and on opposite sides of it. So continue the segment CM past M by the same length. In coordinates the other vertex is 2M − C. With this operation available, one reply and the midpoint suffice.

Could the recipient do this with the returned point alone? For a counterexample, compare the side from (0,0) to (2,0) with the side from (0,2√3) to (2,2√3). The service may return (1,√3) for either. The missing vertex is (1,−√3) for the first and (1,3√3) for the second. A recipient who receives only the point cannot always return the correct pair. The midpoint can be recovered from the pair itself. Given C, any information that lets us construct the pair must therefore let us recover M as well.

**Back to the construction.** To find what to keep, try working backward from a completed result. What could you recover from it that the intermediary might have discarded? Check both that the recipient can recover it and that it suffices for the remaining operations. Here the midpoint passes both tests together with C. For a single vertex either reply was enough.

#### B.5.RC:5.2 - Recovering a display-stand assembly design

A team receives a drawing of a display stand and a base, upright and panel. The organizer wants a stand made to the drawing and asks whether its complete packed kit meets a 10 kg carrying limit. The drawing shows how to join the upright to the base and attach the panel to the mounted upright. Each operation requires matching fittings.

Work back from the mounted panel. It requires a compatible panel and an upright already connected to the base. Work forward on the supplied parts. The base and upright fit, but the supplied panel has a different fitting. That prevents assembly with this set. If the drawing specifies a particular panel, obtain the matching specified part. If the organizer permits alternatives, a compatible panel or an adapter may also be considered. An adapter adds a part and a joint. Check each changed connection and any load requirement it affects under the proposed arrangement.

Suppose the specified panel arrives and its fittings match. The team can now give the assembly sequence. For the carrying decision, identify everything that must travel together. Suppose the verified upper bounds for the base, upright, replacement panel, fittings and case sum to 9.5 kg and cover the complete kit. This establishes the mass requirement before packing, even if the exact packed mass is unknown. A request confined to how the parts connect can end with the sequence. Delivery of an assembled stand still requires someone to assemble and deliver it.

### B.5.RC:6 - Bias-Annotation

A fluent description can hide an unfamiliar operation behind a familiar verb. Keep attention on what the operation takes, permits and produces. Conversely, a formal description can make an existence claim look like an executable recipe; use the next task to decide whether a witness or construction procedure is needed.

Examples can also narrow the apparent method. The circles in :5.1 and fittings in :5.2 supply different subject operations. The common move is recovering and using their prerequisites, including the property needed for continuation.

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
| Flattening a construction into a list that loses a shared object or a joint condition | Preserve those dependencies and perform each operation only when its inputs are available together. |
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

Construction and reasoning about properties remain connected. In the triangle case, the construction creates a common point and the circle properties establish equal sides. In the stand case, fitting conditions permit assembly, while load and carrying requirements can lead to design revision. This relation warrants cooperating methods for construction recovery and argument recovery.

B.5 coordinates these contributions within inquiry. C.39 develops a missing method, C.29.2 develops a computational formulation, and A.6.3.RT prepares an operative expression. Their results can supply a missing step here.

### B.5.RC:11 - SoTA-Echoing

**Constructive and propositional accounts.** Rodin's [One Mathematic(s) or Many? Foundations of Mathematics in Today's Mathematical Practice](https://arxiv.org/html/2301.08131v1), especially its discussion of Euclid's operations and problems, treats object-forming procedures and reasoning about their properties as connected contributions to mathematical practice. This pattern adopts that connection in :4.2–:4.5. It leaves the choice of mathematical foundations to the account being used. A propositional existence result remains sufficient when that is the required result; obtaining an instance calls for the corresponding construction.

**Problem reduction.** Rodin's [Kolmogorov's Calculus of Problems and Its Legacy](https://philomatica.org/wp-content/uploads/2023/07/kolmoeng.pdf), in the 2023 author manuscript's discussion of reductions among problems, supplies an earlier account of solving one problem through solutions to others. The present method uses that idea for prerequisite recovery, including joint and alternative contributions. It does not require the reader to adopt intuitionistic logic for every subject.

**One call, several possible replies.** In [*Weihrauch Complexity in Computable Analysis*, Definition 3.1 and Figure 1](https://arxiv.org/pdf/1707.03202#page=8), Vasco Brattka, Guido Gherardi and Arno Pauly distinguish two ways to solve a computational problem with one use of another. The computation that turns the reply into a solution may have access to the original input. In the strong version it receives only the reply. The construction must work with any function that maps each valid input representation to a representation of a permitted answer (a *realizer*). In [*Guarded commands, non-determinacy and formal derivation of programs*, §3](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD472.html), Edsger W. Dijkstra derives requirements for proper termination with the desired result under any enabled choice. Section 4.4.1 draws on both arguments. Its questions about delivery, authority to alter a request and the information available to the recipient concern the actual arrangement of work. The triangle example fixes what the service receives. Its counterexample concerns that arrangement, leaving other encodings of a request open.

**Bounded method choice.** For a compressed construction whose result is needed, compare a linear paraphrase of the source with backward prerequisite recovery followed by a small forward construction. The triangle case requires two circles together; the stand case exposes the unmatched fitting before a complete display exists. The second method is selected because it makes those dependencies actionable. If the source provides an executable construction understood by the reader, direct use is cheaper.

The recovered procedure and the stand example are the present synthesis. Reconsider the backward-then-forward approach when, for the same unfamiliar construction and reader preparation, another recovery method supplies the missing operation more reliably at comparable effort.

### B.5.RC:12 - Relations

- **B.5:** selects construction recovery as one contribution to inquiry and connects its result with further reasoning.
- **B.5.RA:** recovers the argument for a property that construction or later use needs.
- **B.5.MPC:** uses recovered constructions while connecting physical, mathematical and computational reasoning.
- **A.6.3.RT:** helps change the representation when the inspector needs another operation on the recovered construction. A.6.3.RT.OE supports making an expression under an available notation.
- **C.29.1 and C.29.2:** supply mathematical result transfer and computational formulation when those are the missing constructions.
- **C.39:** develops a missing way of working from the localized problem.
- **C.11.DUA:** selects the additional checking or information worth obtaining for the intended use.

### B.5.RC:End
