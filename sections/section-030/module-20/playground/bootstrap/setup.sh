#!/usr/bin/env bash
# Playground: Fedora 45 with the pinned Podman, a systemd user session for
# student and the hello and busybox images in the rootless store. student has
# no Podman settings files of its own yet.
set -euo pipefail
lab="ats-142-playground-030-02"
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
