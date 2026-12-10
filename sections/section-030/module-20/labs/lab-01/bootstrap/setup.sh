#!/usr/bin/env bash
# Lab: Fedora 45 with the pinned Podman and a systemd user session for
# student. student has no Podman settings files of its own yet, so its
# rootless Podman uses the system files in /usr/share/containers (and
# /etc/containers, which is empty on Fedora 45).
set -euo pipefail
lab="ats-142-lab-030-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
install_podman
enable_linger
preload_image "$IMAGE_HELLO" "$IMAGE_BUSYBOX"
as_student rm -rf /home/student/.config/containers/registries.conf /home/student/.config/containers/containers.conf \
  /home/student/.config/containers/registries.conf.d /home/student/.config/containers/containers.conf.d
