---
name: kubernetes-diagnosis
description: Isolate Kubernetes workload, networking, scheduling or readiness faults when investigating a failing service or pod.
---

# Kubernetes diagnosis

Establish the affected cluster, namespace, workload, time window and intended behavior from authorized evidence. Record resource versions and timestamps; avoid collecting secret values. Use read-only observations and distinguish missing evidence from a negative finding.

For a pending pod, inspect scheduling events, requested resources versus allocatable capacity, node selectors, taints and tolerations, affinity, topology constraints and PVC binding. A `FailedScheduling` message is evidence of a constraint, not proof that adding capacity alone fixes it. For running but unhealthy containers, correlate restart counts, previous termination reason, exit code and time-bounded logs with resource limits and probe failures. Separate an OOM kill from an application exit.

For readiness failures compare probe path, port, scheme, timing and application listening address with actual container behavior. A healthy process can still be absent from Service endpoints. Check Service selectors and EndpointSlice readiness, target ports, DNS resolution and network policies along the request path; distinguish DNS failure from connection refusal and timeout. Compare an affected pod with a healthy peer when available, without assuming identical configuration.

Report the strongest supported cause, competing hypotheses, exact observations and a minimally scoped read-only check that would discriminate them. Do not prescribe rollout, rollback or promotion decisions. Stop if cluster identity or access is uncertain, evidence requires sensitive data, or diagnosis would require mutation; request authorized evidence or escalation instead.
