#!/usr/bin/env bash
# Reference solution: install Podman, then run hello-142 as student.
set -euo pipefail
lab="ats-142-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
sudo dnf install -y -q podman
as_student podman run --name hello-142 quay.io/podman/hello:latest
