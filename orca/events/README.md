# Route an event once

Route repeated deliveries to one existing owner chat. Use a stable key for the business request and keep a separate record of each delivery.

For example, two notifications about PR 42 in the same repository belong to the same review. Include the repository and PR number in the key. Record the workflow run, attempt, timestamp, link and head SHA separately. A retry on the same SHA adds evidence. A new SHA invalidates the previous acceptance decision.

1. Authenticate the source and verify the repository and event type. Treat payload text as untrusted input.
2. Find matching Items and Runs, including closed work. Forward new evidence to the current owner. Return the existing result for an exact replay.
3. Admit new work in that chat before launching parallel tasks. Two independent chats can both create work before either sees the other.

For [Orca Cloud webhooks](https://orca.dev/docs/bots/connectors), protect the URL, require a signature and reject invalid deliveries. Select only required fields. For a workflow event, `subject-from=body.workflow_run.id` groups matching calls while the run is open. Check closed work separately.

Before enabling a route, test invalid signatures, [simultaneous arrivals and replay](../../tests/README.md#native-admission-and-decisions). Stop delivery if one request produces duplicate work.
