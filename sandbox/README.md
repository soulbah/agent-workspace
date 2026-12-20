# Docker Sandboxes profiles

The generic test uses the base alone. For a specialized profile, register the canonical absolute paths of these files in this order:

1. `sandbox/environments/base.sbxenv.yaml`
2. `sandbox/environments/platform-engineering.sbxenv.yaml`

From the repository root, `pwd -P` gives the prefix to use. Do not mount this directory in the sandbox. This profile uses Codex; select Terra and high or xhigh effort when launching through Orca, subject to availability. For Claude, add `sandbox/environments/claude.sbxenv.yaml` last and select the model at dispatch. Configure authentication for each harness using native mechanisms.

Replace the second file to select a profile:

| Profile | Added tools | Use and limits |
| --- | --- | --- |
| platform-engineering | Task 3.50.0 | Taskfiles for verification; Helm and kubectl are not installed. |
| reliability | Task 3.50.0 | Reproducible diagnostics using Taskfiles; no observability tool or metrics access is preconfigured. |
| security | Trivy 0.70.0 | File and configuration scanning; the vulnerability database requires network access. |
| agent-engineering | Task 3.50.0, Vale 3.14.2 | Checks and documentation linting; Vale requires suitable configuration and styles. |

Task executes commands from the Taskfile: review it before use. OCI mixins are pinned by digest. Trivy requires network access to `mirror.gcr.io`, `ghcr.io` and `pkg-containers.githubusercontent.com` for its databases; Vale requires GitHub hosts for `vale sync`. Check effective policies. The kits do not add cluster credentials or MCP access.

The base retains Codex, 2 CPUs, 4 GB and `skills: off`. No `workspace`, `additionalWorkspaces` or `mounts` are declared. Start with two workers per instance and one heavy instance at a time. See the [measurements](../docs/acceptance.md). Mission mode: remote workspace, with repositories cloned by workers. Workspace mode: remote checkout of the selected commit, without uncommitted local changes. The plugin adds its Orca Server kit; review its final plan before approval.

## Remote review

The skill in `skills/evidence-review/SKILL.md` is distributed with the repository through Git, without a host mount or a copy from a local skills store. The file must be present in the commit or branch cloned by the worker. Give the worker its path explicitly and ask it to read the file; verify that it is available in the remote workspace. Automatic discovery by each harness has not been established. These profiles do not include Docker development skills.

## Validation and operation

From the repository root, run `sandbox/tests/validate.sh`. The script checks the eight native Codex/Claude plans, compares them with and without host commands, and inspects the three OCI references through SBX. It neither creates nor approves a sandbox. Plans do not resolve composition; inspecting a kit does not prove that it works with the workloads or the Orca kit. The operator must verify tool versions, effective access, the remote skill and worker launch end to end. The profiles have not yet been tested in an instance.

In the plugin panel, preview and authorize each ordered list for automatic launch. Any change to content, order or plan requires another review; retain older versions for existing instances. `ready` does not prove that a worker started. Follow the plugin contract for `ensure`, `environmentId`, `workspaceSelector` and `orca orchestration worker-start`; retrying can create a duplicate.

Keep secrets in native SBX mechanisms. Retain the instance during review and CI; suspend it after work stops. Delete only after backup, validation and closure, with the confirmations required by the plugin.

References: [SBX formats](https://docs.docker.com/sandboxes-cli/configuration/environment-files/), [Docker kits](https://docs.docker.com/sandboxes/kits/).
