#!/bin/bash
# Exercise first install and ordered grant checks without touching a real account.
set -euo pipefail
export HOME
HOME=$(mktemp -d)
trap 'rm -rf "$HOME"' EXIT
export PATH="$HOME:$PATH" ORCA_CLI_COMMAND="$HOME/orca"
cat > "$HOME/orca" <<'STUB'
#!/bin/bash
case "$*" in
  --version|"plugin open soulbah.sbx-orca --json") ;;
  "plugin list --json")
    if [[ -f "$HOME/installed" ]]; then
      echo '{"result":{"plugins":[{"pluginKey":"soulbah.sbx-orca","version":"2026.1220.7"}]}}'
    else
      echo '{"result":{"plugins":[]}}'
    fi ;;
  "plugin install soulbah.sbx-orca --catalog community --json") touch "$HOME/installed" ;;
  *) exit 2 ;;
esac
STUB
printf '#!/bin/sh\nexit 0\n' > "$HOME/sbx"
chmod +x "$HOME/orca" "$HOME/sbx"
mkdir "$HOME/.sbx-orca"
python3 -c 'import os, socket
socket.socket(socket.AF_UNIX).bind(os.path.expanduser("~/.sbx-orca/recipe.sock"))'
cat > "$HOME/curl" <<'STUB'
#!/bin/bash
while [[ $# -gt 0 && "$1" != --data-binary ]]; do shift; done
[[ "$3" == http://localhost/v1/configurations ]] || exit 2
echo "$2" > "$HOME/request"
echo '{"approved":false,"plan":"fixture","approvalHash":"test"}'
STUB
chmod +x "$HOME/curl"
if scripts/setup.sh security >"$HOME/output" 2>&1; then exit 1; fi
grep -q 'Review and authorize' "$HOME/output"
jq -e --arg dir "$(pwd -P)/sandbox/environments/" '
  .action=="check" and .files==[($dir+"base.sbxenv.yaml"),($dir+"security.sbxenv.yaml")]
' "$HOME/request"
