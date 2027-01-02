## SYSE.34 - Change Software and Persistent Data with a Recovery Boundary

> **Status:** Stable

> **Normativity:** Guidance within the stated software-and-data change use; examples are illustrative.

### SYSE.34:1 - Problem frame

Use this when changing software can alter what survives in storage, what it means or which operation can use it. Take a write the new version could accept. If we had to return to the previous version straight afterwards, what could it read, change and save? Which later work would fail?

**First move.** Find the first change that could prevent a promised use or return. Can we prepare its recipients before allowing that change? Try an old write reaching the new version too. Include work already under way. Establish what the service can actually preserve and who may agree to any loss or interruption.

If the data contract is unchanged, a compatibility check may suffice. Unchanged fields alone do not establish that. When a transition is needed, design and test the change and the way to recover from it. Identify the storage behaviour, permission or other provision still missing.

### SYSE.34:2 - Problem

An editor can lose a distinction before sending a perfectly valid update. A copy can match its source and fall behind on the next write. Restoring a service can leave it unable to act on its own earlier commitments.

What changes must go together, which may proceed independently, and what would it take to recover after any permitted interruption?

### SYSE.34:3 - Forces

| Force | Practical tension |
| --- | --- |
| Continuing service and simple change | Coexistence reduces coordinated interruption but adds compatibility and synchronization work. |
| New meaning and reversibility | A richer representation can improve use while making an exact return impossible. |
| Bounded migration and concurrency | Small batches control load; concurrent writes still need an explicit ordering rule. |
| Technical recovery and acceptable loss | A restore mechanism can work while its time or information loss remains unacceptable to the work that depends on the service. |

### SYSE.34:4 - Solution

#### SYSE.34:4.1 - Recover meaning, consumers and authority

**Start with the work to preserve.** Using [SYSE.2 §4.0](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd), state a change of information as a test. Given the prior state and an authorised action, what should the next agent be able to recover and do? What may the action replace? Which identity, order, precision and distinctions between missing and present values matter? Set the limits on delay, interruption and loss with those entitled to decide.

Take a later use, including any promised return. Try changing a detail of the original record within the permitted range. If the recipient would have to read, report or do something different, follow that detail through submission, storage, transmission and subsequent use. Which representation carries it at each step? Work out the conversion in each required direction. Can the recipient recognise when it applies?

Take two records whose difference the recipient needs. If only one is available, try its variant from the preceding step. Apply the same edit that should leave the relevant difference intact. Compare the intended results with the submissions, what each writer commits and what each reader recovers. At the first merger ask what else the recipient will know. If nothing distinguishes them, no conversion of that result can restore the difference. Preserve it before the merger, restrict the edit or seek agreement to a different result ([§5.1](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3451---define-a-reversible-address-correspondence)).

**Do the edits survive together?** Start two permitted edits from the same state. Let one writer commit, then let the other submit an edit based on the original. May the later writer replace the whole record? If both changes are due, apply the edit to the current state under protection, or make acceptance conditional on the version at the write. On mismatch reconcile and check again. Involve every writer that could undo the result. If the edits conflict, who may settle it? See [§5.2](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3452---keep-one-write-authority-during-coexistence).

Find every relevant writer and reader, including jobs, imports, replicas, recovery tools and infrequent clients. Establish which database or storage edition, constraints, triggers, isolation and permission conditions the procedure will encounter. For an existing installation, check its effective configuration.

**Which change belongs here next?** Version the migration operations and their order with the application. With the operators of each database, compare the intended steps and their prerequisites with what was applied, checked and left in progress there. Can affected teams see the difference? If the record disagrees with the installation, establish which steps are still due. When an outcome is unknown, include the possibility that work continues. Take a step only if its prerequisites hold and its effects are acceptable in every case still possible. Otherwise resolve the difference first ([§4.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3443---construct-the-write-and-backfill-mechanism)). A recorded schema change can leave the data incomplete. The platform operator can supply a mechanism without having authority to accept a loss.

#### SYSE.34:4.2 - Choose a change strategy and its states

**What really has to move?** Is the work to move records once or to keep providing access across systems? Can work already under way finish where it started while new work starts elsewhere? Follow later queries, corrections, retries and restores. How will the service find the responsible store before acting? Account for work spanning both, including joint updates. Price continued support for the original store.

**Which records have to move together?** Suppose we are dividing one collection between its current store and a new one. Each record will have one home for the period in question. Link records that some permitted operation must handle in the same store. Include all such operations that may be needed over that period. Follow every link from each record required in the new store. All records reached must move too, since separating either end of a link would prevent that operation. If one must stay, change the operation, the timing or the placement constraint. Otherwise, when these links and fixed locations are the only restrictions, this is the least set to move. Leaving the rest in place cuts no link. A shared reference alone need not force a move. Check whether a copy, on its actual update terms, would do ([§5.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3456---how-much-must-actually-move)).

**Can service pause?** Compare a bounded interruption with coexistence. Include the wait for earlier work to finish, conversion, the switch, checks, resumption and what to do if the change stops part way. Establish where requests go meanwhile and how much work will be waiting. A pause may cost less than supporting two meanings at once. It cannot bring an unreachable client up to date.

For coexistence, [expand what can be used, move the work and only then remove support](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3446---derive-the-transition-from-compatibility-in-both-time-directions). One implementation may serve both interfaces. For each intermediate state find the permitted reads and writes, the changes still possible and the available return or forward repair. Include partial execution. Which change first needs the new provision? Which first makes the old return impossible?

#### SYSE.34:4.3 - Construct the write and backfill mechanism

Start with one authoritative value for each fact if it can express all accepted changes. Can the other interfaces derive what they need from that value? If separate writes can conflict, settle their order or reconciliation before relying on either result ([§5.2](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3452---keep-one-write-authority-during-coexistence)).

**Which state did the copy catch?** From the operations the copy will support and the agreed scope of the transfer (§4.1), establish which records belong in the copy. Apply that selection to the authoritative starting state. Follow the changes, including deletions, to a chosen point in their order. Apply the selection again at that point. A change to one record can bring another into scope or take it out. Trace the result to the copy. Does it reflect the last applicable change to each record? Check back from the copy for stale entries, including records that should have disappeared. Who will preserve this correspondence from then until the first dependent read and on every subsequent change?

- If the write can maintain both forms in one transaction, establish that it applies on every write path. Fill earlier records from the protected current value or check the version at the write. A copy taken before a correction must not undo it ([§5.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3453---backfill-current-rows-rather-than-cached-values)).
- For separate stores, can we obtain a snapshot and the corresponding position in a reliable history of changes? Account for every change from there. Preserve required ordering and transaction boundaries. Resolve overlaps, duplicates and gaps. Check what a reader may do while the copy lags.
- Where uninterrupted correspondence is unnecessary, can we exclude changes long enough to finish? Block new writes at the old source, settle those already admitted and identify its final position. Bring the replacement through that position, check the result and direct subsequent operations to the right store. Prevent delayed writes to the old one. A momentarily empty queue cannot establish this.

Combine these means where necessary. Test the storage mechanisms actually used. Include lock waits, space, work displaced by copying and the load when queued work resumes. If a gap remains, hold dependent use. Recover the missing changes, compare with the authority again or arrange an interruption.

**If confirmation fails**, what committed together? Check the updates, progress record and effects outside the store separately. Reuse a confirmed result where it suffices. For [repetition after interruption](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable), include intervening writes. Can every still possible history continue safely on the same instruction? Preserve later changes and avoid a second external effect. If this cannot be established, resolve the uncertainty or hold that operation. A correct final value may still leave open which attempt produced it.

**Can we afford to stop writing?** Use [the capacity left after other obligations](../../management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10142---construct-usable-service-and-a-first-load-bound). Of a permitted pause W, let h be the time needed to stop writes and settle pending changes, check the result after replay and reopen. If these steps and replay run in sequence, W must cover h. At a fixed replay rate c > 0 the remaining time allows at most c × (W − h) units of replay work. This much fits if it is all ready when replay starts and there are no other constraints. Divide the work by c to recover the time.

**Will waiting help?** Subtract the net work added while stopping from that allowance. If settling necessarily adds more than the allowance even with an empty queue, that pause cannot work. An upper bound alone exceeding the allowance leaves the question open. For a nonnegative balance, compare the current backlog with it. While the backlog is positive, steady arrivals at rate a and replay at rate c reduce it by c − a per unit time. If c > a, divide any excess by c − a to find how long to wait. If c ≤ a, waiting at these rates cannot clear an excess over a fixed allowance. If you reserved for a possible addition during stopping, an excess over the reduced allowance alone need not rule out a successful switch. In that case check the backlog and the net addition during stopping together for each possible sequence. If the work cannot fit, reduce arrivals, secure more capacity or change the transition. For bursts or variable costs use the work and service possible up to each proposed stop, including delays in seeing the backlog. An upper bound on work and lower bound on service can certify a fit. Missing that test need not mean failure. See [§5.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3456---how-much-must-actually-move).

#### SYSE.34:4.4 - Validate coexistence and the actual recovery claim

Trace the permitted histories first. At every interruption, what can still be read, written or restored, and by when (§§4.1–3, 4.6)? A permitted history that loses a needed distinction with no other way to recover it already rules out a guarantee of exact return. Use that result to revise the design. Derive the trials needed to qualify it from the histories it must support. Include limiting values, concurrent edits, partial execution, lost confirmations and replay. Keep the state that can cross the change. Apply the actual configuration change. Test connections and processes opened before the switch as well as fresh ones. Would a restart remove the very condition that could cause failure? Compare the next action with the one expected in [§4.1](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3441---recover-meaning-consumers-and-authority).

**Test the [means of change](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production) too.** If a migration can outlast the software it uses, keep the required tool and dependencies available or test its successor on a partly completed batch. Can it identify what remains, interpret the progress record, handle a missing acknowledgement and continue under its own permissions? Check the resulting work through the intended reader. Repeat for the means of recovery ([§5.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3453---backfill-current-rows-rather-than-cached-values)).

For a promised return, start in each consequential state or show why another covers it. Can the earlier software use all the *current* information it needs? If relying on an earlier copy instead, establish which changes it lacks. Can we restore the configuration as well as the data, bring legitimate changes forward, and reconcile external effects without repeating them? Use the actual backups and archives or establish their suitability. Compare achieved time and loss with the authorised limits. Keep a forward repair where a return cannot work ([§5.4](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3454---state-the-return-and-its-end)).

#### SYSE.34:4.5 - Execute within the boundary and separate contraction

Before activating a reader, establish coverage and continuing correspondence for every record it will rely on. Can it recognise and handle any excluded population? Proceed by authorised increments with observations and limits for stopping. If uncertainty still matters to that use, suspend it and return to [§4.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3443---construct-the-write-and-backfill-mechanism).

Keep what the promised return depends on. Changing the source of authority, allowing a new value or removing an old field can end that possibility. Apply [§4.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3446---derive-the-transition-from-compatibility-in-both-time-directions) before each such change. Use SYSE.29 to arrange continued use, migration or an authorised end to remaining commitments. Check what must happen to the retained data.

For a planned change, return the qualified procedure, its conditions and limits. After execution, return the state actually achieved, its evidence and any remaining limit to the work that needs them. An engineered procedure is not evidence that it has already run, and a successful migration is not general release permission.

#### SYSE.34:4.6 - Derive the transition from compatibility in both time directions

Start with the first action the new use calls for. Which formats might it encounter? Before the first new write, find every reader that could receive it, including a recovery process. Include queued work and clients that could restart. If consumers can be prepared independently, add the ability to read both forms before enabling that write. Check that it reached **every** affected reader or keep the write out of reach of the others. An adapter over one authoritative representation may cost less if it can express every permitted change.

**Which interpretation is available?** Follow each permitted writer’s output into the same population. If the setting is fixed, find one that gives the required interpretation for every possible write. If the reader can choose anew, group together writes that leave it with the same information at that point. Each group needs a setting that works throughout it and a way to select it from that information. A format identifier carried with the value can help. The running application version may have changed since the write. For a choice of settings on different evidence see [SYSE.53 §4.5](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return).

**Can we edit through an earlier version?** Reading what it understands can suffice for display. On a write, will it preserve the parts it does not understand? Pass them through unchanged only if they remain valid under the edit. Otherwise translate, route to a capable writer or seek authority to restrict the operation. Exercise the result with the version that relies on those parts.

**How far back can we go?** From each point where return is promised, take what could actually have been written there through the entire proposed return. Going back one step leaves the intervening writes in place. A second step tested only on earlier data may no longer work. For every remaining effect keep a capable recipient, convert it faithfully while the information survives or finish the work before taking that step. Compare the load and time of [recovery](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5543---can-we-get-there-from-here) with the promise, including the cost of keeping a receiving copy up to date.

For a guarantee, one tested state covers another only with grounds for every required result. Can all needed distinctions still be recovered? Would starting there demand any more time or resources? Include the work accepted during recovery. One required value that cannot be represented or recovered elsewhere defeats exact return. More time cannot repair that loss.

**When can we withdraw support?** When can a value still be produced? Follow it through each permitted delay, retry, copy and restore. At a proposed withdrawal, could any recipient still need that support, including at the instant of withdrawal ([§5.5](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3455---when-can-we-drop-the-old-reader))? Allow for a new delay that starts on restoration. If, however long we wait, some permitted history would still need the old service, waiting alone cannot let us retire it. Even a finite period of use after each restore gives no common end if restores that still need this service can occur arbitrarily late. Establish one limit covering all the remaining uses, or provide an alternative for any that could continue beyond the proposed cutoff. Keeping a converter on the restore path may be enough.

### SYSE.34:5 - Archetypal Grounding

#### SYSE.34:5.1 - Define a reversible address correspondence

This example illustrates how to preserve an edit through two ways of representing the same information. At ParcelWorks one non-partitioned PostgreSQL 18 table has an immutable row ID and a non-null Unicode text value D, stored as delivery_address. Old applications read and replace that whole value. Operators want to edit the first display line L separately from the remaining display text T. The agreed return to the old application preserves the text of accepted replacements, including trailing line breaks. A split must therefore retain whether the first separator existed even when nothing follows it. The form edits text without inferring postal structure.

Split D at its first line-feed character, LF. If no LF exists, set L = D and T = null. Otherwise L is the text before that LF and T is all text after it, including any further line feeds. Reconstruct D as L when T is null, or L + LF + T otherwise. L must contain no LF. Preserve every character; do not normalize whitespace.

| Old D | New L | New T | Reconstructed meaning |
| --- | --- | --- | --- |
| 12 Oak St | 12 Oak St | null | No line separator was present. |
| 12 Oak St followed by LF | 12 Oak St | empty text | The trailing separator is preserved. |
| 12 Oak St, LF, North, LF, Depot | 12 Oak St | North, LF, Depot | Remaining lines stay in the tail. |
| Empty text | empty text | null | Empty but non-null old text remains representable. |

To check the form, change only the street number from 12 to 14 in the first two rows. One result should end at “St” and the other immediately after the line feed. If both tails appear as a blank field and the form submits empty text for both, the adapter adds a line break to the first address. Both writes can pass a check that compares the stored value with the submission. The first address was already wrong when submitted.

If the editor permits only first-line changes, the form can carry the original T through the edit, including the distinction between null and empty text. The ParcelWorks operators also want to add or remove the first line break deliberately. The form therefore offers “Include line break after first line”. It starts clear for an absent tail and selected for an empty or non-empty tail. While there is text after the break, keep the break and ask the operator to move or remove the text before clearing the option. Changing only the street number leaves the option as it was. Check the two submissions, read back the saved versions and reopen them in each application.

The correspondence is reversible for these values. Reconsider the return if a later change normalizes text, parses postal structure or adds information that the old text cannot express.

#### SYSE.34:5.2 - Keep one write authority during coexistence

Old writers will continue to replace D and every allowed pair L/T can be represented in D. The service accepts whole-address replacements in write order. Keep D as the authoritative value. Old applications write it directly. The new application's adapter validates L/T, joins them into D and writes D. The database derives L/T from that value.

To see when a different write procedure is needed, vary the service agreement. Two operators read the same address. One corrects T and saves. The other changes L and submits the earlier T along with it. Replacing the whole address loses the first correction even though the conversion preserves every submitted character. If both corrections are to survive, one option is to make acceptance conditional on the version still being current at the instant of the write. When it has changed, reconcile the edit with the current value and apply the same check to that revision. Include the old writers in that arrangement or limit simultaneous editing. The single stored value settles which text to read. The agreement determines which edits the writers may replace.

A row-level BEFORE INSERT OR UPDATE trigger computes L/T from NEW.delivery_address and returns the modified row. The [PostgreSQL 18 trigger behavior](https://www.postgresql.org/docs/18/trigger-definition.html) supplies same-transaction execution and returned-row semantics. This construction excludes other address-writing triggers, replicated writers that bypass this trigger and external side effects of these row updates. If those premises are not established, this mechanism is not yet qualified.

The operator blocks new address writes and drains those under way to install the columns and trigger. What could still delay the change? Adding the columns here requires [ACCESS EXCLUSIVE](https://www.postgresql.org/docs/18/sql-altertable.html). Even an ordinary read can [delay that lock](https://www.postgresql.org/docs/18/explicit-locking.html), which itself blocks reads. Allow for both the wait and the time held. Bound them within the interruption allowance. After a timeout establish what actually took effect before resuming or trying again. Ordinary application roles must not bypass the mechanism or independently write the derived columns. The [PostgreSQL 18 privilege rules](https://www.postgresql.org/docs/18/sql-grant.html) require inspection of table grants, inherited rights, ownership and superuser access; revoking a column privilege does not cancel a broad table grant. Resume old writers only after the actual configuration satisfies those conditions.

#### SYSE.34:5.3 - Backfill current rows rather than cached values

Backfill operates in bounded Read Committed transactions over stable ID ranges. For each named ID, it performs the equivalent of:

```sql
UPDATE address
SET delivery_address = delivery_address
WHERE id = the_named_id;
```

Here the_named_id is a bound value for the immutable row identity, not literal executable SQL. The trigger derives from the row being updated. The procedure never writes a D/L/T tuple cached by an earlier SELECT.

Under [PostgreSQL 18 Read Committed](https://www.postgresql.org/docs/18/transaction-iso.html#XACT-READ-COMMITTED), an updater waiting on another updater proceeds against the qualifying updated row after that transaction commits. The immutable ID keeps this case's selection stable. This is not a general guarantee for arbitrary multi-row predicates.

Advance the batch position only after commit. An abort leaves the changes rolled back and the position unadvanced. If the acknowledgement is lost, the authorized operator can replay the range from current values whether the first transaction committed or aborted. This case excludes other update effects and preserves values written in the meantime. The replay establishes no history for the unacknowledged attempt.

**Can another worker take over?** Suppose the installer records the new schema and trigger. That entry does not tell the next worker which ranges are complete. Here a successor with the same rights and replay procedure can resume after the last range known to be complete, starting at the beginning if necessary. Replaying an uncertain range preserves intervening corrections in either history (§4.3). If the installation still needs testing, leave one range committed but unacknowledged. Accept a correction before handing over. Give the successor only the records and access it will have in service. Can it resume under the same migration rules, recover the correction and finish every remaining range? Interrupt again before commit. Before correcting the same locked row, let the outstanding transaction commit or roll back. Count that wait against the time for recovery. Reuse the previous worker if only it can finish in time ([§4.4](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3444---validate-coexistence-and-the-actual-recovery-claim)).

| Constructed history | Result |
| --- | --- |
| Backfill derives A, then an old writer commits B. | The trigger derives B with that write; both representations describe B. |
| Old writer B holds the row while backfill waits. | Backfill acts on the committed current B and does not restore A. |
| Backfill commits A, acknowledgement is lost, old writer commits B, then the range is replayed. | Replay derives B from current D. |
| New writer submits L = PO Box 7 and T = North Depot. | The adapter writes their joined D; the trigger reconstructs the same pair. |
| A backfill transaction fails before commit. | Its derived-field changes are rolled back and the range remains unfinished. |

Enable L/T-dependent readers only after the scoped backfill and a correspondence check establish their required population. Every later write must still leave the two derived fields equal to the split of the current address, including the difference between a missing and an empty tail. The table illustrates these histories. For deployment, use qualification results from exercises of the relevant schema, roles, concurrent operations and recovery arrangement. Exercise any case still missing.

#### SYSE.34:5.4 - State the return and its end

This release retains D, the trigger and both reader contracts. The old executable can use the current D, including legitimate writes through the new form, when its other compatibility conditions hold. Verify that return by reading the changed records through the old application. Compare them with the accepted edits. Restoring the pre-change contents instead would lose later writes unless they were recovered too.

Contraction is separate. Before removing the old contract, fence and drain all old writers and compatibility adapters, select the new write authority and validate its consumers. Once a lossy transformation or incompatible new write has occurred, an old binary alone cannot restore the prior usable state.

Suppose a later contraction removes a trailing LF and retains neither the original D nor another copy of the absent-versus-empty tail distinction. Both `12 Oak St` (T = null) and `12 Oak St` followed by LF (T = empty text) then become `12 Oak St`: whether a separator existed is lost, and returning the old executable cannot reconstruct it. An exact-return promise therefore requires retaining D or that lossless distinction before this change; accepting its removal requires the holder of that decision right to authorize a narrower promise. After the information is gone, exact restoration needs an independently retained, qualified recovery source and is unavailable without one. A qualified forward repair must meet the accepted result; it is not an inverse obtainable from the transformed value alone.

A distinct fallback uses [PostgreSQL 18 point-in-time recovery](https://www.postgresql.org/docs/18/continuous-archiving.html). It needs a suitable base backup and continuous required WAL archive; a logical dump is not a substitute for that mechanism. Restore the whole cluster into an appropriately isolated recovery arrangement, inspect its state and evaluate achieved loss/time. Changes to configuration files do not come back through WAL replay. Recover the necessary settings separately and exercise the restored service under the intended access. Choosing an earlier recovery point does not reconcile all later business events.

If an archive gap prevents that fallback, its recovery claim stops. A qualified forward repair may still be possible, and an independent non-data-changing artifact test can continue.

For each proposed change, locate where information could first disappear, which operation could overwrite a legitimate update and which reader would need the information on return. The remedies here belong in three places. The form retains the operator’s choice, the backfill works from the current row, and the recovery procedure gives the old application the current text.

#### SYSE.34:5.5 - When can we drop the old reader?

Suppose a job-message format gains a new optional field. First release workers able to read both formats while producers continue sending the old one. Then change a bounded producer population and observe completion of whole jobs. Retiring old workers is insufficient evidence to remove old-format reading: queued or archived jobs may still contain it. Conversely, rolling producers back does not remove already emitted new-format messages. If old workers cannot read those messages, recovery must retain compatible workers, translate messages with qualified meaning, or drain the queue under an agreed restriction. Return to [§4.6](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3446---derive-the-transition-from-compatibility-in-both-time-directions) and ask for how long a live or restored job could still call for each format. The last producer can stop long before the last such job runs.

Suppose the intermediate workers can read the optional field but the original ones ignore it. Try an original worker editing a job on return. Saving only the fields it understands can erase the new instruction. If that instruction still applies, preserving it through the edit can suffice. If the edit changes the instruction’s meaning, the intermediate worker may have to take this job. Check the actual edit and read back the result. A successful return to the intermediate version did not settle the next return.

#### SYSE.34:5.6 - How much must actually move?

A test service wants to send new trials to a new store. Can it leave the old ones where they are? Apply [§4.2](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3442---choose-a-change-strategy-and-its-states). Suppose the identifier distinguishes trials by their original store. As long as trials stay put, corrections and retries can follow it there. Now require each trial and its specimen’s remaining allocation to be updated together in one local transaction. A retained trial can still return some of that allocation. If the new trial must use this specimen, moving the allocation also pulls in the retained trial. Follow any further links. Other histories can stay if there are no such obligations and both stores will remain available. An alternative is to use only new specimens until the old allocations can no longer change.

**Can we switch within four minutes?** For the records to move, suppose stopping and settling writes takes one minute and checking and reopening takes another. At 30 units of replay work per minute, at most 60 units may remain once writes stop ([§4.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3443---construct-the-write-and-backfill-mechanism)). If settling can add up to 10 units with no replay during that minute, 50 at the start of the pause covers even that case. With 80 waiting, 20 arriving per minute and 30 processed, wait three minutes under those steady conditions. At 30 arriving, the same wait gains nothing.

**Test the switch.** If we move a retained trial, its original identifier no longer settles the destination. Keep a current assignment for the whole group. While writes are blocked on the source, settle the last changes and check the copy. Redirect the group before resuming. Try a delayed correction addressed to the original store. It must not silently update the stale copy. Return the current assignment to the caller and check whether the edit is still due before acting.

Change the connection settings with a session still open. Compare its next write with one from a fresh session. Which store accepts each? To return, reverse the roles in [§4.3](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3443---construct-the-write-and-backfill-mechanism). Stop writes at the new store and settle outstanding operations at both, including any reverse copying. Bring the original store up to date. If edits diverged, [settle them](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3441---recover-meaning-consumers-and-authority) before resuming. Restore the assignment and exclude stale writes in the other direction. Repeat the session test ([§4.4](56-syse-34---change-software-and-persistent-data-with-a-recover.md#syse3444---validate-coexistence-and-the-actual-recovery-claim)).

### SYSE.34:6 - Bias-Annotation

A static sample can hide races and a rehearsal after restart can hide stale state. Count the cost of temporary compatibility alongside the cost of a pause.

### SYSE.34:7 - Conformance Checklist

- The comparison follows the intended change through submission, storage and later reading. It identifies where information can be lost and what can still be recovered.
- All relevant writers/readers and engine-specific conditions are accounted for.
- Where old and new representations coexist, the procedure identifies the write authority or authorities and how updates are synchronized. With independent writers, specify how their conflicts and order are resolved.
- Where backfill is used, it cannot overwrite a later legitimate write with a stale observation.
- Consequential partial failure, lost acknowledgement and any allowed replay have qualified behavior.
- A new reader starts only with the population and continuing invariant it needs.
- Each promised executable return, data restore or later-event reconciliation is qualified for its own result.
- Contraction and permission to accept loss are not inferred from successful deployment.

### SYSE.34:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Read old values, copy them later, then prefer any non-null new field. | Account for intervening writes and establish a maintained correspondence before new-reader reliance. |
| Make both old and new fields authoritative. | Choose one authority or supply a qualified conflict-resolution Method. |
| Repeat the entire migration after a timeout. | Apply the qualified replay rule to the affected step. If safe continuation depends on an unresolved effect, establish that effect first or hold the step. |
| Reinstall an old binary after irreversible data loss. | Use a qualified forward repair or information recovery with accepted limits. |

### SYSE.34:9 - Consequences

Keeping both versions usable can shorten an interruption but prolong support for the earlier one. Find out when a return would still work and which writes could prevent it. The team can then decide when to keep the extra support or defer a write.

### SYSE.34:10 - Rationale

Compatibility is a relation between actual representations and consumers over time. A transition must maintain that relation under the writers that remain active. Whether recovery is possible therefore depends on the resulting state and available permitted operations, not merely on the availability of an earlier executable.

### SYSE.34:11 - SoTA-Echoing

**What must move?** Adopt the distinction in R8, ch. 7, “Data integration”, between moving information once and continuing access. Adapt [Trigger.dev, “The solution” and “Why the rehearsal didn't catch the bug”](https://trigger.dev/blog/upgrading-a-56tb-database). Routing by identifier let earlier runs stay. The failure needed both a change of username and surviving connections. Each rehearsal missed one condition. In §§4.2 and 4.4 check which operations prevent that split and what must survive the trial. Keeping both stores saves copying but prolongs support. Reconsider when work crosses stores.

**What may run next?** Adopt [DORA, “Establish effective communication” and “Treat all database schema changes as migrations”](https://dora.dev/capabilities/database-change-management/): version the operations and establish their results per installation (§4.1). Adapt [GitLab, “Isolation” and “Depending on migrated data”](https://docs.gitlab.com/development/database/batched_background_migrations/). A batch can outlive the application that launched it. In §§4.3–4 and 5.3 check its continuation by the next worker. [A schema comparison on rollback](https://docs.gitlab.com/development/database/dbcheck-migrations-job/) cannot show whether later edits survive. Recheck after changing the worker or its dependencies.

**When to switch?** Adapt [Shopify, “Entering Cutover”](https://shopify.engineering/mysql-database-shard-balancing-terabyte-scale). Low lag makes an attempt attractive. Excluding source writes and reaching their final position justifies the handover. [PlanetScale’s reverse replication](https://planetscale.com/blog/zero-downtime-migrations-at-petabyte-scale) keeps a return possible at additional cost. In §§4.3 and 5.6 derive the tolerable backlog from the time available. Recheck when load, throughput or the possible pause changes. Neither mechanism by itself preserves a change of meaning.

**Which return remains possible?** Adapt [Danilo Sato’s Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) and [Amazon’s precautions with two-phase deployments](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/). Supporting both forms lets consumers change independently, at a cost in temporary compatibility. Compare a bounded pause. Amazon recommends preserving unfamiliar attributes when writing data back, where the serializer permits it. In §4.6 test whether the next edit would still leave those fields valid. Reconsider when the range of writes or the promised return changes.

**Can two forms stay in step?** Adapt DORA’s address change. The presence of new columns cannot exclude a later old-format edit. DORA offers triggers as well as application writes. For a reversible split with old writers, §§5.1–4 use the linked PostgreSQL 18 contracts to maintain one source and derive the other form. This adds work to writes. Revisit the choice for separate authorities, changes of engine or other effects. Cluster restoration has its own evidence and limits.

### SYSE.34:12 - Relations

SYSE.13 identifies software and data configurations. SYSE.27 and SYSE.29 address consumer compatibility and migration; SYSE.33 supplies controlled test conditions. SYSE.41 consumes the data-change result during deployment, SYSE.35 respects it during exposure recovery, and SYSE.38 uses it when an incident has partial data effects. Use SYSE.14 when a separately authorized release decision is needed.

### SYSE.34:End
