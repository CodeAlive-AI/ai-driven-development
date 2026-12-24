#!/usr/bin/env node
/* Run a command when one of N slots is free, so that agents share a machine.

   node slots.mjs --name <any text, the same for all who share> --slots 2 -- quint verify ...
     --wait <seconds>  give up after this long, default 3600

   A slot is a localhost port held while the command runs. The system frees it however this process
   ends, so no stale lock is ever left to clean up. Slots are per machine and per name.
   Node standard library only.

   Exit: the command's own code, 128 + n after signal n, 75 no slot in time, 2 wrong usage. */

import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { createServer } from "node:net";
import { constants } from "node:os";
import { parseArgs } from "node:util";

const FIRST_PORT = 20000;
const LAST_PORT = 32000; // below the range systems hand out for outgoing connections
const usage = (text) => { console.error(`slots: ${text}`); process.exit(2); };

const take = (port) => new Promise((done, fail) => {
  const server = createServer((socket) => socket.destroy());
  server.once("error", (e) => (e.code === "EADDRINUSE" ? done(null) : fail(e)));
  server.listen({ port, host: "127.0.0.1", exclusive: true }, () => done(server));
});

const split = process.argv.indexOf("--");
if (split < 0 || split === process.argv.length - 1) usage("put the command after --");
let o;
try {
  ({ values: o } = parseArgs({ args: process.argv.slice(2, split), options: {
    name: { type: "string" }, slots: { type: "string", default: "1" }, wait: { type: "string", default: "3600" },
  } }));
} catch (e) { usage(e.message); }
const slots = Number(o.slots);
const wait = Number(o.wait);
if (!o.name) usage("--name is required");
if (!Number.isInteger(slots) || slots < 1 || slots > 64) usage("--slots is a whole number from 1 to 64");
if (!Number.isFinite(wait) || wait < 0) usage("--wait is a number of seconds");

const spread = createHash("sha256").update(o.name).digest().readUInt32BE(0) % Math.floor((LAST_PORT - FIRST_PORT) / 64);
const base = FIRST_PORT + spread * 64;
const started = Date.now();
let held = null;
let told = false;
while (!held) {
  for (let i = 0; i < slots && !held; i++) held = await take(base + i);
  if (held) break;
  if (Date.now() - started >= wait * 1000) {
    console.error(`slots: none of ${slots} free after ${wait} s (ports ${base} to ${base + slots - 1})`);
    process.exit(75);
  }
  if (!told) { console.error(`slots: waiting, all ${slots} in use`); told = true; }
  await new Promise((done) => setTimeout(done, 300 + Math.random() * 400));
}

const [command, ...rest] = process.argv.slice(split + 1);
const child = spawn(command, rest, { stdio: "inherit" });
for (const signal of ["SIGINT", "SIGTERM", "SIGHUP"]) process.on(signal, () => child.kill(signal));
child.once("error", (e) => { console.error(`slots: cannot run ${command}: ${e.message}`); process.exit(2); });
child.once("close", (code, signal) => process.exit(signal ? 128 + constants.signals[signal] : code));
