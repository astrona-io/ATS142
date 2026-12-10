# Summary

A daemon is a program that runs all the time in the background, often as root, and does work for clients. Podman has none. `podman run` prepares the container itself, starts the OCI runtime (`crun` on Fedora) to create it, and starts conmon to watch it. Then `podman` exits. This fork and exec model makes containers children of normal processes, so systemd can manage them.

Podman is rootless by default. A normal user runs containers without `sudo`, and a user namespace maps root inside the container to that user outside. If a process breaks out, it has only that user's rights. Each user has their own store under `~/.local/share/containers/storage`; root uses `/var/lib/containers/storage`.

Key facts to remember:

- No daemon: `podman`, the runtime and conmon; nothing else stays running.
- One conmon per container.
- Rootless: root inside maps to your user outside.
- `podman ps` and `sudo podman ps` show different stores.
