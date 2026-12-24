"""Replay the counterexample from outbox_lease.qnt against a small real implementation,
and check that the model can follow what this implementation does on its normal path.

Standard library only. Run either way:
    python3 -m pytest test_outbox_replay.py
    python3 test_outbox_replay.py
    python3 test_outbox_replay.py --record <dir>    # histories for scripts/history_check.mjs

The model's schedule needs no threads here, because the code already has the two seams
the replay needs: `now` is an argument, and claiming, delivering and recording are
separate calls. Without such seams a counterexample stays a model-only finding.
"""

import json
import pathlib
import sqlite3
import sys

LEASE = 30


def connect():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE outbox (id INTEGER PRIMARY KEY, status TEXT, attempts INTEGER,"
               " lease_until REAL)")
    db.execute("INSERT INTO outbox VALUES (1, 'pending', 0, 0)")
    return db


def claim(db, now):
    """One transaction: take a pending row, or one whose lease ran out."""
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT id, attempts FROM outbox WHERE status = 'pending'"
                     " OR (status = 'sending' AND lease_until < ?)", (now,)).fetchone()
    if row:
        db.execute("UPDATE outbox SET status = 'sending', attempts = attempts + 1,"
                   " lease_until = ? WHERE id = ?", (now + LEASE, row[0]))
    db.execute("COMMIT")
    return (row[0], row[1] + 1) if row else None


def record(db, claimed, accepted, guarded):
    """The final write. `guarded` is the fix: only the current claim may write."""
    row_id, attempt = claimed
    status = "sent" if accepted else "pending"
    if guarded:
        db.execute("UPDATE outbox SET status = ? WHERE id = ? AND attempts = ?",
                   (status, row_id, attempt))
    else:
        db.execute("UPDATE outbox SET status = ? WHERE id = ?", (status, row_id))


def status(db):
    return db.execute("SELECT status FROM outbox WHERE id = 1").fetchone()[0]


def replay(guarded):
    """States 2-8 of the counterexample. Returns the status after each final write."""
    db = connect()
    w1 = claim(db, now=0)              # 2: w1 claims, attempt 1
    #                                    3-4: the lease runs out while the provider accepts
    w2 = claim(db, now=LEASE + 1)      # 5: w2 claims the same row, attempt 2
    record(db, w1, accepted=True, guarded=guarded)    # 6: w1 writes with a stale claim
    after_stale_write = status(db)
    record(db, w2, accepted=False, guarded=guarded)   # 7-8: the provider refused w2
    return after_stale_write, status(db)


def recorded(guarded, normal):
    """Run the code and write down what is visible after each call. Nothing here is computed
    from the model: status and attempts come from the table, effects from the provider."""
    db, delivered, rows = connect(), [], []

    def look(note):
        name, attempts = db.execute("SELECT status, attempts FROM outbox WHERE id = 1").fetchone()
        rows.append({"status": {"tag": name.capitalize()}, "attempts": attempts,
                     "effects": len(delivered), "$note": note})

    look("new row")
    w1 = claim(db, now=0)
    look("w1 claims")
    if not normal:
        w2 = claim(db, now=LEASE + 1)
        look("the lease ran out, w2 claims")
    delivered.append("w1")
    look("the provider accepts w1")
    record(db, w1, accepted=True, guarded=guarded)
    look("w1 records")
    if not normal:
        record(db, w2, accepted=False, guarded=guarded)
        look("the provider refused w2, w2 records")
    return rows


def test_model_follows_the_normal_path():
    # The other direction: what the real code does on its normal path is the path of
    # happyPathTest in the model (claim, provider accepts, record) with the same end state.
    db = connect()
    record(db, claim(db, now=0), accepted=True, guarded=True)
    assert status(db) == "sent"


def test_counterexample_is_real_for_the_unguarded_write():
    # The row is marked sent, then goes back to pending: it will be delivered again.
    assert replay(guarded=False) == ("sent", "pending")


def test_stale_claim_cannot_write():
    # With the fix the stale write changes nothing: the row stays with the current claim.
    assert replay(guarded=True)[0] == "sending"


if __name__ == "__main__":
    if sys.argv[1:2] == ["--record"]:
        out = pathlib.Path(sys.argv[2])
        for name, rows in (("normal", recorded(guarded=False, normal=True)),
                           ("stale_write", recorded(guarded=False, normal=False)),
                           ("stale_write_guarded", recorded(guarded=True, normal=False))):
            (out / (name + ".json")).write_text(json.dumps(rows, indent=1) + "\n")
        sys.exit()
    test_model_follows_the_normal_path()
    test_counterexample_is_real_for_the_unguarded_write()
    test_stale_claim_cannot_write()
    print("3 passed")
