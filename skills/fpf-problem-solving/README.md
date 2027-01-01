# fpf-problem-solving-skill

[Русская версия (README-RU.md)](README-RU.md)

AI coding agent skill for the FPF Library by [Anatoly Levenchuk](https://github.com/ailev):
[First Principles Framework (FPF)](https://github.com/ailev/FPF) Core plus 38 domain frameworks (DPFs),
all stored locally.

FPF is a transdisciplinary reasoning architecture for systems engineering, knowledge coordination, and
mixed human/AI teams. It is a **thinking amplifier**: it helps plan deeper and decide better by
systematically exploring relevant alternatives instead of anchoring on the first idea. The domain
frameworks apply it to particular fields — strategy, goals and OKR, operations, research, decision
design, systems engineering, explanation, mathematics, human capability development and others.

## How it works

Start with the question the answer must settle. If you ask for a rewrite, the agent needs the text.
If you ask how a method works, it can explain it from the local library.

1. **Choose a route.** Map A in [the Core router](references/core-router.md) groups general reasoning
   needs. Map B covers the fields. Map C extends Anatoly Levenchuk's cheatsheet with common agent
   problems. If a benchmark picks a winner, E.13 helps test a requirement both candidates might miss.
   Other routes cover delayed progress events, failures after a switch and proposed speedups.
2. **Read the source.** Run these from the skill directory. A framework name gives its entries.
   Multiple IDs give short cards to compare. Search includes Map C situations and flags partial matches.

   ```bash
   python3 scripts/find_pattern.py GOALS
   python3 scripts/find_pattern.py C.38 C.40
   python3 scripts/find_pattern.py --search agent handoff
   python3 scripts/find_pattern.py --read E.13
   python3 scripts/find_pattern.py --read SYSE.Reference:5.2
   ```

   `--read` shows excerpts from the problem frame, solution and checklist or the requested section.
   A cut is marked with the remaining line range. A missing heading returns a nonzero exit status.
3. **Use the result.** Check the proposed answer against the original question. For example, two
   exports can both be fast and both lose rows. Check completeness before ranking by speed.
   Take an obvious urgent action first, within your authority. Return to Map C if it fails, the
   problem recurs, or the effect is unclear. Stop reading once you can finish the work.

The upstream publications are split into one file per section, and every link between them —
in-document anchors, relative paths, GitHub and fpf.tools links — is rewritten to the local file, so
references can be followed offline.

## Install

```bash
npx skills add CodeAlive-AI/fpf-problem-solving-skill -g
```

## Example prompt

> Use the FPF skill. Help me structure my project / problem / programme.
> Use plain language for an engineer-manager.
> Propose: (1) bounded contexts / specialisations, (2) decision criteria, (3) key alternatives,
> (4) hand-offs, and (5) missing evidence or tests before commitment.
> Introduce internal FPF names only when they add precision.

## Structure

```text
SKILL.md            entry, Step 0, Maps B and C, Map A overview, reading rules
references/         core-router.md — Map A: thinking need → Core patterns
PATTERN-INDEX.md    every DocID and PatternID → local file (generated)
sections/           FPF Core: one folder per part, one file per pattern; _index.md lists the files
dpfs/               domain frameworks: dpfs/<suite>/<docid>/ or dpfs/<docid>/
  management-dpf-suite/goals/_index.md   practical entries, contents with keywords, file list
library/            Library readme, CHANGELOG.md, USING-FPF.md, LICENSING.md, Library Architectural Reference
scripts/            split_spec.py (regenerate), find_pattern.py (resolve), check_skill.py (validate)
```

## Core sections

| # | Section | Sub-sections |
|---|---------|:---:|
| 01 | Title page | 0 |
| 02 | Table of Contents | 0 |
| 03 | FPF Readme | 12 |
| 04 | Architectural Reference | 22 |
| 05 | Part A — Kernel Architecture | 39 |
| 06 | A.IV.A — Signature Stack & Boundary | 37 |
| 07 | A.V — Constitutional Principles | 52 |
| 08 | Part B — Trans-disciplinary Reasoning | 45 |
| 09 | Part C — Kernel Extensions | 155 |
| 10 | Part D — Ethics & Conflict | 7 |
| 11 | Part E — Constitution & Authoring | 71 |
| 12 | Part F — Unification Suite | 24 |
| 13 | Part G — SoTA Patterns Kit | 15 |
| 14 | Part H — Reserved | 0 |

Counts follow upstream H2 headings. The Architectural Reference has 21 content sections plus the
content-free `FPF.Reference:End` boundary marker.

## Domain frameworks

| Suite or group | Frameworks (DocID) |
|---|---|
| Management | STR, GOALS, OPS, ADM, CGOV, MA, FIN, MKT, CUST, EAM, LDR, CB, OCE, HRM |
| Engineering | SYSE, KCAE, SIE, CAD, MNT |
| Foundational Thinking | MATH, MMP, PHY, CMP, NOT |
| Human Capability Engineering | HCD, SOM |
| Standalone | PSDA, RMP, EXD, NSTD, IS, ECO, FDM, DTM, RHY, MDPE, CONF, HLP |

`dpfs/_index.md` is the upstream catalogue with what each framework works on.

## Updating after upstream changes

```bash
git clone --depth 1 https://github.com/ailev/FPF.git /tmp/fpf-upstream
python3 scripts/split_spec.py --source /tmp/fpf-upstream
python3 scripts/check_skill.py
python3 scripts/test_navigation.py
```

The splitter replaces `sections/`, `dpfs/`, `library/` and `PATTERN-INDEX.md` only after every
publication has been split and validated. The checker lists what `SKILL.md` and these READMEs must
change: unresolved IDs, unmapped frameworks, counts, the upstream commit. See
**[FPF-SKILL-UPDATE-GUIDE.md](FPF-SKILL-UPDATE-GUIDE.md)** for the full method.

## Credits

- **FPF Library**: [Anatoly Levenchuk](https://github.com/ailev) — [github.com/ailev/FPF](https://github.com/ailev/FPF)
- **Skill packaging**: [CodeAlive-AI](https://github.com/CodeAlive-AI)

## License

Skill packaging and scripts: MIT. Adapted from the *FPF Library* by Anatoly Levenchuk — *First
Principles Framework (FPF)* Core, its domain frameworks and Library documents —
[ailev/FPF](https://github.com/ailev/FPF), upstream commit `6a375bdab676e8d89d906c3377cf0b31203b27ba`.
The Library text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see the
[upstream licensing scope](https://github.com/ailev/FPF/blob/main/LICENSING.md). Changes: the
publications were split into section files with generated navigation indexes, their links were rewritten
to the local files, and `SKILL.md` adds an agent-oriented router and usage instructions. This adaptation
is not endorsed by the FPF author.
