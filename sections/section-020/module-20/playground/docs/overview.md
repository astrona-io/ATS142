---
learning_objectives:
- Install Podman on Ubuntu and check rootless networking and subordinate IDs
---
# Playground Guide: Install On Ubuntu

You work in a shell on an Ubuntu 24.04 LTS virtual machine, logged in as `student`. This user may run `sudo`. Keep this shell open while you work through the pages of the module.

## Starting state

Podman is not installed, and the package lists are up to date.

```sh
podman --version
grep '^student:' /etc/subuid /etc/subgid
```

The first command fails with `command not found`. The second shows the subordinate ID ranges of `student`.

## Suggested exercises

Install Podman and look at what came with it:

```sh
sudo apt-get install -y podman
podman --version
dpkg -s passt | grep '^Status'
command -v pasta
```

Check the user namespace mapping:

```sh
podman unshare cat /proc/self/uid_map
```

Run your first container and keep it:

```sh
podman run --name hello quay.io/podman/hello:latest
podman ps -a
```

Try the `pasta` network helper for one container:

```sh
podman run --rm --network pasta quay.io/podman/hello:latest
```

Remove the container when you are done:

```sh
podman rm hello
```

## Common pitfalls

> [!WARNING]
> - Use `sudo` only for `apt-get` and `usermod`. A container started with `sudo podman` lands in root's store.
> - After you change `/etc/subuid` or `/etc/subgid`, run `podman system migrate`.
