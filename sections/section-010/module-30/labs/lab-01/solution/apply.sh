#!/usr/bin/env bash
# Reference solution: save three values of podman info and podman version.
set -euo pipefail
lab="ats-142-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student mkdir -p /home/student/look-142
as_student podman info --format '{{.Store.GraphRoot}}' | write_student_file look-142/graphroot.txt
as_student podman info --format '{{range index .Registries "search"}}{{.}}{{"\n"}}{{end}}' | write_student_file look-142/registries.txt
as_student podman version --format '{{.Client.Version}}' | write_student_file look-142/version.txt
