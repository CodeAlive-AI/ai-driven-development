---
name: fpf-problem-solving
description: "Apply the First Principles Framework (FPF) Library, Core and 38 domain frameworks (DPFs), offline. Use for FPF, DPF, fpf.tools, Levenchuk and named patterns (F.19, C.11.DUA, A.15.10, GOALS.7, STR.18). Also use when a hypothesis becomes a constraint, tests pass but users still struggle, alternatives look alike, a decision needs revisiting, evidence or causality is disputed, or delegated work loses the original question. Check what a score or progress signal guarantees, why the same settings give different results, whether replacing a slow component will help, or why an urgent fix did not hold. Supports bounded contexts, assurance, systems and software architecture, control loops, method improvement, agent handoffs, operational parsimony, strategy, OKR, research, knowledge access, explanation, precise rewriting and human capability. Skip routine planning, simple lookups, general philosophy and unrelated Agile questions."
---

# First Principles Framework (FPF) Library

## When to use

Use the local Core (`sections/`) and 38 domain frameworks (`dpfs/`) to do any of the following.

- Apply or explain a named pattern, check a source, or revise reasoning after a correction
- Choose between real alternatives, test a cause, reconsider a decision or make advice actionable
- Model a system, improve a method, or expose what a test or delegated result leaves unsettled
- Answer a field question or make an explanation easier to follow without losing its meaning

Answer routine questions directly. Honour explicit FPF requests.
For an obvious urgent action, act within authority first and check the effect. If delivery failed,
the problem recurs, signals disagree or the effect remains unknown, return to Map C with that evidence.

## How to navigate

### Step 0 — What must the user be able to do with the result?

Recover the question, the subject and any constraints from the conversation or supplied work.
**“Apply F.19” with no text** → look for the text first. Ask for it if missing. **“What is F.19?”**
→ explain it from the source. Keep tentative ideas distinct from confirmed constraints, including in briefs to other agents.

| Situation | First move |
|---|---|
| Named pattern or section | Go straight to `--read`. For a framework or a location only, look up the ID without the flag. |
| A familiar failure, even inside a field | **Map C** → choose by symptom. |
| Field-specific result, such as release recovery or an OKR | **Map B** → open the DocID, choose a matching entry. Use its Core dependencies where the result needs them. |
| General reasoning or design question | **Map A** → choose a group in the Core router. |
| No clear fit | Search one to three English terms or try `FPF`. Clarify only if the answer depends on it. |

Run here or use the absolute path to the script. Output paths are relative to the printed root.

```bash
python3 scripts/find_pattern.py --read C.39.QR     # source excerpts with continuation lines
python3 scripts/find_pattern.py --read SYSE.Reference:5.2
python3 scripts/find_pattern.py C.38 C.40         # compare cards only if both could fit
python3 scripts/find_pattern.py C.40              # family, file and section map
python3 scripts/find_pattern.py GOALS             # entries and methods. Also FPF or a Suite
python3 scripts/find_pattern.py --search shared specialists okr
```

Without Python, use `grep -F "| C.39.QR |" PATTERN-INDEX.md`, then read the third column's file.

### Map A — Core router (thinking need → Core pattern)

Open the matching group in [references/core-router.md](references/core-router.md).

- **A1. Model the subject** — decompose and model; identify, trace, and discover; assign roles and permissions; recover what project or case language refers to; set boundaries on what statements mean; prevent category errors; model context-dependent or indeterminate states; classify; govern ontology
- **A2. Reason, evaluate, and decide** — evaluate confidence; reason through or coordinate development; measure and compare; decide, reconsider, appraise advice, or compare contributions; reason about time and change; establish causality; design a control loop; connect mathematical and computational reasoning; resolve conflicts; define quality
- **A3. Find ways to obtain results and improve work** — recover, qualify, and develop methods; steer, resume, and recovery-test Work, including attention across demands; screen mandatory work; request or reuse specialist results; choose and revise help; generate alternatives; compose; use checklists; probe or develop capability; orchestrate agents and tools; reason about cultural evolution; survey a discipline
- **A4. Architecture and structure** — describe architecture or structural views; connect transformation flows; synthesize architecture; assess structural information
- **A5. Express, publish, and work with sources** — enter and apply; sharpen expression; select and combine representations; find, read, and check sources; unify vocabulary or synthesize source ontologies; transform, document, publish, and reuse epistemes, views, or frameworks; trace provenance and revalidate affected uses

### Map B — Domain frameworks (field question → DPF)

A DocID shows entries and methods. For a whole Suite try `Management`, `Engineering`, `Foundational` or `HCE`.

| Field | Frameworks and starting points |
|---|---|
| **Strategy and goals** | STR — direction, investment, business models, STR.18 · GOALS — OKR/CFR, achievement evidence (GOALS.2), shared capacity (GOALS.3), revision (GOALS.4), agent assignments (GOALS.7) |
| **Operations and business** | OPS — service, queues, capacity · ADM — requests, permissions, obligations · CGOV — governance · MA — accounting, costs, forecasts · FIN — corporate finance · MKT — markets, offers, distribution · CUST — repeatable offerings · EAM — asset renewal |
| **People and organizations** | LDR — leadership · CB — communities · OCE — organizational change · HRM — workforce, selection, reward |
| **Engineering** | SYSE — system and use concepts, architecture, build/buy/reuse (SYSE.24), integration · KCAE — documentary knowledge and search · CONF — protect confidentiality in shared work · SIE — semantic integration · CAD — control architecture, planning, feedback · MNT — maintenance and restoration |
| **Software** | SYSE.6:4.1 architecture decision · SYSE.6:4.4 compare software styles by mechanism · SYSE.54 EventStorming · SYSE.Reference:5.2 delivery and recovery across stages · SYSE.31 CI and flaky feedback · SYSE.34 migration · SYSE.35 release exposure · SYSE.36–SYSE.37 objectives and alerts · SYSE.38 restoration · SYSE.40 overload · SYSE.41 deployment |
| **AI agents** | SYSE.44 split and recombine work · SYSE.46 evaluate an agent with its support · SYSE.47 repair a procedure · SYSE.52 working material · SYSE.42 tool use · SYSE.43 external memory |
| **Foundational thinking** | MATH — mathematical objects, proofs · MMP — mathematical modeling of a subject question · PHY — physical accounts and idealizations · CMP — algorithms under correctness and resource conditions · NOT — notation: tables, diagrams, formulas people can read, trace and change |
| **Human capability** | HCD — human capability development: what to teach for later work, programmes, feedback, assessment, transfer · SOM — somatic movement, effort and coordination · HLP — health and participation in meaningful life |
| **Decisions and research** | PSDA — decision design: reformulate the problem, construct alternatives, compare consequences and uncertainty · RMP — research method: frame and design research, criticize evidence, synthesize studies (RMP.7) |
| **Explanation and narrative** | EXD — explanation design: what the recipient needs explained, examples, repair in dialogue · NSTD — followable narratives and working accounts that keep relations, uncertainty and source returns |
| **Economics and finance modeling** | ECO — exchange, commitments, incentives, shared resources, coordination · FDM — financial positions, rights, obligations, payment flows |
| **Practice change and spread** | IS — implementation facilitation: put an evidence-informed practice to use locally · DTM — how practices persist and spread, and how protective action changes outcomes |
| **Rhythm, music and dance** | RHY — embodied rhythmics · MDPE — music and dance practice engineering |

For connections between fields see `library/reference/_index.md`.

### Map C — Common troubles (what went wrong → pattern)

Start with the first ID for the trouble at hand. Switch when the condition on the right fits better.
These routes extend Anatoly Levenchuk's cheatsheet with situations from agent work.

| What needs to change | Start here and distinguish |
|---|---|
| **The answer itself** | |
| Bureaucratic, mumbling text with needless caveats | F.19 |
| Asked for expertise, the agent repeats "not proven, not verified" instead of giving a judgment from the available evidence | C.11.DUA |
| A useful subtask, delegated result or report leaves the original question open | C.39.QR — what carries over to the requested whole, and what is still missing? |
| A test passed but users fare worse. Could a benchmark hide a shared failure? | E.13 — test each option against one mandatory outcome both could miss. Two fast exports can both drop rows. Check what regressed for users. |
| A score, rate or count hides missing cases or repeated alerts | C.16.MR — trace one observation back to its source. Who entered the denominator? Match alerts to event IDs and times before counting incidents. Keep failures and unknown outcomes visible. C.16.RM to repair a faulty measurement. |
| Shorten a text without losing meaning or turning “sometimes helps” into “always works” | A.6.3.CSC |
| A written plan passed off as done work, a description as a running system, a tool as a skill | A.7 |
| **Working with an agent over time** | |
| Give an agent a goal, means, authority and a clear “done” | GOALS.7 when an ordinary instruction leaves these unclear |
| Multi-agent orchestration or delegation to subagents may lose something between contributors | SYSE.44 — what decision can their results jointly support? · A.15.7 if the next action is undecided · C.24 for tool calls once it is fixed |
| An agent keeps missing applicable methods | A.15.11 for a missed cue · SYSE.47 when a known step loses a needed result |
| Did a skill improvement actually help the agent? | SYSE.46 — compare performance on representative work with the previous support |
| Does a progress indicator guarantee the right state? | A.3.3.TR — find two runs that look alike but need different actions. Replay a late event from a cancelled run after restart. Compare views at the same event position, then check recovery. |
| A warning, intervention or urgent fix may arrive too late | C.43 — work back from the last useful moment (C.43:4.5). Check delivery, action and effect. Count preventable rework and needless interruptions. |
| Restart interrupted work or resume after an agent handoff | A.15.10 when purpose, method or remaining work is in doubt. Continue directly when clear. |
| Wrong premise or “I meant something else” | B.5.RR — revise affected conclusions and briefs, preserve independent evidence |
| New evidence challenges a decision already made | C.11.DBR — which grounds changed, and should the choice stand? |
| A discussion goes in circles or reviewers agree without resolving objections | B.5.SD to resolve objections against evidence · CB.13 if nobody has the mandate to decide |
| **Explaining and writing** | |
| Explain exactly where the reader stopped understanding, with an example that shows how it works | EXD.4 repair in dialogue · EXD.2 the example · EXD.1 when it is unclear what needs explaining |
| Turn scattered thoughts into a text people can follow that still sounds like its author | NSTD.1 purpose and what must survive · NSTD.3 missing connections · B.5.WN while they are still working notes |
| A twenty-section review that never shows how the whole subject fits together and why | C.39.WA |
| A table, diagram or formula nobody can search, trace or change | NOT.7 · NOT.6 when a formula, table and diagram must change together |
| **Sources and evidence** | |
| Recover what an author means by familiar words before inventing a meaning | F.0.1 |
| "Author A thinks…, author B…" — compare their ideas and show what follows from them together | F.0.2 |
| Choose what is worth reading for the question instead of fifty random links | F.1 |
| Search failure or “nothing found” | KCAE.SEARCH — change queries and inspect sources · KCAE.ASSESS for what a source supports |
| Trace each important claim to a source that actually supports it | A.10 |
| A pile of studies: where they agree, why they differ, how many independent results versus retellings | RMP.7 |
| **Explanations and options** | |
| The agent accepts the first plausible explanation | B.5.2 — generate and compare rival accounts |
| A list mixes symptoms, causes and effects, or someone claims a single root cause | C.28.CM — trace the mechanism, identify a rival and a distinguishing observation. Check it before recommending a fix. |
| Same settings, different results after a switch, retry or restart | C.28.CM — hold input and final settings fixed. Compare a clean start with the failing sequence. Find the first state that differs. Check whether that difference should persist. |
| Five “options” are the same idea under different names | C.38 for different ways to one result · C.40 to develop a branching search · C.32 for alternative structures |
| “Both options are bad” | PSDA.1 if the framing rules out useful responses · PSDA.5 to construct options · PSDA.8 to compare consequences |
| **Systems, strategy and ways of working** | |
| "Improve collaboration" or "adopt AI" without a way to get the result: who does what, with what, how actions connect | C.39 |
| A project whose answers to "for whom and why", "how it works", "what it is made of" and "who builds it" do not line up | A.1.STM |
| Only one system design on the table: alternative structures, what each part does, and what each sacrifices | C.32 (it starts from one described system, C.30) · from an outside need through structure to a decision → C.32.P2S |
| Buy, build or "give it to AI": the same result compared by implementation, upkeep and later exit | C.38 · inside an engineering project → SYSE.24 |
| Compare contributions of a rewrite or a new practice against current work, including switching and running costs | C.11.CRC |
| We collect metrics but nothing changes | C.43 — who can act on which observation, and what would change the next action? · C.28.CM for the cause · E.13 for a misleading metric |
| Strategy versus reality: the wanted result, the way to it, and enough people and money for every promise | STR.18 · field detail: MKT market, MA costs, FIN finance |
| **Improving work** | |
| What to improve next: where effort is lost or a useful result is missed, and which change pays off | C.39.WI |
| Replace a slow component to speed up the whole job | C.39.WI — time waiting, setup, execution and cleanup separately. What delay remains if the component takes zero time? For tests, use SYSE.31 to replay known defects and preserve feedback needed before acceptance. |
| Remove make-work without shifting the cost downstream | C.42 · A.11.OP for whether a discretionary step earns its place. Check binding obligations at their source before proposing removal. |
| Reviews that actually improve the result: check that edits help, keep what worked, stop endless polishing | E.23 |
| Training after which people can do the new work, checked in the work rather than in a retelling | HCD.1 what later work needs · HCD.11 check in representative work · HCD.12 transfer |

### Step 1 — Choose the smallest useful starting point

Pick the pattern whose result would change your next move. A card or keyword match is a lead.
Read the source before claiming application. If the problem frame rules it out, change course.

### Step 2 — Read only the part that does the work

`--read ID` shows source excerpts from the problem frame, solution and checklist where present.
For a cut passage follow the printed lines or open a specific subsection with `--read ID:4.1`.
Use the section map for exceptions, examples or nonstandard layouts. Follow another pattern only
for a contribution still missing. Reuse an adequate result already in hand.

### Step 3 — Do the requested work

Apply the method to the user's facts. Give the decision and what would change it, a diagnosis
supported by the evidence, or the requested artifact. Before relying on a signal, try one case
where it looks right but the required result is absent. For repeated reports, verify that the event recurred.
When judging past decisions, assess what
was knowable before revealing outcomes. Include cases with no subsequent feedback.
If new evidence overturns earlier advice, say why. Use ordinary language. Cite the exact ID
when it helps someone return to the source.

### Step 4 — Return to the original question

When delegating or combining results, ask whether correct parts could still leave the whole unusable.
If checkout got faster but returns rose, compare the full cost per completed order. Agreement among reviewers alone cannot settle it.

Stop following references when you have enough to proceed (E.11.PUA). Finish the user's task.
Check the result against the intended use and constraints. If blocked, say what remains open and
what would settle it. Keep these checks in the work itself, without a separate FPF report.

## Library layout

See `PATTERN-INDEX.md` for IDs and files, `dpfs/_index.md` for fields, `library/USING-FPF.md` for
citations and editions, and `library/CHANGELOG.md` for upstream changes.

## Attribution and license

Adapted from the *FPF Library* by Anatoly Levenchuk ([ailev/FPF](https://github.com/ailev/FPF), upstream
commit `6a375bdab676e8d89d906c3377cf0b31203b27ba`), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
split into section files with generated indexes and local links; routing and an extended Map C based on
Anatoly Levenchuk's cheatsheet added. Not endorsed by the FPF author. Full
notice and the list of changes: [README.md](README.md#license). Skill packaging and scripts: MIT.
