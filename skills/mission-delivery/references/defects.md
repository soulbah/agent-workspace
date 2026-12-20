# Defect tracking

1. Reproduce the failure safely. Distinguish an actual defect from an expected rejection or an intentionally failing test. Record expected and observed behavior, impact, affected revision and a minimal sanitized reproduction.
2. Identify the owning repository. Search open and closed GitHub issues before filing one per distinct defect. Reuse or reopen a matching issue when appropriate. Keep its URL in the Item, worker brief and PR. For cross-project failures, link related issues and agree on the integration check.
3. Assign one reporter per defect. Workers without GitHub access send evidence to their coordinator for filing. Never give the sandbox host credentials. For security-sensitive material use an authorized private reporting channel. Keep secrets, private paths, raw logs and real infrastructure details out of publications.
4. Fix the cause on an isolated branch in the responsible repository. Add a regression check. Repeat the original reproduction and relevant integration tests. If blocked, record the blocker, owner and next step on the issue and keep it open.
5. Link the PR to the issue. Verify the actual head SHA, diff, test results, required checks and independent reviews. Record validation on the PR when green. Respect branch protections and separate merge authority. Recheck after changes. Close only once the fix is delivered and verified.
