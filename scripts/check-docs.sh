#!/bin/sh
set -eu
test -f AGENTS.md
for guide in DEVELOPMENT_PHASES CODE_GUARDRAILS UI_UX_GUIDELINES DOCUMENTATION_WORKFLOW; do
  test -f "docs/$guide.md"
  grep -Fq "(docs/$guide.md)" AGENTS.md
done
find . -type d \( -name .git -o -name .venv -o -name node_modules \) -prune -o -name '*.md' -type f -exec awk '
{
  line = $0
  while (match(line, /\]\([^()]+\.md\)/)) {
    path = substr(line, RSTART + 2, RLENGTH - 3)
    line = substr(line, RSTART + RLENGTH)
    if (path ~ /:|^\//) continue
    directory = FILENAME
    sub(/[^\/]+$/, "", directory)
    if ((getline first < (directory path)) < 0) {
      print FILENAME ":" FNR ": missing " path
      failed = 1
    }
    close(directory path)
  }
}
END { exit failed }
' {} +
