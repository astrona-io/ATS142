#!/usr/bin/env bash
# Playground: a fresh Fedora 45 VM without Podman. student has a systemd
# user session (linger) and quay.io/podman/hello:latest in the rootless store,
# so the first container starts without a download.
set -euo pipefail
lab="ats-142-playground-010-02"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
require_selinux_enforcing
freeze_package_repositories
install_packages skopeo
enable_linger
preload_image "$IMAGE_HELLO"
if command -v podman >/dev/null; then
  printf 'Podman must not be installed in this playground\n' >&2
  exit 1
fi
