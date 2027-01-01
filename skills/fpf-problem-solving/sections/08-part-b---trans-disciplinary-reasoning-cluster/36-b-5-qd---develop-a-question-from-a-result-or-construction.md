## B.5.QD - Develop a Question from a Result or Construction

> **Type:** Method-description pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.QD:1 - Problem frame

**Use this when** a result opens an inquiry but you cannot yet say what to ask. On failure, locate the step that breaks. What would make it work? If you need a construction, could that step reveal an obstacle every solution would have to overcome (§§4.1–4.3, [worked argument in §5.1](36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd51---from-a-false-graph-claim-to-a-construction-or-obstruction))?

**On success**, what can you do now? Even before you know what to look for, combine an operation with a question you can already answer ([§4.2.2](36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd422---what-can-i-ask-when-everything-works)).

Give the question an answer form, a way in and a reason to pursue or retain it. That may complete a request to formulate a question. If an earlier answer is still owed, explain the contribution to it. In open research you can develop a concept or an operation before knowing its eventual use.

If the question already suffices and you need a way to answer it, use C.39.

### B.5.QD:2 - Problem

“Find the next interesting problem” leaves the crucial work undone. Many variations merely change a number or a name. Others repeat a failed claim with a convenient exception, ask for information the available description cannot determine, or generate questions whose answers would add nothing to the inquiry.

Which dependency, distinction or newly available operation makes a different question worth asking? Where could we start, keeping what the earlier work established?

### B.5.QD:3 - Forces

| Force | Tension |
|---|---|
| Continuity and novelty | Earlier reasoning supplies operations worth retaining; its original question can also hide the next useful distinction. |
| Refutation and recovery | A counterexample can invalidate a broad claim while leaving much of its construction available. |
| Reach and tractability | A question can open a valuable field while its first attack must fit the contributors and means available. |
| Exploration and present use | Some contributions have an immediate application; others make new questions or operations possible. |
| Variety and attention | Several alternatives can reveal a better question, while indiscriminate generation consumes the effort needed to work one. |

### B.5.QD:4 - Solution

**Recover what changed → find the consequential dependency or new operation → formulate the question it opens → use a case, construction or argument to establish a useful point of entry → choose how to continue.**

Enter with the result that changed the inquiry. Reuse a known formulation or derivation when it supplies the needed step. Return to an earlier step if an attempted answer reveals that the question is ambiguous, underdetermined or more expensive than its use warrants.

#### B.5.QD:4.1 - Recover the contribution of the earlier work

State what the work obtained and recover the earlier question where you can. If the result came without one, inspect what it lets you distinguish or do (§4.2.2). Keep your proposed use separate from any claim about the original purpose. Identify the part that matters: a counterexample, an unresolved inference, a constructed object, a computational operation or a distinction the earlier description omitted.

**On failure**, locate its scope. A counterexample to a lemma can leave the conjecture open. A case meeting the conjecture’s premises but violating its conclusion refutes the conjecture itself. A program can fail even with a sound algorithm. If the scope is unclear, recover the argument (B.5.RA) or trace a changed premise (B.5.RR).

**On success**, recover the inputs, operation and conditions of use. Even if you needed only a grand total, the running totals can answer other questions (§5.3).

Keep independently supported results for the next construction or partial answer.

#### B.5.QD:4.2 - Find the relation that can change the question

Follow the result back to a dependency or forward to something you can now do.

If an inference lacks a step, ask for it. If an operation succeeds, where else would the same relation hold? When two cases look alike but need different answers, their difference suggests what to seek.

**What choice could have escaped every check?** Compare what practitioners can vary in their work with what the method lets them vary. Start where one practice can change a contribution the other takes as given. Who decided to hold it fixed?

* **Looking for another explanation?** Change that contribution. Which finding would change? Try to restore it by changing another contribution. Follow the effects through the other findings, including those you just restored. If all the findings stand, what would the two accounts explain or predict differently? Would that affect an answer or action? Can you still observe the difference?
* **Looking for another way to build something?** Find a feature the proposals so far have in common. Trace how each available operation affects it. Is it fixed by the way you generate proposals? Try changing the feature directly while keeping the outcome the recipient needs and respecting any rules that apply. If that works, look for the choice or combination of steps that kept the feature fixed and try replacing it. A new proposal may already vary a feature shared by your examples.

**Can a hidden change reveal a missing operation?** Suppose the reports give totals for specified groups of quantities. For each quantity introduce one unknown change. Set the sum of changes within each reported group to zero. To investigate a particular missing total over unrestricted real quantities, set the sum over its group to one. Solve these simultaneous linear equations. Any change affecting that total could be scaled to give one, so inconsistency rules out all such changes under these assumptions. With restrictions on values, seek a nonzero difference allowed by the restrictions. Two possible arrangements with identical reports and different required totals establish that the reports cannot settle the question.

Now suppose each permitted operation adds the same amount to every member of one such group and leaves the rest alone. Use the hidden changes as weights on the quantities. Every operation changes the weighted total by the amount added times the sum of the weights in its group, hence by zero. A desired operation that changes this total requires another means. Look for a group whose weights do not sum to zero. Measuring it distinguishes the two arrangements. Allowing a nonzero uniform change on it breaks this particular restriction. Either result can leave other obstacles.

**Can the reason no hidden change exists give us the operation?** For finitely many quantities and groups over the unrestricted reals, eliminate the unknown changes one at a time. Keep track of which multiples of the original equations you add or subtract. If elimination gives zero equal to a nonzero number, the equation for the wanted group must have entered with a nonzero multiplier. It alone had a nonzero right side. Scale the multipliers together until the wanted group has multiplier −1. On the left all terms cancel. So the remaining groups with their multipliers give exactly the wanted sum. Use the same combination on the reports. If the same groups can instead be changed by arbitrary signed amounts, add the corresponding multiplier throughout each group. The changes at each position add to one inside the wanted group and zero elsewhere, since those are its coefficients in the sum. If no contradiction arises, set free changes to zero and solve back for the others to obtain the hidden change.

The two lists of groups can differ. Work with the list governing each inference. Check whether the arithmetic and intermediate changes are allowed (§5.3).

Use variations that have a reason in the work. The following are common ways to construct them.

| What the work reveals | How to form the next question |
|---|---|
| A counterexample refutes the claim or a step in the argument. | Keep the premises the example satisfies. Follow the proposed inference to the first step it defeats. Ask what additional premise would justify that step, whether the job supplies it, or how to find the other cases where the step fails. |
| A successful construction produces more information than the first answer used. | Ask what further result can be obtained from that information and by which operation. |
| Different cases collapse to one description. | Ask what additional distinction determines the answer, or what bound remains possible without it. |
| An argument needs an unavailable intermediate result. | Ask for a lemma, witness or construction that supplies that step; state how it would be used. |
| A familiar operation becomes available in another setting. | Ask whether its required relations hold there and what receiving task it can serve. |

**What does the variation preserve?** When you restrict the question, a counterexample within the restriction can still refute the original universal claim. To infer that the claim holds, show how the argument covers every case left out. A result for trees alone may leave the question for all graphs open. If free to choose, you can pursue the restricted question for its own interest. If the broader answer was requested, say what remains due or agree on a different result.

Combine or repeat variations that expose a useful answer.

When the intended results and limits seem incompatible, even if every pair fits, use B.5.QD.CF to recover the conflicting premises. Could you change a means or representation and meet the same need? If the premises must stand, a proof of impossibility may suffice.

**What did I decide by asking the question this way?** Recover the rule that would make a method eligible. Derive a question on which two plausible rules require opposite answers. For substitutions, keep the tasks, means, deadlines and permitted adaptations fixed.

Take two methods, each known to serve its own task. The first cannot do the second job. Can the second method do the first job?

* **Matching.** If eligibility means that method and task carry the same label, the answer must be no. Each successful pair shares a label. The two pairs must carry different labels since the first method cannot do the second job.
* **Ranking.** If eligibility means reaching a minimum rating for each task on one common scale, the answer must be yes. The second method reaches a minimum the first misses, so it also clears the minimum for the first task.

Look for the missing answer in the work. A failure to find a method tells us little if the selection rule itself excluded it. A change of deadline can change eligibility. To refute a single ranking, find two tasks that require opposite strict rankings of the same methods. To refute matching, find a shared task and a task on which those methods differ. Either result can leave other rules in contention. Compare [three tasks](36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd5---archetypal-grounding). Keep the deadline for doing a job separate from the time available to find out who can do it. If a preliminary test can leave every candidate in play, allow for its cost as well as the complete procedure in that branch.

##### B.5.QD:4.2.1 - Which substitution should we investigate?

In §4.2 we chose two methods and supplied three answers. How would you find a revealing question in a longer, incomplete record? If you only need a way to do one job, a known suitable method may suffice. To choose a rule for future substitutions, look for a pairing on which the rival rules must disagree.

Make a table with one row per method and one column per task, using finite lists of both. Keep the means, deadlines and allowed adaptations for each job fixed. Enter **yes** or **no** where you can establish whether the method can do the job. Leave the rest open. If a matching service withheld a method because of its name, what evidence do you have about its suitability?

Suppose the known answers are all you have to go on and each further test settles just one yes or no under the same conditions. Can each rule in §4.2 account for the record? Choose labels, ratings and minima freely.

* **Labels.** For each known yes, link the method and task. Follow the links in either direction. All the methods and tasks you can reach from one starting point must share a label. A no within any such group rules out matching. Otherwise give each group its own label, including each isolated method or task.
* **Ratings.** For each task put every method with a no below every method with a yes. A chain that puts a method below itself rules out a single scale. Otherwise rank the methods from bottom to top, each time taking any remaining method with none still below it. Such a method exists because otherwise following predecessors on a finite list would revisit one and close a cycle. For each task set its minimum at the lowest rating known to suffice, or above all ratings if it has no known yes.

If a rule fails, the record already refutes it. Check any surviving rule against the work before relying on it.

**If both rules still fit**, look for a no with a yes in the same row and a yes in the same column. The first method can do another job. A second method can do the job the first cannot. Can the second method do both jobs? Look at the fourth corner of this rectangle. Matching predicts no and ranking predicts yes, by the argument in §4.2. The answer must still be open, since either answer rules out one proposal.

**If no such starting point exists**, mark every method and task with at least one yes. Imagine a yes wherever both are marked and a no everywhere else. This preserves every known answer. A conflicting no would have supplied the starting point. Both rules can produce this table. Give the marked items one label, unmarked methods a second and unmarked tasks a third. Or rate marked methods 1 and the rest 0, with minima of 1 for marked tasks and 2 for the rest. If this is how the work turns out, both rules survive every test. No order of questions about these pairs can guarantee a verdict from yes and no answers alone. The actual results could still settle the issue or tell you which method to use.

**When tests take time**, first ask what you could learn from one. For each pairing you can settle in time, try each possible answer in turn. Repeat the two checks above with that answer included. When one rule allows only yes and the other only no, settling this pairing rules out one of them. A disagreement between two particular assignments is weaker. Other assignments might agree.

If one test cannot guarantee a distinction, could several do it together? Try a first test in thought. For each possible answer that leaves both rules in play, add that answer to the table and try the tests you could still complete. Continue until a rule fails or you run out of tests or time. You can choose a different second test for each answer. For a guarantee, keep a plan that rules out at least one proposal in time on every branch (C.39:4.3.4.1).

See §5 for a choice between one test and a second test chosen after the first reply.

**Back to the choice of question.** Why was a method excluded? Its record might save a test. Who could settle a consequential doubt in time? Pass on which answers exclude which rules and why. Less time to test can change the best question. Less time to do the job can change which methods qualify. Recheck those premises.

##### B.5.QD:4.2.2 - What can I ask when everything works?

**Turn an operation into a way of asking.** Start with a question you can settle. If you have only a new operation, follow one permitted input through it. Find something its result lets you establish and make that your question. Look for a change you could make to the subject before using the operation again. Ask *before* acting, “What would the answer be *after* that?” Now you have both a question and a way to investigate it.

*What do I treat alike? → What can I do to both? → What could I tell afterwards? → What would I need to know now to predict that? → What else could I do with that knowledge?*

**Find the distinction without guessing its name.** Where do you drop information? Try changing an input the answer omits. If the answer changes, trace which other contribution might offset that change (§4.2). With two ways to reach the same outcome, look for an available operation whose inputs differ between them. If only one start permits it, ask about feasibility. If both permit it, try it on both in thought, on a model or in the work. Where would a difference show before a correction hides it? In §5.2, letting time pass lets us investigate motion by reading position again.

**What if everything works separately?** Which jobs might draw on the same resource? If each unit can serve only once, vary the overlap while keeping the numbers available to each job fixed. Try a permitted assignment to the first job on paper. Cross off the units it takes from the other jobs’ lists. Check whether the rest can still be assigned together. Compare reserving every eligible unit for the first job with reserving just what it needs, where both are allowed. If a needed unit has gone to the first job, try assigning that job a different unit. To rule out a joint assignment, show why every permitted selection for the first job leaves the rest unable to finish together. If each place needs a distinct unit with one specified feature and several places may require the same feature, [which two features could you combine in one request](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c2914413---what-can-a-selection-rule-tell-me-about-a-collection) to see whether separate counts suffice?

If the answers must differ, the old account cannot predict both. If several responses are possible, first compare which responses each start allows under the same action. With probability models, choose an observable event, such as a reading above a threshold, and compare its probabilities. Try a limit used in the work, or vary the threshold and compare the probabilities of exceeding it. If the order of several responses matters, compare the chances of those sequences too. Two different readings alone could be chance variation. What could explain the divergence? Vary that while protecting the old answer. Where would a rival explanation predict otherwise (B.5.2)?

**Will asking spoil my next question?** A test can work before you know why. To infer the earlier condition, justify how the response depends on it. To compare two interventions, [recover what the second needs](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394343---how-can-i-try-a-change-and-still-try-another). Otherwise you may learn only how the second works *after the first*. That can itself be worth asking.

**Still no difference?** Which earlier action could change the new answer? Build a longer experiment backwards. Agreement can last several steps. An unavailable trial, a missing observation or chance variation can leave the comparison open ([C.40 §4.2](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4042---continue-without-losing-the-question-or-the-material)).

**When to change the repertoire.** Suppose that at every reachable stage the answers you keep settle which operations are possible and what those answers will be after each permitted operation. Then they settle the same things after any finite sequence, one step at a time. To discover a difference they hide, seek a new observation or an operation outside that repertoire. Ask [what another school can do](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms43---derive-a-principle-that-changes-a-decision).

For a finite model with one outcome per available action, [split groups by where a step leads](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another). For each split keep the action and the question that separated the outcomes. Follow them back to a familiar observation or a difference in what you can do. This gives the experiment, provided you can tell which actions are possible. With a large or incomplete model, try a promising dependence directly. Incompatible predictions can settle insufficiency. Unsuccessful trials alone leave other possibilities open.

#### B.5.QD:4.3 - Give the question an answer form

State what you want to explain, build, bound or rule out. What can vary? Which premises matter? When failure of the construction matters too, ask for either a solution or an obstruction. Derive a condition every solution must satisfy, then see whether a failed step lets you recover a violation of that condition. To claim the procedure decides the question, establish termination and one of those two results on every permitted input.

A procedure that can run forever suggests “When does it stop?” or “Which one will always stop?” A failed answer can leave a good question.

Give the person, AI agent or group a start at the first missing contribution. For a physical calculation this could be the model, computation or interpretation for action (B.5.MPC).

#### B.5.QD:4.4 - Find an entry that reveals what the question requires

Try a change that exposes a dependency. If two situations fit the description but give different answers, what would distinguish them? What holds either way? A success can reveal a reusable relation. A failure can expose a missing premise, conflict or operation.

Use a general argument directly when it settles the issue. One counterexample can defeat a universal claim. A hypothetical case can separate explanations. To decide what happened, seek evidence from that occurrence. Check the model before extending a conclusion to a physical system.

#### B.5.QD:4.5 - Choose an attainable inquiry

Which answer would settle an outstanding question or change how you proceed? A bound, conditional result, witness or lemma may suffice. Weigh its contribution to the larger question against the cost of obtaining it, including any learning or help (C.11.DUA).

A question can open other inquiries before its eventual use is known. E.10.INT distinguishes this interest from novelty and local scores. [C.40 §4.6](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4046---develop-a-set-of-challenges-and-ways-of-handling-them) develops tasks and solutions together. Keep promising alternatives.

Pursue the question from the entry you found. Reopen the dependency if it changes. In open research, a better prospect can justify switching. Finish an assigned result or agree on a change with whoever can decide it. State what remains open.

#### B.5.QD:4.6 - Separate question recognition from answer assurance

One counterexample or a useful new operation can reveal an opening.

Judge the question by its meaning, promise and feasible start. Judge the answer on its own grounds. A conjecture, proof, simulation and observation support different claims. Where assurance matters, use the relevant subject methods and B.3.

Reuse a question while its purpose and conditions hold. Revisit it when the result changes the premises, means or scope. A sufficient answer can end the work or suggest another question.

### B.5.QD:5 - Archetypal Grounding

**Can a quick check and a complete decision trade places?** Apply [§4.2](36-b-5-qd---develop-a-question-from-a-result-or-construction.md#b5qd42---find-the-relation-that-can-change-the-question) to a portable instrument built by adding modules of nonnegative mass. Some selections already exceed the mass limit. Rejecting those leaves every completable selection. Of two selections of equal mass, one is complete and within all limits. The other still needs a module heavier than the remaining allowance. A mass check cannot decide both. Suppose checking every possible completion in a finite kit fits the design review but only weighing fits the earlier screening deadline. The complete procedure can screen at the review. The early screen and the exact decision require opposite rankings. Does screening first save more work on discarded designs than it costs to weigh them all?

**What can we learn before the deadline for testing?** For example, suppose you can settle only whether P can do X. Starting at either no in the table leads you to ask about Q on Z or R on Y. Both checks would take too long.

| Method | Task X | Task Y | Task Z |
| --- | --- | --- | --- |
| P | ? | No | Yes |
| Q | No | Yes | ? |
| R | Yes | ? | Yes |

Matching predicts **yes**. Follow the links from P through Z to R and on to X. Ranking predicts **no**. Task Y puts P below Q, and even Q falls short of X.

Now suppose the service merely withheld Q for X and you have no other grounds for that no. Change it to a question mark. Rank P below Q below R. Set the minimum for Z at P’s rating and for Y at Q’s. You could set the minimum for X at R’s rating or lower it to P’s. Both choices fit the remaining evidence, yet they disagree about P on X. A no for P on X still rules out matching. A yes now leaves both rules possible.

To see what two tests together could establish, allow time to check both P and Q on X. Matching still requires P to qualify and Q to fail, since Q shares Y’s label and P cannot do Y. Ranking allows either answer for each method separately. But Q ranks above P. If P qualifies, ranking requires Q to qualify too. Start with P. After a no you can stop. After a yes, check Q. Either answer rules out one rule.

Use §4.2.1 again if the evidence for a refusal or the time available changes.

#### B.5.QD:5.1 - From a false graph claim to a construction or obstruction

An engineer represents pairwise incompatibilities by a finite simple undirected graph. The proposed claim is that connectedness suffices to divide the vertices into two groups so every edge crosses between groups.

A triangle refutes the claim. Assign A to the first group and its neighbour B to the second. The third vertex C is adjacent to both, so neither group is available. The failure concerns the universal claim, not the ability to divide any graph: a four-vertex cycle A-B-C-D-A admits groups {A,C} and {B,D}.

Follow the failed operation. Along a path, successive vertices can alternate between the two groups. Returning around an odd cycle forces its final edge to join vertices assigned to the same group. That identifies an obstruction worth seeking.

The next question is: **For a given finite simple undirected graph, can we construct the division or return an odd cycle that explains why it is impossible?** The answer form serves both allocation and diagnosis.

B.5:5.1 supplies the broader construction. Traverse each component by breadth-first search and assign groups by even or odd depth. If every edge joins opposite parities, the assignment works. An edge joining equal parities combines with the two parent paths up to their last shared vertex to give a simple odd cycle. The construction therefore answers the new question for the stated graph class.

The new procedure also works on disconnected graphs by treating each component, including isolated vertices. For a real allocation, determine which combinations the graph rules out. A restriction on three items together can leave each pair permissible. The allocation question can then require a richer model. A two-colouring that satisfies all the actual restrictions still supplies a feasible allocation. A two-colouring that violates the triple restriction leaves open whether a different allocation works.

#### B.5.QD:5.2 - From a position to a sufficient state or useful bound

**Form the question (§4.2.2).** I can locate a moving point on a line. Take two motions through the same position. I can wait and locate the point again. What could I tell now about where it will be two seconds later?

Use an inertial frame with no net force during that interval and the classical relation q(t) = q(0) + v(0)t. At q(0) = 0 the two motions can have velocities +1 and −1 metre per second. They give q(2) = +2 and −2 metres respectively. Agreement in position now leaves the prediction open.

One next question is **what information completes the state for this prediction?** Under this model, initial velocity together with position suffices. Obtaining velocity could use an available displacement over a known interval of constant velocity. A.3.3 and C.16 develop state and measurement when those contributions are needed.

Another question is cheaper if the decision only asks whether the point stays within three metres of its starting position for the next two seconds. Suppose the available information bounds the initial velocity between -1 and +1 metre per second. Then the displacement magnitude is at most (1 metre per second)t throughout that interval, so the point stays within two metres. The bound answers the decision without acquiring a more specific velocity.

The two questions support different uses. If an actuator must meet the point at a specified position, the bound can be insufficient and the state question becomes useful. If the net force becomes nonzero during the interval, revise the model and its prediction. The construction of the question has located the relevant missing contribution in each case.

#### B.5.QD:5.3 - A successful cumulative computation opens an interval question

For an array of integers, start at `S[0] = 0` and accumulate `S[i+1] = S[i] + a[i]` without overflow. Each `S[i]` sums the entries before position i. For `[2,−1,3,4]` we obtain `[0,2,1,4,8]`.

We needed only the total 8. **What else can we find quickly?** Number the boundaries 0 through n. For `0 ≤ l ≤ r ≤ n`, interval `[l,r)` contains positions l through r−1. Splitting the first r entries at l gives the interval sum `S[r] − S[l]`. The last two entries give `S[4] − S[2] = 7`.

With all the prefixes stored, each answer costs two lookups and a subtraction. Changing entry i by d adds d to every S[j] for j > i. Check that the differences, updates and resulting values also fit the arithmetic. Frequent changes raise another question. Which arrangement of data suits this mix of updates and queries?

**Suppose we inherit only sums for certain intervals.** The totals for `[0,2)`, `[1,3)`, `[2,4)` and `[0,4)` cover every entry. Each entry belongs to a different combination of intervals. What could still escape us?

Add 1 to the first entry. To preserve the first sum, subtract 1 from the next entry. Continue restoring sums. We get `[3,−2,4,3]`. All four totals still agree. Which interval could expose the change?

**Now try to generate a variant.** Suppose an editor can add or subtract 1 throughout any listed interval, as often as needed. Can we raise just the first entry by 1? Use the changes we just found as weights. Every edit preserves the alternating sum `a[0] − a[1] + a[2] − a[3]`. The proposed edit changes it.

**How can we find the hidden choice in a long list?** The common argument in §4.2 applies to arbitrary groups. Consecutive intervals also give a way to construct either the operation or the obstruction. Link the boundaries of each listed interval, separately for measurements and edits.

* **Path from l to r.** Each step contributes the prefix at arrival minus the prefix at departure. Intermediate prefixes cancel. Add intervals traversed to the right and subtract those traversed to the left. On measurement links combine the sums. On edit links apply the signed changes. To see their combined effect at one entry, give each boundary a mark of 1 if it lies to the right of that entry and 0 otherwise. Each step adds the arrival mark minus the departure mark to the entry. The net change is 1 inside `[l,r)` and 0 outside.
* **No path.** Mark r and every boundary reachable from r with ones and all others with zeros. At each entry take the right mark minus the left. The differences sum to zero over every listed interval and to 1 from l to r. They give the hidden changes or the weights of §4.2.

Thus for unrestricted integers and these operations alone, a path is necessary and sufficient. Here odd and even boundaries are separate. Reading `[0,1)` distinguishes the arrays. Allowing that edit enables every interval edit. For instance, lower the first entry and raise both to raise just the second.

Label connected groups by following links from each unvisited boundary. Keep the first link to each new boundary to recover paths. Can we edit every interval whose sum we can find? If each measurement link has an edit path between its ends, replace every step by such a path. A link without a path gives a counterexample. Exchange drawings to test the converse. Both hold exactly when the groupings agree.

To gain all intervals from c groups, add available links joining still separate groups. Each can remove at most one separation, so c−1 successful joins are necessary and sufficient. If the available links run out first, some consecutive boundaries remain separate.

With increases alone a path requiring subtraction can fail as an edit. For arbitrary groups even the arithmetic matters. From all pair sums of three integers, halve the sum of the three totals and subtract the opposite pair to find each entry. Yet adding or subtracting 1 on a pair always changes the grand total by an even number.

### B.5.QD:6 - Bias-Annotation

The original formulation can anchor subsequent questions. Recovering its failed condition or unused operation helps reveal alternatives, but the new question should explain what it contributes. A more familiar or easier formulation can silently abandon the unresolved use.

Mathematical search often favors statements that can be proved. Question development also benefits from locating a false conjecture, an underdetermined description or a construction that cannot meet its conditions. Their usefulness comes from the inquiry they enable.


### B.5.QD:7 - Conformance Checklist

- The earlier work and its consequential result are recoverable.
- A failure is located at the claim, premise, inference or implementation it affects; a success exposes its reusable operation or relation.
- The new question states an answer form and the conditions needed to understand it.
- For a question already assigned, the contribution of the new formulation to its answer is warranted. A separate research direction can be chosen by whoever holds that choice.
- A case, existing derivation or other attainable contribution shows what the proposed inquiry could establish, including whether any result is still owed for the earlier question.
- The question's possible contribution and its attainable first step justify pursuing or retaining it.
- The proposed answer is used with the scope and support appropriate to its claim.
- Further work can stop when an available answer suffices; explanations and records are only as extensive as their receiving use requires.

### B.5.QD:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
|---|---|
| Appending exceptions until a refuted claim survives, while losing the original use. | Locate the step the counterexample defeats. Try the original use on a case the extra premise would exclude. If the case still matters, find another argument or state what prevents the result there. |
| Treating a failed lemma as a refutation of the main conjecture. | Recover which argument used the lemma and what remains undecided; investigate an alternative step where useful. |
| Generating many syntactic variants and counting them as progress. | Work a variation that changes an available construction, an answer or a useful distinction. |
| Asking for a unique prediction from information shared by physically different continuations. | Exhibit the differing cases; obtain sufficient state information or return a useful bound. |
| Discarding a useful operation once it has given the requested answer. | Inspect the intermediate results. What else could you obtain by combining them or applying the operation after a change (§§4.2.2, 5.3)? |
| Making proof of eventual usefulness a prerequisite for exploration. | Identify the nearer inquiry or construction the question can enable and compare that contribution with its cost. |

### B.5.QD:9 - Consequences

A failed argument can expose a tractable premise. A successful construction can serve another practice. A dependency shows contributors where to divide the work.

Opening alternatives costs effort. Try a few consequential changes. Retain a question awaiting an operation, collaborator or use if that prospect warrants it. If free to choose, drop one with little promise.

### B.5.QD:10 - Architectural Rationale

A failed dependency or a newly available operation gives us something to vary. This works both ways. An application can expose a theoretical question and a theoretical construction can make an application feasible.

The answer form determines what counts as progress. An obstruction can settle the feasibility of a division. A bound can settle a decision that an exact prediction would leave waiting.

A small case can expose the difference. Returning to the broader question tells us what we can use elsewhere. Retain unaffected results so the next inquiry can build on them.

An intelligible next contribution can justify inquiry even with later uses open.

### B.5.QD:11 - SoTA-Echoing

For §4.2.2 **adapt** [Angluin’s repair of an inconsistent observation table in L*, pp. 93–95](https://neurart.tmit.bme.hu/sites/default/files/learningRegSetsFromQueriesAndCounterExamples.pdf#page=8). When two histories give identical rows but appending the same symbol gives different rows, put that symbol before the test that distinguishes them. This constructs a question without naming a hidden state. [Littman, Sutton and Singh’s predictive representations of state](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) use predictions of observations under actions. For uncertain responses the predicted probabilities can differ while individual observations agree. Neither a reliable answer to every query nor a complete model is generally available in field inquiry.

For developing a question after a failed proof or conjecture, **adapt** Lakatos's proof-analysis method in *Proofs and Refutations (I)* (1963), §3 and the beginning of §4. Distinguishing a counterexample to a lemma from one to the main conjecture preserves recoverable reasoning; asking for the missing construction improves on protecting the claim by convenient restrictions alone. Sections :4.1–:4.3 and :5.1 use that contribution.

The historical dialogue supplies a method of criticism and question change; the resulting mathematical claims need their arguments. Reopen the choice when a different failure prevents recovery of the consequential dependency. [Original article](https://pi.math.cornell.edu/~mann/classes/chicago/Lakatos.pdf).

For obtaining questions from either an unfinished proof or available constructions, **adapt** the distinction between goal-directed lemma discovery and bottom-up theory exploration in Zhang and Tan's *Automated Conjecturing and Theorem Finding: A Survey* (2026), §§3 and 5. The two approaches support different entries in :4.2. The surveyed filters for false, redundant or uninteresting conjectures help theorem search; using those filters as a general question filter would discard a useful counterexample.

Section :4.3 instead evaluates the question's contribution separately from a proposed answer's truth. Syntactic complexity and proof-related scores remain local heuristics. Reopen when a stronger generation method offers more useful questions at comparable effort for the receiving practice. [Survey](https://jcst.ict.ac.cn/cn/article/pdf/preview/10.1007/s11390-026-6040-0.pdf).

For deriving an inquiry from competing substitution rules, **adapt** [Dyer and Richerby, *An Effective Dichotomy for the Counting Constraint Satisfaction Problem*, Lemma 1](https://algorithms.leeds.ac.uk/wp-content/uploads/sites/117/2017/09/DR-2013.pdf#page=6) and [Damásdi et al., *On Covering Numbers, Young Diagrams, and the Local Dimension of Posets*, §4](https://page.math.tu-berlin.de/~felsner/Paper/loc-bip.pdf#page=15). Apply the first result on rectangular relations to methods paired with tasks by equality of labels. The sets of tasks served by any two methods are identical or disjoint. The second source describes nested sets in difference graphs. Ranking by a single score with a threshold for each task gives just such sets. Section :4.2 uses these consequences to find a case worth investigating. How well a method serves a task calls for evidence from the work itself. Reconsider both rules when the answer depends on who performs the work or on which adaptations are allowed.

For a successful computation **adopt** the all-prefix-sums operation in [Blelloch (1993), §1.1](https://www.cs.cmu.edu/afs/cs/academic/class/15750-s11/www/handouts/PrefixSumBlelloch.pdf). Keeping intermediate results opens other questions. Associativity alone does not supply subtraction. Reconsider §5.3 with different arithmetic, operators or workloads. The parallel implementations are separate methods.

**Extend** the [AtCoder range-sum argument](https://atcoder.jp/contests/abc238/editorial/3370?lang=en) from the grand total to finding an unanswerable question. Shift the prefix values on one component and subtract the new value at boundary 0 from all prefixes. This preserves [all observed differences](https://www.cs.columbia.edu/~djhsu/coms3251-f22/notes/connectivity.pdf#page=8). Section 5.3 turns that shift into both a rival account and an obstruction to editing. Compare [Sevi and Laulainen, p. 4](https://arxiv.org/pdf/2611.30070#page=4), a preprint on alternatives that agree throughout the observed combinations. For §4.2 ask what can still vary before choosing which uncertainty to reduce. Revisit the alternatives if the admissible changes or observations differ.

For questions beyond a fixed objective, **adapt** Wang et al.'s *Enhanced POET* (2020), §§2–3, through C.40's coupled development of problems and ways. Relative difficulty and transfer can make a question worth retaining even when it is poorly served by the present best method. Against requiring a known route to a final objective, :4.5 keeps a useful nearer contribution and examines its cost.

The reported computational environments demonstrate that search approach under their conditions; they do not establish a universal measure of interest or development. E.10.INT supplies the broader distinction. Reopen when retained questions cease to enable useful transfer or the contributors' capabilities change. [Paper](https://proceedings.mlr.press/v119/wang20l/wang20l.pdf).

### B.5.QD:12 - Relations

- **B.5** coordinates the reasoning cycle. **B.5.RA** recovers an argument; **B.5.RR** revises reasoning after a premise or question changes. This pattern constructs a question that can start that revision.
- **B.5.TC** can reveal a newly expressible question when comparing accounts. **B.5.2** generates candidate explanations once that is the needed contribution.
- **B.5.MPC** connects the physical, mathematical and computational contributions a question needs. **A.3.3**, **C.16** and **C.29.2** supply state, measurement and computational-formulation work where applicable.
- **C.39** obtains a missing way to produce a distinguished result. **C.40** develops problems and ways together; this pattern contributes the question-construction step.
- **C.22.2** describes a problem claim when that description is needed. **E.10.INT**, **C.11** and **C.11.DUA** help choose a worthwhile inquiry and the effort to spend.
- **C.36.RP** supports continuing a shared practice by recovering and changing its ways of inquiry. **A.15.9** helps obtain and use a bounded contribution from another practice when needed.

### B.5.QD:End
