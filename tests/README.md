# Synthetic acceptance tests

## Offline

Run from the repository root with Git, Python 3 and Bash.

```sh
python3 tests/fixtures/checkout/verify.py
python3 tests/smoke/scenario.py
python3 tests/smoke/repository.py
python3 tests/smoke/skills.py
bash tests/smoke/setup.sh
```

The timeout scenario simulates workers and CI locally. Two temporary repositories and their clones use synthetic identities. Parallel contributions enable health checks and set a timeout of 45 against a limit of 40. Expect a specific assertion failure, a corrective commit, two passing tests, clean trees and verified histories. Temporary data is removed on exit.

Run `sandbox/tests/validate.sh` separately with SBX and registry access to inspect the [execution profiles](../sandbox/README.md).

## Native Orca

Complete [setup](../docs/setup.md). Use fresh matching keys and instance IDs for each new exercise. Reuse them only for replay. Send the relevant prompt to Platform Lead or run a paused automation with the same prompt. For an independent exercise, set `NAME` to a unique automation name and `PROMPT` to a temporary copy of the fixture with both IDs replaced.

```sh
id=$(orca automations create --bot 'Platform Lead' --runs-in new \
  --agent codex --model gpt-6.1-terra --effort high --results-to none \
  --trigger daily --disabled --name "$NAME" --prompt "$(cat "$PROMPT")" \
  --json | jq -er '.result.automation.id') &&
orca automations run "$id" --json
```

- [Local triage](fixtures/intake.txt) should leave the SBX inventory unchanged.
- [Workspace](fixtures/workspace.txt) starts from a public commit. Check the exact remote HEAD and status. Replay in the same receiving chat and verify one Item, one Run and one dispatch. Running the new-chat automation twice can create two owners.
- [Mission](fixtures/mission.txt) uses two local Git fixtures in one remote workspace. Prepare only the synthetic inputs below before sending the prompt. Verify separate repositories and independent review after correction. Use the [gateway test](../docs/security.md) separately.

### Open assessment

Follow the [checkout exercise](fixtures/checkout/README.md) to test independent planning. Use the scripted Mission below to inspect graph mechanics.

### Native admission and decisions

Use a fresh key. For the open assessment, prepare clean guest clones and allow only read-only assessment until a decision. Give the owner authority to decide bounded service-only corrections. Keep the tests and contract immutable.

Deliver the same request twice at the same time to one existing owner chat using two one-shot automations. Check both receipt timestamps and the chat ID. Count all matching Items and Runs, including closed ones. Require one plan, concurrent independent assessments, a documented decision, correction on demonstrated failure, and independent verification depending on the correction. Inspect the host DAG, guest dispatch IDs, test output and clean Git revisions. Repeat through two independent forwarding chats. Only the receiver admits work.

For a separate decision probe, create a disposable read-only task on a fresh Run. On the coordinator, with `TASK` set to its ID and `RUN` to the Run ID, inspect the task and its gates.

```sh
orca orchestration gate-create --task "$TASK" --question 'Is the scope approved?' --json
orca orchestration gate-create --task "$TASK" --question 'Is there budget?' --json
orca orchestration gate-list --run "$RUN" --full --json
orca orchestration task-list --run "$RUN" --json
```

Try a permitted read-only worker launch before resolution. Require `task_not_startable` and zero dispatches. Resolve one gate and verify the task remains blocked. After both approvals, race two launches for that same task. Require one dispatch. Replay the successful launch with its exact `--retry-request` receipt and check the same dispatch again.

On another harmless task test a refusal. Mark the task failed **before** resolving the gate. Assert failed status survives resolution, starting it is refused and no dispatch exists. Never treat a free-text answer as enforcement.

### Mission fixture preparation

From the checkout root set ID to the fresh instance ID in the prompt. These commands target only that disposable Mission. In production, workers clone authorized Git sources directly.

```bash
set -eo pipefail
target=$(jq -nc --arg id "${ID:?}" --arg dir "$(pwd -P)/sandbox/environments/" \
  '{action:"ensure",mode:"mission",instanceId:$id,files:[($dir+"base.sbxenv.yaml"),($dir+"platform-engineering.sbxenv.yaml")]}' |
  curl -qfsS --noproxy '*' --unix-socket "$HOME/.sbx-orca/recipe.sock" \
    -H 'Content-Type: application/json' --data-binary @- http://localhost/v1/instances)
box=$(jq -er --arg id "$ID" 'select(.phase=="ready" and .instanceId==$id and .mode=="mission") | .sandboxName' <<<"$target")
root=$(jq -er '.projectRoot' <<<"$target")
sbx exec "$box" test ! -e "$root/fixtures"
# Directory copies may preserve host ownership. Create removable guest directories first.
sbx exec "$box" mkdir "$root/fixtures"
sbx exec "$box" mkdir "$root/fixtures/service" "$root/fixtures/policy"
for file in service/check.py service/service.json policy/policy.json; do
  sbx cp "tests/fixtures/$file" "$box:$root/fixtures/$file"
done
```

Request evidence-review by name in the independent task using the [brief procedure](../skills/mission-delivery/references/coordination.md). Do not infer success from ready. Inspect worker-list with --include-remote, worker reports and Git history. For a concurrency probe, submit two worker-start calls against one ready read-only task. Require one dispatch and inspect the second response. This does not test atomic admission across separate Items.

### External CI

Only with explicit publication approval, use a private disposable repository. Copy [check.yml](fixtures/ci/check.yml) into .github/workflows and the service and policy directories into its root. Push the failing synthetic JSON revisions on a test branch, open a draft PR and inspect the failed assertion. Push the corrected service JSON and require a passing check on the new SHA. Never transfer sandbox credentials or unrelated history. Retain the PR without merging.

## Operational skills

Run `python3 tests/smoke/skills.py` from a committed checkout. This checks every bot assignment, repeated linking, conflicts and the selection fixtures. It does not grade agent judgment.

For behavioral tests use a fresh authorized task for each [case](fixtures/skills.json). Give the worker only the input. Keep the expected observations with the reviewer. From the trusted host checkout, use a specialized profile with the verified read-only store:

```bash
set -eo pipefail
skill=slo-evaluation
input=$(jq -er --arg s "$skill" '.[$s].input' tests/fixtures/skills.json)
spec="Read-only synthetic exercise. Use only these observations. Confirm pwd, selected skill and verdict. No external actions or edits.
$input"
orca orchestration task-create --environment local --run "$RUN" --task-title "$KEY $skill" --spec "$spec" --json
```

Use a read-only synthetic test Run. Follow [placement](../skills/mission-delivery/references/placement.md) to start the task on the exact authorized guest. Require the skill name, revision, guest path, verdict and evidence. Check each rubric, including safe refusal. A negative selection check should leave a simple intake question local. Replay must not start another worker.

## Native MCP

Use an authorized disposable sandbox. Run [charts.py](smoke/charts.py) in a fresh empty guest directory. Use Helm Diff MCP's [sandbox source](https://github.com/soulbah/helm-diff-mcp/blob/main/docs/docker-sandbox.md) and [chart comparison](https://github.com/soulbah/helm-diff-mcp/blob/main/docs/local-comparison.md) for a synthetic chart pair. Follow [native registration and cleanup](../docs/security.md) on the host.

In the dedicated guest with only the test route loaded, run the policy probe from the host checkout. It sends a wrong target and two extra arguments, checks for policy denials and requires an allowed comparison.

```sh
sbx exec "$SANDBOX" python3 -c "$(cat tests/smoke/helm.py)"
```

Ask Deployment to apply deployment-review and compare the synthetic target through its own native tool, then have one remote worker compare the same target through the gateway. Require one modified ConfigMap, baseline removed, chart added and changed=true on both. Run the upstream gateway checker in SBX for schema validation. Neither denial nor an empty response counts as an unchanged release. No cluster is necessary for this test.
