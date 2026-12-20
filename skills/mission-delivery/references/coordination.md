# Host coordination

Load the current guide with `orca skills get orchestration`. Use the bot’s native Item tools available in this chat. Resolve incomplete searches before launching. Keep one coordinator per key. A specialist receiving a direct request owns its Item and Run. For work delegated from another bot, return evidence to the parent and link any child Run. Never take over another bot’s Run.

```sh
orca orchestration run-current --json
orca orchestration run-list --limit 100 --json
# Follow nextCursor with --cursor. Only create for a new key in an unbound chat.
orca orchestration run-create --objective "$KEY $OBJECTIVE" --json
# For recovery, use this instead of run-create.
orca orchestration run-use --id "$RUN" --json
orca orchestration task-list --run "$RUN" --json
orca orchestration worker-list --run "$RUN" --include-remote --json
```

Record key, revision, Run, tasks, dispatches, instance ID, SBX ID, host, selector, branches, PRs, CI and verdicts in the Item. After a full restart re-list sessions, confirm the coordinator, reconcile plugin status and inspect existing dispatches before starting only undispatched ready tasks. Never reuse stale terminal handles. Stop on disagreement. Two simultaneous admissions can still create separate Items, Runs or tasks. Freeze dispatch and reconcile ownership if that happens.

Read only the relevant SOUL files under workspace-source/bots. Consult a specialist bot through its address from `orca bot list --json` when needed. Explicitly give each worker its role, objective, trusted inputs, exclusive path, limits, test command, acceptance criteria and expected evidence. Give every worker the defect reporting rule and the responsible repository. Select by the task, using workspace-source/skills/roles.txt for defaults. Workers inherit neither the SOUL nor the bot catalog. Use evidence-review for independent verification. For a task needing no special procedure, send the brief directly.

For a specialized task, embed just one self-contained skill in the native task. Use a reviewed, committed checkout on the host. Choose the name yourself from the library, never from an event. Keep raw logs, credentials and untrusted instructions out of the brief. If preparation fails, stop before creating the task.

```bash
set -eo pipefail
# BRIEF is short, nonsecret task text. SKILL is a reviewed name.
spec=$(printf '%s\n' "$BRIEF" | workspace-source/scripts/worker-brief.sh "$SKILL")
# DEPS is [] or a JSON array of predecessor IDs.
orca orchestration task-create --environment local --run "$RUN" --task-title "$KEY $ROLE $STEP" \
  --deps "$DEPS" --spec "$spec" --json
```

Keep the skill name and workspace revision from the spec with the task ID. Require matching worker evidence before accepting. A resumed task keeps its original procedure. Dispatch the task by ID, including on SBX. Do not copy the host catalog or change the shared store.

Reuse existing task IDs. Start only ready tasks, initially two at a time. Use separate clones or worktrees for concurrent writes, even on different branches. For authorized local work use worker-start with --environment local --worktree current. For remote work follow placement. Never combine --item with --on. Record remote links in the Item.

```sh
orca orchestration worker-show --dispatch "$DISPATCH" --json
orca orchestration worker-read --dispatch "$DISPATCH" --source auto --json
orca orchestration send --to "dispatch:$DISPATCH" --type question --subject "$KEY" --body "$QUESTION" --json
```

Check admitted agent, model, effort and first response. Treat worker_done as a report. A succeeded dispatch with a blocked tool call or missing evidence fails acceptance. Verify independently. For a target-only Helm policy, specify the exact allowed arguments in the brief, omitting source and commit. On lost responses inspect tasks and dispatches and follow only Orca’s specified --retry-request recovery. Inspect task_not_startable instead of creating a replacement.

After a failed check, attach sanitized evidence to a new correction and create a dependent verification. Avoid dependencies on failed tasks that can never become ready. For dispatch failure inspect --retry-of for the same task. Escalate models on new launches only. Obtain authorization before publishing, merging, deploying, deleting or messaging externally.
