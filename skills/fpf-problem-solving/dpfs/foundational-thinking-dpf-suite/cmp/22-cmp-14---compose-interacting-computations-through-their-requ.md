## CMP.14 - Compose Interacting Computations through Their Required Observations

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### CMP.14:1 - Problem frame

**Use this when** computations that work separately must run together, but shared state, communication or scheduling can change their results. You need to construct their interaction, repair a failing interleaving, or replace a component while retaining the behavior on which the rest relies.

Start from what the recipients must observe and what may occur between their observations. If the components are given, recover their operations and interaction. When their boundaries are yours to design, try dividing the work, then let each part meet its local promise. What state, event or responsibility must they share to make the combined observation possible? Move a boundary, keep a common revision, or add an interaction where the separate results lose that relation. This applies to concurrent algorithms and protocols, including computations performed by cooperating software agents. The implementation language, machine and operating environment determine which operations are available and which failures the composition must allow for.

The first useful result is a composed procedure with a trace or invariant explaining how it obtains the required observation, or a counterexample that identifies the interaction to change. A small shared-state example needs only a few explicit steps. A general guarantee over an implementation needs the corresponding memory, scheduling and failure assumptions.

Use ordinary sequential composition or dependency scheduling when completed outputs suffice and no relevant interference remains. If the algorithms are already adequate and only their physical communication or timing is unresolved, trace a message from the sending operation to the point where the recipient can use it. Use C.29.3 to check whether the actual connection supplies the delivery and timing assumed in the argument. An organizational division of work needs its own account of actual roles, capabilities and authority; a computational model can help compare it once that correspondence is established.

### CMP.14:2 - Problem

How can separately useful computations be connected so that their possible interactions produce the required behavior, and what must change when one component's assumptions fail?

Two correct increments can lose an update. Retrying a request can repeat its effect. Individually finite operations can wait forever for one another. A replacement that returns the same final value can expose a different intermediate state to its neighbors. These failures concern the composition, so executing each component alone does not expose them.

### CMP.14:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Local reasoning and interference | A component's facts must survive the environment steps allowed between its own steps. |
| Independence and coordination cost | Isolation can simplify reasoning while synchronization, copying or serialization adds work. |
| Final result and observed history | Calls, replies and intermediate effects can distinguish executions with equal final values. |
| Excluding failure and ensuring progress | An execution can avoid every prohibited state yet never return a required answer. |
| Abstract operation and available primitive | A convenient atomic step requires an implementation or a justified coarser observation. |

### CMP.14:4 - Solution

**Choose the observations; expose the interactions; construct compatible steps; find the failing order or invariant; repair the protocol; establish progress under its actual assumptions.**

#### CMP.14:4.1 - Specify what the combined computation must make observable

State the allowed inputs and required results. Include the observations a receiving component can make while work is in progress, such as returned values, shared-state reads, messages, failures or completed operations. Distinguish a request from each attempt to transmit or execute it when retries are possible. Which observations must refer to the same revision, request or execution? Try the recipient’s operation with an intervening update. If the two observations can each be correct yet give a wrong result together, identify what has to agree. Preserve that connection or reconstruct it before use. If a person moves between teams, reports taken on opposite sides of the transfer can count that person twice or miss them altogether. To count people at one instant, use a revision that covers both teams at that instant or reconstruct both rosters for it. Count each person present then once. Separate reports as of each team’s own observation can still satisfy their respective promises.

Choose the required ordering. For a concurrent object, **linearizability** compares a history of calls and responses with legal sequential behavior. A finite history can contain pending calls. Append responses to any selected pending calls, then omit those still pending. Keep every originally completed operation, including its arguments and returned value. Seek a legal sequential order of the retained operations that respects every case where one operation returned before another was called. Each retained operation appears to take effect between its call and response in this extended history.

The appended responses belong to this comparison; they do not establish that the pending operations will return. Section :5.4 shows a pending call whose effect another operation has already observed. Other applications may accept weaker order, duplicate-tolerant combination or eventual agreement; use the property the receiving computation needs.

Also state required eventual events, such as a pending operation returning. An acceptable state or finite history does not alone settle that question. For a **safety property**, every violation has a finite prefix that no continuation can repair. For a **liveness property**, every finite prefix has some continuation satisfying the property. To guarantee a response, show that every execution allowed by the scheduling and delivery assumptions eventually supplies it for each call the promise covers (§4.5).

#### CMP.14:4.2 - Expose steps, shared state and the environment

Give each component its local state and point of execution. Identify shared variables, owned data, channels and the operations that connect them. For each elementary action, specify when it is enabled, what it reads and changes, and which other values remain unchanged.

Choose the granularity supported by the computational model. A source statement that reads and then writes a value may allow another component's step in between. If a compare-and-swap or transaction is assumed atomic, its availability and scope are part of the construction.

Under an interleaving shared-memory model, form the combined state from the components and shared store, and let an enabled component take one step at a time. Message passing adds channel states and send/receive transitions; rendezvous requires the participating steps together. Include the admitted environment transitions, such as message loss, duplication, restart or input arrival, where the required claim depends on them.

A real language or memory model may permit observations absent from simple interleaving. Recover its ordering and visibility rules before transferring the argument. The method can then change the synchronization or the model instead of concealing the missing premise.

#### CMP.14:4.3 - Derive a compatible invariant or interaction rule

Take an observation the recipient requires. Work back to the changes it must reflect and the events that count as committing them. Try interposing a neighbouring step between each read and its use. Use any resulting mismatch to propose a relation the combined steps must maintain. For example, the shared counter must equal the number of committed increments, a request identifier must have at most one committed effect, or a waiting computation must request only a resource later in an acquisition order.

Establish that relation initially and inspect each allowed transition that can affect it. Local predicates must survive permitted environment steps. **Rely/guarantee reasoning** makes this explicit: a component assumes a stated interference relation from its environment and establishes a stated relation for its own steps. Its neighbors' possible steps must fit that assumption. Check the step-level conditions and their initial basis; mutually assuming that the other component eventually succeeds supplies no initial progress.

When finite exploration is the chosen proof or diagnostic method, follow enabled interleavings until the required counterexample or a closed set covering the permitted runs is obtained. An established invariant may already prove the safety property over that entire set. CMP.4 supplies search and CMP.13 supplies a qualified abstraction when the state space is too large. A counterexample should retain enough state and ordering to reproduce the offending interaction.

When operations commute under the observations of interest, exploit that property: some orders can be combined or avoided in exploration. Check that both orders remain possible and leave the same relevant continuations. Include intermediate observations in the comparison. For progress claims, also account for any schedules and fairness conditions the reduction could hide. Equality of the final store is insufficient if a neighboring read distinguishes the swapped operations.

#### CMP.14:4.4 - Change the interaction that causes the failure

Construct a repair from the failed premise. Common choices have different costs:

| Exposed difficulty | Constructive choice | Cost or condition to retain |
| --- | --- | --- |
| An intervening write invalidates a read | Use a single indivisible operation if available, or validate and update atomically. On mismatch reread and recompute. | The primitive must cover the relevant state; retries have a progress cost. |
| Intermediate state is observed inconsistently | Serialize the affected operation, protect its critical region or publish an immutable result. | Waiting, ownership or retained copies replace the former interference. |
| A repeated message repeats an effect | Identify the logical request and combine effect application with remembering its result. | Keep the identifier and result while any attempt or duplicate can still arrive. Rely on repeatability alone only if intervening work cannot make the retry change the required effect or reply. |
| Components wait in a resource cycle | Order all resources and require each new acquisition to rank strictly above every resource still held. In a cycle each wait would lead to a higher rank and eventually back to the starting rank. | Cover every participating acquisition. Fair access and eventual release need their own grounds. |
| The cost of the proposed coordination threatens the intended use | Determine whether a cheaper implementation can still supply the promised observation. If the observation itself must change, establish what the existing commission already permits. For a change outside those terms, obtain the decision of whoever holds that right, including a joint decision when required. | Establish what the receiving algorithm can conclude under the agreed result specification. |

For a repair, use the original failing trace to explain the changed behavior when that trace is available and informative. Justify the property over the interaction family the receiver needs. A new composition may admit a direct argument from its transition rules before any run has taken place.

#### CMP.14:4.5 - Establish the progress actually promised

Identify what can enable and execute each required next step. A component may wait for another component, a message or a resource. A finite dependency with an available first move differs from a cycle in which every participant waits.

Choose only scheduling and delivery assumptions the intended use can support. **Weak fairness** excludes postponing an action forever once it remains continuously enabled. **Strong fairness** also excludes postponing an action forever when it becomes enabled infinitely often. Name the action or action family: fairness for an entire process does not make every branch of its code fair.

Use those assumptions with a progress measure or a dependency argument. From a state with the call pending, what can happen before the reply? Suppose the graph is finite and every path can continue until it either runs for ever or has no next step, and all such executions are allowed, with no fairness restriction. Follow every step until this call gets the promised reply. Keep reply steps as successful exits. Count a cancellation as a reply only if the promise accepts that response. Keep tracking the obligation even if the system loses its record of the call. A reachable state with no next step at all while a reply is still owed, or a reachable cycle that can repeat while it remains owed, defeats the promise. Include waiting as a step if it can last indefinitely. In the absence of both failures the graph before the exits is acyclic. Working back from the replies, bound the steps to a reply by one plus the largest bound after a possible next step, counting zero steps after a reply. Check every way the call can become pending. Where scheduling restricts paths, check that a proposed failure is still admitted. Even with eventual service, postponement can have no uniform bound. A bound on elapsed time additionally needs timing and resource bounds. With a retry limit, the caller can return failure after the final unsuccessful attempt if each attempt ends or times out. That failure return leaves open whether the requested effect occurred.

Test the relevant lost-progress case: an unavailable participant, an indefinitely lost reply, a stopped lock holder or an unfair scheduler. Return the supported result or the unresolved execution status. If a delivery or scheduling premise is removed, check the newly admitted runs. Retain a promise of eventual response only if you can still show why every such run supplies it.

#### CMP.14:4.6 - Compare replacements through the composed observation

Relate the detailed execution to the promised higher-level operation. Some implementation steps may leave the chosen observation unchanged. To hide such a step, show that the coarser description still accounts for what can be observed or chosen afterwards (CMP.12 §4.5). Also check whether infinitely many hidden steps can prevent a required response.

For replacement, ask whether the new component introduces an observation the allowed context could not obtain before. Also check that any required outcomes remain available. When another participant chooses the next operation, use CMP.12 §4.5 to check each promised option at every relevant decision, including after hidden steps. Include context interactions, failure and progress when they are part of the required behavior. A final-value comparison is sufficient only for a receiving use governed by that value.

Return the constructed coordination procedure, the result it supports and the assumptions the next user must retain. If a supplier changes its operation, memory rule, failure behavior or response promise, reopen the dependent composition. Provide the required evidence and run any prescribed experiment. For optional work, use the common result-cost comparison and C.11.DUA §4.2. What would another experiment, proof or implementation add to the answer, its grounds or its use?

### CMP.14:5 - Archetypal Grounding

#### CMP.14:5.1 - Two increments need an operation that survives interference

Initially `x=0`. Two components each perform `r=x; x=r+1` once. Reads and writes are atomic, arithmetic uses unbounded integers, but the pair is not atomic. The required final result after both operations is 2.

One admitted execution is:

```text
A reads 0
B reads 0
A writes 1
B writes 1
```

The final value 1 violates the required result. Replace each increment by:

```text
repeat:
    v = read(x)
    if compare_and_swap(x, v, v+1) succeeds:
        return
```

Compare-and-swap tests the current value and, only if it equals `v`, changes it to `v+1` in one atomic action. A failed attempt leaves `x` unchanged.

The invariant is `x = number of successful compare-and-swap actions`. It holds initially; each success increases both sides by one, while reads and failed attempts change neither. Each component returns after its first success. Thus, when both return, `x=2`. A successful action supplies the point at which its increment takes effect in the sequential account.

If A and B both read 0, A can succeed first; B's stale attempt fails. B then reads 1 and succeeds with 2. For these two one-shot callers, each failed attempt is attributable to the other caller's success, so there can be at most one failed attempt before that caller completes. With both callers continuing to receive steps, both finish. A system with an unlimited stream of competing callers needs a different per-caller progress argument.

**Changed condition:** the environment supplies only a separate comparison and write. The old failing order is possible again. Use a primitive that combines them atomically or protect the read-modify-write region.

#### CMP.14:5.2 - A retry must refer to the same logical operation

A sender requests that a receiver add 5 to a stored counter. Initially the counter is 0. Messages may be lost or duplicated; the receiver continues running and retains its state. The receiver performs the addition, but the reply is lost. Blindly repeating the addition can leave 10 even though the sender requested one increment.

Assign a fresh identifier `k` before the first transmission of each logical request. Retry the original pair `(k, add 5)`. At the receiver, process the following as one atomic state transition:

```text
if k is already in completed:
    result = completed[k]
else:
    counter = counter + 5
    result = counter
    completed[k] = result
send reply(k, result)
```

Only the state-changing conditional must be atomic; sending the reply can occur afterward. The first request changes the counter to 5 and stores `completed[k]=5`. Every duplicate returns 5 without another addition. The invariant relates a remembered identifier to its one committed effect. Two separate requests to add 5 need different identifiers even though the payloads coincide.

At-most-once effect needs no promise that a message is eventually delivered. To promise a returned answer as well, suppose the sender keeps retrying, delivered requests are eventually processed, and each direction is a fair-loss channel: a message sent infinitely often is delivered infinitely often. The receiver answers each delivered request. These conditions ensure a reply eventually arrives. The result is a delivery-and-processing argument, not a deadline.

**Changed condition:** after applying the effect, the receiver can restart with the counter retained but `completed` lost. A later retry can again produce 10. Preserve the effect and its identifying result together across the admitted failure, for example through a durable atomic state update, or establish the retry condition in §4.4. Setting a value to 1 twice in succession leaves 1. A retry after another writer set 2 undoes that writer’s change. If another service performs the effect, it too must provide the guarantee. A local record alone leaves a gap at a crash.

#### CMP.14:5.3 - An acquisition order removes a waiting cycle

Two computations need exclusive resources `L` and `R`. A obtains L and waits for R; B obtains R and waits for L. Both acquisitions were locally valid, but neither computation can proceed to release its first resource.

Choose one strict total order, `L<R`, and require both computations to acquire L before R. More generally, each computation acquires resources in strictly increasing order and releases them after its finite protected work. It waits only for these resource acquisitions.

A resource-wait cycle would require a strictly increasing sequence of resource positions to return to its starting position, which is impossible. The construction therefore excludes deadlock of this acquisition form. A waiting computation can still be postponed indefinitely by unfair grants. A starvation-freedom claim additionally needs a suitable grant policy and progress by holders; a bounded waiting time needs further bounds on their work and scheduling.

**Changed condition:** introduce a callback while holding R that tries to acquire L. This violates the shared order and can restore a cycle. Move the callback outside the protected region or redesign the acquisition protocol and its argument.

#### CMP.14:5.4 - Include an observed effect of a pending call

An initially empty FIFO queue has this history: A calls `enqueue(7)` at t=1; B calls `dequeue()` at t=2 and receives 7 at t=3; A has not returned by t=4. Comparing only completed operations would leave a dequeue from an empty queue.

For the comparison, append A's response at t=5. The sequential order `enqueue(7); dequeue() returns 7` is legal. For example, their effects can be placed at t=1.5 and t=2.5, within their call/response intervals. This is a witness for the finite history; it supplies no promise that A will eventually respond when the program runs.

If there is no enqueue call at all, appending responses cannot invent one: a dequeue returning 7 from the empty queue remains invalid. If A instead returned at t=2 before B called at t=3, the sequential order must keep A before B. Pending-call completion thus preserves both the observed values and the order already imposed by completed calls.

### CMP.14:6 - Bias-Annotation

Sequential intuition can hide an interleaving between a read and its use. An atomic-looking API can hide a smaller implementation primitive. A successful retry demonstration can hide the uncertainty introduced by a lost reply or restart. Recover the transitions and observations the implementation permits before assigning the result of a simpler model to them.

### CMP.14:7 - Conformance Checklist

- The combined result includes the intermediate observations and eventual responses its recipients need. Observations that must refer to one revision, request or execution retain that connection in the joint history.
- The model states atomicity, visibility, communication and admitted environment changes where they affect the argument.
- Initial conditions and each relevant component or environment step support the shared invariant or protocol relation.
- A proposed repair changes the offending interaction and its general transition family.
- Progress uses named scheduling, delivery and failure assumptions; a finite timeout has its own qualified outcome.
- A replacement preserves the observations, choices and progress required by its receiving context, with physical realization checked where that correspondence matters.

### CMP.14:8 - Common Anti-Patterns and How to Avoid Them

| Tempting move | Failure | Useful repair |
| --- | --- | --- |
| Compose isolated correctness results | Another component invalidates a locally established fact. | Test the permitted interference against that fact. |
| Treat a read-modify-write statement as indivisible | Interleaving can lose an update. | Construct or justify the required atomic operation. |
| Infer failure of the effect from a missing reply | The effect may have happened before the reply was lost. | Use the request ID or other evidence linking the operation to this request. Return any established result and say what is still pending or unknown (§4.5). Retry only if the required effect and reply are preserved even if the earlier attempt completes (§4.4). |
| Infer eventual response from absence of a bad state | All participants may keep waiting. | Establish an enabled progression and its fairness conditions. |
| Assume each component progresses because the other does | The circular assumptions may admit no first move. | Derive progress from initial enabling and justified dependencies. |
| Hide a changed memory or crash model in an implementation detail | The former permitted executions no longer cover the implementation. | Reconstruct the affected interaction and preservation argument. |

### CMP.14:9 - Consequences

The reader can construct an interaction protocol, locate a failed order, and explain which whole-computation property follows. An invariant, counterexample or progress argument supports division of algorithmic work while exposing the assumptions shared across components.

Coordination can add waiting, retries, retained state or stronger primitives. Sometimes changing the required observation admits a cheaper useful composition. The improvement is conditional on the receiving computation accepting that changed result.

### CMP.14:10 - Architectural Rationale

Mathematical composition supplies an operation for combining descriptions. Computational composition must also establish how the resulting process runs and what other processes can observe. Interference makes a component's admissible context part of its meaning.

Which interaction can defeat the result? Trace a required observation to the steps that supply it. Try inserting another allowed step where it can upset their agreement. If it can, change the interaction that permits the mismatch (§§4.3–4.4). An atomic conditional update can prevent the use of a stale value. Remembering the request and result together with the effect can protect a retry. A common acquisition order can prevent a resource cycle. Justify allowed histories and progress separately. To compare working methods, trace what each participant reads, changes or waits for. Look for intervening changes and cycles of waiting. Where a request can be retried, follow it through assignment, action and acknowledgement. Check what another attempt could repeat and how the participants could recognise the first attempt and its effect.

### CMP.14:11 - SoTA-Echoing

How should local computations be combined without losing the required whole behavior? **Adopt** the separation of state/action description, refinement, progress and environment-dependent composition in Lamport's [*A Science of Concurrent Programs*](https://lamport.azurewebsites.net/tla/science-book.html), chapters 3, 4, 6 and section 8.2. It supports :4.2–4.6. Its composition discussion exposes the circularity of proving each component's eventual success by assuming the other's. A direct global invariant remains a serious simpler choice for small interacting systems; a component proof becomes useful when its explicit environment assumptions reduce repeated reasoning. The accepted cost is recovering those assumptions. Changes in observed behavior or progress premises reopen the choice.

When reasoning about a concurrent implementation by using an abstract atomic specification, **adapt** the composition-sensitive account in [Oliveira Vale, Shao and Chen](https://flint.cs.yale.edu/flint/publications/ctlinear-jacm.html). It relates linearizability, locality and observational refinement through explicit composition operations. For the observation and replacement questions in :4.1 and :4.6, identify the client context and establish that its observations with the implementation are permitted by the abstract specification. The specification may permit additional behavior. A short history/linearization-point argument is sufficient for :5.1; the richer algebra is useful when it reduces the work of proving the composition correct. It does not automatically preserve progress or supply an implementation. A new interaction context can reverse the choice.

Which interference may a component assume? **Adopt** the memory-model parameterization demonstrated by [Lahav and colleagues' rely/guarantee treatment of causally consistent shared memory](https://arxiv.org/abs/2305.08486) as a boundary on :4.2–4.3. Sequential interleaving is a convenient comparator, while weaker visibility needs a compatible semantics and reasoning rules. Retaining the simpler model is justified when the implementation supplies its conditions. Otherwise synchronization, the algorithm or the claimed observation must change.

When restart is admitted, **adapt** the explicit crash-aware observation in [*Linearizability with Crashes*](https://flint.cs.yale.edu/flint/publications/crashlin.html) for :4.2 and :5.2. A no-crash history can omit the retained-state distinction that recovery needs. A durable coordination protocol incurs persistence and recovery costs. If the task permits an uncertain result, returning it can cost less. Another option is to justify safe repetition under §4.4. The framework distinguishes forms of crash-aware correctness. Change the failure model or the effect's location and reconsider the corresponding claim.

### CMP.14:12 - Relations

- **MATH.17 and MATH.18:** supply composition of operations and interpretation between accounts; this method constructs their interacting computational execution.
- **CMP.3 and CMP.10:** supply dependency scheduling and data representations; interference can change the operations those representations must support.
- **CMP.4 and CMP.13:** supply exploration and qualified abstraction for the composed state or trace system.
- **CMP.12:** supplies interpretation and behavior-preserving translation when the component's executable description changes.
- **C.29.2 and C.29.3:** supply computational formulation and realization, including whether the modeled primitives and resource conditions are available.
- **C.11.DUA:** governs the worth of stronger analysis or testing for the proposed use.

### CMP.14:End
