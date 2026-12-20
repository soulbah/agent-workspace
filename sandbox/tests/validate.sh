#!/bin/sh
set -eu
root=$(CDPATH='' cd -- "$(dirname -- "$0")/../.." && pwd -P)
base="$root/sandbox/environments/base.sbxenv.yaml"
for profile in platform-engineering reliability security agent-engineering; do
  case "$profile" in security) kit=trivy-mixin ;; *) kit=task ;; esac
  for harness in codex claude; do
    set -- "$base" "$root/sandbox/environments/$profile.sbxenv.yaml"
    if [ "$harness" = claude ]; then set -- "$@" "$root/sandbox/environments/claude.sbxenv.yaml"; fi
    plan=$(sbx --no-input env plan --name sbxo-preview --skip-host-commands "$@")
    full_plan=$(sbx --no-input env plan --name sbxo-preview "$@")
    [ "$plan" = "$full_plan" ] || { printf 'Host commands detected: %s / %s\n' "$profile" "$harness" >&2; exit 1; }
    printf '%s\n' "$plan" | grep -q "agent: $harness"
    printf '%s\n' "$plan" | grep -q 'sandboxOptions.memory: 4g'
    printf '%s\n' "$plan" | grep -q 'sandboxOptions.cpus: 2'
    printf '%s\n' "$plan" | grep -q 'sandboxOptions.skills: readonly'
    printf '%s\n' "$plan" | grep -q "sbx/$kit:"
    if [ "$profile" = agent-engineering ]; then printf '%s\n' "$plan" | grep -q 'sbx/vale:'; fi
    if printf '%s\n' "$plan" | grep -Eiq 'workspace:|additionalWorkspaces|mounts:|host commands'; then
      printf 'Unexpected plan: %s / %s\n%s\n' "$profile" "$harness" "$plan" >&2
      exit 1
    fi
    printf 'OK %s / %s\n' "$profile" "$harness"
  done
done
sed -n 's/^  - \(sbx\/.*\)$/\1/p' "$root"/sandbox/environments/*.yaml | sort -u | while read -r ref; do
  printf '%s\n' "$ref" | grep -Eq '@sha256:[0-9a-f]{64}$'
  result=$(sbx --no-input kit inspect "$ref")
  printf '%s\n' "$result" | grep -q 'Kind: *mixin'
  printf 'OK kit %s\n' "$ref"
done
