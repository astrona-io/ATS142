#!/usr/bin/env bash
# Reference solution: a user registries.conf that searches only quay.io and
# blocks docker.io, and a user containers.conf that logs events to a file.
set -euo pipefail
lab="ats-142-lab-030-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
write_student_file .config/containers/registries.conf <<'TOML'
unqualified-search-registries = ["quay.io"]

[[registry]]
location = "docker.io"
blocked = true
TOML
write_student_file .config/containers/containers.conf <<'TOML'
[engine]
events_logger = "file"
TOML
