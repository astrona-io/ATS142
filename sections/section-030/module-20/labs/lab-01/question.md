# Change Podman Settings For One User

You start as `student` on a Fedora 45 machine with Podman installed. The `probe` team wants different Podman settings for `student` only. Other users and root must keep the system settings.

1. `student`'s Podman searches only `quay.io` for short image names.
2. `student`'s Podman blocks the registry `docker.io`, so every pull from it fails.
3. `student`'s Podman writes its events to a file instead of the system journal.
4. Make each change in `student`'s own settings files under `~/.config/containers`.

Do not edit any file in `/etc/containers` or `/usr/share/containers`, and do not set `CONTAINERS_CONF` or `CONTAINERS_REGISTRIES_CONF`.
