import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "scripts/sessions.py"
A, B, C = ("%08d-0000-4000-8000-000000000000" % n for n in (1, 2, 3))


def claude(text, day, cwd, **extra):
    return {"type": "user", "timestamp": f"{day}T10:00:00Z", "cwd": cwd, "message": {"content": text}, **extra}


class Sessions(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.repo = "/work/app"
        self.claude = self.tmp / "claude/projects/-work-app"
        self.codex = self.tmp / "codex/sessions/2026/01/02"
        self.claude.mkdir(parents=True)
        self.codex.mkdir(parents=True)

    def write(self, path, *rows):
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        return path

    def run_script(self, *args):
        env = {**os.environ, "CLAUDE_CONFIG_DIR": str(self.tmp / "claude"), "CODEX_HOME": str(self.tmp / "codex"),
               "AGENT_SESSION_ROOTS": "", "HOME": str(self.tmp)}
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env)

    def test_an_archived_log_behind_a_link_is_found_by_id(self):
        kept = self.write(self.tmp / "archive.jsonl", claude("hi", "2026-01-01", self.repo))
        (self.claude / f"{A}.jsonl").symlink_to(kept)
        out = self.run_script("locate", A, B, "job-7")
        self.assertIn(f"{A}.jsonl", out.stdout)
        self.assertIn(f"{B}: no log on this machine", out.stdout)
        self.assertIn("job-7: not a session id", out.stdout)
        self.assertEqual(out.returncode, 1)

    def test_only_typed_messages_are_printed_and_keys_are_hidden(self):
        key = "sk-" + "a1" * 12
        self.write(self.claude / f"{A}.jsonl",
                   claude("engine from a skill", "2026-01-01", self.repo, isMeta=True),
                   claude([{"type": "tool_result", "content": "engine in output"}], "2026-01-01", self.repo),
                   claude(f"engine chosen, key {key}", "2026-01-01", self.repo))
        out = self.run_script("grep", A, "engine").stdout
        self.assertIn("engine chosen, key [redacted]", out)
        self.assertNotIn("from a skill", out)
        self.assertNotIn("in output", out)

    @unittest.skipUnless(shutil.which("rg"), "needs ripgrep")
    def test_first_orders_by_start_across_tools_and_stays_in_the_project(self):
        self.write(self.claude / f"{A}.jsonl", claude("later Движок", "2026-01-05", self.repo))
        self.write(self.codex / f"rollout-2026-01-02T00-00-00-{B}.jsonl",
                   {"type": "session_meta", "timestamp": "2026-01-02T00:00:00Z", "payload": {"cwd": self.repo + "/sub"}},
                   {"type": "response_item", "timestamp": "2026-01-02T00:00:01Z", "payload": {
                       "type": "message", "role": "user", "content": [{"type": "input_text", "text": "earlier движок"}]}})
        other = self.tmp / "claude/projects/-work-app-two"
        other.mkdir()
        self.write(other / f"{C}.jsonl", claude("foreign движок", "2026-01-01", "/work/app-two"))
        out = self.run_script("first", "движок", "--project", self.repo).stdout
        self.assertLess(out.index("earlier"), out.index("later"))
        self.assertNotIn("foreign", out)
        before = self.run_script("first", "движок", "--project", self.repo, "--before", "2026-01-03").stdout
        self.assertIn("earlier", before)
        self.assertNotIn("later", before)


if __name__ == "__main__":
    unittest.main()
