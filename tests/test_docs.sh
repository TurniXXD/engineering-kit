#!/usr/bin/env bash
# shellcheck disable=SC2016 # backticks and $ in patterns are literal
# Documentation integrity: links, referenced paths, skill and command metadata.
# shellcheck source=helpers.sh
. "$(dirname "$0")/helpers.sh"
# shellcheck disable=SC2034 # read by helpers.sh
CURRENT=docs

doc_files() {
  find "$ROOT" -name '*.md' -not -path '*/node_modules/*' -not -path '*/.git/*' \
    -not -path "$ROOT/.agents/*" -not -path "$ROOT/boilerplate/*" -not -path "$ROOT/docs/superpowers/*"
}

# Relative Markdown links resolve to existing files.
for f in $(doc_files); do
  dir=$(dirname "$f")
  links=$(sed -e '/^```/,/^```/d' "$f" | grep -oE '\]\([^)#[:space:]]+[^)]*\)' | sed -e 's/^](//' -e 's/)$//' -e 's/#.*//' || true)
  for link in $links; do
    case "$link" in http://* | https://* | mailto:* | "") continue ;; esac
    [ -e "$dir/$link" ] || fail "${f#"$ROOT"/}: broken link $link"
  done
done

# Backticked repository paths in the entry documents exist.
for f in "$ROOT/AGENTS.md" "$ROOT/README.md" "$ROOT"/adapters/*/README.md; do
  [ -f "$f" ] || continue
  for p in $(grep -oE '`(bin|lib|skills|commands|templates|adapters|docs|tests|boilerplate)/[A-Za-z0-9_./-]+`' "$f" | tr -d '`' | sort -u); do
    [ -e "$ROOT/$p" ] || fail "${f#"$ROOT"/}: missing path $p"
  done
done

# Skills: frontmatter name matches directory, portable name, bounded description.
for d in "$ROOT"/skills/*/; do
  name=$(basename "$d")
  # This is a shared upstream library, not a workflow skill installed by agents-md.
  if [ "$name" = claude ]; then
    [ -f "$d/app-bootstrap/SKILL.md" ] || fail "shared Claude library has no bootstrap skill"
    [ -z "$(find "$d" -type l -print -quit)" ] || fail "shared Claude library must not contain symlinks"
    continue
  fi
  skill="$d/SKILL.md"
  [ -f "$skill" ] || { fail "skills/$name has no SKILL.md"; continue; }
  [ "$(head -n 1 "$skill")" = "---" ] || fail "skills/$name: frontmatter must start on line 1"
  fm_name=$(awk 'NR > 1 && /^---$/ { exit } /^name:/ { sub(/^name:[ ]*/, ""); print }' "$skill")
  desc=$(awk 'NR > 1 && /^---$/ { exit } /^description:/ { sub(/^description:[ ]*/, ""); print }' "$skill")
  assert_eq "$fm_name" "$name" "skills/$name frontmatter name"
  printf '%s' "$name" | grep -Eq '^[a-z0-9]+(-[a-z0-9]+)*$' || fail "skills/$name: name not portable"
  [ -n "$desc" ] || fail "skills/$name: missing description"
  [ "${#desc}" -le 1024 ] || fail "skills/$name: description longer than 1024 characters"
  for l in "$d"templates/*; do
    [ -e "$l" ] || [ ! -L "$l" ] || fail "skills/$name: broken template link $(basename "$l")"
  done
done

# Commands: description present and delegated skill exists.
for c in "$ROOT"/commands/*.md; do
  name=$(basename "$c" .md)
  grep -q '^description: ' "$c" || fail "commands/$name: missing description"
  skill=$(sed -n 's/^Load and follow the `\([a-z0-9-]*\)` skill.*/\1/p' "$c" | head -n 1)
  [ -n "$skill" ] || fail "commands/$name: does not name a skill"
  [ -z "$skill" ] || [ -f "$ROOT/skills/$skill/SKILL.md" ] || fail "commands/$name: unknown skill $skill"
done

# Root router stays small enough to load every session.
size=$(wc -c <"$ROOT/AGENTS.md" | tr -d ' ')
[ "$size" -le 6144 ] || fail "AGENTS.md is $size bytes; keep it under 6 KB"

finish
