## B.5.RR - Revise Reasoning After a Premise or Question Changes

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.RR:1 - Problem frame

Use this pattern when reasoning that you could previously use needs to answer a changed question, or when a premise, observation or application condition changes. You need to know what still follows, what must be worked again and what can be done.

The object of revision is the reasoning used for that question: its premises, intermediate contributions, conclusion and conditions of application. The relevant practice supplies its inference rules and the grounds for using its premises.

**First useful move:** state the change beside the result you need. Find where the earlier reasoning used the changed condition, or where the new result requires a contribution the earlier argument did not supply.

This work requires enough subject knowledge to follow the argument. Use B.5.RA when that reasoning must first be recovered. If the established result answers the new question under conditions that hold, apply it and stop. Rebuilding the entire argument is useful when recovery would cost more, or when an obligation requires a full new derivation.

### B.5.RR:2 - Problem

A familiar answer often survives in a formula, report or program after the reason for using it has changed. Repeating the earlier steps can produce a convincing answer to the former question. Discarding everything can waste constructions and arguments that remain useful.

Revision requires following the reason for a result. One conclusion may need several premises together; another may have two sufficient arguments. A premise may be shared by apparently different arguments. A change can also make a formerly fixed quantity the unknown, so replacing a number leaves the task undone.

The result is reasoning that answers the changed question at its supported scope, or a partial result and the contribution needed. It should let the receiver act, obtain that contribution or pursue the newly exposed question.

### B.5.RR:3 - Forces

| Force | Tension |
| --- | --- |
| Reuse and hidden dependence | Retaining an established result saves work, but its application may use the changed premise indirectly. |
| Local repair and a changed question | A small correction can preserve the conclusion; a new objective may require another argument. |
| Several arguments and a shared weakness | An alternative can preserve a conclusion, while a premise common to both can defeat that apparent independence. |
| Useful qualification and continued inquiry | A conditional result or bound may suffice; another use may need the unresolved premise or a new construction. |

### B.5.RR:4 - Solution

Start with the receiving question, follow the affected reasoning and derive the result that can be used. A reminder is:

**Changed question or condition → affected reasoning → retained or replacement contribution → revised conclusion → receiving use.**

#### B.5.RR:4.1 - Say what changed and what is needed

Put the earlier question beside the present one. What changed in the range, unknown, observation, population or operating conditions? Distinguish a physical change from a correction to your account. Yesterday’s measurement may remain sound for yesterday. If a term now denotes another quantity, translate before substituting. A spelling change alone needs no new derivation.

Which question governs? You can explore a proposed change or pursue an inquiry entrusted to you. To replace an agreed result, establish who may adopt the change and whether the terms or a decision put it into effect. If you use a different working question while the original result is still due, could two situations answer yours alike and the commissioned one differently? Recover what distinguishes them.

#### B.5.RR:4.2 - Recover the dependence that matters

Begin at the changed premise and at the desired conclusion. Find which intermediate claims or constructions connect them. At each relevant transition, ask what is needed together, what is produced and why that transition is allowed.

Keep a sufficient alternative separately. For example, recovering a file may require either a readable local copy or an available remote copy. If both are encrypted with one unavailable key, the two storage locations leave the same prerequisite unresolved.

Inspect a lemma's statement and conditions first. Open its proof if the revision calls those grounds into question. Likewise inspect the affected part of a measurement or computation.

Sketch the dependencies if useful. A reasoning dependency tells you which premise or operation supports a conclusion. Physical causation and time order require their own relations (B.1.1). If support is unclear, recover the argument (B.5.RA) or ask for it before reusing that part.

#### B.5.RR:4.3 - Derive what follows after the change

Work from available premises through the affected transitions. Reuse a contribution whose conditions and required result fit. Where they do not, derive the replacement, select an adequate alternative or identify the unresolved step.

Withdrawing a premise removes that premise as a basis for asserting the conclusion. Another sufficient argument may support it. To assert the opposite conclusion, obtain a reason for that assertion. The conditional argument can remain available for situations in which its premises hold. When you need a different answer, [find what would allow one](30-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr432---could-another-answer-fit-the-same-evidence).

Follow the change through each needed use of a shared prerequisite. Keep the premises of an alternative argument together: pieces from two incompatible situations do not form a supported argument for either situation. If conclusions refer back to one another, recover the grounding of that reasoning, such as an initial case and induction step. Mutual repetition alone cannot replace the starting support.

Work backward from a changed result too. A quantity held fixed in the old derivation may be the new unknown. A fresh calculation can be cheaper than maintaining all the dependencies.

**Did the old method make failure impossible?** If the requirement still holds, find the operation that secured it. After relaxing it, [derive what the remaining tests specify](../09-part-c---kernel-extension-specifications/110-c-39-rq---derive-criteria-for-a-method-in-use.md#c39rq411---what-do-the-tests-specify). Use the revised method to construct a failure of that requirement that still passes every test. Other unchecked requirements may fail too. If you find one, restore checks or restrict generation to exclude the failure throughout the range. Otherwise seek a proof that the remaining conditions suffice. An unsuccessful search leaves this open.

**Which observations are indispensable?** Start with one result the examiner must accept. Change one observation at a time to produce a result that requires rejection. Preserve all other evidence, including answers to all other permitted queries. To guarantee the verdict, obtain all such observations on the original result. Why would an adaptive examiner need them too? Skip one and the other answers lead through the same queries to acceptance of a result that requires rejection. Redo the argument if the instrument can combine observations (§5.1).

##### B.5.RR:4.3.1 - Which losses would remove every ground for a conclusion?

**Which grounds do I need now?** For a decision on today's premises, derive the conclusion from the facts that still hold. Keep one supporting argument. On withdrawal of a premise, reuse independent results and derive the affected part afresh, including alternative rules. A cycle among affected conclusions needs surviving grounds. For a finite set of positive rules on a fixed finite stock of facts, mark each newly supported fact once and update the counts of missing premises (C.39.SMS:4.4).

**Do we need every minimal set of sufficient premises?** With a fresh pair of interchangeable sources at each of `n` independent required steps there are `2ⁿ` sets (1,024 for ten steps). Keeping the pairs and the rule can cost less than listing the sets. What must the recipient reconsider without you?

Fix the question, the rules and the facts that will hold throughout the comparison. List the premises that could vary, including ones you might acquire later. Work with a finite collection of claims and rules. Each rule gives a sufficient inference when all its premises hold together. Adding a premise must leave earlier inferences valid. Where a rule may cease to apply, include its applicability as a premise if you can establish that separately in each case.

1. Give each variable premise one set containing just itself. A fixed fact needs no variable premise, so give it one empty set. For any other claim, start with **no sets**.
2. For a rule, choose one set for each of its premises. Combine their members into one set for the conclusion, counting a shared premise once. Try every combination. A premise with no sets gives you no combination for that rule.
3. Keep the alternatives from all rules for the same claim. Discard duplicate sets and any set that contains a smaller sufficient set. Whenever the list changes, use it again where the claim supplies a premise. Stop when no list changes.

Each new set comes from a grounded argument. A cycle alone contributes nothing. Replacing a set with a smaller one preserves every use that could supply the larger set. Each change therefore lets some new combination of available premises support a claim, and there are only finitely many combinations. Take any finite argument for the conclusion. Starting at its premises, each step supplies a set or one already covered by a smaller set. The final list therefore covers every such argument. The empty set means the fixed grounds suffice. No sets means the given arguments fail to establish the claim.

**To reconsider the conclusion**, try a set whose premises all hold. What else can you acquire in time and at acceptable cost? Subtract only premises that will remain available. Then discard duplicates and strict supersets. If acquisition can displace a premise, test the original alternatives against what can hold together afterwards. Recompute the sets when rules or routes change. The shortest list need not be cheapest.

**Which losses defeat every argument?** Take the sufficient sets valid now. A loss defeats them exactly when it hits every set. For [minimal cuts in a fault tree](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf#page=174) use working paths as sufficient sets. Start with the empty loss. Take one set at a time. Keep losses that hit it. Extend each other loss by each possible single hit, discarding duplicates and strict supersets. A smaller loss can take the same later hits. An empty sufficient set survives every loss. The list can grow exponentially. For one proposed loss try finding a surviving path directly. If new premises can arrive, include the ways they enable.

A fault tree can miss a failure of choice. If the fault indicator fails, [can the operator still select a working repair in time?](../09-part-c---kernel-extension-specifications/122-c-40-op---maintain-opportunities-and-stepping-stones.md#c40op441---which-alternatives-will-we-need-if-a-service-becomes-unavailable) Decide [which tests can replace a record](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference117---what-can-we-give-up-together-and-still-answer-the-next-question) from the use of the evidence. Check shared resources. For actual reliance trace the argument used at the time. If new facts can defeat an inference, resolve the conflict under the applicable rule (§4.3).

**Which premises could matter together?** Suppose we can retain any selection. When would we need two particular premises? Retain just a minimal sufficient set containing both. Withhold either and the argument fails. Could either replace the other? Take a minimal loss containing both and keep everything outside it. Restoring either now suffices. The same pair can play both roles on different grounds.

Why does this find every such pair? Where both are needed, trim the sufficient grounds until nothing else can go. Both stay. A guarantee may need both in reserve even if we use just one after learning more. Where either alone restores support, return as much as possible while support still fails. The loss left is minimal and still includes both. **After dropping one premise, what became indispensable?** Take one surviving argument. A newly indispensable premise must occur in it. For each premise we could previously spare, can we still conclude without it by any route? If not, losing both defeats the conclusion. This is exactly a minimal loss of two. After several withdrawals look for larger losses too. [How can I make the difference matter?](../09-part-c---kernel-extension-specifications/112-c-40---develop-branching-search-from-reusable-material.md#c40461---how-do-i-invent-a-challenge-that-needs-this-move)

##### B.5.RR:4.3.2 - Could another answer fit the same evidence?

Start with one account that fits. Fix the question, the evidence and what counts as an admissible account. Decide what would count as a different answer. If I need the opposite conclusion, I must show why it follows. Separate what the sources establish from choices I made to interpret them. Losing the arguments I know may still leave the original answer as the only possibility.

* **Find what would have to change.** Take one reason why my answer must stand. Which assumptions together exclude the rival, however I settle the rest? Reopen at least one from each such group I know. Keep the others fixed.
* **Build the rival.** Take an observation my explanation accounts for. How else could it arise if the rival were right? Follow the consequences of that proposal to the other observations. Where it fails, what did that failure depend on? Try another way to account for the observation. One rival has to explain them all together.
* **Learn from the obstacle.** Can I show that **every** such attempt fails while certain choices stand? I have found another group. Identify the choices the argument actually needs. Reopen one of those too or [try another combination](../09-part-c---kernel-extension-specifications/99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943414---which-choices-can-i-keep-open). If the evidence and rules alone rule it out, stop. Failing to invent a rival leaves the question open.

Here is why this works. A rival must depart from every group that rules it out. If I have reopened at least one choice from **every** such group, a rival exists. Otherwise the choices left fixed would themselves form a group I missed. This argument works even when some choices make others impossible. It concerns what we **allow to vary**. A reopened choice may keep its old value. Requiring each reopened choice to change could eliminate the very account we seek.

**Which changes does a rival really need?** Starting with one that works, try fixing each reopened choice back to its old value. Allow the other open choices to be made afresh. Keep the restriction if any rival remains. A proved impossibility persists as you add restrictions. With finitely many choices and each question settled, one pass leaves a set from which you cannot spare a single change. Another set may cost less. Whether the rival describes what happened or [can be reached by the permitted moves](../09-part-c---kernel-extension-specifications/112-c-40---develop-branching-search-from-reusable-material.md#c40411---build-the-representation-together-with-its-changes) needs its own grounds.

#### B.5.RR:4.4 - Choose the result the present reasoning supports

Give the answer, condition, bound or obstruction in the terms of §4.1. Carry the mathematical domain and assumptions into the conclusion. For empirical use, establish how the revised model applies to the physical situation.

Impossibility can settle feasibility. If an object is still needed, say what the obstruction excludes under the original terms. Direct a proposed change to whoever can authorize it through the agreed channel. Obtain further evidence when its possible outcomes could change the decision enough to warrant the cost (C.11.DUA).

#### B.5.RR:4.5 - Apply the result and carry the change to its users

Give the commissioning party the conclusion and the conditions needed to use it. Delivery can complete the inquiry. Apply the result when implementation is yours. If the commission or a standing duty calls for further notice, establish who must give it and what each recipient may receive. A designated intermediary can convey an authorized conclusion or a change of status while protected premises stay with their custodian. If a required notice cannot reach its recipient on those terms, report that gap through the authorized channel. Unaffected uses can retain their earlier grounds.

Check the changed transition by the method appropriate to its claim. A small instance can reveal a substitution error; a proof establishes its stated general conclusion; an observation can test a physical consequence. Choose the check for the result being relied on.

Locating a missing contribution can finish the diagnosis. Obtain it and complete the revision when that work is yours. A useful new question can begin another inquiry under B.5.

### B.5.RR:5 - Archetypal Grounding

#### B.5.RR:5.1 - Changing the range of a sum

B.5.RA §5.1 derives S(n)=n² for the first n positive odd numbers, starting at S(0)=0 and adding 2n+1 to go from n terms to n+1. For n terms beginning at 3, remove the initial 1 from a longer sum. Then T(n)=S(n+1)−1=n²+2n. For n=4 we get 24 where the old substitution gave 16.

For n terms beginning at a with step 2, add a−1 to every original term. The total is n²+n(a−1). Now require four terms totalling 28. Solving 16+4(a−1)=28 gives a=4, and 4+6+8+10=28. Requiring odd terms makes this impossible since the only start is even. With zero terms no start yields a positive sum. Changing the step would require another derivation.

**Change the generator in the ordering problem from B.5.RA §5.1.** The old one emitted the first n positive odd numbers in increasing order. We now let the generator permute those terms, still using each once. We still require the running total after k terms to equal k² at certain positions. Set aside the positions where this is already established for the very run in question. Suppose every order meeting those guarantees remains possible.

**What must we inspect?** Suppose we can only ask for the actual running total at one position per query. For each required interior position k still open, swap terms k and k+1 in the increasing order. Only the total at k changes, by 2. The swap respects all retained guarantees. A procedure skipping k on the increasing order would receive the same replies and accept this failure too. With m required positions still open, m queries are necessary in the worst case. Asking once at each suffices. The final sum follows from using each term once.

**Can one report suffice?** Yes, for a fixed choice of positions. For each, subtract k² from the actual total. Every difference is nonnegative by the minimum argument in B.5.RA. Their sum is zero exactly when all pass. A supplier observing the run can send that one bit. The shorter message alone saves no observations. Computing k² again without observing the emitted order would miss every violation.

**What if the recipient chooses later?** Suppose any of the m checks can be requested separately and the report will be the only evidence. Mark zero, n, every guaranteed position and just the checks you want to pass. Reverse the increasing sequence within each block between marks. At each mark the same smallest terms have appeared. Every interior position of that block includes a larger term in place of a smaller one and fails. All `2^m` pass patterns are possible. A fixed-length report needs at least m bits. One per check suffices. If the generator imposes further restrictions, return to the orders it actually permits before sizing the report.

For example, suppose the generator can emit only (1,3,5) or (5,3,1). We require totals of 1, 4 and 9. Checking the final total alone misses the reversal. Both earlier totals fail together, so either one suffices to detect it.

#### B.5.RR:5.2 - Losing one way to recover a report

A team needs to read revision 17 of a report. Its established account has two ways to obtain that revision's bytes: decrypt the local backup using its available key and decryptor, or obtain an unencrypted remote copy. An available viewer then displays the report.

The key becomes unavailable. Following that change removes the local decryption route. The remote copy and viewer supply the requested reading, so the team can proceed through them. The missing key need not be recovered for this use.

Now consider a different finding: the supposed remote alternative is encrypted with the key. Both routes need that key, so neither supplied route obtains the bytes. The next contribution is the key, another usable copy or a different way to obtain the report. A second storage location had concealed a shared prerequisite.

If instead the viewer becomes unavailable, either route may provide the bytes. Reading needs a suitable viewer or format conversion. This repair preserves the obtained result and locates the different operation that the receiving use requires.

**Example of deciding what to protect (§4.3.1).** Return to the case with two encrypted copies. Hold the decryptor and viewer available. The two minimal sets for reading the report are {key, local copy} and {key, remote copy}. A loss of the key alone suffices to block both. To block both while preserving the key, you must lose both copies. Protecting a third copy under the same key still leaves that first loss decisive. An independently readable copy would change the sets to check.

#### B.5.RR:5.3 - A repeated conclusion loses its starting support

An analysis establishes claim A from an observation O, derives B from A and uses B in a further argument for A. A corrected interpretation of O removes its support for A.

The second occurrence of A does not preserve that support: its offered reason B was obtained from A. Reopen both uses and look for an argument grounded in retained premises. The conclusion may be true, but this circular route no longer establishes it.

Contrast this with an induction argument whose base case remains established and whose step derives the next case from the preceding one. Its recurrence has a grounded way to obtain each finite case. The relevant inference, rather than the visual presence of a cycle or repeated letter, decides what can be retained.

### B.5.RR:6 - Bias-Annotation

The examples favor explicit premises and recoverable derivations. In statistical or interpretive work, revising one observation can require reconsidering dependence, selection or meaning before the changed conclusion can be obtained. Use the practice's inference method.

The method can also overvalue salvage. When the earlier reasoning is poorly recoverable and an adequate new answer is cheap, obtain the new answer.

### B.5.RR:7 - Conformance Checklist

- The present question and the consequential change are stated.
- The reasoning used by the receiving conclusion is recoverable at the needed depth.
- Joint prerequisites, shared premises and sufficient alternatives are preserved.
- The revision covers the affected inferences and constructions, including checks previously left to a restriction on what could be generated.
- The revised conclusion retains its domain, conditions and any unresolved premise.
- The receiver can identify the next action, useful stop or contribution required.

### B.5.RR:8 - Common Anti-Patterns and How to Avoid Them

| Observed failure in revision | Why it matters | Repair |
| --- | --- | --- |
| Replace a number while retaining the old question | The calculation solves for the former unknown. | Restate the givens and requested result before choosing the computation. |
| Treat the loss of one argument as a refutation | A different sufficient argument may remain. | Examine its premises and derive the conclusion or its negation separately. |
| Count two dependent arguments as independent | Both can fail with their shared prerequisite. | Follow the common premise through both uses. |
| Preserve a conclusion through circular repetition | The retained statements supply no starting support. | Recover a grounded argument or leave the conclusion unresolved. |
| Repair the whole report to answer a small change | Unaffected results are needlessly reproduced. | Compare affected repair with a fresh sufficient answer and choose the useful scope. |

### B.5.RR:9 - Consequences

The practitioner can change an application while retaining useful reasoning, or explain why a larger change is required. A failure can expose a missing condition, a different construction or a worthwhile next question.

Recovery costs attention and sometimes specialist help. Its value increases when the same reasoning must be adapted repeatedly or divided among contributors. A short independent solution may remain the better choice for one small question.

### B.5.RR:10 - Architectural Rationale

An argument and an application can change separately. A theorem can remain established while its former substitution ceases to answer the question. An empirical premise can become doubtful while its conditional consequences remain worth investigating. Keeping those distinctions lets revision preserve knowledge without preserving an unsupported use.

The method therefore joins backward recovery of what the desired result needs with forward derivation from the premises available. Alternative arguments preserve useful results; shared prerequisites explain where that preservation fails. Detailed deduction, statistical inference and physical-model revision remain contributions of their respective practices.

When a former parameter becomes an unknown, derive the family of answers as it varies. Can the next investigator obtain the parameter, bound its effect or work without it? An unresolved dependence can become a research question.

### B.5.RR:11 - SoTA-Echoing

**Which part of an argument needs revision?** Adapt the assumption-sensitive reasoning of de Kleer's [*A General Labeling Algorithm for Assumption-Based Truth Maintenance* (1988), §§2–3](https://dekleer.org/Publications/Corrected%20AAAI88.pdf#page=2). Compared with discarding every conclusion that used a removed premise, §4.3 retains sufficient alternatives and their shared conditions. This historical computational method supplies a model of conditional support. The present method uses that insight without requiring an ATMS or exhaustive assumption labels for an ordinary inquiry.

**How much reasoning should you retain?** Section 4.3.1 uses the positive case of sufficient fact sets in Bourgaux, Bourhis, Peterfreund and Thomazo, [*Revisiting Semiring Provenance for Datalog* (2022), Property 2](https://arxiv.org/pdf/2202.10766#page=7). It keeps enough to test support after an input change. Different proofs using the same premises can disappear in this representation. Fan, Koutris and Roy, [*Circuits and Formulas for Datalog over Semirings* (2025), §§1, 2.4](https://arxiv.org/pdf/2504.08914), explain how computations can share intermediate results. Keeping the rules and shared subarguments can avoid listing every alternative.

**What could overturn an answer?** [Ignatiev and colleagues, Theorem 1 and the distinction following it](https://alexeyignatiev.github.io/assets/pdf/inams-aiia20-preprint.pdf#page=9) relate sufficient feature values to the changes that allow a different classification. [Cooper and Amgoud, §§1–2](https://arxiv.org/pdf/2409.12154#page=1) show why dependencies matter to such explanations. In §4.3.2 compare whole admissible accounts. A constraint can rule out a seemingly decisive variation. To seek one particular outcome, keep asking what rules out **that** outcome. A change in classification alone need not yield it.

**When is incremental repair cheaper than starting again?** Adapt the comparison in Hu, Motik and Horrocks, [*Optimised Maintenance of Datalog Materialisations* (2018), §§1–4](https://www.cs.ox.ac.uk/people/boris.motik/pubs/hmh18optimised-maintenance.pdf): eagerly finding alternative derivations can avoid unnecessary deletion, but that search can be costly; recursive support needs more than simple counting. Section 4.3 therefore compares recovery and repair with a fresh answer. These are results for Datalog maintenance; selecting subject premises and interpreting empirical change require further reasoning.

**What should repair preserve for its receiver?** Adapt Klowden and Tao's [*Mathematical methods and human thought in the age of AI* (2026), §§4.4–4.6](https://arxiv.org/html/2603.26524v1). An inspectable proof result can serve one use, while changing its assumptions or applying its idea needs recoverable reasoning. Sections 4.1–4.5 retain that receiving question. The trade-off is explanation and recovery effort when another use needs them; full exposition is unnecessary for an adequate application.

**What does automated proof repair contribute?** [Wang et al., *Learning to Repair Lean Proofs from Compiler Feedback* (2026), §§3–5](https://arxiv.org/html/2602.02990v1), studies repair from generated failures and compiler feedback. Adapt its use of a localized failing transition when such feedback is available. Its single-shot formal-repair result answers a narrower question than choosing changed premises or interpreting an application. Section 4.4 preserves those questions instead of using compiler success as their answer.

Reconsider the repair when better dependency recovery, subject inference or repair support changes the attainable result or the cost of obtaining it.

### B.5.RR:12 - Relations

- **B.5** coordinates inquiry and the next useful question. **B.5.RA** recovers the argument; **B.5.RC** recovers a needed construction.
- **B.1.1** clarifies the represented dependency relation. **A.6.3.RT** helps when the expression prevents the revision operation.
- **B.5.MPC** connects physical, mathematical and computational contributions. **B.5.MPC.R** uses this reasoning revision to repair a failed connection.
- **B.3, B.3.3 and A.10** supply the claim-specific assurance and evidence conditions. **C.11.DUA** helps choose worthwhile additional checking or information.
- **C.39** develops a missing way of obtaining a result. Revision may supply the construction from which that work begins.

### B.5.RR:End
