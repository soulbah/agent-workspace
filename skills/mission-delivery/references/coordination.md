# Host coordination

Load the current guide with `orca skills get orchestration`. Use the bot’s native Item tools available in this chat. Resolve incomplete searches before launching. For repeatable inputs, choose one owner chat before admission. Target it with `--runs-in chat:<id>`. Other sources forward the same stable key via `send --to bot:<name> --chat <id> --type handoff` without creating tracking or workers. If the owner chat is unavailable, stop and reconcile. Never race fresh chats. A specialist receiving a direct request owns its Item and Run. For work delegated from another bot, return evidence to the parent and link any child Run. Never take over another bot’s Run.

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

For specialized work use the verified SBX read-only store. Check `sbx skills ls --json` against the approved catalog before launch. Before dispatch, resolve provenance on the host using [placement](placement.md#skill-provenance). Give each worker its skill name, verified revision and digest. Require discovery, relevant references and applied evidence in the task itself. Stop on mismatch. Never copy skills into prompts, import the host catalog or include credentials and raw logs. Base alone disables sharing.

Create explicit tasks on the coordinator. Use the actual correction task IDs as review prerequisites. A message to a completed worker is not a tracked correction.

```sh
orca orchestration task-create --run "$RUN" --task-title "$TITLE" --spec "$SPEC" --deps "$DEPS_JSON" --full --json
```

Keep result.mutation.requestId for request-show on the original runtime. Dispatch ready tasks by ID. Verify host dependency edges and remote task and dispatch IDs. Guest Run IDs can differ. End the coordinator turn after launch; Orca wakes it on messages or events. Do not poll or create a separate graph store. Inspect receipts when messaging a finished dispatch, since it can create a follow-up task.

Reuse existing task IDs. Start only ready tasks, initially two at a time. Use separate clones or worktrees for concurrent writes, even on different branches. For authorized local work use worker-start with --environment local --worktree current. Before local dispatch, resolve workspace-source in the bot home and verify the input. Pass the canonical absolute path. Never append workspace-source to the project root or pass a Mac path to a guest. For remote work follow placement. Never combine --item with --on. Record remote links in the Item.

```sh
orca orchestration worker-show --dispatch "$DISPATCH" --json
orca orchestration worker-read --dispatch "$DISPATCH" --source auto --json
orca orchestration send --to "dispatch:$DISPATCH" --type question --subject "$KEY" --body "$QUESTION" --json
```

Check admitted agent, model, effort and first response. Treat worker_done as a report. A succeeded dispatch with a blocked tool call or missing evidence fails acceptance. Verify independently. For a target-only Helm policy, specify the exact allowed arguments in the brief, omitting source and commit. On lost responses inspect tasks and dispatches and follow only Orca’s specified --retry-request recovery. An absent receipt does not prove non-execution. Inspect task_not_startable instead of creating a replacement.

After a failed check, attach sanitized evidence to a new correction and create a dependent verification. Avoid dependencies on failed tasks that can never become ready. For dispatch failure inspect --retry-of for the same task. Escalate models on new launches only. Obtain authorization before publishing, merging, deploying, deleting or messaging externally.

For a blocking decision use `gate-create --task "$TASK" --question "$QUESTION"` before dispatch. Leave it pending until the authorized decision. Record it with `gate-resolve --id "$GATE" --resolution "$ANSWER"`. Even “Deny” clears a gate. For a final refusal on an undispatched task, **first** use `task-update --id "$TASK" --status failed --result "$REASON"`, verify failure, then resolve and confirm it stays failed. Never launch on refusal or uncertainty. Check every decision, dependencies and readiness before starting. Gates do not test results. Require independent evidence and green CI on the delivered SHA. Escalate on exhausted budget.

Use native bot question, handoff or status messages as appropriate; status can be passive, and a handoff transfers responsibility. Bots and specialist workers have distinct roles. Link federated work to its Item and Run using supported native metadata; `worker-start --item` cannot combine with `--on`. Verify result delivery end to end.
