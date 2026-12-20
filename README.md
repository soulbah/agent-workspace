# Agent Workspace

Ask any specialist directly for work in its scope. Each bot can supervise its own local or isolated workers. Use **Platform Lead** for coordination across roles. Orca tracks the work and runs independent tasks in parallel. For isolated work, sbx-orca connects Docker Sandboxes to Orca. The coordinating bot verifies results and [tracks each defect through GitHub](skills/mission-delivery/references/defects.md).

[Setup](docs/setup.md) · [SBX profiles](sandbox/README.md) · [Events](orca/README.md) · [Security](docs/security.md) · [Evidence and limitations](docs/acceptance.md)

## Try it

After setup, send the [Workspace request](tests/fixtures/workspace.txt) with a fresh key and instance ID. Expect the worker to confirm the public commit and a clean checkout. Replay the same message to retrieve progress. For the multi-repository exercise, see [testing](tests/README.md).

Git holds [roles](bots/) and [skills](skills/). Orca owns Items, Runs and dispatches. The plugin owns SBX identity. No additional service is required. Load the [mission workflow](skills/mission-delivery/SKILL.md) and [model guidance](skills/mission-delivery/references/models.md) as needed.

## Checks

```sh
python3 tests/smoke/scenario.py
sandbox/tests/validate.sh
```

The first check uses temporary repositories. The second verifies plans and contacts kit registries. MCP tests run separately.
