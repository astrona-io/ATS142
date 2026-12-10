#!/usr/bin/env bash
# Reference solution: install Podman and passt, give student a free
# subordinate ID range, then run hello-142 as student.
set -euo pipefail
lab="ats-142-lab-020-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
sudo DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=300 -y -qq install podman passt
sudo usermod --add-subuids 200000-265535 --add-subgids 200000-265535 "$LAB_USER"
as_student podman system migrate
as_student podman run --name hello-142 quay.io/podman/hello:latest
