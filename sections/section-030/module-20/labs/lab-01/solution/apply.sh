#!/usr/bin/env bash
# Reference solution: a user registries.conf.d drop-in that searches only
# quay.io and blocks docker.io, and a user containers.conf.d drop-in that
# logs events to a file. Fedora 45 sets the search list in the system drop-in
# /usr/share/containers/registries.conf.d/00-vendor.conf, which Podman reads
# after any registries.conf, so the user setting must be a drop-in whose name
# sorts after 00-vendor.conf.
set -euo pipefail
lab="ats-142-lab-030-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
write_student_file .config/containers/registries.conf.d/50-probe.conf <<'TOML'
unqualified-search-registries = ["quay.io"]

[[registry]]
location = "docker.io"
blocked = true
TOML
write_student_file .config/containers/containers.conf.d/50-probe.conf <<'TOML'
[engine]
events_logger = "file"
TOML
