# Summary

On macOS, Podman has two parts: the `podman` command on your Mac and a Linux virtual machine that runs the containers. Install the command with the official `podman-installer-macos-arm64.pkg` from podman.io or the Podman release page. It installs to `/opt/podman`, and the project recommends it over Homebrew. Current releases support only Macs with Apple silicon.

`podman machine init --now` creates and starts the default machine, `podman-machine-default`, with 1 CPU, 2048 MiB of memory and a 10 GiB disk unless you set `--cpus`, `--memory` and `--disk-size`. `podman version` then shows a `Client` and a `Server` block, and `podman system connection list` shows how the client reaches the machine. `podman machine set --rootful` switches a stopped machine to rootful mode. On macOS, the default provider is libkrun; `applehv` is the other choice.

The installer's `podman-mac-helper` links `/var/run/docker.sock` to the machine, so Docker tools work; otherwise set `DOCKER_HOST` to the machine's socket. The machine shares `/Users`, `/private` and `/var/folders`, and published ports answer on `localhost`.

Key facts to remember:

- Update the machine with `podman machine os upgrade` after you update the command.
- Remove machines with `podman machine reset` before you delete `/opt/podman`.
