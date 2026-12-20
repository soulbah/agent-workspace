# Agent Workspace

- Keep repository content in English. Preserve unrelated work and sibling projects.
- Use native Orca orchestration and sbx-orca provisioning. Demonstrate a missing capability before adding a service, dependency or workaround.
- Keep role boundaries in `bots/`, reusable procedures in `skills/` and assignments in `skills/roles.txt`. Load only the relevant guidance. Keep personal settings and development skills outside the product.
- Use disposable fixtures. Keep secrets, private paths and runtime records out of Git. Live infrastructure and publication require explicit authorization.

## Deliver a change

1. Track each defect in its owning repository. Reproduce it, fix the cause and retest without weakening checks.
2. Follow [CONTRIBUTING.md](CONTRIBUTING.md) for branch names, scoped commits and PRs. Run the [relevant checks](tests/README.md) and inspect the complete diff.
3. For orchestration changes, verify the actual outcome, guest identity and dispatch count on replay. A successful worker exit alone proves none of these.
4. Write concise, present-tense documentation. Show defaults and a reproducible result. Verify changed commands, links and rendering.
5. Link evidence to the issue. Verify CI on the exact revision and again after merge.
