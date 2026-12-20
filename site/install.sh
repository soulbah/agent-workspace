#!/bin/sh
set -eu
version='@VERSION@'
base="https://github.com/soulbah/agent-workspace/releases/download/$version"
case "$(uname -s)" in
  Darwin) os=darwin ;;
  Linux) os=linux ;;
  *) echo "Use a Linux or macOS shell." >&2; exit 1 ;;
esac
case "$(uname -m)" in
  x86_64|amd64) arch=amd64 ;;
  arm64|aarch64) arch=arm64 ;;
  *) echo "Unsupported CPU." >&2; exit 1 ;;
esac
file="agent-workspace-$os-$arch"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -fsSL --proto '=https' "$base/$file" -o "$tmp/$file"
curl -fsSL --proto '=https' https://soulbah.github.io/agent-workspace/SHA256SUMS -o "$tmp/checksums"
(
  cd "$tmp"
  awk -v file="$file" '$2 == file { print $1 "  " file }' checksums > selected
  if command -v shasum >/dev/null; then
    shasum -a 256 -c selected
  else
    sha256sum -c selected
  fi
)
chmod 700 "$tmp/$file"
"$tmp/$file" "${1:-agent-workspace}"
