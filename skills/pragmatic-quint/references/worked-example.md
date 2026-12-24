# Worked example: an outbox row under a lease

The whole loop on one small behaviour, with the commands that were run and what they printed
(Quint 0.35.1, TLC through Apalache 0.62.4, 2026-12-24). The model is
[outbox_lease.qnt](../assets/example/outbox_lease.qnt), 111 lines; the replay is
[test_outbox_replay.py](../assets/example/test_outbox_replay.py).

## Contents

1. The code and the reading table
2. The question
3. The model
4. Runs and results
5. The two counterexamples
6. What the results mean
7. Replay on the real code
8. The record
9. What the checker added here

## 1. The code and the reading table

A worker delivers messages from an `outbox` table:

```text
claim:    BEGIN IMMEDIATE; pick a row that is pending, or sending with lease_until < now;
          set status = sending, attempts = attempts + 1, lease_until = now + 30; COMMIT
deliver:  call the provider, outside the transaction
record:   UPDATE outbox SET status = 'sent' | 'pending' WHERE id = ?
```

| Column | Filled in |
|---|---|
| Actors | Two or more workers; time; the provider |
| Shared state | `outbox.status`, `attempts`, `lease_until` (the table owns them); the provider's own record of deliveries |
| Interruption points | After the claim commits; during the provider call; between the provider's answer and the final write |
| Failure outcomes | The provider refuses; the provider accepts slowly, after the lease has run out |
| Property | P1 *contract*: one logical message is delivered at most once (product rule). P2 *descriptive*: a row marked sent stays sent |

Reading already raises one suspicion: the final `UPDATE` does not check who holds the claim.
That is a reading finding and is recorded as one.

## 2. The question

> Need to find out whether P1 and P2 can be violated when a lease expires during a provider
> call, a second worker claims the row, and the two final writes land in either order. A
> separate model allows exploring every interleaving of claim, expiry, accept, refuse and
> record for two workers, which a test with one chosen order does not establish. It also
> tells whether the obvious fix, an ownership check on the final write, is enough.

Four kinds of events meet around an external effect, and the fix is in doubt. That passes the
threshold.

## 3. The model

Three choices carry the fidelity:

- `claim` is one action because it is one transaction. `providerAccepts`, `providerRefuses`
  and `record` are separate actions because the code does them outside it.
- Each worker keeps the attempt number of its own claim, a stale snapshot. `record` writes
  from that snapshot.
- `effects` counts what the provider did, apart from `status`.

The as-is `record` is unconditional. The fix and an assumption about the provider are step
variants, not edits of the as-is model:

```quint
action step = stepWith(false, false)                 // as-is
action stepGuarded = stepWith(true, false)           // "AND attempts = <my claim>" on the write
action stepGuardedIdempotent = stepWith(true, true)  // plus an idempotency key at the provider
```

Bounds: two workers, one row, at most three claims. All three are exploration limits.

## 4. Runs and results

```bash
quint typecheck outbox_lease.qnt                       # exit 0
quint test outbox_lease.qnt                            # 2 passing
quint run outbox_lease.qnt --no-invariant --max-samples 2000 --max-steps 20
quint run outbox_lease.qnt --step stepGuarded --max-samples 5000 --max-steps 20
quint verify outbox_lease.qnt --backend tlc --step stepGuarded --invariant sentIsFinal --verbosity 4
```

The model declares its properties with `invariant` and its signs of life with `observation`, so
a plain run checks the first and counts the second. `delivered` was reached in 88.7% of 2,000
traces, `retried` in 80.0%, `twoInFlight` in 72.2%. The model does real work. The as-is variant violating both properties is the negative control.

| Step variant | P1 `deliveredAtMostOnce` | P2 `sentIsFinal` |
|---|---|---|
| `step`, as-is | Violated, shortest trace 6 states | Violated, shortest trace 8 states |
| `stepGuarded` | Violated, the same 6 states | Holds: 277 distinct states, depth 12, queue empty |
| `stepGuardedIdempotent` | Holds | Holds: 225 distinct states, depth 11, queue empty |

Simulation found the first violation in 16 ms. Each TLC run took 4 s of wall time, 0.4 s of
it in the checker.

## 5. The two counterexamples

P1 under the guard, condensed from TLC's output (each line is an action and the state after it):

```text
1 init                      Pending  attempts=0             w1=Idle       w2=Idle       effects=0
2 claim(w1)                 Sending  attempts=1             w1=Claimed@1  w2=Idle       effects=0
3 leaseRunsOut              Sending  attempts=1 expired     w1=Claimed@1  w2=Idle       effects=0
4 providerAccepts(w1)       Sending  attempts=1 expired     w1=Accepted@1 w2=Idle       effects=1
5 claim(w2)                 Sending  attempts=2             w1=Accepted@1 w2=Claimed@2  effects=1
6 providerAccepts(w2)       Sending  attempts=2             w1=Accepted@1 w2=Accepted@2 effects=2
```

No final write is involved, so no guard on the write can prevent it.

P2 as-is continues from state 5:

```text
6 record(w1)                Sent     attempts=2             w1=Idle       w2=Claimed@2  effects=1
7 providerRefuses(w2)       Sent     attempts=2             w1=Idle       w2=Refused@2  effects=1
8 record(w2)                Pending  attempts=2             w1=Idle       w2=Idle       effects=1  leftSent
```

A delivered row is back in the queue and will be sent again.

## 6. What the results mean

- The ownership guard removes the second failure and not the first. It guarantees P2, not P1.
  **P2 is the strongest property the guarded code holds**, and it should be stated as such.
- P1 holds only with deduplication at the provider. Whether the provider honours an
  idempotency key is an environment guarantee to verify against its contract; the model
  assumed it in the third variant and did not establish it.
- With the guard, the late successful worker's write is dropped, so a message the provider
  accepted is not recorded as sent and is retried. The guard trades "sent row reverted" for
  "accepted delivery forgotten". Without the key that retry is a duplicate.
- "Holds" means: in every reachable state of a model with two workers, one row and three
  claims. More workers or rows were not explored.

## 7. Replay on the real code

The implementation in the replay file has the seams the schedule needs: `claim(db, now)` takes
the time, and claiming and recording are separate calls. The 8-state trace becomes five calls
in order, no threads:

```python
w1 = claim(db, now=0)
w2 = claim(db, now=LEASE + 1)
record(db, w1, accepted=True, guarded=guarded)
record(db, w2, accepted=False, guarded=guarded)
```

`python3 test_outbox_replay.py` prints `3 passed`: unguarded, the row goes `sent` then
`pending`, so the counterexample is real for this code; guarded, the stale write changes
nothing. That guarded test is the one worth keeping in the suite. Every state is reached by
calling `claim` and `record`; no row is written by hand into the bad state. P1 has no replay:
its fix is at the provider boundary and is checked there, with the provider's sandbox or
contract.

`test_model_follows_the_normal_path` goes the other way. It runs the code's normal path and
ends in `sent`: the same calls and the same end state as `happyPathTest` in the model, so the
model can follow what the code does. One such run does not show the model complete. It rules
out the cheapest mistake, a model too narrow to make the moves the code makes.

## 8. The record

```text
Question: can one outbox message be delivered twice, or a sent row leave "sent", when a lease
  expires during the provider call and a second worker claims the row; direct tests cover one
  chosen order
Code read: the worker of section 1 at its current revision: claim, deliver, record
Model: assets/example/outbox_lease.qnt; one row, two workers, at most three claims (limits);
  provider latency and refusal modelled, crashes and several rows not
Properties: deliveredAtMostOnce · contract · product rule
  sentIsFinal · descriptive · read from the code
Ran: quint verify --backend tlc, complete, per variant:
  as-is: both violated · guarded: P1 violated, P2 holds (277 states) ·
  guarded + provider idempotency: both hold (225 states)
Findings: unguarded final write · first seen by reading · 8-state schedule from the checker ·
  replay on real code: reproduced, fixed by the guard
  duplicate delivery after lease expiry · first seen by modelling · 6-state schedule ·
  replay: not run, depends on the provider
Kept: test_stale_claim_cannot_write in the normal suite; the model is one-off
Not established: provider deduplication; behaviour with crashes; more than two workers
```

## 9. What the checker added here

The example was built to show the loop, so nothing in it was a surprise. Attributed the way it
would be in real work: the missing guard is visible while reading, and the duplicate delivery
becomes clear while writing the model, at the moment `providerAccepts` is separated from
`record`. The checker contributes three things reading does not: the shortest concrete schedule
for each failure, the statement that the guard is *not* enough for P1, and the bounded "no" for
P2 under the guard and for both properties with the key.

A pilot on real code showed the same division of labour. On a 458-line admission queue script,
reading found all four issues. The checker added a complete exploration of 554,196 states in
12 s for the one property that does hold, and the attribution of each violation to a single
environment behaviour through step variants.
