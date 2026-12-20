# Choose an execution profile

Use **Workspace** for a clean checkout at one commit. Use **Mission** for several repositories in one guest folder. Workers clone approved sources there. Neither mode mounts the host checkout.

The [base](environments/base.sbxenv.yaml) selects Codex, two CPUs, 4 GB of memory and no shared skills. The [sbx-orca plugin](https://github.com/soulbah/sbx-orca/releases/tag/v2026.1220.7) adds Orca Server and pairs the guest. Start with two workers per instance and one memory-intensive instance at a time. See [measurements](../docs/acceptance.md#native-evidence).

## Add a specialist profile

| Profile | Added tools | Use and limits |
| --- | --- | --- |
| platform-engineering | Task 3.50.0 | Taskfiles for verification. Helm and kubectl are not installed. |
| reliability | Task 3.50.0 | Reproducible diagnostics using Taskfiles. No observability tool or metrics access is preconfigured. |
| security | Trivy 0.70.0 | File and configuration scanning. The vulnerability database requires network access. |
| agent-engineering | Task 3.50.0, Vale 3.14.2 | Checks and documentation linting. Vale requires suitable configuration and styles. |

Task executes commands from the Taskfile: review it before use. OCI mixins are pinned by digest. Trivy requires network access to `mirror.gcr.io`, `ghcr.io` and `pkg-containers.githubusercontent.com` for its databases. Vale requires GitHub hosts for `vale sync`. Check effective policies. The kits do not add cluster credentials or MCP access.

1. Verify the [shared skills](../docs/setup.md#shared-skills). Each profile exposes the complete store read-only.
2. Run `pwd -P` at the repository root. In Docker Sandbox Workspaces, register the absolute path to `sandbox/environments/base.sbxenv.yaml` followed by the chosen layer, for example `sandbox/environments/reliability.sbxenv.yaml`.
3. [Review and authorize](../docs/setup.md#authorize-the-base-configuration) that exact ordered pair. Run `scripts/setup.sh reliability` for this example. Keep the approved files stable while instances depend on them.

## Run and resume

Follow [placement](../skills/mission-delivery/references/placement.md) to select the environment and workspace. A ready sandbox can still have zero workers. Check the dispatch receipt, skill provenance and results before starting another task.

Retain the instance during review and CI. Suspend it when work stops. On resume, match the instance ID, environment, selector and Git revision before continuing. If the registration is missing, preserve the files and stop. Delete only the verified instance after backup, acceptance and explicit authorization.

## Validate a profile

Run `sandbox/tests/validate.sh` from the repository root. The check compares eight [environment plans](https://docs.docker.com/sandboxes-cli/configuration/environment-files/) with host commands enabled and disabled and inspects three OCI kits. It contacts registries without creating or authorizing instances. For runtime coverage, see the [four Codex exercises](../docs/acceptance.md#native-evidence).
