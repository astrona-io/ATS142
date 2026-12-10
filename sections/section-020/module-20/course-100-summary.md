# Summary

On Debian and Ubuntu, `sudo apt-get update` and `sudo apt-get install -y podman` install Podman from the main archive. The package depends on `conmon`, an OCI runtime and the shared settings, and `apt-get` also installs its recommended packages, such as `passt`, `slirp4netns` and `uidmap`. At the time of writing, Ubuntu 24.04 ships Podman 4.9.

`passt` provides the `pasta` program, which connects rootless containers to the host network in newer Podman versions. Check it with `dpkg -s passt` and `command -v pasta`, and install it on its own if Podman was installed without recommended packages.

Rootless containers need subordinate ID ranges in `/etc/subuid` and `/etc/subgid`. Add a free range with `sudo usermod --add-subuids` and `--add-subgids`, run `podman system migrate`, and check the mapping with `podman unshare cat /proc/self/uid_map`, which prints two lines.

Every other distribution installs Podman with its own package manager: `dnf`, `apt-get`, `zypper`, `pacman` or `apk`. A long-term support release keeps an older Podman version, so check the version with the package manager before you install.

Key facts to remember:

- `apt-get install podman` brings `passt` as a recommended package.
- `/etc/subuid` and `/etc/subgid`: a range of 65536 IDs per user, with no overlap.
- After changing the ranges: `podman system migrate`.

<!-- astrona:playground:destroy -->
