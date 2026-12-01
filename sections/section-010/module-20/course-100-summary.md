# Summary

Podman is a normal package on Linux. On Fedora, `sudo dnf install -y podman` installs it together with the programs it relies on: conmon, the `crun` runtime, `netavark` and `aardvark-dns` for container networks, `passt` (the `pasta` program) for rootless networking, and the shared configuration in `containers-common`. Installing is the only step that needs `sudo`.

After the install, `podman --version` and `rpm -q podman` show the version. A rootless setup needs a range of extra user IDs for each user in `/etc/subuid` and `/etc/subgid`, which Fedora adds automatically. `podman info --format '{{.Host.Security.Rootless}}'` prints `true` when Podman runs as your own user. SELinux stays in enforcing mode; Podman labels container files for it.

The first container proves the setup: `podman run --name hello quay.io/podman/hello:latest` prints a greeting and exits with code 0. The stopped container stays in `podman ps -a` until you remove it, and it lives in your own store, so `sudo podman ps -a` does not list it.

Other Linux distributions install Podman with their own package manager. On macOS and Windows, an installer, Homebrew or `winget` installs the `podman` client, and `podman machine init` and `podman machine start` create and boot the Linux virtual machine where containers run.

Key facts to remember:

- `sudo dnf install -y podman` on Fedora; then never `sudo` to run containers.
- `/etc/subuid` and `/etc/subgid` hold the user ID ranges of rootless containers.
- `podman ps -a` lists stopped containers too.
- macOS and Windows: `podman machine init` once, `podman machine start` after each restart.

<!-- astrona:playground:destroy -->
