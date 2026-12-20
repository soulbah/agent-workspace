---
name: slo-evaluation
description: Evaluate service SLI performance, error budget consumption, and fast or slow burn against a defined SLO.
---

# SLO evaluation

Identify the objective, compliance period, eligible event population, good-event definition, exclusions, and measurement source. For request-based availability, calculate SLI as good eligible requests divided by all eligible requests; latency objectives require the fraction meeting the threshold, not an average or percentile substituted for that fraction. Align numerator, denominator, labels, and windows, and count retries according to the agreed user-facing definition.

For target S and N eligible requests, the allowed error fraction is 1 − S and the budget is N × (1 − S) bad requests. Remaining budget is allowed minus observed bad requests; it can be negative. Distinguish observed consumption from projections and state traffic assumptions. A time-based SLO requires time-weighted accounting instead of request counts.

For a 100% objective, any bad event breaches the target and normalized burn is undefined. Otherwise burn rate is observed bad-event fraction divided by 1 − S. Evaluate short and long windows together: a fast-burn alert may require both a short window and a longer confirmation window above the chosen threshold; a slow-burn alert uses longer windows and a lower threshold. Under uniform traffic or time weighting, derive thresholds from the fraction of total period budget at risk: burn = budget fraction × period duration / alert window duration. State chosen thresholds and windows.

Example: 99.9% target, 1% bad requests gives burn 10; at constant rate this consumes a 30-day budget in 3 days. Validate counts and coverage. With zero eligible traffic, SLI and burn are undefined, not 100% success or zero burn. Stop and flag missing data, undefined objectives, or unreliable instrumentation before issuing a compliance verdict.
