#!/usr/bin/env python3
"""Read what people and agents said in local coding-agent sessions (Claude Code, Codex).

  sessions.py locate ID...                    files of the sessions named in commit trailers
  sessions.py grep ID PATTERN                 messages of one session that match
  sessions.py first PATTERN --project DIR     earliest sessions of a project that mention it

Only typed messages are printed: no tool calls, tool output, injected instructions or
reasoning. Read-only. Extra archive folders: AGENT_SESSION_ROOTS (os.pathsep-separated).
Standard library only; `first` needs ripgrep, compressed logs need zstd.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
UUID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", re.I)
INJECTED = ("# AGENTS.md instructions", "<environment_context>", "<system-reminder>",
            "<INSTRUCTIONS>", "Base directory for this skill:")
SECRET = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|\Z)"
    r"|\b(?:sk|pk|rk|ghp|gho|ghs|github_pat|xox[a-z]|glpat|AKIA|AIza)[-_A-Za-z0-9]{16,}"
    r"|(?<=://)[^\s/:@]+:[^\s/@]+(?=@)"
    r"|(?i:(?<=bearer )[-._~+/A-Za-z0-9]{16,})", re.S)


def roots():
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR", HOME / ".claude"))
    codex = Path(os.environ.get("CODEX_HOME", HOME / ".codex"))
    extra = os.environ.get("AGENT_SESSION_ROOTS", "").split(os.pathsep)
    found = [claude / "projects", codex / "sessions", codex / "archived_sessions"]
    found += [Path(p).expanduser() for p in extra if p]
    return [p for p in found if p.is_dir()]


def desktop_store():
    if sys.platform == "darwin":
        return HOME / "Library/Application Support/Claude/claude-code-sessions"
    if sys.platform == "win32":
        return Path(os.environ.get("APPDATA", HOME)) / "Claude/claude-code-sessions"
    return HOME / ".config/Claude/claude-code-sessions"


def resolve_id(raw):
    """The log id behind a trailer value; a desktop `local_<id>` maps to its CLI session."""
    match = UUID.search(raw)
    if not match:
        return None
    if f"local_{match[0]}" in raw:
        for record in desktop_store().glob(f"**/local_{match[0]}.json"):
            try:
                return json.loads(record.read_text()).get("cliSessionId") or match[0]
            except (OSError, ValueError):
                continue
    return match[0]


def is_log(name):
    return name.endswith((".jsonl", ".jsonl.zst"))


def locate(ids):
    """{id: [paths]}. Matches by name, never by date: archiving rewrites modification times."""
    hits = {i: [] for i in ids}
    for root in roots():
        for folder, _, names in os.walk(root, followlinks=True):
            for name in filter(is_log, names):
                for i in ids:
                    path = Path(folder, name)
                    if i in name and path.exists() and path.resolve() not in {p.resolve() for p in hits[i]}:
                        hits[i].append(path)
    return hits


def lines(path):
    if path.name.endswith(".zst"):
        if not shutil.which("zstd"):
            raise SystemExit(f"zstd is needed to read {path}")
        with subprocess.Popen(["zstd", "-dcq", str(path)], stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL,  # a reader that stops early breaks the pipe
                              text=True, encoding="utf-8", errors="replace") as proc:
            yield from proc.stdout
    else:
        with open(path, encoding="utf-8", errors="replace") as handle:
            yield from handle


def records(path):
    for number, line in enumerate(lines(path), 1):
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            yield number, record


def texts(content):
    if isinstance(content, str):
        return [content]
    return [b.get("text") or "" for b in content or []
            if isinstance(b, dict) and b.get("type") in ("text", "input_text", "output_text")]


def messages(path):
    """(line, timestamp, role, text) of every message a person or the agent wrote."""
    for number, record in records(path):
        kind = record.get("type")
        if kind in ("user", "assistant") and not record.get("isMeta"):
            role, content = kind, (record.get("message") or {}).get("content")
        elif kind == "response_item" and (record.get("payload") or {}).get("type") == "message":
            role, content = record["payload"].get("role"), record["payload"].get("content")
        else:
            continue
        if role not in ("user", "assistant"):
            continue
        for text in texts(content):
            if text.strip() and not text.lstrip().startswith(INJECTED):
                yield number, (record.get("timestamp") or "")[:16], role, text


def cwd_and_start(path):
    cwd = start = None
    for number, record in records(path):
        payload = record.get("payload") if isinstance(record.get("payload"), dict) else {}
        cwd = cwd or record.get("cwd") or payload.get("cwd")
        start = start or record.get("timestamp")
        if (cwd and start) or number > 200:
            break
    return cwd or "", start or "9999"


def matching(path, pattern, limit, width):
    shown = []
    for number, stamp, role, text in messages(path):
        hit = pattern.search(text)
        if hit:
            begin = max(0, hit.start() - width // 3)
            part = SECRET.sub("[redacted]", text)[begin:begin + width].strip()
            shown.append(f"L{number} {stamp} {role}\n{part}\n")
            if len(shown) == limit:
                break
    return shown


def inside(cwd, project):
    return cwd == project or cwd.startswith(project + os.sep)


def search_paths(project, before):
    """Claude keeps one folder per project; `before` also narrows by start day and folder inside the log."""
    slug = re.sub(r"[^A-Za-z0-9]", "-", project)
    paths = []
    for root in roots():
        folders = [p for p in root.iterdir() if p.is_dir() and p.name.startswith("-")]
        folders = [p for p in folders if p.name.startswith(slug)] if folders else [root]
        if not before:
            paths += folders
            continue
        for start in folders:
            for folder, _, names in os.walk(start, followlinks=True):
                for path in (Path(folder, name) for name in names if is_log(name)):
                    # The day and folder cost a few lines; the search reads whole logs.
                    day = re.search(r"\d{4}-\d{2}-\d{2}", path.name)
                    if (day and day[0] > before) or not path.exists():
                        continue
                    cwd, began = cwd_and_start(path)
                    if inside(cwd, project) and began[:10] < before:
                        paths.append(path)
    return [str(p) for p in paths]


def candidates(pattern, project, before):
    if not shutil.which("rg"):
        raise SystemExit("ripgrep (rg) is needed for `first`")
    found = set()
    paths = search_paths(project, before)
    for chunk in (paths[i:i + 500] for i in range(0, len(paths), 500)):
        # -z reads compressed logs, -L follows logs that an archive replaced with links.
        run = subprocess.run(["rg", "-lzLi", "--no-messages", "--no-ignore", "--hidden",
                              "-g", "*.jsonl", "-g", "*.jsonl.zst", "-e", pattern, "--", *chunk],
                             capture_output=True, text=True)
        if run.returncode == 2 and not run.stdout and run.stderr.strip():
            raise SystemExit(run.stderr.strip())
        found.update(Path(p) for p in run.stdout.splitlines())
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    one = sub.add_parser("locate"); one.add_argument("ids", nargs="+")
    two = sub.add_parser("grep"); two.add_argument("id"); two.add_argument("pattern")
    three = sub.add_parser("first"); three.add_argument("pattern")
    three.add_argument("--project", required=True, help="repository root; its subfolders count too")
    three.add_argument("--before", metavar="YYYY-MM-DD", help="only sessions started before this day; much faster")
    three.add_argument("--sessions", type=int, default=3)
    for command in (two, three):
        command.add_argument("--limit", type=int, default=5, help="messages per session")
        command.add_argument("--width", type=int, default=1200, help="characters per message")
    args = parser.parse_args()

    if args.command == "first":
        pattern = re.compile(args.pattern, re.I)
        project = os.path.abspath(os.path.expanduser(args.project))
        dated = []
        for path in candidates(args.pattern, project, args.before):
            cwd, start = cwd_and_start(path)
            if inside(cwd, project) and start[:10] < (args.before or "9999"):
                dated.append((start, str(path)))
        shown = 0
        for start, name in sorted(dated):
            hits = matching(Path(name), pattern, args.limit, args.width)
            if hits:
                print(f"=== {start[:16]} {name}\n" + "\n".join(hits))
                shown += 1
                if shown == args.sessions:
                    break
        print(f"{len(dated)} session logs of this project contain the pattern; {shown} shown, oldest first.")
        return 0 if shown else 1

    raw = args.ids if args.command == "locate" else [args.id]
    resolved = {r: resolve_id(r) for r in raw}
    hits = locate({i for i in resolved.values() if i})
    missing = False
    for value, session in resolved.items():
        paths = hits.get(session, [])
        if not paths:
            missing = True
            print(f"{value}: " + ("no log on this machine" if session else "not a session id"))
        for path in paths:
            if args.command == "locate":
                print(f"{value}: {path}")
            else:
                shown = matching(path, re.compile(args.pattern, re.I), args.limit, args.width)
                print(f"=== {path}\n" + ("\n".join(shown) or "no message matches"))
    return 1 if missing else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
