# Can the model follow the code?

Replaying a counterexample asks whether the code does what the model did. This page asks the
opposite question: can the model take a path the running code took? The Quint docs call it trace
validation. It is the cheap guard against the commonest failure of a recovered model, a
well-formed description of some other program.

## Contents

1. Why both directions
2. Record a history
3. Project the model
4. Run the check
5. Read the answer
6. What to record, and what it proves

## 1. Why both directions

A model is pulled two ways. Loosened until it explains anything, it produces counterexamples the
code cannot make. Tightened until every property passes, it stops describing the code. Each pull
has one guard:

| Pressure | Guard |
|---|---|
| Too strict: "holds" because the bad path was removed | Recorded histories of the code must be **accepted** |
| Too loose: anything is possible | Damaged histories must be **rejected**, and a counterexample must replay on the code |

Whoever edits the model to pass one guard runs the other again.

## 2. Record a history

A history is a JSON array: what is visible from outside after each step of one real run.

- **Record from a test, not in production code.** Call the real entry points against the real
  storage engine, and after each call read back the durable state and what the fake provider
  received. The product code gets no instrumentation.
- **Write what was read, never what was expected.** A row computed from the model or from the
  test's own bookkeeping makes the check circular.
- **A partner you play must speak like the real one.** When the test stands in for another process,
  copy its messages from a run or from the code that builds them, absent fields included. What the
  schema allows is wider. With an invented message the history shows a system that does not exist, the
  model agrees with it, and this check cannot notice. Better: run the real partner too.
- **Reuse the model's constant names** for ids, so that `run-1` in the code becomes `1` or `"r1"`
  by one mapping in the recorder. Leave out what the model does not have.
- **Keep an unknown out of the row.** A field that was not read at that moment is absent, not null.

```json
[
  {"status": {"tag": "Pending"}, "attempts": 0, "effects": 0},
  {"status": {"tag": "Sending"}, "attempts": 1, "effects": 0, "$note": "w1 claims"}
]
```

Variants, sets, maps and tuples use the ITF notation; the header of
[history_check.mjs](../scripts/history_check.mjs) lists it. A recorder is a few lines in any
language. In TypeScript with Vitest or `bun test`:

```ts
const rows: object[] = [];
const look = async (note: string) => rows.push({ ...(await readRow(db)), effects: provider.received.length, $note: note });
await look("new row");
const first = await claim(db, now);   // the code's own function
await look("w1 claims");
await writeFile(join(outDir, "normal.json"), JSON.stringify(rows));
```

A complete one is `recorded` in `../assets/example/test_outbox_replay.py`.

## 3. Project the model

Declare in the model what the same observer would see. This definition is the abstraction, in one
place where a reviewer can read it:

```quint
val observed = { status: status, attempts: attempts, effects: effects }
```

It only reads state. A projection that repairs a value, or answers a constant for something the
code really returned, hides the mismatch that the check exists to find.

## 4. Run the check

```bash
python3 assets/example/test_outbox_replay.py --record "$histories"
node scripts/history_check.mjs --model assets/example/outbox_lease.qnt \
  --history "$histories/normal.json" --history "$histories/stale_write.json"
```

```text
ACCEPTED normal.json: the model can show all 4 rows
  damaged copy, row 3: status = {"tag":"Pending"}: rejected
  damaged copy, row 1 removed: rejected
  ...
```

The script writes a small module around the model and lets TLC search every path that shows these
rows in this order. The model may take steps in between that change nothing visible, such as a
lease running out. Each search takes 2 to 6 seconds.

The same history against the variant with a guard the code does not have:

```text
$ node scripts/history_check.mjs ... --step stepGuarded --history "$histories/stale_write.json"
REJECTED stale_write.json: no path of the model shows all 6 rows
  last row it can show, 4: {"status":{"tag":"Sent"},...,"$note":"w1 records"}
  first row it cannot, 5: {"status":{"tag":"Pending"},...,"$note":"the provider refused w2, w2 records"}
```

That is the drift this check is for: someone reading the code quickly writes the ownership check
that ought to be there, every property passes, and the model is of a better program.

| Need | Option |
|---|---|
| Rows are snapshots, and visible changes were missed between them | `--gaps`. Weaker: any path that passes through the rows is accepted |
| It matters who acted | `"$via": "claim(\"w1\")"` in a row, a model action with its arguments. Name an actor from its first step on: actors are interchangeable in a model, and an unnamed step can be explained by another one |
| The model has constants | `--main` with an instance module that also says `export` for the names used |

## 5. Read the answer

| Answer | Meaning and next step |
|---|---|
| Accepted, damaged copies rejected | The model can follow this run, and the check can fail |
| Accepted, some damaged copies accepted | Read each one. Either that order is legal in the code too, or the model is looser there |
| Accepted, every damaged copy accepted (exit 3) | The model follows anything it is shown. Not evidence |
| Rejected | The row named is the first that no path explains; the cause can be an earlier step. The model, the projection, the recorder or the bounds are wrong. Compare with the source, fix that one, run all histories again |
| Inconclusive (exit 2) | A parse error, a timeout, an unfinished search. Never report it as a rejection |

A rejected history is a fact about the model, not a bug in the code: the code did this. It becomes
a finding only when a *contract* forbids what was recorded.

Do not repair a rejection by adding an action that writes the missing row. Name the line of source
that makes the step, or leave the history rejected and say so.

## 6. What to record, and what it proves

Record one history for the normal path, one for each failure outcome that the question is about,
and one with two actors interleaved, by calling the separate steps in that order. Then list the
actions of the model and mark which ones some history used. **An action that no history used is
unchecked:** say so next to any result that depends on it. For a hunt, aim at nine actions in ten.

An accepted history shows that the model is not too narrow for that run. It does not show that the
model covers every behaviour of the code, nor that anything is correct. In the Specula study the loop
without this step still found 166 of 194 bugs, so expect it to keep a model honest, not to find
defects by itself.

Histories from production follow the same format but need more care: entity and correlation ids,
committed versus merely attempted, duplicates, and how complete the collection is. Do not infer a
global order from the clocks of different processes. Use minimized, authorized data and never
export raw customer payloads.
