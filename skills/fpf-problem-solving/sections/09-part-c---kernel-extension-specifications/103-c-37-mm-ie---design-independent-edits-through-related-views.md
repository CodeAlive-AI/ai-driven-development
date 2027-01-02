## C.37.MM.IE - Design Independent Edits through Related Views

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Guidance within the stated applicability

### C.37.MM.IE:1 - Problem frame

**If I undo my changes through different views, what will I get back?** I may recover the settings and still lose a detail needed for the next edit. The question arises even when I am the only one editing the model and every view agrees.

To design or check an editor, start with work someone will want to do after trying a change and undoing it. Compare paths from the same start to any one set of settings, including a return to the old ones. Could the paths leave different work possible? Determine when they need the identical source and when they need the same opportunities for work (§4.1). Find a rule for choosing the revised source model on every request, determine how much the editor must remember or show which change prevents the promised return.

For [one correction](102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm44---reopen-only-the-dependent-conclusions), trace what it changes and find a source that meets the commitments. For [a sequence of replacements](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order), establish who may choose the order and which intermediate arrangements have to work. Come here when the next request can reopen a choice indefinitely, even if all combinations already work.

### C.37.MM.IE:2 - Problem

Two source models can look the same in every editable view. Does it matter which one the editor returns? The next edit may depend on a distinction the previous one erased. Even if each editor can undo its own change, using them together may defeat the promised return.

### C.37.MM.IE:3 - Forces

Users want the freedom to try a setting without committing to it. They may also want an earlier trial to influence the next revision. Keeping every trial costs space and may disclose choices. Discarding a distinction may foreclose work nobody has asked for yet.

### C.37.MM.IE:4 - Solution

*Which settings can I change independently? → What else should change with them? → What must come back when I restore the settings? → Which edits will still let me do that next time? → What must the editor remember?*

#### C.37.MM.IE:4.1 - What must come back?

Start with one request. Trace each displayed value it could affect back to the decision, calculation or observation that supplied it. Try asking for one value to change while another stays put. Check who is entitled to choose each and which combinations the work requires. Separate independent choices from the values calculated from them and details left open by the edit. A **setting** is the value selected for one such choice. Read the choices in a fixed order from each source model. Call the list its **settings**. A request selects a value for one choice. The editor must return a definite source model. Read it back. The requested value must appear and every other independent choice must keep its value. Recalculate dependent fields.

Establish which source changes are permitted for each request, including a request for the current value. If reselection must leave the source unchanged, allow only that result. Respect prescribed edits. Retain the information, authority and means needed to do the work. Check that changing the source model is within the editor’s power. Acting on what the model describes is a separate undertaking.

Compare any two finite sequences from the **same start** that end at the same settings. Include doing nothing. Ask what ought to agree:

* **The source itself**, including what no view displays. With just the current source and the request, use §4.2. If a separate record can guide the edits, use §§4.3–4.4 with the identity of the source itself as the required entry at every destination.
* **Exactly the same opportunities for work** at those settings. Identify who or what will need the result and what counts as the same opportunity for each. Compare the two destinations at the same settings. Take an action available at the first and try to complete it with the material, permissions and time available at the second. For a return to the starting settings include the unchanged source in this comparison. Repeat in the other direction to find any new choices. Check each opportunity the agreement covers, including any the user has yet to exercise. Include the ability to [revise a parent](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another), challenge a translation or reopen a decision when required. If the work calls for the original evidence, can you still produce it? Preserving [all guaranteed answers](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning) can still cost someone a choice. Use §§4.3–4.4.

Use a finite number of choices. Any admitted model can be the start. There is at least one such model. At each turn the users can select any value for any one choice. The editor knows the current model and request. The same rules apply throughout. Nothing else changes between turns. Keep a [history of trials](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394343---how-can-i-try-a-change-and-still-try-another) outside the source if it need not be restored.

Can the settings [combine freely](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent)? Asking for each in turn must reach any list. A missing combination defeats both promises. A source for every list still leaves the problem of reaching it by permitted edits. What if users need only the freedom to edit again? Under the conditions above, check that every request at every model has a permitted reply with the right settings. This is necessary since any model can be the start. This suffices to leave a reply possible after any finite sequence of permitted replies. Each leaves an admitted model where the same test holds. To run the editor, show how to find and apply one such reply in time. For a finite list of models and requests with known permissions, choose and store one allowed reply for each pair. Two paths back to the same settings could still leave different work possible.

#### C.37.MM.IE:4.2 - Recover the very same source

**If you already have an editor**, check the following laws from every model, in addition to reading back the settings. The editor here uses only the current model and request.

1. Selecting the current value leaves the source unchanged.
2. Setting one choice twice has the effect of setting it directly to the second value.
3. For any two different choices, setting them in either order gives the same source.

The promise requires these comparisons because the final settings agree. Conversely, exchange adjacent requests on different choices until each choice has its own run. Keep only its last request. Insert selections of the initial values for untouched choices. Every sequence is now equivalent to setting all choices once in a fixed order. Only the start and final settings matter.

**Can the authors supply their commands independently?** Suppose each author supplies the rule for setting one choice. They may install any combination of the offered rules, then keep those rules throughout the edits. The rules use only the current model and the request. Check that every offered rule always makes a permitted edit with the right settings and passes tests 1 and 2. Apply test 3 to each pair of rules for different choices. If every author offers at least one rule, these tests are necessary since each rule and each such pair could be installed. They suffice because every installation now meets all three laws. What if editors can [switch rules between edits](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie43---preserve-the-work-after-any-further-revision)?

**To construct an editor**, choose one complete list of settings as a reference. Imagine switching a model to that list. Call the result its partner. Switching back must restore the model, by comparison with doing nothing. Starting at the reference and switching out and back proves the converse. Thus at every list the models must pair one to one with the reference models. Each edit must leave the partner unchanged. Switching to the reference after the edit must give the same source model as switching there directly. This follows by comparing the two paths from the same start.

For finite sets, start a group at each reference model. Give it one member at every other list, using every model exactly once. With unrestricted edits, equal counts at every list suffice: match by position in any fixed ordering at each list. With restrictions, try the following.

* Keep the results of prescribed edits with their sources. Reject a group with two different models at the same list.
* Between members whose lists differ in just one choice require the corresponding edit **both ways**. Require permission to leave the source unchanged on reselection.
* Fill the groups, trying unused models at the missing lists. If a link fails or a group cannot be filled, reconsider earlier placements. If every arrangement fails, no such editor exists. [Why can reversible links fail together?](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie51---can-the-drawing-office-trust-two-reversible-edits)

On a request use the member of the same group at the new settings. No trip through the reference is necessary. The group never changes, so its unique member at the final settings gives the promised result. A failure can prompt you to retain a dormant alternative in the source, [branch](122-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces) or negotiate a narrower promise.

#### C.37.MM.IE:4.3 - Preserve the work after any further revision

Suppose there are finitely many source models, choices and values. Which opportunities for work does each model give each participant? Account for rights, capabilities and deadlines. If several tasks must remain possible together, check them together. The editor may see more than the participant who must act. Hold fixed what that participant can tell in time. Is there a permitted way to proceed that works across all the models still possible for them? [Check later choices](../../dpfs/foundational-thinking-dpf-suite/not/14-not-5---translate-between-notations-while-tracking-lost-dist.md#not544---expose-distinctions-the-target-collapses) with what they can learn by then. The test below assumes we can now specify the opportunities at each model. If they depend on which replies the editor will give, test the editing procedure and the way the participants do the work together. The record considered below guides the editor alone. If someone uses it to do the work, include its contribution in the model.

**What would you have to promise at the start?** Draw up a table with one row for each complete list of settings. At the initial settings enter the starting model’s full set of opportunities within the agreed scope. For each other row try each distinct set offered by a model at those settings. Check that the required work is possible in every row where it is due. If a start comes with further restrictions on its table, count it as covered only by a table meeting those restrictions. Different starts can require different tables.

A successful editor determines such a table at the start. Request all the settings in a row to find its entry. Every other route there must give the same opportunities. After any first edit, all rows are still within reach. Prepending that edit to the requests for a row makes no difference to the promised entry. Thus **a change can alter the work available now but must preserve the entire table for later**.

**Can the next editor choose afresh?** Suppose every model can be a start. For each model and request, anyone taking over can use any reply on offer there, however we reached that model. No separate record guides the edits. Check first that every request has a reply and every reply meets the terms of the edit. Join each model to every model any offered reply can produce, including replies that change the settings. Follow links in either direction to form groups. Within each group, compare the opportunities at each list of settings. They must agree wherever the settings agree. For exact restoration require just one source model there.

Why check even a link that works only one way? From either end we can ask for any list of settings. Every continuation from the destination is also possible after taking that step from the origin. So if the promise holds, the tables at both ends must be identical. This equality carries along the links in either direction. Conversely, edits never leave their group. Agreement there gives the promised return for every sequence. Check any further restrictions on each start’s table as well. To design **one** editor that can choose its replies, use the following less restrictive tests.

**Can the model itself tell the editor enough?** For each model choose a table that covers it as a start and matches the opportunities at its own settings. For every request from every model, find a permitted result with the requested settings and the same table. Try other assignments if a request fails. If successful, fix one such reply for each model and request. Each reply preserves the table, which proves sufficiency through any number of edits. Conversely, an editor using just the current model and request must make the same future choices there however it got there. Its tables give just such an assignment.

**Would keeping a record help?** For each candidate table list all models that agree with the entry for their own settings. Remove any model from which some request has no permitted result at the required settings still on the list. Repeat until no further removal is possible.

* For each starting model, check whether it remains on the list of at least one table admissible for that start. If any starting model fails this test, even keeping the full history cannot help. From any start, all models a successful editor could reach fit the start’s table. Each request at any such model has a reply within that reach. There could be no first removal of one of those models.
* Otherwise, for each start choose an admissible table whose surviving list still contains the starting model. Keep its identity and always choose an allowed reply on its list. This gives a working editor. Before storing the whole table identity, ask how much the current model already tells you (§4.4).

See [§5.2](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie52---what-must-survive-a-switch-to-a-summary) for the difference between a lost source and a lost choice of work.

#### C.37.MM.IE:4.4 - How many values must the editor remember?

Suppose you can initialise a mark from the starting model, read it with the current model and rewrite it at each edit. The editor has no other memory. Marks do not change the permitted edits or the opportunities. One possible value means no extra information.

For each table retain a subset of its surviving list, possibly empty. Each start must belong to at least one retained subset for a table admissible at that start. In each retained subset, every request at every member must have at least one permitted reply at the required settings **within that subset**. Recheck this after any pruning.

Count the retained tables at each model. Take the largest count. **Minimise that largest count** over the covers that pass both tests. For small designs try the possible subsets, discarding any that fail the reply test before combining them. If the storage limit is fixed, stop a trial as soon as one model exceeds that limit or a still uncovered start has no remaining candidate.

**Why this is enough.** Number the retained tables separately at each model. At the start choose one covering table and store its local number. Read the number at the current model to recover the table. Give a reply within its subset and write the number of the same table **at the new model**. The largest count supplies enough numbers. One number may denote different tables at different models. Through a run keep the table, changing its number when necessary.

**Why fewer values cannot work.** Take any working editor. Collect, for each starting table, the models it can reach from the starts with that table. These subsets cover the starts and pass the reply test. Two different tables reaching the same model need different marks there. Otherwise ask for a row on which they differ. From the same model and mark, the same sequence of requests gets the same replies, so the editor would have to supply two different sets of opportunities with one result. Hence no editor can use fewer values than the minimum above.

The largest surviving lists answer whether a record can suffice. Counting their overlaps can overstate the memory needed. See [§5.3](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie53---would-two-summaries-save-any-memory).

**For exact restoration with unrestricted edits there is a shortcut.** Suppose the only requirements are to read back the settings correctly and to recover exactly the same source at the same settings from each start. For finitely many sources, let the largest number of sources at any one list of settings be M and the smallest be m, with m positive. The least number of mark values is M divided by m, rounded up. Here the editor chooses the initial mark for each source. If instead every pair of source and mark can be a start and must itself be restored, apply §4.2 to those pairs.

Start all M sources at the most populous list and ask for the least populous one. The m possible destinations, together with their marks, must distinguish the M starts, since requesting the original settings must recover each of them. Conversely, prepare M tables. At each list distribute its sources among the M tables as evenly as possible, one source per table, cycling through all the sources there. This represents every start. A source at a list with n models appears in at most M divided by n tables, rounded up. The editor can move to the prescribed source in the same table on every request. The local numbering above therefore attains the bound. See [§5.2](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie52---what-must-survive-a-switch-to-a-summary).

#### C.37.MM.IE:4.5 - Which promise or means should change?

Find the first blocked request, forced disagreement or loss of a needed distinction. Would authority to change another part of the source remove it? Would a separate version cost less than carrying the distinction through every edit? Try the revised conditions across the whole design. Compare the cost of [keeping starting materials](122-c-40---develop-branching-search-from-reusable-material.md#c40412---develop-and-use-materially-different-continuations), the right to retain them and the time to find and execute a reply.

**How fast can I edit with this much memory?** In a finite design suppose the current source, request and new source fix the entire response time, including the choice of reply and any change of mark. Try the distinct times as limits, shortest first. At each limit discard slower replies and test §§4.3–4.4 with the available memory. Exactly the replies meeting the limit remain, so the first success gives the least possible worst-case time. If all limits fail, the editor needs different means or a changed promise. If times depend on mark values, compare actual transitions between model and mark pairs, including the numbering.

If the editor cannot see which model it has, local numbers alone may be unreadable. Choose [one instruction that works for every source the editor cannot yet distinguish](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent). Allow for every possible outcome. What can the editor observe by the time it updates its memory? For each observation, including no visible change, find a mark that covers all possibilities still consistent with the evidence then available. Check that the same procedure works for every permitted continuation. If only some later settings are available, a request that would distinguish two tables may be impossible. Establish the needed distinctions again for the permitted continuations. When a trial is meant to [teach us to change the next model](109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms46---reopen-the-method-when-the-task-or-the-practice-changes), ask which effects of the trial ought to persist.

### C.37.MM.IE:5 - Archetypal Grounding

#### C.37.MM.IE:5.1 - Can the drawing office trust two reversible edits?

A plan editor offers portrait or landscape on the page panel and a border on or off on the print panel. The source also records which of two title blocks the office will use on issue. Neither panel shows it. For each pair of settings both source models are valid. The office wants to try the settings in any order without affecting the choice it will recover on return.

The only installed commands work as follows. Changing the border preserves the title block. Changing orientation preserves it on an unbordered page but exchanges the blocks on a bordered page. Reselecting does nothing. Each panel alone can restore either of its settings and the whole source.

Start in portrait without a border. Add a border and then switch to landscape: the block changes. Switch first and add the border afterwards: the original block remains. The print settings agree. The office cannot promise the same source. By [§4.2](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie42---recover-the-very-same-source) the commands force two members at the same settings into one group. If the office installs a command that also preserves the block on bordered pages and can choose it instead, it can form one group per block. All eight sources now have a place.

What if each drafter may use either of two orientation commands on every change? One always preserves the block. The other always exchanges the blocks when the orientation changes. Both leave the source alone on reselection. With the border command unchanged, either installation on its own restores the source. But switch to landscape with one command and back with the other. The portrait now has the other title block. To let drafters change tools freely, [check the replies together](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie43---preserve-the-work-after-any-further-revision).

#### C.37.MM.IE:5.2 - What must survive a switch to a summary?

A maintenance planner can set a job sheet to detailed or summary form. There are two detailed layouts and just one summary. The summary generator discards the layout. From the summary the planner can restore either detailed layout. The editor can always leave the current sheet unchanged.

The planner first asks for the very same source back without any other record. Two detailed sources cannot pair with one summary. If the editor can remember the original layout separately, one mark value per layout suffices for exact restoration. At the single summary the editor needs both mark values to tell the two possible origins apart. But if either detail layout allows exactly the same checks, the planner can ask instead to preserve the checks. Both layouts supply the same row of [the table in §4.3](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie43---preserve-the-work-after-any-further-revision). In summary form only the job totals can be checked. One table covers all three sources. Returning from the summary to the first layout every time works.

Change the brief. One detailed form supports a check of each part against the issue register, the other a check of each shift against the roster. The summary still retains just the totals. The planner must recover exactly the previous choice of checks on returning to detail. The two tables now disagree in the detail row. At the sole summary the editor has to tell them apart. A mark with two values suffices. At the start in detail record which check the form supports. At a fresh start in summary either table may be chosen. On return to detail use the recorded choice. If one form can no longer be produced from the summary, even the record cannot secure the return to that form’s check.

#### C.37.MM.IE:5.3 - Would two summaries save any memory?

Offer a left-aligned and a centred summary, each allowing just the check of totals. Alignment is an internal layout choice, not another setting the user selects. Either detailed form may now produce either summary. Both summaries can still produce either detailed form. Both summaries therefore survive for both tables of §5.2.

Counting that overlap suggests two marks. Instead reserve the left-aligned summary for the parts check and the centred one for the shifts check. Pair each with its detailed form both ways, leaving the source unchanged on reselection. Each source now carries just one table. [Section 4.4](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie44---how-many-values-must-the-editor-remember) gives one mark value, hence no extra memory. If the print service requires both detailed forms to produce the centred summary, the promise about checks requires both tables there again. The left-aligned summary can still serve as a start.

Allow either summary again. Making the left-aligned summary from either detailed sheet takes four seconds. All other edits take one second. Both times include any work on the mark. To preserve the checks without extra memory, the detailed forms must lead to different summaries. Otherwise how could we tell which check to restore? The pairing above attains four seconds.

With two mark values, remember the check. Choose either at a fresh start in summary and leave the sheet alone on reselection. After a visit to detail always return to the centred summary. Every edit now takes one second. If we need the **same sheet** back, a trip from the left-aligned summary to detail forces a four-second return even with memory ([§4.5](103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie45---which-promise-or-means-should-change)).

### C.37.MM.IE:6 - Bias-Annotation

A changed value can be easy to see in a view that says nothing about a lost option. From the agreed work and the means available to the next user, derive which choices are open to them (§4.1). Ask them about any missing purpose or resource that would change the comparison. Compare the choices after different routes to the same settings. A hidden difference matters only under the promise being made.

### C.37.MM.IE:7 - Conformance Checklist

* Who may request which changes? Which settings, source distinctions and opportunities must the editor preserve?
* For each request, can the editor identify and execute a permitted change using what it will know then?
* Does one rule cover every continuation from each admitted start, including return to the starting settings? Which argument establishes this?
* If memory is needed, what survives, who can read and rewrite it, and what rules out a smaller record if a minimum is claimed?

### C.37.MM.IE:8 - Common Anti-Patterns and How to Avoid Them

**Accepting each pair of versions separately.** A permitted match at one place can force a different match elsewhere. Follow the same source through the other choices before accepting the editors together.

**Storing every possible distinction.** One editor needs a reply for each request. If it can choose which allowed reply to give, try narrowing its choices before buying storage. If the user has the right to select the reply too, include that selection in the requests.

### C.37.MM.IE:9 - Consequences

You can distinguish a missing source, a forbidden change and a lost distinction. Each calls for a different revision. The construction may require a large search even when applying the chosen edits is cheap. Check the cost and feasibility of the actual implementation.

### C.37.MM.IE:10 - Architectural Rationale

A view specifies what someone can read or change. The source can carry distinctions outside that view. Returning to a particular source and recovering the same work impose different constraints on how those distinctions travel. Both constraints reach beyond one correction because each result is the starting material for another edit.

### C.37.MM.IE:11 - SoTA-Echoing

Here a *lens* in bidirectional programming pairs an operation for reading a view from a source with an operation for updating the source given a requested view. C.29 uses *mathematical lens* more broadly. A calculation on a representation can answer a question without giving anyone a way to edit the source through it. The [constant complement account of lenses](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/ssbx-intro.pdf#page=8) explains why an editor that forgets overwritten settings can retain a stable partner. [Foster, Pardillo-Laursen and Zeyda, §3.9](https://isa-afp.org/browser_info/current/AFP/Optics/document.pdf#page=12) give the independence laws for separate views. For exact restoration by an editor using just the current source and request, check them together with readback, reselection and overwriting for each choice (§4.2). When the permitted changes are given instead, §4.2 works back to compatible groups. Checking each view alone costs less but misses a conflict forced by the other edits. With separate authors we apply the same laws to the commands they can install together. If each editor may choose a command afresh, §4.3 derives a test for all the offered replies from the right to continue any edit. It can reject an offer even when every fixed installation works (§5.1). Reconsider that test if the available commands depend on earlier choices.

[Matsuda, Nguyen and Wang](https://mengwangoxf.github.io/Papers/ESOP26.pdf#page=2) allow partly specified updates to express what the user cares to change. Establish what is left open before requiring any value to stay fixed. Even a fully specified choice can leave several sources. When exact restoration would impose unnecessary restrictions, §§4.3–4.4 derive what to retain from the promised work. They require an account of opportunities and legal replies that a comparison of displayed values alone cannot supply.

When only the work matters, matching the sources themselves can rule out a design that serves the user (§5.2). If there is room for the identity of the selected table, the elimination in §4.3 can save a search over subsets. Spend the extra design effort in §4.4 when storage matters: overlaps in the surviving lists need not be compulsory (§5.3). Reopen the choice if requests become conditional or the record starts to serve the work as well (§4.5).

### C.37.MM.IE:12 - Relations

[C.37.MM §4.4](102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm44---reopen-only-the-dependent-conclusions) traces a correction to the decisions that still bind, values that need recalculation and choices the editor still has. [B.5.MR §4.2](../08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness) compares the commitments of models. [C.36.RP §4.6](157-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp46---keep-the-means-of-renewal-available) also eliminates possibilities that cannot continue. [C.39 §4.3.4.17](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent) considers what to remember when handing on a choice under incomplete observation.

### C.37.MM.IE:End
