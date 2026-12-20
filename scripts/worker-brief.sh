#!/bin/bash
# Render one reviewed skill and an authorized task for Orca's --spec-file.
set -euo pipefail
cd "$(dirname "$0")/.."
skill=${1:?Supply one worker skill name and pipe the task on stdin}
[[ $# == 1 && "$skill" =~ ^[a-z][a-z0-9-]*$ && "$skill" != mission-delivery ]] || exit 2
revision=$(git rev-parse --verify HEAD)
file="skills/$skill/SKILL.md"
body=$(git show "$revision:$file")
[[ "$body" == "---"$'\n'"name: $skill"$'\n'* ]] || exit 2
task=$(cat)
[[ "$task" =~ [^[:space:]] ]] || exit 2
printf 'Apply %s from agent-workspace %s within the task scope. Report the skill, revision and evidence.\n\n%s\n\nTask\n%s\n' "$skill" "$revision" "$body" "$task"
