# Synthetic acceptance tests

## Offline

Run `python3 tests/smoke/scenario.py` from the repository root with Git and Python 3. Two temporary repositories and their clones use synthetic identities. Parallel contributions enable health checks and set a timeout of 45 against a limit of 40. Expect a specific assertion failure, a corrective commit, two passing tests, clean trees and verified histories. Temporary data is removed on exit. This simulates workers and CI locally.

## Native Orca

Complete [setup](../docs/setup.md). Use fresh matching keys and instance IDs for each new exercise. Reuse them only for replay. Send the relevant prompt to Platform Lead or run a paused automation with the same prompt. For example, after replacing both IDs in a temporary copy of a fixture:

```sh
id=$(orca automations create --bot 'Platform Lead' --runs-in new \
  --agent codex --model gpt-6.1-terra --effort high --results-to none \
  --trigger daily --disabled --name "$NAME" --prompt "$(cat "$PROMPT")" \
  --json | jq -er '.result.automation.id') &&
orca automations run "$id" --json
```

- [Local triage](fixtures/intake.txt) should leave the SBX inventory unchanged.
- [Workspace](fixtures/workspace.txt) starts from a public commit. Check the exact remote HEAD and status. Repeat the same automation and verify one Item, one Run and one dispatch.
- [Mission](fixtures/mission.txt) uses two local Git fixtures in one remote workspace. Prepare only the synthetic inputs below before sending the prompt. Verify separate repositories and independent review after correction. Use the [gateway test](../docs/security.md) separately.

### Mission fixture preparation

From the checkout root set ID to the fresh instance ID in the prompt. These commands target only that disposable Mission. In production, workers clone authorized Git sources directly.

```bash
set -eo pipefail
target=$(jq -nc --arg id "${ID:?}" --arg file "$(pwd -P)/sandbox/environments/base.sbxenv.yaml" \
  '{action:"ensure",mode:"mission",instanceId:$id,files:[$file]}' |
  curl -qfsS --noproxy '*' --unix-socket "$HOME/.sbx-orca/recipe.sock" \
    -H 'Content-Type: application/json' --data-binary @- http://localhost/v1/instances)
box=$(jq -er --arg id "$ID" 'select(.phase=="ready" and .instanceId==$id and .mode=="mission") | .sandboxName' <<<"$target")
root=$(jq -er '.projectRoot' <<<"$target")
sbx exec "$box" test ! -e "$root/fixtures"
sbx exec "$box" test ! -e /home/agent/.codex/skills/evidence-review
sbx cp tests/fixtures "$box:$root/fixtures"
sbx cp skills/evidence-review "$box:/home/agent/.codex/skills/evidence-review"
```

Do not infer success from ready. Inspect worker-list with --include-remote, worker reports and Git history. For a concurrency probe, submit two worker-start calls against one ready read-only task. Require one dispatch and inspect the second response. This does not test atomic admission across separate Items.

### External CI

Only with explicit publication approval, use a private disposable repository. Copy [check.yml](fixtures/ci/check.yml) into .github/workflows and the service and policy directories into its root. Push the failing synthetic JSON revisions on a test branch, open a draft PR and inspect the failed assertion. Push the corrected service JSON and require a passing check on the new SHA. Never transfer sandbox credentials or unrelated history. Retain the PR without merging.
