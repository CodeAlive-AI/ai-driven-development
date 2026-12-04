#!/usr/bin/env python3
"""Collect bounded, read-only repository facts for a pragmatic-quint assessment.

No installation, network access, project imports, script execution, or inferred
incident/severity scores. The caller chooses where the JSON report is written.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from itertools import combinations
import json
import os
from pathlib import Path
import re
import selectors
import subprocess
import sys
import time


VERSION = "0.2.0"
MANIFEST_COVERAGE = {"package.json": "npm_metadata", "go.mod": "path_only",
                     "pyproject.toml": "path_only"}
EXCLUDED_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "coverage", "vendor",
    "__generated__", "generated", ".turbo", ".venv", "venv", "__pycache__",
}
LOCKFILES = {
    "package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "yarn.lock",
    "bun.lock", "bun.lockb", "Cargo.lock", "poetry.lock", "uv.lock",
}
SOURCE_SUFFIXES = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".go", ".rs",
    ".java", ".kt", ".kts", ".cs", ".rb", ".php", ".swift", ".scala",
    ".ex", ".exs", ".c", ".h", ".cpp", ".hpp", ".vue", ".svelte",
}
SCHEMA_SUFFIXES = {".sql", ".prisma", ".graphql", ".gql", ".proto"}
CANDIDATE_PATTERN = re.compile(
    r"\b(fix(?:e[ds])?|bug|regression|race|deadlock|rollback|revert|incident|hotfix)\b",
    re.IGNORECASE,
)
FILE_COUNTERS = ("touches", "added_lines", "deleted_lines", "binary_touches",
                 "message_candidate_touches", "bulk_touches")
SUMMARY_COUNTERS = (
    "commits_observed", "merge_commits_skipped", "shallow_boundary_commits_skipped",
    "commits_with_readable_diff", "root_commits", "bulk_commits", "all_path_touches",
    "included_path_touches", "excluded_path_touches", "included_binary_touches",
    "included_text_added_lines", "included_text_deleted_lines",
)


class ReadFailure(Exception):
    pass


def command(argv, cwd, limit=8 * 1024 * 1024, timeout=30):
    """Bound captured bytes and execution time; never pass a shell command."""
    env = os.environ.copy()
    env.update({"GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0",
                "GIT_NO_LAZY_FETCH": "1", "LC_ALL": "C", "TZ": "UTC"})
    try:
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE)
    except (OSError, ValueError) as exc:
        raise ReadFailure(type(exc).__name__) from exc
    captured = {"stdout": bytearray(), "stderr": bytearray()}
    started = time.monotonic()
    try:
        with selectors.DefaultSelector() as selector:
            selector.register(proc.stdout, selectors.EVENT_READ, "stdout")
            selector.register(proc.stderr, selectors.EVENT_READ, "stderr")
            while selector.get_map():
                if time.monotonic() - started > timeout:
                    raise ReadFailure("command_timeout")
                for key, _ in selector.select(timeout=0.2):
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    captured[key.data].extend(chunk)
                    if sum(map(len, captured.values())) > limit:
                        raise ReadFailure("command_output_limit")
        remaining = max(0.1, timeout - (time.monotonic() - started))
        proc.wait(timeout=remaining)
    except (ReadFailure, subprocess.TimeoutExpired) as exc:
        proc.kill()
        proc.wait()
        raise ReadFailure(str(exc)) from exc
    finally:
        proc.stdout.close()
        proc.stderr.close()
    return proc.returncode, bytes(captured["stdout"]), bytes(captured["stderr"])


def git(repo, *args, limit=8 * 1024 * 1024):
    return command(["git", "--no-pager", "-c", "core.fsmonitor=false",
                    "-c", "log.showSignature=false", *args], repo, limit=limit)


def decode(value):
    # JSON escapes surrogate bytes, preserving unusual Git filenames.
    return value.decode("utf-8", errors="surrogateescape")


def utc(value):
    if value is None:
        return datetime.now(timezone.utc).replace(microsecond=0)
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("--as-of must include a timezone, e.g. 2026-12-02T00:00:00Z")
    return result.astimezone(timezone.utc).replace(microsecond=0)


def iso(value):
    return value.isoformat().replace("+00:00", "Z")


def excluded(path):
    parts = path.split("/")
    name = parts[-1]
    return (any(part in EXCLUDED_DIRS for part in parts[:-1])
            or name in LOCKFILES or name.endswith((".map", ".min.js", ".min.css"))
            or ".generated." in name or name.endswith(".gen.ts"))


def category(path):
    p = Path(path)
    if p.suffix in SCHEMA_SUFFIXES or "migrations" in p.parts:
        return "schema_or_migration"
    if (any(x in {"test", "tests", "__tests__", "fixtures"} for x in p.parts)
            or re.search(r"\.(?:test|spec)\.", p.name)):
        return "test"
    if p.suffix in SOURCE_SUFFIXES:
        return "source"
    if p.name in MANIFEST_COVERAGE:
        return "manifest"
    if p.suffix.lower() in {".md", ".mdx", ".rst", ".txt"}:
        return "documentation"
    return "other"


def parse_numstat(data):
    """Parse -z records, including the extra two pathname fields for renames."""
    parts = data.split(b"\0")
    pos = 0
    result = []
    while pos < len(parts):
        record = parts[pos]
        pos += 1
        if not record:
            continue
        fields = record.split(b"\t", 2)
        if len(fields) != 3:
            raise ReadFailure("invalid_numstat_record")
        added, deleted, raw_path = fields
        old_path = None
        if raw_path == b"":
            if pos + 1 >= len(parts):
                raise ReadFailure("incomplete_rename_record")
            old_path, raw_path = decode(parts[pos]), parts[pos + 1]
            pos += 2
        result.append({"path": decode(raw_path), "old_path": old_path,
                       "added": None if added == b"-" else int(added),
                       "deleted": None if deleted == b"-" else int(deleted)})
    return result


def manifest_location(path):
    return {"path": path, "detail": MANIFEST_COVERAGE[Path(path).name]}


def npm_manifest_summary(path, content):
    parsed = json.loads(content)
    if not isinstance(parsed, dict):
        raise ValueError("package manifest is not an object")
    dependencies = {}
    total = 0
    for field in ("dependencies", "devDependencies", "peerDependencies"):
        values = parsed.get(field, {})
        if not isinstance(values, dict):
            continue
        total += len(values)
        for name, version in sorted(values.items()):
            if len(dependencies) >= 100:
                break
            # Omit Git URLs/registry credentials or arbitrary dependency specs.
            safe_version = (version if isinstance(version, str) and len(version) <= 80
                            and re.fullmatch(r"[v0-9xX*^~<>=| .+\-]+", version)
                            else "non-semver specification omitted")
            dependencies[name] = safe_version
    scripts = parsed.get("scripts", {})
    return {**manifest_location(path), "dependencies": dependencies,
            "dependency_entries_total": total,
            "dependency_names_returned": len(dependencies),
            "script_names": sorted(scripts)[:50] if isinstance(scripts, dict) else [],
            "script_values_omitted": True}


def filesystem_manifests(root, warnings):
    """Fallback for exported source trees: bounded, no symlink traversal."""
    candidates = []
    visited = 0
    for directory, dirs, files in os.walk(root, followlinks=False):
        visited += 1
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED_DIRS
                         and not (Path(directory) / d).is_symlink())
        if visited > 2000:
            warnings.append("filesystem_manifest_directory_limit_2000")
            break
        for name in sorted(MANIFEST_COVERAGE.keys() & set(files)):
            p = Path(directory) / name
            if not p.is_symlink() and p.is_file():
                candidates.append(p)
        if len(candidates) > 50:
            warnings.append("filesystem_manifest_limit_50")
            break
    result = []
    for p in candidates[:50]:
        path = p.relative_to(root).as_posix()
        if MANIFEST_COVERAGE[p.name] == "path_only":
            result.append(manifest_location(path))
            continue
        try:
            if p.stat().st_size > 512 * 1024:
                warnings.append("oversized_manifest_skipped")
                continue
            result.append(npm_manifest_summary(path, p.read_bytes()))
        except (OSError, ValueError, UnicodeError):
            warnings.append("unreadable_or_invalid_manifest")
    return result


def collect(args):
    root = Path(args.repo).resolve()
    as_of = utc(args.as_of)
    windows = sorted({min(90, args.days), args.days})
    warning_list = []
    report = {
        "schema_version": VERSION,
        "input": {"requested_repo": str(root), "revision": args.revision,
                  "as_of_utc": iso(as_of), "days": args.days,
                  "window_days": windows, "max_commits": args.max_commits,
                  "bulk_cutoff": args.bulk_cutoff, "max_files": args.max_files,
                  "max_pairs": args.max_pairs},
        "git": {"available": False, "history_status": "unavailable"},
        "manifest_coverage": MANIFEST_COVERAGE,
        "manifests": [], "files": [], "cochange": [], "rename_events": [],
        "message_candidates": [], "warnings": warning_list,
        "interpretation_limits": [
            "Counts describe reachable commits at the pinned revision, not production incidents.",
            "Message keywords are unconfirmed candidates; subjects/authors/emails are not exported.",
            "Churn and cochange are navigation aids, not severity or causal risk estimates.",
            "Only committer timestamps are used; dates are not deployment or incident dates.",
            "Merge diffs are skipped: merge-only resolutions may be missing; squash commits count once.",
            "Paths retain their names at each commit; rename edges are reported, not merged into lineage.",
            "Rename detection is heuristic (50 percent similarity); copies are not tracked.",
            "Bulk and root commits contribute raw counts but not cochange; no semantic formatter detection.",
            "Classification/exclusions are lexical; inspect the policy before interpreting hotspots.",
            "Git submodules are not traversed; partial clones are not hydrated.",
            "No production telemetry, incident verification, coverage, or behavioral boundaries are inferred.",
        ],
        "exclusion_policy": {"directory_segments": sorted(EXCLUDED_DIRS),
                             "lockfiles": sorted(LOCKFILES),
                             "other": ["*.map", "*.min.js", "*.min.css", "*.generated.*", "*.gen.ts"]},
    }
    if not root.is_dir():
        raise ValueError("--repo must be an existing directory")
    try:
        rc, out, _ = git(root, "rev-parse", "--show-toplevel")
    except ReadFailure:
        rc, out = 1, b""
    if rc:
        warning_list.append("git_unavailable_or_not_a_worktree")
        report["manifest_snapshot"] = "filesystem"
        report["manifests"] = filesystem_manifests(root, warning_list)
        return report
    root = Path(decode(out).strip())
    report["git"].update({"available": True, "root": str(root), "scope": "entire_git_root"})

    # A conservative fail-closed policy prevents implicit object fetching in
    # partial clones, including installations with older Git versions.
    partial = False
    for config_args in (("--get", "extensions.partialClone"),
                        ("--get-regexp", r"^remote\..*\.promisor$")):
        rc, out, _ = git(root, "config", *config_args, limit=65536)
        if rc == 0 and out.strip():
            partial = True
    report["git"]["partial_clone"] = partial
    if partial:
        warning_list.append("partial_clone_history_skipped_to_prevent_implicit_network")
        report["manifest_snapshot"] = "filesystem"
        report["manifests"] = filesystem_manifests(root, warning_list)
        return report

    rc, out, _ = git(root, "rev-parse", "--verify", "--end-of-options",
                     args.revision + "^{commit}")
    if rc or not re.fullmatch(rb"[0-9a-f]{40,64}\s*", out):
        warning_list.append("revision_missing_or_unborn_repository")
        report["manifest_snapshot"] = "filesystem"
        report["manifests"] = filesystem_manifests(root, warning_list)
        return report
    sha = out.decode().strip()
    report["git"]["revision_sha"] = sha
    rc, out, _ = git(root, "rev-parse", "--is-shallow-repository")
    shallow = out.strip() == b"true" if rc == 0 else None
    report["git"]["shallow"] = shallow
    if shallow is not False:
        warning_list.append("history_completeness_not_established_shallow_or_unknown")
    rc, out, _ = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=no")
    report["git"]["tracked_worktree_dirty"] = bool(out) if rc == 0 else None
    report["git"]["untracked_files_checked"] = False
    report["git"]["analysis_snapshot"] = "committed_revision_only"

    current_paths = None
    try:
        rc, out, _ = git(root, "ls-tree", "-r", "-z", sha, "--")
        if rc:
            raise ReadFailure("ls_tree_failed")
        current_paths = set()
        manifest_paths = []
        for entry in filter(None, out.split(b"\0")):
            metadata, separator, raw_path = entry.partition(b"\t")
            if not separator:
                raise ReadFailure("invalid_ls_tree_record")
            path = decode(raw_path)
            current_paths.add(path)
            if (metadata.startswith(b"100") and Path(path).name in MANIFEST_COVERAGE
                    and not excluded(path)):
                manifest_paths.append(path)
        manifest_paths.sort()
        report["manifest_snapshot"] = sha
        report["manifest_paths_total"] = len(manifest_paths)
        if len(manifest_paths) > 50:
            warning_list.append("git_manifest_limit_50")
        for path in manifest_paths[:50]:
            if MANIFEST_COVERAGE[Path(path).name] == "path_only":
                report["manifests"].append(manifest_location(path))
                continue
            try:
                rc, body, _ = git(root, "cat-file", "blob", sha + ":" + path, limit=512 * 1024)
                if rc:
                    raise ReadFailure("cat_file_failed")
                report["manifests"].append(npm_manifest_summary(path, body))
            except (ReadFailure, ValueError, UnicodeError):
                warning_list.append("unreadable_oversized_or_invalid_manifest")
    except ReadFailure:
        warning_list.append("revision_inventory_unavailable_or_exceeds_byte_limit")

    since = as_of - timedelta(days=args.days)
    # Expand by one second, then apply exact inclusive timestamp bounds below.
    try:
        rc, raw, _ = git(
            root, "log", "--date-order", "--format=%H%x00%P%x00%ct%x00%s", "-z",
            "--max-count=" + str(args.max_commits + 1),
            "--since-as-filter=" + iso(since - timedelta(seconds=1)),
            "--until=" + iso(as_of + timedelta(seconds=1)), sha, "--")
        if rc:
            raise ReadFailure("git_log_failed")
        fields = raw.split(b"\0")
        if fields and fields[-1] == b"":
            fields.pop()
        if len(fields) % 4:
            raise ReadFailure("invalid_log_records")
        commits = []
        for pos in range(0, len(fields), 4):
            commit_sha, parents, ts, subject = fields[pos:pos + 4]
            timestamp = int(ts)
            if since.timestamp() <= timestamp <= as_of.timestamp():
                commits.append((commit_sha.decode(), parents.split(), timestamp, decode(subject)))
    except (ReadFailure, ValueError, UnicodeError):
        warning_list.append("history_query_failed_or_limit_reached_requires_git_since_as_filter")
        return report

    capped = len(fields) // 4 > args.max_commits
    commits = commits[:args.max_commits]
    if capped:
        warning_list.append("commit_limit_counts_are_lower_bounds")
    counters = {d: Counter() for d in windows}
    files = defaultdict(lambda: {d: Counter() for d in windows})
    eligible_sets = []
    failures = 0
    rename_count = 0
    candidates_count = 0

    for commit_sha, parents, timestamp, subject in commits:
        active_windows = [d for d in windows if timestamp >= (as_of - timedelta(days=d)).timestamp()]
        tokens = sorted({x.lower() for x in CANDIDATE_PATTERN.findall(subject)})
        if tokens:
            candidates_count += 1
            if len(report["message_candidates"]) < 100:
                report["message_candidates"].append({"sha": commit_sha, "keywords": tokens,
                                                     "status": "unconfirmed_message_match"})
        for d in active_windows:
            counters[d]["commits_observed"] += 1
        if len(parents) > 1:
            for d in active_windows:
                counters[d]["merge_commits_skipped"] += 1
            continue
        if shallow and not parents:
            # Git exposes a shallow boundary like a root; treating its tree as
            # newly added source would invent a large churn event.
            for d in active_windows:
                counters[d]["shallow_boundary_commits_skipped"] += 1
            continue
        try:
            rc, data, stderr = git(root, "diff-tree", "--root", "--no-commit-id", "-r",
                                   "--numstat", "-z", "--find-renames=50%", "-l1000",
                                   "--no-ext-diff", "--no-textconv", commit_sha, "--",
                                   limit=4 * 1024 * 1024)
            if rc:
                raise ReadFailure("diff_tree_failed")
            changes = parse_numstat(data)
            if stderr:
                warning_list.append("diff_tree_warning_possible_rename_detection_limit")
        except (ReadFailure, ValueError):
            failures += 1
            continue
        included = [c for c in changes if not excluded(c["path"])]
        cofiles = {c["path"] for c in included if c["added"] is not None
                   and category(c["path"]) in {"source", "test", "schema_or_migration"}}
        is_bulk = len(included) > args.bulk_cutoff
        if parents and not is_bulk and cofiles:
            eligible_sets.append((timestamp, cofiles))
        for d in active_windows:
            counters[d]["commits_with_readable_diff"] += 1
            counters[d]["root_commits"] += int(not parents)
            counters[d]["bulk_commits"] += int(is_bulk)
            counters[d]["all_path_touches"] += len(changes)
            counters[d]["included_path_touches"] += len(included)
            counters[d]["excluded_path_touches"] += len(changes) - len(included)
        for change in included:
            path = change["path"]
            if change["old_path"] is not None:
                rename_count += 1
                if len(report["rename_events"]) < 200:
                    report["rename_events"].append({"sha": commit_sha, "from": change["old_path"], "to": path})
            for d in active_windows:
                stats = files[path][d]
                stats["touches"] += 1
                stats["message_candidate_touches"] += int(bool(tokens))
                stats["bulk_touches"] += int(is_bulk)
                if change["added"] is None:
                    stats["binary_touches"] += 1
                    counters[d]["included_binary_touches"] += 1
                else:
                    stats["added_lines"] += change["added"]
                    stats["deleted_lines"] += change["deleted"]
                    counters[d]["included_text_added_lines"] += change["added"]
                    counters[d]["included_text_deleted_lines"] += change["deleted"]

    ordered = sorted(files, key=lambda p: (-files[p][args.days]["touches"],
                                         -files[p][args.days]["added_lines"]
                                         -files[p][args.days]["deleted_lines"], p))
    for path in ordered[:args.max_files]:
        report["files"].append({"path": path, "category": category(path),
                                "present_at_revision": path in current_paths if current_paths is not None else None,
                                "windows": {str(d): {key: files[path][d][key] for key in FILE_COUNTERS}
                                            for d in windows}})
    # Limit the pair universe after raw collection so a large repository cannot
    # create an unbounded all-file cochange matrix.
    universe = set([p for p in ordered if category(p) in {"source", "test", "schema_or_migration"}]
                   [:min(args.max_files, 200)])
    supports, pairs = Counter(), Counter()
    for _, paths in eligible_sets:
        selected = sorted(paths & universe)
        supports.update(selected)
        pairs.update(combinations(selected, 2))
    edges = [(a, b, count) for (a, b), count in pairs.items() if count >= 2]
    edges.sort(key=lambda e: (-e[2], -(e[2] / (supports[e[0]] + supports[e[1]] - e[2])), e[0], e[1]))
    for a, b, count in edges[:args.max_pairs]:
        report["cochange"].append({"a": a, "b": b, "joint_commits": count,
                                   "a_eligible_touches": supports[a], "b_eligible_touches": supports[b],
                                   "jaccard": round(count / (supports[a] + supports[b] - count), 4)})
    if failures:
        warning_list.append("unreadable_commit_diffs_counts_are_lower_bounds")
    report["git"].update({
        "history_status": "partial" if capped or shallow is not False or failures else "complete_within_requested_window",
        "commit_limit_reached": capped, "commits_observed": len(commits),
        "diff_failures": failures, "observed_oldest_committer_time_utc":
            iso(datetime.fromtimestamp(min(c[2] for c in commits), timezone.utc)) if commits else None,
    })
    report["statistics"] = {str(d): {key: counters[d][key] for key in SUMMARY_COUNTERS} for d in windows}
    report["output_bounds"] = {
        "files_total": len(files), "files_returned": len(report["files"]),
        "rename_events_total": rename_count, "rename_events_returned": len(report["rename_events"]),
        "message_candidates_total": candidates_count, "message_candidates_returned": len(report["message_candidates"]),
        "cochange_pair_universe_files": len(universe), "cochange_eligible_commits": len(eligible_sets),
        "cochange_window_days": args.days, "cochange_edges_with_support_at_least_2": len(edges),
        "cochange_edges_returned": len(report["cochange"]),
    }
    report["warnings"] = sorted(set(warning_list))
    return report


def positive(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--as-of", help="ISO-8601 timestamp with timezone; defaults to now UTC")
    parser.add_argument("--days", type=positive, default=180)
    parser.add_argument("--out", required=True, help="JSON output path, or - for stdout")
    parser.add_argument("--max-commits", type=positive, default=2000)
    parser.add_argument("--bulk-cutoff", type=positive, default=50)
    parser.add_argument("--max-files", type=positive, default=200)
    parser.add_argument("--max-pairs", type=positive, default=100)
    args = parser.parse_args()
    try:
        report = collect(args)
    except (ValueError, OSError, ReadFailure) as exc:
        # Do not echo Git stderr, manifests, URLs, or project script contents.
        parser.error(str(exc))
    content = json.dumps(report, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    if args.out == "-":
        sys.stdout.write(content)
    else:
        destination = Path(args.out)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
        print("Evidence report written: " + str(destination))


if __name__ == "__main__":
    main()
