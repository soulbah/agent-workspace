---
name: incident-triage
description: Triage an active or recently mitigated service incident using evidence to assess impact, choose mitigation, and hand off decisions.
---

# Incident triage

Establish observation time and timezone, affected service and dependencies, incident owner, and current status. Group duplicate alerts by service, symptom, scope and time, preserving sources and first occurrence. Build a timeline from timestamped alerts, changes, symptoms, and mitigation attempts; distinguish event time from detection time and observed facts from hypotheses. Record evidence sources and gaps, including stale or conflicting signals. Do not infer causation from a coincident deployment alone.

Quantify impact using affected users or requests, error and latency changes, regions, and start and end bounds. Compare with a relevant baseline; distinguish confirmed impact from estimates and say when scope is unknown. If telemetry is missing, use available independent signals and state the blind spot rather than treating silence as recovery.

Choose a mitigation against the strongest plausible failure mode. Compare expected benefit, blast radius, reversibility, and a measurable rollback condition; record who decided, when, alternatives, and uncertainty. A rollback may restore service faster than a root-cause fix, but only when evidence and authorization support it. Avoid changing multiple variables at once when this would obscure validation.

Validate with independent customer-facing and dependency signals over a stated observation window; check for shifted failures and recurrence. Stop and escalate when authority, impact, or safe rollback is unclear, or mitigation worsens the signal. Handoff includes current impact, timeline, decisions, attempted changes and outcomes, open hypotheses, owner, next observation time, and explicit recovery criteria. Label unverified recovery and unresolved cause.
