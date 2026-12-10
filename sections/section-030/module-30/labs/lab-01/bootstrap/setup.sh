#!/usr/bin/env bash
# Lab: Fedora 45 with the pinned Podman, a systemd user session for
# student and the busybox image in the rootless store. No probe-142
# container and none of the answer files exist yet.
set -euo pipefail
lab="ats-142-lab-030-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
install_podman
enable_linger
preload_image "$IMAGE_BUSYBOX"
as_student podman rm -f --ignore probe-142 >/dev/null
as_student rm -f /home/student/events-142.txt /home/student/logger-142.txt /home/student/flag-142.txt
