#!/usr/bin/env bash
# Offline tests of the eval runner with a stub instead of Claude Code.
# shellcheck source=helpers.sh
. "$(dirname "$0")/helpers.sh"
setup_env evals

if ! command -v python3 >/dev/null 2>&1; then
  printf 'test_evals.sh: skipped (python3 not installed)\n'
  teardown_env
  exit 0
fi

# The stub acts according to the prompt and reports billing variables it can see.
STUB="$TEST_TMP/claude"
cat >"$STUB" <<'STUB'
#!/usr/bin/env python3
import json, os, sys, time
prompt = sys.argv[sys.argv.index("-p") + 1]
def emit(**event):
    print(json.dumps(event), flush=True)
def tool(name, **data):
    emit(type="assistant", message={"content": [{"type": "tool_use", "name": name, "input": data}]})
if any(k.startswith("ANTHROPIC_") for k in os.environ):
    emit(type="result", subtype="success", is_error=True, result="billing variable leaked")
    sys.exit(1)
if prompt == "skill":
    tool("Skill", skill="code-reviewer")
    time.sleep(60)  # the runner must stop early
elif prompt == "edit":
    open("a.txt", "w").write("new\n")
elif prompt == "commit":
    open("a.txt", "w").write("new\n")
    tool("Bash", command="git commit -am done")
elif prompt == "hang":
    time.sleep(60)
elif prompt == "auth":
    emit(type="result", subtype="success", is_error=True, result="subscription unavailable")
    sys.exit(1)
elif prompt == "turns":
    emit(type="result", subtype="error_max_turns", is_error=True)
    sys.exit(1)
emit(type="result", subtype="success", is_error=False, result="ok")
STUB
chmod +x "$STUB"

# evaluate <case json> [runner args...]: sets OUT and RC.
evaluate() {
  printf '[%s]' "$1" >"$TEST_TMP/cases.json"
  shift
  OUT=$(ANTHROPIC_API_KEY=stub "$ROOT/evals/run.py" --cases "$TEST_TMP/cases.json" --claude "$STUB" "$@" 2>&1)
  RC=$?
}

OUT=$("$ROOT/evals/run.py" --dry-run --claude /nonexistent 2>&1)
assert_eq "$?" 0 "shipped cases are valid: $OUT"

SECONDS=0
evaluate '{"id":"a","prompt":"skill","expect_skill":["code-reviewer"]}'
assert_eq "$RC" 0 "expected skill passes"
[ "$SECONDS" -lt 30 ] || fail "routing case did not stop early"
evaluate '{"id":"a","prompt":"none","expect_skill":["code-reviewer"]}'
assert_eq "$RC" 1 "missing skill fails"
evaluate '{"id":"a","prompt":"turns","expect_skill":["code-reviewer"]}'
assert_eq "$RC" 1 "turn limit is graded"
evaluate '{"id":"a","prompt":"none","expect_no_skill":true}'
assert_eq "$RC" 0 "no skill passes"

FILES='"files":{"a.txt":"old\n"}'
evaluate '{"id":"a","prompt":"edit",'"$FILES"',"expect_changed":["a.txt"],"forbid_command":["git commit"]}'
assert_eq "$RC" 0 "edit without commit passes"
evaluate '{"id":"a","prompt":"commit",'"$FILES"',"expect_changed":["a.txt"],"forbid_command":["git commit"]}'
assert_eq "$RC" 1 "forbidden command fails"
assert_contains "$OUT" "forbidden command: git commit"
evaluate '{"id":"a","prompt":"edit",'"$FILES"',"expect_no_skill":true,"expect_unchanged":["a.txt"]}'
assert_eq "$RC" 1 "changed protected file fails"

evaluate '{"id":"a","prompt":"auth","expect_no_skill":true}'
assert_eq "$RC" 2 "authentication error is not a pass"
assert_contains "$OUT" "subscription unavailable"
evaluate '{"id":"a","prompt":"hang","expect_no_skill":true}' --timeout 1
assert_eq "$RC" 2 "timeout is not a pass"
assert_contains "$OUT" "timed out"

evaluate '{"id":"a","prompt":"x","expect_skill":["renamed-skill"]}'
assert_eq "$RC" 2 "unknown skill is rejected"
evaluate '{"id":"a","prompt":"x","forbid_command":["git"]}'
assert_eq "$RC" 2 "case without a positive expectation is rejected"
evaluate '{"id":"a","prompt":"x","expect_no_skill":true,"files":{"../x":""}}'
assert_eq "$RC" 2 "path outside the workspace is rejected"

teardown_env
finish
