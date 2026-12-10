---
learning_objectives:
- Find the Podman settings files and change settings for one user
---
# Playground Guide: Configuration Files

You work in a shell on a Fedora 45 virtual machine with Podman installed, logged in as `student`. Keep this shell open while you work through the pages of the module.

## Starting state

`student` has no Podman settings files of its own, so rootless Podman uses the system files.

```sh
command ls /usr/share/containers /etc/containers
podman info --format '{{.Registries.search}}'
podman info --format '{{.Host.EventLogger}}'
```

## Suggested exercises

Write your own `registries.conf`. First create the folder:

```sh
mkdir -p ~/.config/containers
```

Save this as `~/.config/containers/registries.conf`:

```toml
unqualified-search-registries = ["quay.io"]

[[registry]]
location = "docker.io"
blocked = true
```

Then check it:

```sh
podman info --format '{{.Registries.search}}'
podman pull docker.io/library/busybox:1.37.0
```

Write your own `containers.conf`. Save this as `~/.config/containers/containers.conf`:

```toml
[engine]
events_logger = "file"
```

Then compare it with root's settings:

```sh
podman info --format '{{.Host.EventLogger}}'
sudo podman info --format '{{.Host.EventLogger}}'
```

Undo both changes:

```sh
rm ~/.config/containers/registries.conf ~/.config/containers/containers.conf
podman info --format '{{.Registries.search}}'
```

## Common pitfalls

> [!WARNING]
> - Do not edit files in `/usr/share/containers`. A package update replaces them.
> - `sudo podman` ignores your files in `~/.config/containers`.
