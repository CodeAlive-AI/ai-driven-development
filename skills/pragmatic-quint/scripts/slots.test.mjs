import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";

const script = join(import.meta.dirname, "slots.mjs");
const run = (args) => {
  const child = spawn(process.execPath, [script, ...args], { stdio: ["ignore", "ignore", "pipe"] });
  let errors = "";
  child.stderr.on("data", (x) => (errors += x));
  return { child, ended: new Promise((done) => child.once("close", (code) => done({ code, errors }))) };
};
const log = () => join(mkdtempSync(join(tmpdir(), "slots-")), "log");
// Writes + when it starts and - when it ends, so the log shows how many ran together.
const job = (file, ms = 250) => ["--", process.execPath, "-e",
  `const f=require("fs");f.appendFileSync(${JSON.stringify(file)},"+");setTimeout(()=>f.appendFileSync(${JSON.stringify(file)},"-"),${ms})`];
const most = (file) => {
  let now = 0;
  let top = 0;
  for (const mark of readFileSync(file, "utf8")) { now += mark === "+" ? 1 : -1; top = Math.max(top, now); }
  return top;
};

for (const slots of [1, 3]) {
  test(`never more than ${slots} at once, and all ${slots} are used`, async () => {
    const file = log();
    const ends = await Promise.all(Array.from({ length: 7 }, () => run(["--name", file, "--slots", String(slots), ...job(file)]).ended));
    assert.deepEqual(ends.map((x) => x.code), Array(7).fill(0));
    assert.equal(readFileSync(file, "utf8").length, 14);
    assert.equal(most(file), slots);
  });
}

test("a killed holder leaves no lock behind", async () => {
  const file = log();
  const first = run(["--name", file, ...job(file, 1500)]);
  while (true) { try { if (readFileSync(file, "utf8")) break; } catch { /* not started yet */ } await new Promise((done) => setTimeout(done, 20)); }
  assert.equal((await run(["--name", file, "--wait", "0", ...job(file)]).ended).code, 75);
  first.child.kill("SIGKILL");
  await first.ended;
  assert.equal((await run(["--name", file, "--wait", "2", ...job(file, 1)]).ended).code, 0);
});

test("the command's exit code comes through, wrong usage is 2", async () => {
  const name = log();
  assert.equal((await run(["--name", name, "--", process.execPath, "-e", "process.exit(7)"]).ended).code, 7);
  assert.equal((await run(["--name", name, "--", process.execPath, "-e", "process.kill(process.pid,'SIGTERM')"]).ended).code, 143);
  for (const bad of [["--name", name], ["--slots", "1", "--", "true"], ["--name", name, "--slots", "0", "--", "true"], ["--name", name, "--", "no-such-command"]]) {
    assert.equal((await run(bad).ended).code, 2);
  }
});
