## GOALS.11 - Build a priority scale for offers and replacements

**Type:** Method pattern.
**Status:** Stable.

### GOALS.11:1 - Problem frame

**Use this when** you have to set priorities that will work across many different offers of work. Which jobs can come first? Which alternatives must a customer see together? Which changes of assignment must remain possible? Even with those answers agreed, can one scale do the job with the information each decision maker can use at the time?

Take one occasion. What would have to score as high as what else, and where must it score **higher**? Try the same comparison on the next occasion. Keep which demand gave rise to each comparison. You can return scores and the distinctions they need, a conflict that rules out the proposed kind of scale or the decision still needed to set one.

Use [GOALS.10](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md) to decide what the use of the scores must protect and to check what they will induce. Use [PSDA.6 §4.5](../../psda/23-psda-6---represent-values-and-trade-offs.md#psda645---construct-preferences-from-comparisons-of-consequences) to represent a decision maker's preferences. If an existing priority rule meets the requirements in the situations where you will use it, keep it.

### GOALS.11:2 - Problem

Promises made on separate occasions constrain the same scale. An option that must lose to another to stay off a list may have to match it to remain an allowed replacement. Designing the list first can leave no way to arrange the changes of work.

### GOALS.11:3 - Forces

A short scale is easy to apply but can create unwanted ties. Asking for another fact can cost time, disclose information or put a choice out of reach. A fixed priority makes the order predictable across occasions. A recipient may value having several different options on the same occasion.

### GOALS.11:4 - Solution

*What can turn up together? → Who needs which choices then? → What may replace what? → Which offers must the rule treat alike? → What must tie, match or beat what else? → How many ranks would do? → What would we have to distinguish or change?*

#### GOALS.11:4.1 - Fix what the rule has to decide

Which facts may the rule use in time on every occasion? Treat options it has to score alike as one category. If the decision must use only the reported facts about an offer, put offers with the same facts together. Distinguish a change in those facts from a change in how they are scored. Use one score per category throughout. Work with finitely many options, categories, sets of competing offers and proposed replacements. Include every situation the same rule has to cover, even if two of them cannot arise on the same job. If facts will be reported only when the rule is used, include each possible report with the choices it must serve. A difference still hidden from the rule cannot change the score. If you do not yet know the range of reports, state which ones your conclusion covers.

Work out the acceptable choices in each situation **before** assigning scores. With [GOALS.10 §4.3](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md#goals1043---derive-the-comparisons-the-promise-requires), distinguish permission to take any one acceptable job from a promise to show a particular range. Does the rule have to protect individual offers, outcomes or both? Who can act on a tie, and how? If the procedure uses a further test or settles for a score within a margin, include that procedure before drawing conclusions about the choice.

#### GOALS.11:4.2 - When any one acceptable choice will do

Suppose you may put the categories in any strict order. Take any option in the highest category present. No other consideration narrows the choice. Each set must have at least one option. A category is safe **in that set** when it is present and every option in it would serve.

1. Choose a category still present that is safe wherever it appears among the sets still under consideration. Put it first among the remaining categories. Set aside all the sets containing it: their choices are now protected.
2. Repeat until all sets are covered. Put any unused categories last in any order. A choice in a set depends only on the first category to cover it.
3. Stuck with sets still uncovered? For each category still present, keep a set that shows why it cannot come first. Every proposed order must put some remaining category ahead of the others. In its offending set that exposes an unacceptable option. No order can serve even these sets.

A safe first choice never costs a solution. Moving it up protects every set containing it and changes nothing in any other set. This is the [ordering argument of C.40 §4.8.4](../../../sections/09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c40484---what-can-i-learn-from-the-winners-when-i-do-not-know-who-competed) in reverse: for each unsafe category in a set, at least one safe category from that set must precede it. A category mixing good and bad options need not be split if a safer choice can always take precedence.

If ties are permitted, a failure still rules out any scale on which **any** top scorer may be taken. A working scale would still work after breaking all its ties in one fixed order. A success here gives a sufficient order with as many ranks as categories. To use fewer, or to satisfy additional requirements, take the displays that would serve to §§4.3–4.4. [Try setting the order before knowing which offers will compete](20-goals-11---build-a-priority-scale-for-offers-and-replacement.md#goals115---archetypal-grounding).

#### GOALS.11:4.3 - Derive the comparisons for display and replacement

**Can we always show exactly the promised options?** Take nonempty sets. Specify a nonempty required selection for each set. This time we may freely assign a fixed score to each category, allowing ties and as many ranks as needed. Show **all and only** the options with the highest score present.

* In each set, tie the categories of all required options. Carry ties through any shared category. Every category in a group tied this way must have the same score.
* Put that group strictly ahead of the group of each excluded option present in the set. Keep the set that required each tie or precedence. A chain of strict precedences back to its start, even inside one group, rules out the scoring rule. Follow the chain back to the conflicting demands.
* Otherwise give the highest remaining score to a group with no remaining predecessor and remove it. Repeat with successively lower scores. Such a group always exists: following predecessors in a finite collection would otherwise produce a cycle. In every set all required options now tie above every excluded one.

With a limited number of ranks, place **all** groups with no remaining predecessor at the same rank in each round. A group placed in the second or any later round must have had a predecessor in the round just before it. Following these back gives a chain needing one distinct rank per round. So this uses the fewest ranks.

A tie in the display rule says nothing about whether the recipient values the options equally. If the rule is impossible, could the procedure [compare the alternatives directly](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c1142---decision-discipline-over-a-live-option-set) in each set? A conflict between sets need not prevent returning the full undominated set in each.

**Which replacements must stay possible?** Fix a finite list of possible switches. Suppose a switch on this list is allowed **if and only if** it leads to equal or higher priority. For each switch that would break the promise, put the category in use strictly above the proposed replacement. With only these restrictions the ordering argument above applies directly. A chain back to its start rules out an order. Otherwise repeatedly put next a category with no outstanding predecessor.

If a particular switch must remain available, put the proposed replacement **at least as high as** the category in use. A rule can block every harmful switch and block this one too. If any one of several switches would suffice, try each as the one to keep, choosing together wherever there are several such requirements. Who can actually carry out each change and by when? Keep this question open even when the scores work. [Compare a display with a right to change the choice](20-goals-11---build-a-priority-scale-for-offers-and-replacement.md#goals115---archetypal-grounding).

#### GOALS.11:4.4 - Find one scale and the fewest ranks it needs

For a nonempty list of categories use one fixed score per category, allowing ties. Combine all the required comparisons, whether they come from replacements, displays or both. A tie requires each category to score at least as high as the other. Keep the reason for each comparison.

1. Trace chains of “at least as high as” and “strictly higher than”. Even one strict comparison makes the whole chain strict. A strict chain back to its start would require a category to beat itself. No scores can do that. Trace the conflict back to the choices that required those comparisons.
2. If there is no such conflict, group together categories linked by chains in both directions. They have to tie. Set aside comparisons within a group. A cycle between groups would have put them in the same group.
3. Start at zero for groups that need not match or beat any other group. Score a group once all those it must match or beat have scores. For each requirement, take the other group’s score and add one if the requirement is strict. Use the largest of the resulting numbers. There is always a group to score until we finish. Otherwise following the outstanding requirements would lead back to a group already visited.
4. Each group meets every requirement on it because we took the largest lower bound. How many ranks are necessary? Start at a group with the highest score and follow a requirement that set it. Repeat until you reach a starting group. On this chain the score fell by one at each strict comparison and stayed the same at every other comparison. Any scale needs a distinct step down at each of those strict comparisons. So the highest score we computed, plus one, is exactly the number of ranks needed.

**Would several displays serve?** For each set keep the nonempty displays that meet the whole promise in §4.1. Drop any that show some but not all options of one category present: they would score alike. No display left for a set? The rule cannot work. Try one remaining display for each set. Check any joint requirements and combine the comparisons with the requirements for replacements. Where there is also a choice of replacements to keep, try the combinations of both choices. A conflict rules out that combination. Try changing one of the displays responsible for the conflict. With finite alternatives, search all remaining combinations if necessary. Success on one suffices. A rule that works would itself supply one such combination, so failure on all of them rules it out.

A limit of *r* ranks rules out any combination needing more than *r*. To find the minimum over the whole job, take the smallest requirement among the combinations that work. One successful combination suffices for feasibility. To certify a minimum, rule out any improvement by another combination. Include each permitted display and each sufficient way of meeting the requirements on switches in this comparison. If the requirements concern what the rule actually permits, check forbidden switches as well as those to keep.

**Which additional switches would a tie permit?** If the promise concerns combinations of permissions, naming one switch to keep can leave another open that defeats the promise. For the finite list in §4.3 take each complete set of permitted switches that would serve, together with the display choices. Require at least equal priority for the replacement in every switch in the set and strictly lower priority for the proposed replacement in every switch outside it. These comparisons ensure the rule allows exactly that set. Conversely, any scale that works determines such a set. This lets us test a joint restriction even when it forbids no particular switch on its own ([§5](20-goals-11---build-a-priority-scale-for-offers-and-replacement.md#goals115---archetypal-grounding)).

#### GOALS.11:4.5 - Which additional facts could repair the scale?

More ranks can resolve a shortage of steps. They cannot resolve a demand that a job outrank itself. Before asking for more information, trace the conflict to the jobs.

1. For one combination, write the comparisons between the **individual options** that gave rise to them. Keep ties demanded by the display itself. Add ties between options solely because the rule cannot yet tell them apart. Count each tie as two comparisons, as in §4.4. Include a display that had to be dropped because it split a category when testing whether finer distinctions could make it work.
2. Follow a chain back to itself with a strict comparison, or a chain with at least *r* strict comparisons if only *r* ranks are available. When you pass through a group tied in §4.4, recover the comparisons that let you get from the entry option to the exit. Even if you could distinguish every option, the demands alone might force the chain. No refinement of categories can then save this combination.
3. Otherwise, which comparisons along the chain come solely from giving indistinguishable options the same score? **At least one such pair must be separated.** If all those ties remain, every step of the chain still holds. Look for facts the rule may use in time to separate one of those pairs. If you need a starting point, take the offers in the pair back to the requirements that gave rise to the comparisons. What differed in the terms of use or in what the offers could supply? Who could establish such a difference from the records or the work itself before scoring? One fact may separate many pairs. Rebuild the categories with that distinction and try again. A difference the scale can use does not oblige it to give two different scores.

**Which facts shall we ask for?** Suppose there is a finite list. Within each original category, two options will still be in the same category exactly when they agree on every fact we use. If the rule can use a derived fact but not its inputs, take that fact as a whole. Can you obtain and combine the inputs in time, and who is entitled to do so?

Try adding each of the facts that can break the chain, one at a time in separate attempts. At each new conflict try again. Each addition splits at least one category, so the search stops. Why is this enough? A successful set of facts must split a pair on the first chain. At least one fact in that set must tell the two apart. Adding just that fact leaves the rest of the set as a possible remedy. The same argument works at every further conflict. So if the facts can be added in any order and we try all these alternatives, we will find a solution if one exists. Check that the chosen facts can be obtained and used together in time. If only certain packages of facts are available, compare those packages on the same conflicts. A failure to obtain a fact separately need not prevent obtaining it in a package. For the fewest new facts compare the lengths of the successful lists, including across all permitted displays and switches. If obtaining a fact itself changes the offers, timing or permissions, reconsider the changed work.

#### GOALS.11:4.6 - Take the priorities back to the work

The order calculation is exact for fixed sets and comparisons. Different situations need not occur together for their demands on the same standing rule to conflict. But can every situation used in the argument still arise **under that rule**? Start before the first offer. Follow the responses each proposed rule allows, including declining or waiting. After each response work out which jobs, evidence and time would still be available for the next choice. Use actual booking or submission terms to rule out a sequence. A conflict confined to cases the rule prevents cannot refute it. Check what the prevention itself costs the recipients. Did we still provide what they had a right to be offered?

For a small fixed set of categories, suppose the rules, the rights they must preserve and the participants’ responses depend on scores only through order and ties. If the same priorities change which offers come in, try the possible orders, including ties, and follow each through the work as above. Include every response still allowed on its terms. There is no need for more ranks than categories. Removing unused ranks preserves all those comparisons and therefore leaves the same responses open. If the amounts scored also determine pay, check what participants would gain from submitting the work at those amounts (GOALS.10 §4.4).

If the scale fails, ask which decision it would be better to make separately. Could you show the whole set and test a proposed replacement on its merits? Compare the time and skill needed to judge changes separately with the cost of obtaining the distinctions for one scale. Who would have to prepare an offer or an objection under each arrangement? Rebuild the comparison if that work puts any option out of reach. If someone can authorize exceptions, include those choices too. If the scale works, use the terms, timing and means available to the performer to work out how the promised [range can actually be supplied](../cust/17-cust-4---configure-a-customer-solution-and-place-differentia.md#cust4421---what-can-the-customer-choose-before-they-know-the-final-variant) and what [choices the implementation preserves](../../engineering-dpf-suite/cad/13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command). Ask the performer about any missing provision or commitment that could change that conclusion. Can the customer exercise the right while it is useful?

**Can the service finish on time?** If every permitted switch raises the score on a fixed finite scale and the retained option’s score cannot fall between switches, the ranks above its present score bound the number of switches left. If new facts can lower that score, follow those changes too. The same step up could become available again. When the rule admits a return to the same option, check whether the same rights and conditions would still hold there. A repeatable cycle that participants can choose indefinitely defeats a guarantee of completion. Allow for every change the customer can still request at each step. A bound on the number of switches leaves the time for each request and response open. Who can close the choice, what happens in the absence of a request and how long will delivery take? Check [how many rounds the work could take and how long they could last](../../../sections/09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence). Return to [GOALS.10 §4.6](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md#goals1046---repair-the-part-that-permits-the-loss) for the consequences of the rule and what to change. [Trace a right to revise through to delivery](20-goals-11---build-a-priority-scale-for-offers-and-replacement.md#goals115---archetypal-grounding).

### GOALS.11:5 - Archetypal Grounding

**A slot at the press (§§4.1–5).** [In the print shop](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md#goals1051---the-press-has-one-slot-left-today) either batch size can have the earlier deadline. The press scores each batch using only attributes of that batch. Giving the batch due today sole priority requires the larger size to beat the smaller on one occasion and the smaller to beat the larger on another. Trace the cycle through the actual batches. The demand that the two large batches score alike comes from using size. So does the tie between the two small ones. If the press can also use the due date, jobs of the same size with different due dates can now be scored differently. If only the large batches can be marked, can we manage? Put a large batch due today above the small ones, a large batch due tomorrow below them. This works for these two pairs. With only two ranks the small batches could not occupy the middle. For the same two pairs, learning which batch is due today in both sizes lets two ranks suffice. A scheduler allowed to infer one deadline from the other and the promise of exactly one urgent job would have a different rule.

Now suppose the shop is allowed to rank jobs only by the time left until collection, with every order due today having less time left than any order due tomorrow. The clerk obtains the time both batches became available for scheduling and each promised collection time, and passes on the interval. The press can give priority to the shorter interval even if it may not rank customers by either time separately. If the clerk obtains the second time only after assigning the slot, return to §4.5: this distinction would arrive too late.

**The draft on offer (§§4.3–5).** In [the editor’s choice](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md#goals1052---may-the-assistant-replace-its-answer), the full draft with the extension must beat the complete shorter one at first, yet the editor wants to be able to switch to the shorter one. The resulting conflict survives even with a distinct category for every draft. If the editor agrees, offer both complete drafts initially. To keep the original offer, propose allowing a switch on request when the shorter draft preserves both prices and their applicable limitations (GOALS.10 §5.2).

**Who can stop the revisions (§§4.4, 4.6)?** This time either complete draft may already be in use, independently of its score. Only those two drafts are eligible and their scores stay fixed. Each time the editor receives a draft, the service holds it for five minutes. Up to and including the end of the fifth minute the editor may request a switch exactly when the other draft scores at least as high. The service takes ten minutes to supply the replacement. The same terms apply again. Without a timely request the service delivers the current draft. Delivery takes another five minutes and must finish within 25 minutes of first showing the editor a draft.

The service has promised to allow at least one direction of change. Either direction alone works. Even at the latest permitted request, one switch takes 5 + 10 + 5 + 5 = 25 minutes including the two holds and delivery. With both directions open, two requests made within their respective limits can take 5 + 10 + 5 + 10 minutes even before the final hold and delivery. Neither switch is forbidden on its own.

A higher score for the shorter draft allows the switch from the longer to the shorter and prevents the return. Reversing the scores reverses those permissions. A tie would permit both. If the service must first show **both** drafts under the highest-score rule, the tie is compulsory. No scale then keeps the promise about revisions. The service could negotiate a single right to revise that expires when used, or offer a choice once and take the selected draft straight to delivery. Those are changes to the terms, not new scores.

### GOALS.11:6 - Bias-Annotation

Who supplies the categories? A rule using only what the provider records can erase a difference that matters to the customer. Recover the promises before treating past displays as the complete list of intended choices. A rejected offer may never have reached the record.

### GOALS.11:7 - Conformance Checklist

* What combinations of offers and changes must the rule cover? Which facts may affect a score, on which occasions?
* How does each comparison follow from a requirement? What can be taken on a tie? What has to be offered together?
* For a proposed scale, why will it work on every required occasion? For a minimum, what rules out fewer ranks? For a rejection, which alternatives does the conflict exclude?
* Which distinctions could break a conflict? Can they be obtained and used together in time? What remains to do to honour the choices the scale permits?

### GOALS.11:8 - Common Anti-Patterns and How to Avoid Them

**Using a priority tie as a judgement of equal value.** Ask why the options must appear together. A promise of choice can require a tie even if the customer strongly prefers one.

**Repairing just the first bad comparison.** Rebuild all the comparisons on the new categories. A new fact may resolve one conflict and leave another.

**Dividing by the occasion.** If the same category has to score alike everywhere, test demands from separate occasions together.

### GOALS.11:9 - Consequences

You can tell the provider what a common scale would have to recognize and when asking extra questions cannot help. Finding one contradiction can be cheap. Choosing among many acceptable displays, replacement paths and sources of information can make the search costly. Stop at one workable scale when the task does not require the cheapest or shortest one.

### GOALS.11:10 - Architectural Rationale

The same comparisons control what can come first in a set and what can take the place of a current choice. They come from different promises. Retaining the source of each comparison lets the practitioner change the use of the scale, its inputs or the promise that made it necessary.

### GOALS.11:11 - SoTA-Echoing

[Möhring, Skutella and Stork](https://doi.org/10.1137/S009753970037727X) give the feasibility method for scheduling with alternative predecessors ([Stork, §2.3, Algorithm 1](https://webdoc.sub.gwdg.de/ebook/diss/2003/tu-berlin/diss/2001/stork_frederik.pdf#page=29)). Section 4.2 derives those alternatives from the decisions a priority rule must protect. It needs the sets of competing options and the acceptable choices within each, but no estimate of willingness to respond to pay. Use it for an actual priority rule, not as a substitute for those estimates in a payment decision.

For complete, transitive preferences, Richter’s congruence axiom rules out cycles with a strict comparison ([Cajueiro and Ribeiro, Axiom 1 and discussion](https://www.bristol.ac.uk/efm/media/workingpapers/working_papers/pdffiles/dp25806.pdf#page=10)). In §§4.3–4.4 the comparisons come from the options a recipient must see and the changes the procedure must allow or prevent. Counting strict increases gives the rank requirement for that design. A category must receive the same score wherever it appears, even when its members have different consequences. Imposing that restriction can rule out a display that item-by-item scores could produce. A failure here leaves open both a different display procedure and the recipient’s preferences.

Can an incomplete preference explain the choices observed across sets of offers? For a finite set of alternatives see [Cajueiro and Ribeiro, Theorem 1](https://www.bristol.ac.uk/efm/media/workingpapers/working_papers/pdffiles/dp25806.pdf#page=13). Here the offers and requested switches constrain a single score. Section 4.5 returns from those constraints to the facts the procedure needs in time to compare the options.

### GOALS.11:12 - Relations

[GOALS.10](19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md) supplies the choices to protect. [PSDA.6](../../psda/23-psda-6---represent-values-and-trade-offs.md) deals with constructing and using preferences. [E.13 §4.5.1](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/43-e-13---pragmatic-utility-and-proxy-to-value-alignment.md#e13451---can-a-rule-based-on-these-measures-respect-every-required-verdict) handles the separate question of preserving approval decisions. [GOALS.12 §4.2](09-goals-12---pursue-a-goal-from-agreement-to-revision.md#goals1242---choose-a-way-that-can-deliver-substantiate-and-correct-the-result) takes a change in the way work is selected back to the evidence of achievement.

### GOALS.11:End
