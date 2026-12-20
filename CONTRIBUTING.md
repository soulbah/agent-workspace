# Contributing

Open an issue for each reproducible defect. Include the narrowest synthetic example, affected versions and the expected outcome. For security reports use [private disclosure](SECURITY.md).

## Submit a change

1. Configure a public Git identity and the no-reply address in your GitHub email settings. Check the author and committer before pushing.
2. Use a branch such as `fix/checkout-paths`. Follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) with a required lowercase scope for commits and the PR title, for example `fix(setup): preserve the selected sandbox profile`.
3. Link the issue with `Closes #123`. Explain the user-visible change, how you verified it and what remains untested. For runtime, installer or site changes add a new section at the top of [CHANGELOG.md](CHANGELOG.md) with a short heading and one to three user-facing bullets. Release notes take the first section.
4. Run the [offline checks](tests/README.md#offline). For installer changes run `go test ./...` and `go vet ./...`. Run `actionlint` and ShellCheck for workflow and shell changes. Review the complete diff, including staged files.
5. Wait for `verify` and required reviews. Squash using the reviewed title. GitHub removes the merged branch.

## Test boundaries

Use disposable inputs. Keep account settings, personal agent instructions, credentials and run receipts outside Git. Product role templates and skills belong in `bots/` and `skills/`. Document the affected role, how the worker discovers the skill and the evidence that supports the result.

The six hosted jobs exercise Git, the installer and portable fixtures. Live Orca, SBX and cluster checks require a separately authorized environment. Documentation checks run without provisioning infrastructure.
