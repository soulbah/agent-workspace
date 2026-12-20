---
name: telemetry-analysis
description: Analyze service logs, traces, and Prometheus metrics to explain a reported symptom or investigate an anomalous signal.
---

# Telemetry analysis

Anchor the investigation to a symptom, time range, timezone, service, and relevant deployment or region. Compare against a similar baseline and preserve query expressions, time ranges, units, labels, and sampling assumptions. Check scrape freshness, ingestion delay, clock skew, and instrumentation changes before interpreting a gap as zero.

Use logs to identify error types and affected operations; account for sampling, retries, and duplicate events before counting users. Follow trace IDs across service boundaries to locate latency or errors, but check span coverage and sampling bias before generalizing. Correlation is evidence of association, not proof of cause. Avoid exposing sensitive log fields in findings.

For Prometheus counters, calculate per-series `rate(counter[5m])` before aggregation so individual resets are handled; then sum over matching dimensions. Check reset and scrape patterns, range length, and series churn. Do not apply counter rates to gauges. Align numerator and denominator populations and time windows for ratios; aggregate counts before dividing rather than averaging per-instance ratios. For classic latency histograms, aggregate bucket rates by `le` and desired dimensions before calculating quantiles; do not average per-instance percentiles.

Report observed magnitude, baseline, query and corroborating log or trace evidence, with plausible alternatives and uncertainty. Explicitly mark absent series, zero denominators, sparse samples, and partial coverage as unknown where appropriate. Stop causal claims when time alignment, instrumentation, or sample coverage cannot support them; request targeted evidence instead of inventing a value.
