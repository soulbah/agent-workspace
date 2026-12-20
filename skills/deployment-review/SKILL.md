---
name: deployment-review
description: Review a proposed Helm deployment against its release and live state when assessing promotion or rollback readiness.
---

# Deployment review

Identify the authorized target, release, namespace, cluster, candidate chart revision and values, deployed revision and observation time. Resolve ambiguity before comparing; never infer a live target from a synthetic example. For a Douve policy permitting target-only calls, invoke `helm_diff` with exactly `{"target":"<approved-target>"}`. For the synthetic policy the exact arguments are `{"target":"synthetic"}`. Omit optional `source` and `commit` and all other fields. A denial, timeout, malformed response or missing diff is not a clean comparison; stop and report it, without bypassing the gateway.

For a release, require the expected `release_revision`, a boolean `changed` and one text result consistent with it. For changes, verify the actual removed or added lines and resource counts. Treat missing or contradictory evidence as inconclusive. Confirm inputs and baseline: a release-based comparison describes the last deployed Helm manifest versus rendered candidate, not live object drift. A configured file baseline is not a release. Independently compare authorized live resource observations against the deployed manifest; identify admission defaults, controllers and manual changes before calling a difference drift. Redact secrets and avoid reproducing sensitive values in evidence.

Evaluate changes to images, configuration, Service ports, probes, resource requests, permissions and persistent data. Promotion needs agreed health and compatibility criteria, successful relevant checks and a known recovery path; unchanged diff alone is insufficient. Rollback assessment must include previous revision availability, database or data compatibility and whether reverting restores service. State evidence, uncertainty and unmet criteria separately. Stop for wrong target, unknown baseline, missing health data or irreversible migration uncertainty; leave the decision to the authorized owner.
