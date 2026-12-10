#!/usr/bin/env bash
# Reference solution: run probe-142, save its past events, the event logger
# and the podman events option that turns the stream off.
set -euo pipefail
lab="ats-142-lab-030-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman run --name probe-142 docker.io/library/busybox:1.37.0 echo ready
as_student podman events --stream=false --filter container=probe-142 | write_student_file events-142.txt
as_student podman info --format '{{.Host.EventLogger}}' | write_student_file logger-142.txt
printf '%s\n' '--stream' | write_student_file flag-142.txt
