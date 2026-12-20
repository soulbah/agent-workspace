# Route CI results to Orca

[Setup](../../docs/setup.md) creates a paused intake check. It runs on demand and posts no external reply. Choose one native wait per request to follow a real PR.

## Verify the receiving chat

Connect GitHub through Orca Cloud and restrict the GitHub App to the authorized repository. Inspect the bot’s eligible events and select the existing chat that owns the request.

```sh
orca automations trigger-options --bot 'Platform Lead' --source github --json
orca bot chats --bot 'Platform Lead' --all --json
```

In that bot’s chat, run `orca bot connectors --json`. If the bot needs to read GitHub directly, verify `gh auth status` and `gh pr view "$PR" --json headRefOid` there. Event delivery and CLI authentication are separate. An authorization failure leaves the check unresolved.

## Watch a pull request

Set `PR` to the PR URL and `CHAT` to the owner chat ID. Confirm the active agent and effort before scheduling.

```sh
orca automations watch-pr "$PR" --bot 'Platform Lead' --runs-in "chat:$CHAT" --results-to none --for 45m
```

The first matching event or deadline consumes the wait. Read the current head and check conclusions before scheduling another wait. Distinguish cancellation, timeout and pending approval from a failed assertion. Require passing checks on the corrected SHA.

For CI alone, filter `github.ci_finished` by `in=OWNER/REPO subject=OWNER/REPO#NUMBER`. For one Actions run use `github.workflow_finished run=RUN_URL`. Check [available filters](https://orca.dev/docs/cli/automations) for the receiving bot.

## Check once at a deadline

Without a connector, use an authorized CLI read at a deadline. Set `KEY` to the request key, `DEADLINE` to an absolute time with time zone and `TRUSTED_BRIEF` to instructions you control. Keep event text out of the prompt.

```sh
orca automations create --name "$KEY" --bot 'Platform Lead' \
  --runs-in "chat:$CHAT" --results-to none --once --by "$DEADLINE" \
  --prompt "$TRUSTED_BRIEF" --json
```

If a mutation times out, inspect `orca orchestration request-show --request "$REQUEST_ID" --json` on the original runtime before retrying. Follow the receipt’s replay instructions. A missing receipt leaves execution uncertain.

[Event identity and replay](../events/README.md) · [Test with a disposable PR](../../tests/README.md#external-ci)
