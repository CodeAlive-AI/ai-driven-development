# tracing-decision-history

Finds out why something in a repository is the way it is, and tells a recorded reason from a guess.

It follows the trail that agent-written projects leave: docs → full commit descriptions → the coding-agent
session named in the commit (`Agent-Session: <id>`) → the first conversation that raised the subject →
pull requests, where there are any.

`scripts/sessions.py` searches local Claude Code and Codex logs, compressed and archived ones included, and
prints only what people and agents wrote. It is read-only and sends nothing anywhere. Python 3.9+; `first`
needs [ripgrep](https://github.com/BurntSushi/ripgrep), compressed logs need `zstd`.

Replaces `investigating-repository-history`, which covered GitHub pull requests only.

Tests: `python3 -m unittest discover -s skills/tracing-decision-history/tests`
