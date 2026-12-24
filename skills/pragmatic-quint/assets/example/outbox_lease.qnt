// Worked example for pragmatic-quint: one outbox row delivered by workers under a lease.
// See references/worked-example.md for the question, the commands and the results.
//
// The model is "as-is" for a common shape of code:
//   claim:   BEGIN IMMEDIATE; pick a pending row or one whose lease ran out; mark it sending
//   deliver: call the provider outside the transaction
//   record:  UPDATE outbox SET status = ... WHERE id = ?        <- no check of who holds the claim
module outbox_lease {
  type Status = Pending | Sending | Sent
  type Progress = Idle | Claimed | Accepted | Refused
  // A worker's local snapshot: how far it got, and which claim (attempt number) it took.
  type Worker = { progress: Progress, attempt: int }

  pure val WORKERS = Set("w1", "w2")
  pure val MAX_ATTEMPTS = 3      // exploration bound, not a product rule

  var status: Status             // outbox.status
  var attempts: int              // outbox.attempts, bumped by every claim
  var leaseExpired: bool         // now > outbox.lease_until
  var workers: str -> Worker
  var effects: int               // messages the provider really delivered
  var leftSent: bool             // history: the row moved out of Sent

  action init = all {
    status' = Pending, attempts' = 0, leaseExpired' = false,
    workers' = WORKERS.mapBy(_ => { progress: Idle, attempt: 0 }),
    effects' = 0, leftSent' = false,
  }

  // One transaction in the code, so one action here.
  action claim(w: str): bool = all {
    workers.get(w).progress == Idle,
    status == Pending or (status == Sending and leaseExpired),
    attempts < MAX_ATTEMPTS,
    status' = Sending, attempts' = attempts + 1, leaseExpired' = false,
    workers' = workers.set(w, { progress: Claimed, attempt: attempts + 1 }),
    effects' = effects, leftSent' = leftSent,
  }

  // Environment: time passes while a worker is inside the provider call.
  action leaseRunsOut = all {
    status == Sending, not(leaseExpired),
    leaseExpired' = true,
    status' = status, attempts' = attempts, workers' = workers,
    effects' = effects, leftSent' = leftSent,
  }

  // The provider call returns. The effect and the worker's knowledge of it are separate
  // facts, and the row is not written here: the code does these in separate steps.
  action providerAccepts(w: str, idempotent: bool): bool = all {
    workers.get(w).progress == Claimed,
    effects' = if (idempotent and effects > 0) effects else effects + 1,
    workers' = workers.set(w, { ...workers.get(w), progress: Accepted }),
    status' = status, attempts' = attempts, leaseExpired' = leaseExpired, leftSent' = leftSent,
  }

  action providerRefuses(w: str): bool = all {
    workers.get(w).progress == Claimed,
    workers' = workers.set(w, { ...workers.get(w), progress: Refused }),
    status' = status, attempts' = attempts, leaseExpired' = leaseExpired,
    effects' = effects, leftSent' = leftSent,
  }

  // The final write. As-is it is unconditional; `guarded` adds "AND attempts = <my claim>".
  action record(w: str, guarded: bool): bool = {
    val me = workers.get(w)
    val owns = not(guarded) or attempts == me.attempt
    val written = if (not(owns)) status else if (me.progress == Accepted) Sent else Pending
    all {
      me.progress == Accepted or me.progress == Refused,
      status' = written,
      leftSent' = (leftSent or (status == Sent and written != Sent)),
      leaseExpired' = if (owns) false else leaseExpired,
      workers' = workers.set(w, { progress: Idle, attempt: 0 }),
      attempts' = attempts, effects' = effects,
    }
  }

  // One step relation per variant, so a violation can be attributed to its cause:
  // pass --step to choose.
  action stepWith(guarded: bool, idempotent: bool): bool = {
    nondet w = WORKERS.oneOf()
    any {
      claim(w), leaseRunsOut, providerAccepts(w, idempotent), providerRefuses(w),
      record(w, guarded),
    }
  }
  action step = stepWith(false, false)                 // as-is
  action stepGuarded = stepWith(true, false)           // proposed: ownership check on the write
  action stepGuardedIdempotent = stepWith(true, true)  // plus an idempotency key at the provider

  // P1, contract: one logical message is delivered at most once.
  invariant deliveredAtMostOnce = effects <= 1
  // P2, descriptive: a row marked Sent stays Sent.
  invariant sentIsFinal = not(leftSent)

  // Observations: the model can do real work.
  observation delivered = status == Sent
  observation retried = attempts >= 2
  observation twoInFlight = WORKERS.forall(w => workers.get(w).progress != Idle)

  // What a reader of the table and the provider's log can see. scripts/history_check.mjs
  // compares it with rows recorded from the running code.
  val observed = { status: status, attempts: attempts, effects: effects }

  run happyPathTest =
    init.then(claim("w1")).then(providerAccepts("w1", false)).then(record("w1", false))
      .expect(status == Sent and effects == 1)

  run refusalIsRetriedTest =
    init.then(claim("w1")).then(providerRefuses("w1")).then(record("w1", false))
      .expect(status == Pending and effects == 0)
      .then(claim("w2")).then(providerAccepts("w2", false)).then(record("w2", false))
      .expect(status == Sent and effects == 1)
}
