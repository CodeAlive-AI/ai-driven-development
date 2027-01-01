# Platform Facts: Listing Budgets & Native Controls

Vendor behavior that changes often. **Verified 2027-01-01** against Claude Code 2.1.358, Codex CLI 0.177.3 and Skills CLI 1.13.1. When an installed version is newer, recheck the linked source before relying on a number, then update the date here and `AGENT_CONTEXT_CAPS` in `scripts/skill_topology.py` in the same change.

## Claude Code

Source: [skills](https://code.claude.com/docs/en/skills), [settings](https://code.claude.com/docs/en/settings-reference), [plugin evals](https://code.claude.com/docs/en/plugin-evals).

- The skill listing gets **1% of the context window** (documented fallback: 8,000 characters). On overflow every name stays, but descriptions of the least-used skills are dropped, so those skills stop auto-triggering reliably.
- Each `description` + `when_to_use` is cut at 1,536 characters (`skillListingMaxDescChars`).

| Need | Use |
|---|---|
| See cost and use of each skill | `/skill-doctor` (`claude -p "/skill-doctor"` prints text) |
| Enlarge the listing | `skillListingBudgetFraction`, e.g. `0.02` |
| Hide a skill or its description without editing it | `skillOverrides`: `on`, `name-only`, `user-invocable-only`, `off` (not for marketplace plugin skills; manage those in `/plugin`) |
| Find instructions written for older models | `/doctor prompt-audit` |
| Find frontmatter that does not parse | `claude plugin validate <skills-dir>` |
| Measure a plugin with and without it | `claude plugin eval` (2.1.269+; calls models, so it uses quota) |

MCP servers can also provide skills (`server:skill`); skills enabled on claude.ai sync into `~/.claude/skills/synced/`. Never edit that folder: the next sync overwrites it.

## Codex CLI

Source: [skills](https://developers.openai.com/codex/skills).

- Since 0.176.0 the model sees only each skill's **name and location** by default. A skill whose task appears only in its description will not be chosen implicitly: name it after the task (`write-release-notes`, not `release`), or restore descriptions.
- Names, locations and any descriptions share 2% of the context window (8,000 characters if unknown). On overflow Codex shortens descriptions first, then omits skills.

```toml
[features]
omit_skill_descriptions = false

[skills]
max_context_tokens = 10000   # the maximum
```

Check what the model actually receives: `codex debug prompt-input "hi"`.

## Skills CLI

Source: [commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), [v1.12.1 notes](https://github.com/vercel-labs/skills/releases/tag/v1.12.1).

- `add`, `update` and `use` consult skills.sh security audits. Without a TTY, medium and high risk only warn; critical risk blocks (`SKILLS_AUDIT_BLOCKED`).
- **Do not pass `-y` or `--bypass-audit` to `add`**: the release notes list both as bypassing that block. `DO_NOT_TRACK=1` and `DISABLE_TELEMETRY=1` also turn audits off. A clean audit does not replace reading the skill.
- `check` is read-only and supports `--json`; older versions could install updates during `check`.
- `migrate --dry-run` previews moving legacy agent folders into `.agents/skills`.
