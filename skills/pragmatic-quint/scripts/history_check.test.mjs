/* node --test scripts/history_check.test.mjs
   The checker part needs quint ($QUINT_BIN or PATH) and Java; it is skipped, visibly, without them. */
import assert from "node:assert/strict";
import { execFileSync, spawn, spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, test } from "node:test";
import { damage, literal, toModule } from "./history_check.mjs";

const here = import.meta.dirname;
const example = join(here, "../assets/example");
const model = join(example, "outbox_lease.qnt");
const names = { model: "./m.qnt", main: "m", observed: "observed", init: "init", step: "step", gaps: false };

test("JSON values become Quint values", () => {
  const cases = [
    [-3, "-3"], [true, "true"], ["w1", '"w1"'], [[1, 2], "List(1, 2)"], [{ a: 1, b: { tag: "Sent" } }, "{ a: 1, b: Sent }"],
    [{ tag: "Failed", value: 2 }, "Failed(2)"], [{ tag: "None", value: { "#tup": [] } }, "None"], [{ "#set": [1] }, "Set(1)"],
    [{ "#map": [["w1", 1]] }, 'Map("w1" -> 1)'], [{ "#tup": [1, "x"] }, '(1, "x")'], [{ "#bigint": "90071992547409930" }, "90071992547409930"],
  ];
  for (const [json, quint] of cases) assert.equal(literal(json), quint);
});

test("a value that Quint cannot hold is refused, not guessed", () => {
  for (const json of [null, undefined, 1.5, 2 ** 60, 'say "hi"', "a\nb", {}, { tag: "not a name" }]) assert.throws(() => literal(json));
  assert.throws(() => toModule([{ "$note": "nothing seen" }, { n: 1 }], names), /row 0 records nothing/);
});

test("damaged copies differ from the original and leave it alone", () => {
  const rows = [{ n: 0, s: "a" }, { n: 1, s: "a" }, { n: 1, s: "b" }];
  const before = structuredClone(rows);
  const copies = damage(rows, 9, false);
  assert.deepEqual(rows, before);
  assert.ok(copies.length >= 3);
  for (const copy of copies) assert.notDeepEqual(copy.rows, rows);
  assert.ok(damage(rows, 9, true).every((copy) => copy.rows.length === rows.length), "a lost row is legal between snapshots");
});

test("a port taken by another program is tried again, three times at most", () => {
  const dir = mkdtempSync(join(tmpdir(), "history-check-port-"));
  const calls = join(dir, "calls");
  // Stands in for quint: the first `busy` runs fail to bind, then intact rows are reached and damaged ones are not.
  const fake = join(dir, "quint");
  const check = (busy) => {
    writeFileSync(calls, "");
    writeFileSync(fake, `#!/bin/sh
echo x >> "${calls}"
[ $(wc -l < "${calls}") -le ${busy} ] && { echo "Failed to bind to address: Address already in use"; exit 1; }
case "$2" in *damaged*) echo "0 states left on queue. Observation not reached"; exit 1;; esac
`, { mode: 0o755 });
    writeFileSync(join(dir, "n.json"), JSON.stringify([{ n: 0 }, { n: 1 }, { n: 2 }]));
    const { status } = spawnSync(process.execPath, [join(here, "history_check.mjs"), "--model", model, "--history", join(dir, "n.json"), "--corrupt", "1", "--quint", fake]);
    return [status, readFileSync(calls, "utf8").length / 2];
  };
  assert.deepEqual(check(0), [0, 2]);
  assert.deepEqual(check(2), [0, 4]);
  assert.deepEqual(check(9), [2, 3]);
});

const quint = process.env.QUINT_BIN ?? "quint";
const ready = spawnSync(quint, ["--version"]).status === 0;

describe("against the example model", { skip: !ready && "quint is not installed", concurrency: 3 }, () => {
  const dir = mkdtempSync(join(tmpdir(), "history-check-test-"));
  if (ready) execFileSync("python3", [join(example, "test_outbox_replay.py"), "--record", dir]);
  const file = (name, rows) => { const path = join(dir, name); writeFileSync(path, JSON.stringify(rows)); return path; };
  const run = (...args) => new Promise((done) => {
    const child = spawn(process.execPath, [join(here, "history_check.mjs"), "--quint", quint, "--corrupt", "0", "--model", model, ...args]);
    let output = "";
    child.stdout.on("data", (x) => (output += x));
    child.stderr.on("data", (x) => (output += x));
    child.on("close", (code) => done({ code, output }));
  });
  const sending = (attempts, effects) => ({ status: { tag: "Sending" }, attempts, effects });

  test("a recorded run of the code is accepted and damaged copies are not", async () => {
    const { code, output } = await run("--history", join(dir, "stale_write.json"), "--corrupt", "3");
    assert.equal(code, 0, output);
    assert.equal(output.match(/: rejected/g)?.length, 3, output);
  });
  test("a model with a guard the code lacks is caught, sooner when the history names the actor", async () => {
    const path = join(dir, "stale_write.json");
    const { code, output } = await run("--history", path, "--step", "stepGuarded");
    assert.equal(code, 1, output);
    // Unnamed, the write that made the row Sent could have been w2's, so only the next row is impossible.
    assert.match(output, /first row it cannot, 5: /);
    const rows = JSON.parse(readFileSync(path));
    rows[1].$via = 'claim("w1")'; // from its first step: the model's workers are interchangeable
    rows[3].$via = 'providerAccepts("w1", false)';
    const named = await run("--history", file("named.json", rows), "--step", "stepGuarded");
    assert.match(named.output, /first row it cannot, 4: .*"w1 records"/);
  });
  test("a field nobody recorded may be left out", async () => {
    const rows = JSON.parse(readFileSync(join(dir, "normal.json"))).map(({ effects, ...row }) => row);
    assert.equal((await run("--history", file("partial.json", rows))).code, 0);
  });
  test("$via demands that action", async () => {
    const rows = JSON.parse(readFileSync(join(dir, "normal.json"))).slice(0, 2);
    rows[1].$via = 'claim("w2")';
    assert.equal((await run("--history", file("via.json", rows))).code, 0);
    rows[1].$via = "leaseRunsOut";
    assert.equal((await run("--history", file("via-wrong.json", rows))).code, 1);
  });
  test("snapshots need --gaps", async () => {
    const path = file("snapshots.json", [sending(1, 0), sending(2, 2)]);
    assert.equal((await run("--history", path)).code, 1);
    assert.equal((await run("--history", path, "--gaps")).code, 0);
  });
  test("a broken model or a timeout is inconclusive, never a rejection", async () => {
    const path = join(dir, "normal.json");
    assert.equal((await run("--history", path, "--observed", "nothing")).code, 2);
    assert.equal((await run("--history", path, "--timeout", "1")).code, 2);
  });
  test("a model that follows anything is reported", async () => {
    const loose = join(dir, "loose.qnt");
    writeFileSync(loose, `module loose {
  var n: int
  val observed = { n: n }
  action init = { nondet x = 0.to(3).oneOf() n' = x }
  action step = { nondet x = 0.to(3).oneOf() n' = x }
}`);
    const { code, output } = await run("--model", loose, "--corrupt", "3", "--history", file("n.json", [{ n: 0 }, { n: 1 }, { n: 2 }]));
    assert.equal(code, 3, output);
  });
});
