#!/usr/bin/env bash
# Builds the local `kicad-mcp:local` Docker image (KiCad 9 + Freerouting + a third-party KiCad MCP server).
# Building only; this script does not run the server. Downloads go to tooling/build/ (git-ignored).
set -euo pipefail
cd "$(dirname "$0")"
B=build
MCP_REPO=https://github.com/greg3001/kicad-claude-mcp
MCP_COMMIT=19fc15022e55a4ef53cdad83745cdb9a586add0e
FR_URL=https://github.com/freerouting/freerouting/releases/download/v2.1.0/freerouting-2.1.0.jar
JRE_URL='https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.5%2B11/OpenJDK21U-jre_x64_linux_hotspot_21.0.5_11.tar.gz'
mkdir -p "$B"
[ -f "$B/freerouting.jar" ] || curl -fsSL -o "$B/freerouting.jar" "$FR_URL"
[ -f "$B/jre.tgz" ] || curl -fsSL -o "$B/jre.tgz" "$JRE_URL"
if [ ! -d "$B/src/.git" ]; then git clone "$MCP_REPO" "$B/src"; fi
git -C "$B/src" fetch -q origin "$MCP_COMMIT" 2>/dev/null || true
git -C "$B/src" checkout -q "$MCP_COMMIT"
if [ ! -d "$B/pydeps" ]; then
  uv pip install --python-platform x86_64-manylinux_2_28 --python-version 3.11 --target "$B/pydeps" \
    "mcp[cli]>=1.25,<2" "kicad-skip>=0.2.5" "httpx>=0.27" "pydantic>=2" "rapidfuzz>=3" "python-dotenv>=1.0"
fi
docker build -f Dockerfile -t kicad-mcp:local "$B"
