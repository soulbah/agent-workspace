# Agent Workspace

Ask any specialist directly for work in its scope. Each bot can supervise its own local or isolated workers. Use **Platform Lead** for coordination across roles. Orca tracks the work and runs independent tasks in parallel. For isolated work, sbx-orca connects Docker Sandboxes to Orca. The coordinating bot verifies results and [tracks each defect through GitHub](skills/mission-delivery/references/defects.md).

[Setup](docs/setup.md) · [SBX profiles](sandbox/README.md) · [Events](orca/README.md) · [Security](docs/security.md) · [Evidence and limitations](docs/acceptance.md)

## Try it

After setup, send the [Workspace request](tests/fixtures/workspace.txt) with a fresh key and instance ID. Expect the worker to confirm the public commit and a clean checkout. Replay the same message to retrieve progress. For the multi-repository exercise, see [testing](tests/README.md).

Git holds [roles](bots/) and [skills](skills/). Orca owns Items, Runs and dispatches. The plugin owns SBX identity. No additional service is required. Load the [mission workflow](skills/mission-delivery/SKILL.md) and [model guidance](skills/mission-delivery/references/models.md) as needed.

## Operational skills

Every bot has mission-delivery and evidence-review. The [role map](skills/roles.txt) lists each specialty followed by its primary bot and any other bots that use it. Platform Lead delegates by task. A specialist can own its own Run. Load only the matching procedure and use the [native task brief](skills/mission-delivery/references/coordination.md) for remote work. Specialized profiles expose the eleven reviewed skills through the read-only SBX store. The base alone keeps sharing off.

[Operational cases](tests/fixtures/skills.json) · [Native MCP consumption](docs/security.md)

## Checks

```sh
python3 tests/smoke/scenario.py
python3 tests/fixtures/checkout/verify.py
python3 tests/smoke/repository.py
python3 tests/smoke/skills.py
bash tests/smoke/setup.sh
sandbox/tests/validate.sh
```

The Python checks run offline. The sandbox check verifies plans and contacts kit registries. MCP tests run separately.
