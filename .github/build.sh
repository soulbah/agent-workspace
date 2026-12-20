#!/usr/bin/env bash
set -euo pipefail
revision=$(git rev-parse HEAD)
mkdir dist
for os in linux darwin windows; do
  for arch in amd64 arm64; do
    file="agent-workspace-$os-$arch"
    if [[ "$os" == windows ]]; then file+=.exe; fi
    CGO_ENABLED=0 GOOS="$os" GOARCH="$arch" go build -trimpath -buildvcs=false \
      -ldflags="-s -w -X main.revision=$revision" -o "dist/$file" ./cmd/agent-workspace
  done
done
cat LICENSE LICENSES/Go.txt > dist/LICENSES.txt
cd dist
shasum -a 256 LICENSES.txt agent-workspace-* > SHA256SUMS
shasum -a 256 -c SHA256SUMS
