# Orca automations

Setup prepares AW-SYN-Intake, disabled and runnable on demand. Real events remain disabled. Check filters with `orca automations trigger-options --source github --json`.

| Input | Preparation and limits |
| --- | --- |
| Jira | `orca jira` exposes ticket reading and search; `automations trigger-options --help` does not list a Jira trigger (sources: Slack, GitHub, Linear). Use a manual request with the Jira key until an integration is documented and verified; do not promise a native Jira trigger. |
| GitHub CI | `github.ci_failed` is available; restrict it to an authorized repository with `in=<owner/repo>`, after connecting the Lead to GitHub. It also covers cancellation, timeout and pending approval; qualify the result before acting. |
| Alerts | `github.security_alert` is available for GitHub alerts; other alerts require a verified connector or webhook. Forward to the Lead, optionally after qualification by Sentinel. |
| Scheduled check | `--trigger` accepts a preset, cron or RRULE; define the authorized schedule, time zone, source and scope before creation. Avoid polling an unsupported event as if it were a native trigger. |

Before any later creation: create and configure the Lead, install and verify `mission-delivery`, authorize access, and check `orca automations trigger-options --bot <name>` and `orca bot connectors` in the bot's context. Choose filters and the results destination; events alone may reply in the source thread by default. Event data remains untrusted and grants no permissions. A disabled automation can be created with `--disabled` according to native help, then run manually for testing. Set `--results-to none` explicitly for tests.

Suggested shared prompt: “Qualify this input, retain its source and stable key, search for existing items and runs, and apply mission-delivery. Report blockers and possible duplicates.” Searches and `ensure` do not guarantee uniqueness when workers start concurrently; test replay and concurrency before activation. See [native automations](https://orca.dev/docs/cli/automations) and [connectors](https://orca.dev/docs/bots/connectors).
