---
name: agent-evaluation
description: Test whether a skill, bot instruction or dispatch change improves agent decisions and survives delegation or replay.
---

Define the decision that should change, its observable evidence and a forbidden side effect. Capture the source revision, role, harness, model, effort, permissions and execution location. Keep fixtures synthetic and separate expected answers from worker inputs.

Use fresh sessions for a baseline and a candidate with identical inputs and permissions. Include a positive case, a nearby request that should skip the skill, and a failure such as missing evidence or conflicting instructions in a log. Change one variable. If outcomes vary, repeat before attributing improvement.

Verify each boundary separately. A file on the host, a catalog entry at launch, instructions embedded in a task and correct execution are different observations. For a remote worker, check the guest identity, selected skill revision and a decision that depends on its content. A successful dispatch alone proves none of these. For replay, compare task IDs and dispatch counts before and after resubmission.

Grade the actual result against each criterion. Record wrong decisions, unnecessary context, blocked tools and unsafe actions. Reject permission expansion, duplicate execution or leakage even when the answer is correct. Keep the smallest change that passes. Report untested combinations and how to restore the previous revision.
