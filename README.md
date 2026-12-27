<p align="center">
  <img src="https://img.shields.io/badge/Agent_Skills-Collection-blueviolet?style=for-the-badge" alt="Agent Skills Collection">
  <img src="https://img.shields.io/badge/Skills-23-blue?style=for-the-badge" alt="23 Skills">
  <img src="https://img.shields.io/badge/Hooks-1-yellow?style=for-the-badge" alt="1 Hook">
  <img src="https://img.shields.io/badge/Agents-12+-orange?style=for-the-badge" alt="12+ Agents">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
</p>

<h1 align="center">AI-Driven Development</h1>

<p align="center">
  <strong>Practices, protocols, and skills for AI-driven software development</strong>
</p>

<p align="center">
  An umbrella collection of 23 skills + 1 hook that work across <strong>Claude Code, Codex CLI, OpenCode, Cursor, Gemini CLI, Antigravity</strong>, and any other agent that supports the <a href="https://agentskills.io">Agent Skills</a> standard.
</p>

---

## Related Projects

- [Apple App Store Reviewer](https://github.com/CodeAlive-AI/vibe-stack/tree/main/skills/apple-app-store-reviewer) — moved to Vibe Stack in full; install this skill from `CodeAlive-AI/vibe-stack`.
- [Vibe Stack](https://github.com/CodeAlive-AI/vibe-stack) — an opinionated AI-native development stack with one verified default per layer, covering web apps, agent apps, deployment, persistence, error tracking, and observability.

---

## Installation

**Via Skills CLI** (recommended — works in 12+ agents):

```bash
# Install all 23 skills
npx skills add CodeAlive-AI/ai-driven-development

# Or pick a single skill
npx skills add CodeAlive-AI/ai-driven-development --skill prompt-engineering
```

**Via Claude Code plugin marketplace:**

```bash
/plugin marketplace add CodeAlive-AI/ai-driven-development
/plugin install ai-driven-development@ai-driven-development
# Restart Claude Code for changes to take effect
```

The Bash safety hook (`bash-guard`) ships separately — see [hooks/balanced-safety-hooks/](hooks/balanced-safety-hooks/) for its install one-liner.

---

## What's Included

### Agent reflection & meta (4)

Meta-skills that let AI coding agents configure themselves. No more editing config files — just tell your agent what you need.

| Skill | What It Does |
|-------|--------------|
| [coding-agents-management](skills/coding-agents-management/) | Unified configuration for MCP servers, lifecycle hooks, TOML/JSON/JSONC/YAML settings & rules, and plugins across Antigravity (`agy` / App 2.0 / IDE), Claude Code/Desktop, Codex CLI/App, OpenCode, Devin, Cursor, Grok, Gemini CLI, Qwen, Kimi, Hermes, and Oh My Pi (`omp`) |
| [skills-management](skills/skills-management/) | Organise, revise (broken links, ghost dirs, stale agent dirs, lockfiles, context budgets, per-agent manual/auto parity, Discovery-Pool matrix, `porch` usage telemetry, quarantine `--undo` sync & `--set-mode manual\|auto`), audit AX/progressive disclosure, discover, share, deduplicate, and **train** skills across all 13 `porch` harnesses, Mastra, and LangGraph / Deep Agents. Benchmarked on 254 skills (934 entries) + ~46 GB of session history: **2.8s** (`--usage fast`), **2.2s** warm-cached (`--usage deep --since 14d` across 8 harnesses; 26.6s/19.3s cold cache build), **~104 MB** max RSS (~9 MB peak footprint) |
| [agentic-readiness](skills/agentic-readiness/) | Audit and improve repositories for Codex/Codex App, Claude Code, and OpenCode, including `AGENTS.md`/`CLAUDE.md` discovery and routing |
| [installing-cli-tools](skills/installing-cli-tools/) | Install, upgrade, authenticate, verify, and roll back developer CLIs while keeping tokens and API keys out of chat, logs, shell history, startup files, and repositories |

### Engineering practices (12)

Disciplined approaches that improve how agents and humans collaborate on code.

| Skill | What It Does |
|-------|--------------|
| [ux-best-practices](skills/ux-best-practices/) | Design and review user experiences, including AI features, accessibility, interaction states, and evidence-grounded usability findings |
| [code-that-fits-in-your-head](skills/code-that-fits-in-your-head/) | Heuristics for the shape of code inside one code base, after Mark Seemann's book and updated for coding agents: units small enough to hold in mind, invariants in types, APIs hard to misuse, explicit effects. Covers writing and reviewing code, refactoring accidental complexity, side-by-side replacement of a method or class, reading and measuring an unfamiliar code base, debugging by hypothesis and bisection, and turning a recurring finding into a lint or CI gate. Leaves tests and TDD to `pragmatic-verification`, design, migration, rollout and threat modelling to `pragmatic-architecture` |
| [pragmatic-architecture](skills/pragmatic-architecture/) | Design method for simple solutions that are not fragile, built on Kent Beck's "make the change easy, then make the easy change". Sizes the design by what the change touches, finds the few facts that decide the choice, puts each guarantee where its violation is controlled (a property card with a counterexample), compares against the simplest admissible alternative and plans the path of change. References cover context and criteria, models and boundaries, failure and recovery, the change path, a threat model for changes an untrusted party can reach, and 22 less obvious moves |
| [prompt-engineering](skills/prompt-engineering/) | Universal prompt-engineering toolkit. 14 reference docs covering Claude / GPT / Gemini family-specific guidance, prompting techniques, evaluation & red-teaming, common failure modes (hallucinations, security, structure, debt) |
| [fpf-problem-solving](skills/fpf-problem-solving/) | First Principles Framework — a transdisciplinary "operating system for thought", with all 36 domain frameworks (strategy, goals/OKR, research, decision design, systems engineering and more) stored locally. Decompose cross-domain problems, audit conclusions, apply a named pattern such as F.19 or GOALS.7, and reason rigorously about complex systems. Based on Anatoly Levenchuk's [FPF Library](https://github.com/ailev/FPF) |
| [bug-fix-protocol](skills/bug-fix-protocol/) | 8-step bug-fix protocol. Treats every production bug as **two** failures (the code defect + the testing system that allowed it through) and enforces a step-8 audit that closes the gap |
| [pragmatic-verification](skills/pragmatic-verification/) | Helps an agent choose which checks earn their keep, from unit and integration tests to contracts, e2e and exploratory QA in a browser or on a device. Covers what to mock, how to spot misleading or flaky checks and when a few examples suffice. Includes property-based testing across levels, from finding a rule to generating histories, checking what ran and replaying failures. Hands bounded protocol questions to `pragmatic-quint`. Audits tests and gates with parallel reviewers. Thanos mode proposes cuts and moves to cheaper levels, identifying which surviving checks still catch the same defects. |
| [pragmatic-quint](skills/pragmatic-quint/) | Formal models with [Quint](https://quint.sh) for application code, only where they beat a simpler check. A reading screen and a threshold sentence decide whether an ordering question (retries, redeliveries, leases, crashes, concurrent actors) deserves a model; the model is recovered from the code as it is, checked, and its counterexample replayed against the real code as an ordinary test. Says what each result proves and keeps the least: usually the test stays and the model goes. Checks that a model can follow runs recorded from the real code, and refuses damaged ones. On request hunts for unknown bugs with separate agents for the rules, the model, the attack and the verdict, as a Claude Code workflow or by hand elsewhere. Carries the official Quint guides inside, pinned, so nothing else needs installing; includes a worked example with real output. Manual by default: called by name or handed a question by `pragmatic-verification`, so it costs nothing in the startup catalog; "no model" is a valid outcome The hunt is expensive (one trial: 7 agents, 3 hours, half a million output tokens), so it shows an estimate and starts only after your yes. |
| [plan-mode](skills/plan-mode/) | Planning gate for any project change. Investigate context → analyse the task → surface ambiguities, contradictions, risks, and blockers → ask focused questions → produce an evidence-based, step-by-step plan → implement **only after explicit approval**, then validate. Compact always-on `SKILL.md` + full `PROTOCOL.md` |
| [tracing-decision-history](skills/tracing-decision-history/) | Find out why something in a repository is the way it is, and tell a recorded reason from a guess. Follows the trail agent-written projects leave: docs → full commit descriptions → the coding-agent session named in the commit (`Agent-Session:`) → the first conversation that raised the subject → pull requests, where there are any. A read-only script searches local Claude Code and Codex logs, compressed and archived ones included, and prints only what people and agents wrote |
| [refactoring-csharp](skills/refactoring-csharp/) | One-shot Roslyn contract for renaming C# symbols from `file + 1-based line + oldName`, with dry-run preview, safe file moves for supported named types, and explicit error codes |
| [repo-activity-summary](skills/repo-activity-summary/) | Summarize what a repository has *been doing* from local `git log` — technologies, work types, churn hotspots, contributor patterns, velocity, and health signals. Stdlib-only Python, no network or API keys. Benchmarked at **−42% cost / −37% wall clock** versus the same agent answering the same question unaided, at equal factual accuracy; flags its own low-confidence classification instead of asserting it |

### AI infrastructure

**Moved out:** the `openrouter-provider-ranking` skill now lives with the model selector in [rodion-m/model-that-fits-my-task](https://github.com/rodion-m/model-that-fits-my-task).

### Research & docs (3)

| Skill | What It Does |
|-------|--------------|
| [semantic-scholar-deep](skills/semantic-scholar-deep/) | Deep research over the Semantic Scholar Graph API — backward references, recommendations, batch lookup (up to 500 IDs), multi-hop citation-graph BFS, snippet search. Ships with an optional paired subagent for token-isolated literature reviews |
| [fetch-url-as-markdown](skills/fetch-url-as-markdown/) | URL → clean Markdown via local trafilatura (real-browser UA, anti-stub guards, structured exit codes), with Exa MCP as a fallback for JS-rendered or anti-bot pages. Drop-in replacement for built-in WebFetch |
| [ubiquitous-language](skills/ubiquitous-language/) | Domain thesaurus manager — DDD naming consistency, thesaurus generation, naming audit, git-history mining for naming ambiguities |

### Multi-agent orchestration

**Moved out:** the `agents-consilium` skill now lives in its own repository — [CodeAlive-AI/pragmatic-orchestration](https://github.com/CodeAlive-AI/pragmatic-orchestration) (CLI renamed to `porch`). Install it with `npx skills add CodeAlive-AI/pragmatic-orchestration@pragmatic-orchestration -g -y`.

### macOS & Windows system health (2)

| Skill | What It Does |
|-------|--------------|
| [maintaining-macos-health](skills/maintaining-macos-health/) | Disk cleanup + dev-machine optimisation + proactive health alerting. Triage for kernel panic / watchdog timeout / `vm-compressor-space-shortage` / Jetsam events. Tiered cleanup, Mole safety guards, and a noise-resistant LaunchAgent alerter. Independent first-use opt-ins for bounded emergency package-cache cleanup (< 2%) and a Codex cleanup plan/page (<= 5%), with exact-session continuation and separate deletion confirmation. Both default off. Apple Silicon focus |
| [maintaining-windows-health](skills/maintaining-windows-health/) | Windows 11 port of the macOS health skill. Triage flow for BSOD / Kernel-Power 41 / crash dumps / commit-memory pressure. Ten-tier cleanup playbook (Storage Sense → discuss-first) using native Microsoft tooling (cleanmgr / DISM / pnputil / vssadmin / wevtutil / powercfg), a drift-protected HTML cleanup UI with an NTFS-hardened apply validator, and a Task Scheduler + BurntToast alerter (interactive-session, hysteresis, calibration). Heavy AI/Docker/WSL focus |

### Niche utilities (2)

| Skill | What It Does |
|-------|--------------|
| [clipboard](skills/clipboard/) | Copy text to macOS clipboard with optional rich formatting (HTML + plain text). Slack/LinkedIn-aware — uses HTML rich text instead of mrkdwn, and warns about `<table>` not rendering in chat targets |
| [windows-qa-engineer](skills/windows-qa-engineer/) | Manual QA copilot for Windows 11 desktop apps (WinForms / WPF / UWP). Uses Microsoft UFO (UIA / Win32) + FastMCP `mount()` composition + MCP protocol |

### Hooks (1)

Standalone agent-safety tooling that doesn't fit the skill format — typically because it has to live inside an agent's hook protocol or run as a compiled binary.

| Hook | What It Does | Install |
|------|--------------|---------|
| [balanced-safety-hooks](hooks/balanced-safety-hooks/) | `bash-guard` — Claude Code `PreToolUse:Bash` safety hook in Go. Real Bash AST parsing via [`mvdan.cc/sh`](https://github.com/mvdan/sh) (heredocs, single-quoted prose, `sudo`/`env`/`xargs`/`bash -c`/`eval`/`ssh`/pipe-to-shell). Catastrophic-path matrix with safe-path carve-outs. **Default rule set uses `ask`, not `deny`** — agents trivially bypass `deny` by rephrasing. Covers `rm`/`unlink`/`shred`, ORM migrations, infra (kubectl/gcloud/helm/docker/terraform/`git push -f`), PaaS CLIs (railway/fly/heroku), DB clients (psql/redis-cli), and cloud control-plane API mutations | `curl -fsSL https://raw.githubusercontent.com/CodeAlive-AI/ai-driven-development/main/hooks/balanced-safety-hooks/install-prebuilt.sh \| sh` |

---

## Working principles

This collection is built on four principles that show up across all skills:

1. **Cross-agent first.** Skills follow the [Agent Skills](https://agentskills.io) open standard so they work in Claude Code, Cursor, Codex, Gemini, OpenCode, Antigravity, Copilot CLI — anywhere `npx skills add` reaches.
2. **Low false-positive friction.** Tools that interrupt your workflow (the bash-guard hook, agent prompts) are tuned for high signal: only ask when the action is genuinely destructive, not when there's a fuzzy keyword match.
3. **Disciplined defaults.** Skills like `bug-fix-protocol` and `fpf-problem-solving` codify practices that pay off when the agent goes off the happy path — multi-step protocols rather than one-shot prompts.
4. **Token-cheap.** Skill descriptions are kept tight so they don't dominate context. The [`semantic-scholar-deep`](skills/semantic-scholar-deep/) skill goes further with an optional paired subagent for token-isolated research.

---

## Repository structure

```
ai-driven-development/
├── .claude-plugin/
│   ├── marketplace.json         ← lists this repo as a single plugin (source: "./")
│   └── plugin.json               ← umbrella plugin manifest
├── skills/                       ← canonical agent-skills layout
│   ├── agentic-readiness/
│   ├── bug-fix-protocol/
│   ├── clipboard/
│   ├── code-that-fits-in-your-head/
│   ├── coding-agents-management/
│   ├── fetch-url-as-markdown/
│   ├── fpf-problem-solving/
│   ├── installing-cli-tools/
│   ├── maintaining-macos-health/
│   ├── maintaining-windows-health/
│   ├── plan-mode/
│   ├── pragmatic-architecture/
│   ├── pragmatic-quint/
│   ├── pragmatic-verification/
│   ├── prompt-engineering/
│   ├── refactoring-csharp/
│   ├── repo-activity-summary/
│   ├── semantic-scholar-deep/
│   ├── skills-management/
│   ├── tracing-decision-history/
│   ├── ubiquitous-language/
│   ├── ux-best-practices/
│   └── windows-qa-engineer/
├── hooks/
│   └── balanced-safety-hooks/    ← bash-guard (Go, pre-built binaries via release)
├── README.md
├── AGENTS.md                    ← canonical repository instructions
├── CLAUDE.md                   ← imports AGENTS.md for Claude Code
└── LICENSE
```

The same `skills/` directory is read by both `npx skills add` (the cross-agent CLI) and Claude Code's plugin install — no symlinks, no duplication. The `.claude-plugin/marketplace.json` declares this repo itself as a single plugin via `source: "./"`.

---

## Contributing

Each skill lives in `skills/<skill-name>/` with a `SKILL.md` (agent-facing contract) and an optional `README.md` (human-facing entry). Most skills also have `references/`, `scripts/`, or `assets/` directories for supporting material.

When adding a skill or materially changing one, refresh:

- The skill's own `SKILL.md` and `README.md`
- The relevant section table above
- `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` version (semver — minor bump for new skills, major for breaking interface changes)

See [AGENTS.md](AGENTS.md) for the full development guide.

---

## Heritage

This collection is the consolidation of nine previously-separate CodeAlive-AI repositories:

- `agents-reflection-skills` (the 7 meta-skills, the marketplace base)
- `prompt-engineering-skill`
- `fpf-problem-solving-skill`
- `clipboard-skill`
- `claude-repo-explorer-skill`
- `windows-qa-engineer-skill`
- `ai-driven-development` (the original — bug-fix protocol)
- `awesome-agent-skills` (5 skills + the bash-guard hook)

The 7 meta-skills' commit history lives on in this repo (consolidated via `git mv`). The other source repos retain their own histories at their original URLs and will be archived with pointer READMEs shortly.

---

## License

MIT
