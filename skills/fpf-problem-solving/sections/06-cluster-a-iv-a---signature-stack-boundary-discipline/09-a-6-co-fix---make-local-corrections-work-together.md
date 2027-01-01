## A.6.CO.FIX - Make Local Corrections Work Together

**Type:** Method
**Status:** Stable

### A.6.CO.FIX:1 - Problem frame

Different agents keep restoring conditions on which others depend. Each may be able to finish its own correction in one go. You need to know what will happen when all keep doing so.

### A.6.CO.FIX:2 - Problem

Which local rules will bring the shared result into use and keep it there? If the rules interfere, what has to change?

### A.6.CO.FIX:3 - Forces

A later correction can recreate an earlier fault. Everybody can take turns and still miss the moment at which their intervention would help. Everyone may stop correcting while the result remains unusable.

### A.6.CO.FIX:4 - Solution

Find out **what each agent would set right** and what would prompt it to act. Would a result that satisfied them all be usable? Try the repairs on one another’s results. Where a reason to intervene returns, follow the whole sequence. Which intervention must actually take effect, and while which conditions still hold?

#### A.6.CO.FIX:4.1 - What would count as recovery?

Consider each use of the shared result. Trace what would happen if it were delayed, changed or interrupted. Find who could still proceed, for how long and with what help. Use that comparison to identify what must hold together for their work, what must never be interrupted and what may wait. Check separately what continuity anyone has promised. Must the agents make the result usable at least once, stay within a usable range, stop making changes or agree on a particular outcome? Check each requested property. Stable service can require continuing changes.

For each agent find what it examines, when it reads it, what would satisfy it, and what it can actually change. Derive the possible effects from the procedure, permissions and conditions of execution. For a claim about actual effects, check the relevant work and its records. A rule may merely report a deviation. Include any effect on service during a change. Keep pending changes and the readings that prompted them whenever they affect what can happen next. Include any new disturbance that must be tolerated during recovery. State when you may assume the disturbance has ceased.

If all local conditions have to hold together, try to meet them together with the conditions of use. If the permitted states are known and finite, cross out those that fail each condition in turn. An empty remainder rules out satisfying them all. Otherwise start where the rules permit and try to reach one of the remaining states (§4.2). For an infinite range take one local target and work out what meeting it would force. Look for a conflict with another target or with what the others imply together. To isolate a conflict, drop one condition at a time whenever the rest still conflict. Keep the conditions of use fixed if only the local targets may change. Check who can revise each target and what the users would lose. Propose changing the targets, separating what each agent may alter or renegotiating the result, then check which changes can take effect. Merely changing turn order cannot make incompatible conditions hold together.

#### A.6.CO.FIX:4.2 - Which correction can undo which?

Start wherever an agent can change something another uses, including the sign by which the other recognises success. Apply the first change. What will the next agent now see and do? Can a decision taken before the change still take effect? Compare the opposite order and any actual overlap. If reading and writing can be separated, [treat them as separate steps](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr41---choose-the-state-step-and-inputs). In a finite model, follow each branch to a permitted stop, the promised recovery or a repeated situation, including pending actions (§4.1). At a possible stop, check what could happen if work continues too. For an infinite range try bounding the number of changes from each start, or find a nonnegative integer that decreases with every change. Check possible waits separately. Leave termination open if the grounds fall short. Look also for an unusable result nobody will correct.

Two shortcuts can justify a design. Use the one for which you can establish the premises.

* **Repetition and order.** On a range the actions cannot leave, let each act determine the next state from the current one. Check over that range that doing each twice gives the same state as doing it once, and that exchanging any two consecutive acts leaves their joint result unchanged. With finitely many such rules and no other changes, once every rule has run, none can change the result. Move a new application next to its earlier occurrence and drop the repetition. The same argument gives the same result for all covering orders **from the same start**. Check that result against the use and check intermediate effects separately.
* **Progress even when order matters.** In a finite range, try to rank situations so every permitted change moves strictly forward. To find such a ranking, repeatedly remove the situations with no remaining incoming change, putting each batch before the next. If any remain, following predecessors among them must repeat a situation. There is a cycle of changes. If none remain, the ordering bounds the number of changes. Check what can happen without a change and where the work can come to rest. When agents choose what improves their own position, use the improvements they can actually make. A move chosen from an old reading may no longer improve anything.

These are sufficient arguments under their conditions. Failure to exchange two acts need not prevent recovery. Even a cycle need not be sustainable under the actual rules for taking turns.

#### A.6.CO.FIX:4.3 - Can the corrections keep missing their opportunity?

Start with the [possible changes and stops](../09-part-c---kernel-extension-specifications/75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) from §4.2. A sequence that restores the result tells you what to arrange. To rely on autonomous restoration, ask **which failures to restore are still permitted**. A constraint on turn order counts only if it is secured. A limit on waiting needs its own grounds.

For this test take a finite set of states and rules. Include enough of the past in each state to determine all possible next steps. Suppose every rule can be called at any time, even when it does nothing. Each call makes one step. Every rule must be called infinitely often on an endless run and there are no other restrictions on order. Include all outcomes of the calls and keep the rule name on every step. Assume every infinite path of such steps that meets the call rule is possible. A separate assurance that failures stop after some finite but unknown number of calls would change this assumption.

1. From the allowed starts follow all paths until they reach the required condition. Keep the states reached **without** meeting it and the steps between them. Exclude any permitted final stop there before claiming recovery.
2. Group these states by mutual reachability along the retained steps. For an ungrouped state, mark what can be reached from it and, by following the steps backwards, what can reach it. Their intersection, including the state itself, is one group. Repeat until all are grouped. In any one such group, can you find a step staying inside for **each** rule? Count a call that leaves the state unchanged.
3. If so, take one such step for each rule and connect them within the group into a round trip. Repeating it gives every rule a turn and never restores the result. Conversely, an endless failure eventually visits only states it visits infinitely often. They can reach one another, and each rule takes a step among them. Thus finding no such group rules out endless failure on these terms.

If instead only continuously enabled rules must eventually run, look for a group containing a cycle. For each rule require either an internal step or a state in the group where the rule is disabled **in the original work**. Having only steps out to success is not being disabled. Connect the steps and visits, including the cycle, as before. Repeated disablement excuses an omitted rule under this weaker condition. This test does not apply if even a fleeting but recurring opportunity must be taken.

#### A.6.CO.FIX:4.4 - Change the interaction that sustained the failure

Use the failed run. Where does a repair create another fault, or where is a useful opportunity lost? Try keeping one agent from overwriting the other’s contribution, requiring a current reading before acting, or letting the necessary repair finish before another can remove its occasion. Establish who can recognise that occasion and secure that order. If no one can, change the information, combine the changes or redesign the contributions.

Recheck the new stops and returns, including work already in progress at the switch. To keep the result usable from the first recovery, check every permitted next step from each reachable usable state. What if early setbacks are allowed but the result must eventually remain usable? Under §4.3 take **all** reachable states, following paths through recoveries as well. A single reachable state in which work may stop for good outside the usable range rules out that promise. In the test for an endless run, look for a group that also contains an unusable state. Include a visit to it in each round trip. This gives recurring failure. Conversely, in a finite graph endlessly recurring failure must revisit some unusable state infinitely often. The states visited infinitely often therefore belong to a group that passes the round-trip test in §4.3. Without such a group or a final stop outside the range, every permitted run eventually stays in range. This gives no common deadline. To agree on an outcome, compare the possible outcomes on the distinctions that matter to the recipient. To promise a time, include delays between calls as well as the [duration of the changes](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent).

### A.6.CO.FIX:5 - Archetypal Grounding

#### A.6.CO.FIX:5.1 - Three correctors that all get a turn

One service restores a work item from a holding area to an active queue. A second returns an unreviewed item to holding. A reviewer can clear the item only while it is active. Each operation, repeated immediately, makes no further change. Clearance ends the work. Nothing else moves the item.

From holding, run the first, the second, then the reviewer. The item is back in holding and the reviewer finds nothing. All three can keep taking turns. In §4.3 the two locations form one group. The reviewer’s call in holding supplies the third internal step. Requiring equally many calls solves nothing.

If the agents may change the return rule, require review to finish in the active queue before a return. The agent that can return the item needs evidence of clearance or must be prevented from acting early. If a previous return is already in flight, first ensure it cannot reverse clearance. With those conditions and recurring calls, review now succeeds. A particular review time still needs a bound on waiting.

#### A.6.CO.FIX:5.2 - Choosing which copy to use

Two editions each carry one of two dates. Each editor copies the date from the other edition on seeing a difference. With fresh reads and one editor at a time, either first act brings agreement, but which date wins depends on who goes first. If both read before either writes, they can swap dates and repeat. If only agreement matters, making each comparison and change indivisible can suffice. If the date must be the one in the signed decision, first establish it from that decision and restore it wherever it differs.

### A.6.CO.FIX:6 - Bias-Annotation

An observation taken only after an agent finishes may miss a failure during the repair. Count service interruptions and unsuccessful attempts even if the final condition is right.

### A.6.CO.FIX:7 - Conformance Checklist

* What can trigger each intervention and what can it change, including after a delay?
* What excludes unwanted stops and indefinitely repeated failures under the actual terms of participation?
* For each use in §4.1, trace what users could still obtain and do at every reachable stage during and after recovery (§§4.2–4.4). Does the resulting behaviour meet any commitments to provide service at those times?

### A.6.CO.FIX:8 - Common Anti-Patterns and How to Avoid Them

**Mistake: test each repair twice and accept the combination.** Try the repairs between one another’s readings and changes.

**Mistake: rely on a turn to ensure an opportunity.** Find out whether the reason to intervene will still be there when that turn comes.

### A.6.CO.FIX:9 - Consequences

Independent corrections can remain independent where their interactions permit it. Giving one repair priority may require new observations, authority or time from another participant.

### A.6.CO.FIX:10 - Rationale

A remedy can be its own stopping condition and someone else’s reason to start again. The order in which agents act matters through what they can still observe and change. Checking the permitted returns shows which order or change of responsibility the agents actually need.

### A.6.CO.FIX:11 - SoTA-Echoing

[Burgess, §VI.H, (60)–(61)](https://arxiv.org/html/2604.10505v1) treats restoration to a desired state. His [Theorems 2 and 4](https://markburgess.org/papers/immune.pdf#page=10) distinguish failure of composition and convergence of self-ordering operations. [Couch and Sun, pp. 3–7](https://www.cs.tufts.edu/~couch/publications/dsom-03.pdf#page=3) study the algebra of repair actions. The proof by exchanging acts in §4.2 gives a sufficient condition for a single round. Determine what the policy actually does: [CFEngine’s action policy](https://docs.cfengine.com/docs/lts/reference/promise-types/) can call for a warning alone.

[Monderer and Shapley, Lemmas 2.3 and 2.5](https://people.csail.mit.edu/jrennie/trg/papers/monderer-potential-96.pdf#page=5) connect termination of every path of strict unilateral improvement in a finite game to a generalised ordinal potential. [Apt and Simon](https://arxiv.org/pdf/1206.0130) examine games with *some* such path to equilibrium from each start. The distinction matters when agents choose for themselves. [Dijkstra’s self-stabilisation](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html) allows continuing work in legitimate states. Section 4.3 derives the test for the stated turn rules, which need not be those of these systems.

### A.6.CO.FIX:12 - Relations

Use [A.6.CO](05-a-6-co---design-cooperation-between-autonomous-agents.md#a6co4---solution) to change what agents undertake and [CMP.14](../../dpfs/foundational-thinking-dpf-suite/cmp/22-cmp-14---compose-interacting-computations-through-their-requ.md#cmp1445---establish-the-progress-actually-promised) for the interaction of concurrent computations. For control when disturbance continues, [connect observation, choice and action](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c434---solution).

### A.6.CO.FIX:End
