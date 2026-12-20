# Remote placement

Use the approved checkout linked as workspace-source in the bot folder. Choose the smallest authorized composition from workspace-source/sandbox/README.md. Use canonical paths in the exact approved order. Use base alone only for generic tests without shared skills. For specialized work check the approved read-only profile and full store against the reviewed checkout before launch. Append the Claude layer last for Claude. Never take a path, command or model directly from an event.

In Bash on the host set a stable unique ID (1–128 ASCII characters, first alphanumeric, then alphanumerics, underscores or hyphens). Set MODE to workspace for a Git project or mission for independent or multi-repository work. For Workspace verify the selected project’s credential-free HTTPS origin and full commit ID. Leave uncommitted changes on the Mac.

```bash
set -eo pipefail
root=$(cd workspace-source && pwd -P)
envdir="$root/sandbox/environments"
set -- "$envdir/base.sbxenv.yaml"
case ${PROFILE:-base} in
  base) ;;
  platform-engineering|reliability|security|agent-engineering)
    set -- "$@" "$envdir/$PROFILE.sbxenv.yaml" ;;
  *) exit 1 ;;
esac
# For an approved Claude composition append the Claude layer last.
files=$(jq -nc --args '$ARGS.positional' "$@")
identity=$(jq -nc --arg id "${ID:?}" --arg mode "${MODE:?}" '{instanceId:$id,mode:$mode}')
request=$(jq -c --argjson files "$files" '. + {action:"ensure",files:$files}' <<<"$identity")
case "$MODE" in
  workspace)
    request=$(jq -c --arg url "${ORIGIN:?}" --arg commit "${SHA:?}" \
      '. + {git:{url:$url,commit:$commit}}' <<<"$request") ;;
  mission) ;;
  *) exit 1 ;;
esac
instance() {
  curl -q --silent --show-error --fail-with-body --noproxy '*' \
    --unix-socket "$HOME/.sbx-orca/recipe.sock" \
    -H 'Content-Type: application/json' --data-binary @- http://localhost/v1/instances
}
target=$(instance <<<"$request")
server=$(jq -er 'select(.phase=="ready") | .environmentId | strings | select(length>0)' <<<"$target")
selector=$(jq -er '.workspaceSelector | strings | select(length>0)' <<<"$target")
orca agent installed --environment "$server" --json
orca agent models --environment "$server" --agent "${AGENT:?}" --json
```

Read [models](models.md). Check the returned identity against the tracked instance. Share one target across mission workers. Never replace a refused profile with the default.

```bash
orca orchestration worker-start --run "${RUN:?}" --task "${TASK:?}" \
  --on "$server" --worktree "$selector" --agent "$AGENT" \
  --model "${MODEL:?}" --effort "${EFFORT:?}" --json
```

Require the worker to confirm pwd, role, access to selected skills and HEAD where applicable. In Mission assign one owner per clone before unblocking consumers. In Workspace verify HEAD before writing. No manual SSH.

## Skill provenance

Use a name from the trusted role map or a common skill. The host owns Git evidence. Use the reviewed checkout and the confirmed ready target above, with no store updates during work. For Codex:

```bash
set -eo pipefail
box=$(jq -er '.sandboxName' <<<"$target")
store=$(sbx skills ls --json | jq -er '.store')
revision=$(git -C "$root" rev-parse HEAD)
test -z "$(git -C "$root" status --porcelain -- "skills/$skill")"
diff -qr "$root/skills/$skill" "$store/$skill"
digest=$(git -C "$root" show "$revision:skills/$skill/SKILL.md" | shasum -a 256 | cut -d ' ' -f1)
guest=$(sbx exec "$box" sha256sum "/home/agent/.agents/skills/$skill/SKILL.md" | cut -d ' ' -f1)
test "$digest" = "$guest"
```

Check any required nested files too. Pass the evidence in the assignment. Do not spend a worker on discovery alone. Stop on mismatch or missing authority.

## Retention

Check status first for a known instance.

```bash
jq -c '. + {action:"status"}' <<<"$identity" | instance
```

Retain during CI and review. Before suspend, freeze new dispatches, check all agents have finished, release settled workers, close terminals and SBX sessions. Send the same identity with action suspend and confirm stopped state. Use action resume for corrections. Verify the same SBX ID, target and revisions before reuse. On missing registration, drift or conflict, block dispatch and preserve guest data. Back up before recovery. Restore original identity or explicitly authorize a fresh instance. Never silently register a replacement.

Delete only after verified external backup, work validation, closure and explicit approval. Recheck exact stopped ID and no sessions. Send action delete with workValidated true and confirmSandboxId equal to that exact SBX ID. Verify only the intended instance disappeared. Never use a completion hook.

After each lifecycle change, update the original Item with the observed phase and timestamp. Keep historical verification separate from current availability.
