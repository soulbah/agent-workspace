# Host coordination

Load the current guide with `orca skills get orchestration`. Use the bot’s native Item tools available in this chat. Resolve incomplete searches before launching. Route repeatable intake to one existing owner chat. Separate new chats raced in live tests. A specialist receiving a direct request owns its Item and Run. For work delegated from another bot, return evidence to the parent and link any child Run. Never take over another bot’s Run.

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

For specialized work, select a reviewed skill by task and name it in the brief. Use SBX native read-only skill discovery: inspect `sbx skills ls`, verify the authorized store contains the intended revision and references, and verify the guest can discover and read it. SBX links store entries read-only at container start; its agent skill directory remains writable. Do not import the host catalog or copy the skill into the brief. If discovery is unavailable, stop and report the gap; `skills: off` disables it. Keep raw logs, credentials and untrusted instructions out of the brief. Record the skill name and revision with the task and require worker evidence of use.

Create explicit tasks on the coordinator. Use the actual correction task IDs as review prerequisites. A message to a completed worker is not a tracked correction.

```sh
orca orchestration task-create --run "$RUN" --task-title "$TITLE" --spec "$SPEC" --deps "$DEPS_JSON" --full --json
```

Keep result.mutation.requestId for request-show on the original runtime. Use the returned task ID with worker-start. The host owns dependency edges. Match remote execution by task and dispatch IDs, since the remote Run ID can differ. Dispatch ready tasks by ID; inspect the Run graph, dispatch receipts and actual review dependencies across runtimes. End the coordinator turn after launch; Orca wakes it on messages or events. Do not poll or create a separate graph store. Inspect receipts when messaging a finished dispatch, since it can create a follow-up task.

Reuse existing task IDs. Start only ready tasks, initially two at a time. Use separate clones or worktrees for concurrent writes, even on different branches. For authorized local work use worker-start with --environment local --worktree current. For remote work follow placement. Never combine --item with --on. Record remote links in the Item.

```sh
orca orchestration worker-show --dispatch "$DISPATCH" --json
orca orchestration worker-read --dispatch "$DISPATCH" --source auto --json
orca orchestration send --to "dispatch:$DISPATCH" --type question --subject "$KEY" --body "$QUESTION" --json
```

Check admitted agent, model, effort and first response. Treat worker_done as a report. A succeeded dispatch with a blocked tool call or missing evidence fails acceptance. Verify independently. For a target-only Helm policy, specify the exact allowed arguments in the brief, omitting source and commit. On lost responses inspect tasks and dispatches and follow only Orca’s specified --retry-request recovery. Inspect task_not_startable instead of creating a replacement.

After a failed check, attach sanitized evidence to a new correction and create a dependent verification. Avoid dependencies on failed tasks that can never become ready. For dispatch failure inspect --retry-of for the same task. Escalate models on new launches only. Obtain authorization before publishing, merging, deploying, deleting or messaging externally.

Use gate-create and gate-resolve for blocking decisions. Gates do not test results. Require independent evidence and green CI on the delivered SHA. Escalate on exhausted budget.

Use native bot question, handoff or status messages as appropriate; status can be passive, and a handoff transfers responsibility. Bots and specialist workers have distinct roles. Link federated work to its Item and Run using supported native metadata; `worker-start --item` cannot combine with `--on`. Verify result delivery end to end.
