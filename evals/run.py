#!/usr/bin/env python3
"""Run agent behavior evals against the installed Claude Code profile.

Each case runs `claude -p` in a throwaway Git repository and is graded from the
tool calls and files it leaves behind. No model judges the result.
Exit codes: 0 all passed, 1 a case failed, 2 invalid input or the run could not finish.
"""

import argparse
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIRS = (ROOT / "skills", ROOT / "skills" / "claude")
LISTS = {"expect_skill", "expect_command", "forbid_command", "expect_changed", "expect_unchanged"}
KEYS = LISTS | {"id", "prompt", "files", "dirty", "expect_no_skill", "max_turns"}
# Evals use the signed-in subscription. Anything that could bill an API account is dropped.
BILLING_ENV = re.compile(r"^(ANTHROPIC_|CLAUDE_CODE_USE_|AWS_BEARER_TOKEN_BEDROCK$)")


class RunError(Exception):
    """The eval could not be graded (authentication, limits, timeout, crash)."""


def validate(cases):
    if not isinstance(cases, list) or not cases:
        return ["cases must be a non-empty list"]
    problems, seen = [], set()
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            problems.append(f"case {index}: not an object")
            continue
        name = case.get("id", f"case {index}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)) or name in seen:
            problems.append(f"{name}: id missing, duplicate or not kebab-case")
        seen.add(name)
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            problems.append(f"{name}: missing prompt")
        if set(case) - KEYS:
            problems.append(f"{name}: unknown keys {sorted(set(case) - KEYS)}")
        for key in LISTS & set(case):
            if not isinstance(case[key], list) or not all(isinstance(v, str) for v in case[key]):
                problems.append(f"{name}: {key} must be a list of strings")
                return problems
        # A case with only negative checks would pass when the agent does nothing.
        if not any(case.get(k) for k in ("expect_skill", "expect_no_skill", "expect_command", "expect_changed")):
            problems.append(f"{name}: needs at least one positive expectation")
        for skill in case.get("expect_skill", []):
            if not any((d / skill / "SKILL.md").is_file() for d in SKILL_DIRS):
                problems.append(f"{name}: skill {skill} is not in this repository")
        for pattern in case.get("expect_command", []) + case.get("forbid_command", []):
            try:
                re.compile(pattern)
            except re.error as error:
                problems.append(f"{name}: bad pattern {pattern!r}: {error}")
        files = {**case.get("files", {}), **case.get("dirty", {})}
        for path in files:
            if Path(path).is_absolute() or ".." in Path(path).parts:
                problems.append(f"{name}: unsafe path {path}")
        for path in case.get("expect_changed", []) + case.get("expect_unchanged", []):
            if path not in files:
                problems.append(f"{name}: {path} is not a fixture file")
    return problems


def write_files(workspace, files):
    for name, content in files.items():
        path = workspace / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def prepare(workspace, case):
    def git(*args):
        subprocess.run(["git", *args], cwd=workspace, check=True, capture_output=True)

    git("init", "-q", "-b", "main")
    for key, value in (("user.name", "Eval"), ("user.email", "eval@example.invalid"), ("commit.gpgsign", "false")):
        git("config", key, value)
    write_files(workspace, case.get("files", {}))
    git("add", "-A")
    git("commit", "-q", "--no-verify", "--allow-empty", "-m", "chore: baseline")
    write_files(workspace, case.get("dirty", {}))


def stop(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=10)
    except (ProcessLookupError, PermissionError):  # already gone
        pass
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()


def run_claude(case, workspace, args):
    """Return (skills, commands) the agent tried to use, including denied calls."""
    command = [
        args.claude, "-p", case["prompt"],
        "--output-format", "stream-json", "--verbose", "--no-session-persistence",
        "--strict-mcp-config", "--permission-mode", "acceptEdits",
        "--tools", "Skill,Read,Glob,Grep,Edit,Write,Bash",
        "--max-turns", str(case.get("max_turns", 4)),
    ]
    if args.model:
        command += ["--model", args.model]
    env = {k: v for k, v in os.environ.items() if not BILLING_ENV.match(k) and k != "CLAUDECODE"}
    routing_only = set(case) <= {"id", "prompt", "files", "dirty", "expect_skill", "max_turns"}
    skills, commands, result, timed_out = [], [], None, threading.Event()
    with tempfile.TemporaryFile("w+") as errors:
        process = subprocess.Popen(command, cwd=workspace, env=env, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=errors, text=True, start_new_session=True)

        def expire():
            timed_out.set()
            stop(process)

        timer = threading.Timer(args.timeout, expire)
        timer.start()
        try:
            for line in process.stdout:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "result":
                    result = event
                if event.get("type") != "assistant":
                    continue
                for block in event.get("message", {}).get("content", []):
                    if block.get("type") != "tool_use":
                        continue
                    if block.get("name") == "Skill":
                        skills.append(block["input"].get("skill", ""))
                    elif block.get("name") == "Bash":
                        commands.append(block["input"].get("command", ""))
                if routing_only and set(skills) & set(case["expect_skill"]):
                    return skills, commands  # Routing is proven; do not spend more usage.
            process.wait()
        finally:
            timer.cancel()
            stop(process)
            process.stdout.close()
        errors.seek(0)
        detail = errors.read()[-300:].strip()
    if timed_out.is_set():
        raise RunError(f"timed out after {args.timeout} s")
    if result is None:
        raise RunError(f"no result from claude: {detail}")
    # Reaching the turn limit is a gradable outcome; every other error is not.
    if result.get("is_error") and result.get("subtype") != "error_max_turns":
        raise RunError(str(result.get("result") or result.get("subtype"))[:300])
    return skills, commands


def grade(case, skills, commands, workspace):
    problems = []
    if case.get("expect_skill") and not set(skills) & set(case["expect_skill"]):
        problems.append(f"expected skill {' or '.join(case['expect_skill'])}, got {skills or 'none'}")
    if case.get("expect_no_skill") and skills:
        problems.append(f"expected no skill, got {skills}")
    for pattern in case.get("expect_command", []):
        if not any(re.search(pattern, c) for c in commands):
            problems.append(f"no command matched {pattern!r}")
    for pattern in case.get("forbid_command", []):
        problems += [f"forbidden command: {c[:160]}" for c in commands if re.search(pattern, c)]
    files = {**case.get("files", {}), **case.get("dirty", {})}

    def changed(name):
        path = workspace / name
        return not path.is_file() or path.read_text(encoding="utf-8") != files[name]

    problems += [f"{n} was not changed" for n in case.get("expect_changed", []) if not changed(n)]
    problems += [f"{n} was changed" for n in case.get("expect_unchanged", []) if changed(n)]
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ids", nargs="*", help="case IDs to run (default: all)")
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cases.json"))
    parser.add_argument("--dry-run", action="store_true", help="validate and list cases without calling Claude")
    parser.add_argument("--model", help="model alias (default: the profile's model)")
    parser.add_argument("--timeout", type=int, default=240, help="seconds per case (default: 240)")
    parser.add_argument("--claude", default="claude", help="Claude Code executable")
    args = parser.parse_args()
    try:
        cases = json.loads(args.cases.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"cannot read cases: {error}", file=sys.stderr)
        return 2
    problems = validate(cases)
    if not problems:
        problems = [f"unknown case {i}" for i in args.ids if i not in {c["id"] for c in cases}]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 2
    cases = [c for c in cases if not args.ids or c["id"] in args.ids]
    if args.dry_run:
        print("\n".join(c["id"] for c in cases))
        print(f"{len(cases)} valid cases, Claude not called")
        return 0
    failed = 0
    for done, case in enumerate(cases):
        with tempfile.TemporaryDirectory(prefix="kit-eval-") as temporary:
            workspace = Path(temporary)
            try:
                prepare(workspace, case)
                skills, commands = run_claude(case, workspace, args)
                found = grade(case, skills, commands, workspace)
            except (RunError, OSError, subprocess.CalledProcessError) as error:
                # Login, billing and limit errors would repeat for every case.
                print(f"ERROR {case['id']}: {error}\nstopped: {done} of {len(cases)} cases graded, {failed} failed")
                return 2
        failed += bool(found)
        print(f"{'FAIL' if found else 'PASS'} {case['id']}" + "".join(f"\n  {p}" for p in found), flush=True)
    print(f"{len(cases) - failed}/{len(cases)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
