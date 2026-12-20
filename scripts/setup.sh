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
  set -- plugin install "$plugin" --catalog community
  if [[ -n ${ORCA_PLUGIN_APPROVAL:-} ]]; then set -- "$@" --approve "$ORCA_PLUGIN_APPROVAL"; fi
  "$orca_cli" "$@" --json
  installed=$("$orca_cli" plugin list --json | jq -r --arg p "$plugin" '.result.plugins[] | select(.pluginKey==$p) | .version')
fi
[[ "$installed" = 2026.1220.7 ]] || { echo "Review sbx-orca version: $installed" >&2; exit 1; }
# Worker activation can lag behind plugin registration.
socket="$HOME/.sbx-orca/recipe.sock"
if [[ ! -S "$socket" ]]; then
  "$orca_cli" plugin open "$plugin" --json >/dev/null
fi
for attempt in {1..15}; do
  if [[ -S "$socket" ]] && curl -qs --noproxy '*' --max-time 1 --unix-socket "$socket" \
    -o /dev/null http://localhost/v1/instances; then
    break
  fi
  if [[ "$attempt" == 15 ]]; then echo "sbx-orca socket unavailable" >&2; exit 1; fi
  sleep 1
done
base="$(pwd -P)/sandbox/environments/base.sbxenv.yaml"
printf 'Base SBX: %s\n' "$base"
sbx --no-input env plan --name awpreview --skip-host-commands "$base"
approved=$(jq -nc --arg file "$base" '{action:"check",files:[$file]}' |
  curl -qfsS --noproxy '*' --max-time 90 --unix-socket "$socket" \
    -H 'Content-Type: application/json' --data-binary @- http://localhost/v1/configurations |
  jq -r '.approved == true')
if [[ "$approved" != true ]]; then
  echo "Review and authorize the base configuration in Docker Sandbox Workspaces, then rerun setup." >&2
  exit 1
fi
bot_home=${BOT_HOME:-"$HOME/.orca/bots/platform-lead"}
[[ -f "$bot_home/bot.json" ]] || { echo "Create the bot manually (docs/setup.md)" >&2; exit 1; }
bot_name=$(jq -er '.name | strings | select(length>0)' "$bot_home/bot.json")
bot_id=$(jq -er '.id | strings | select(length>0)' "$bot_home/bot.json")
for file in skills/{mission-delivery,evidence-review}/SKILL.md skills/mission-delivery/references/*.md; do
  cmp "$file" "$bot_home/$file"
done
[[ "$bot_home/workspace-source" -ef "$PWD" ]]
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
