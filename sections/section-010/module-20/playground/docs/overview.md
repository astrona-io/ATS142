---
learning_objectives:
- Install Podman on Fedora and run a first rootless container
---
# Playground Guide: Install Podman

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. This user may run `sudo`. Keep this shell open while you work through the pages of the module.

## Starting state

Podman is not installed. SELinux is in enforcing mode. The image `quay.io/podman/hello:latest` is already in the container store of `student`, so the first container starts without a download. The machine installs packages only from the Fedora 45 release repository.

```sh
podman --version
getenforce
```

The first command fails with `command not found`. The second prints `Enforcing`.

## Suggested exercises

Install Podman, then check it:

```sh
sudo dnf install -y podman
podman --version
rpm -q podman
grep student /etc/subuid /etc/subgid
podman info --format '{{.Host.Security.Rootless}}'
```

Run your first container and keep it:

```sh
podman run --name hello quay.io/podman/hello:latest
podman ps -a
```

Compare your store with root's store:

```sh
sudo podman ps -a
podman images
```

Remove the container when you are done:

```sh
podman rm hello
```

## Common pitfalls

> [!WARNING]
> - Use `sudo` only for `dnf`. A container started with `sudo podman` lands in root's store.
> - `podman run --rm` removes the container when it stops, so `podman ps -a` no longer lists it.
