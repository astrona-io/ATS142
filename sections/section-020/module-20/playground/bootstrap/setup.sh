#!/usr/bin/env bash
# Playground: Ubuntu 24.04 LTS without Podman. student has a systemd user
# session (linger). Background package jobs are stopped, so the learner's
# apt-get never waits for a lock.
set -euo pipefail
lab="ats-142-playground-020-02"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
sudo cloud-init status --wait >/dev/null 2>&1 || true
sudo systemctl disable --now unattended-upgrades.service apt-daily.timer apt-daily-upgrade.timer >/dev/null 2>&1 || true
ensure_lab_user
enable_linger
for attempt in 1 2 3; do
  if sudo apt-get -o DPkg::Lock::Timeout=300 -qq update; then
    break
  fi
  sleep 10
done
if command -v podman >/dev/null; then
  printf 'Podman must not be installed in this playground\n' >&2
  exit 1
fi
