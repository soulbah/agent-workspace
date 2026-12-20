#!/bin/bash
# Prepare native dependencies and a paused smoke automation. Never edit bot settings.
set -euo pipefail
cd "$(dirname "$0")/.."
orca_cli=${ORCA_CLI_COMMAND:-orca}
for tool in jq curl git sbx "$orca_cli" python3; do command -v "$tool" >/dev/null; done
"$orca_cli" --version
sbx version
plugin=soulbah.sbx-orca
installed=$("$orca_cli" plugin list --json | jq -r --arg p "$plugin" '.result.plugins[] | select(.pluginKey==$p) | .version')
if [[ -z "$installed" ]]; then
  install=(plugin install "$plugin" --catalog community)
  if [[ -n ${ORCA_PLUGIN_APPROVAL:-} ]]; then install+=(--approve "$ORCA_PLUGIN_APPROVAL"); fi
  "$orca_cli" "${install[@]}" --json
  installed=$("$orca_cli" plugin list --json | jq -r --arg p "$plugin" '.result.plugins[] | select(.pluginKey==$p) | .version')
fi
[[ "$installed" = 2026.1220.7 ]] || { echo "Review sbx-orca version: $installed" >&2; exit 1; }
# Worker activation can lag behind plugin registration.
socket="$HOME/.sbx-orca/recipe.sock"
if [[ ! -S "$socket" ]]; then
  "$orca_cli" plugin open "$plugin" --json >/dev/null
fi
envdir="$(pwd -P)/sandbox/environments"
files=("$envdir/base.sbxenv.yaml")
case ${1:-base} in
  base) ;;
  platform-engineering|reliability|security|agent-engineering)
    files+=("$envdir/$1.sbxenv.yaml") ;;
  *) echo "Unknown SBX profile" >&2; exit 2 ;;
esac
request=$(jq -nc --args '{action:"check",files:$ARGS.positional}' "${files[@]}")
for attempt in {1..15}; do
  if [[ -S "$socket" ]] && response=$(curl -qsS --fail-with-body --noproxy '*' \
    --max-time 90 --unix-socket "$socket" -H 'Content-Type: application/json' \
    --data-binary "$request" http://localhost/v1/configurations); then
    break
  fi
  if [[ "$attempt" == 15 || ( -n "${response:-}" && "$response" != *'"busy"'* ) ]]; then
    echo "SBX configuration check failed. Inspect plugin status and file order." >&2
    exit 1
  fi
  sleep 1
done
jq -er '.plan, .approvalHash' <<<"$response"
if ! jq -e '.approved == true' <<<"$response" >/dev/null; then
  echo "Review and authorize the displayed files in Docker Sandbox Workspaces." >&2
  exit 1
fi
if (( ${#files[@]} > 1 )); then
  inventory=$(sbx skills ls --json)
  store=$(jq -er '.store' <<<"$inventory")
  expected=()
  for directory in skills/*/; do
    skill=${directory%/}
    expected+=("${skill#skills/}")
  done
  if ! diff -u <(printf '%s\n' "${expected[@]}" | LC_ALL=C sort) \
      <(jq -r '.skills[]' <<<"$inventory" | LC_ALL=C sort); then
    echo "Review shared skills before using this profile (docs/setup.md)." >&2
    exit 1
  fi
  for skill in "${expected[@]}"; do
    diff -qr "skills/$skill" "$store/$skill"
  done
fi
bot_home=${BOT_HOME:-"$HOME/.orca/bots/platform-lead"}
[[ -f "$bot_home/bot.json" ]] || { echo "Create the bot manually (docs/setup.md)" >&2; exit 1; }
bot_name=$(jq -er '.name | strings | select(length>0)' "$bot_home/bot.json")
bot_id=$(jq -er '.id | strings | select(length>0)' "$bot_home/bot.json")
python3 scripts/bot-skills.py "$bot_home"
name=AW-SYN-Intake
if [[ "$bot_name" != "Platform Lead" ]]; then name="$name-$bot_id"; fi
id=$("$orca_cli" automations list --json | jq -r --arg name "$name" '.result.automations[]|select(.name==$name)|.id')
if [[ -z "$id" ]]; then
  id=$("$orca_cli" automations create --bot "$bot_name" --runs-in new \
    --agent codex --model gpt-6.1-terra --effort high --results-to none \
    --trigger daily --disabled --name "$name" --prompt "$(cat tests/fixtures/intake.txt)" \
    --json | jq -er '.result.automation.id')
fi
"$orca_cli" automations show "$id" --json | jq -e --arg bot "$bot_id" \
  --arg prompt "$(cat tests/fixtures/intake.txt)" '.result.automation |
    .enabled==false and .bot.botId==$bot and .prompt==$prompt and .bot.resultsTo=="none" and
    .bot.agentSetup.agent=="codex" and .bot.agentSetup.launch.model=="gpt-6.1-terra" and
    .bot.agentSetup.launch.options.effort=="high"' >/dev/null
printf 'Paused smoke automation: %s\n' "$id"
