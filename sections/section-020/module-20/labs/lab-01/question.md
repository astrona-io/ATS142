# Install Podman On Ubuntu For An Older Account

You start on an Ubuntu 24.04 LTS machine as `student`. Podman is not installed, and the `student` account was created without subordinate user and group ID ranges.

1. Install the `podman` package, so `student` can run `podman --version`.
2. Make sure the `passt` package is installed and the `pasta` program is on the `PATH`.
3. Give `student` a range of at least 65536 subordinate user IDs and 65536 subordinate group IDs that no other user has, so `podman unshare cat /proc/self/uid_map` as `student` prints two or more lines.
4. As `student`, without `sudo`, run a container named `hello-142` from the image `quay.io/podman/hello:latest`. It must finish with exit code 0 and stay in the container list.

Do not turn off the AppArmor user namespace restriction, and do not remove the container when it stops.
