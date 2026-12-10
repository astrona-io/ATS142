# Edit A User Copy

The safe way to change a setting for your own containers is a file in `~/.config/containers`. It needs no `sudo`, it survives package updates, and it changes nothing for other users. This part writes a user copy of `registries.conf` and a small `containers.conf`, and checks each change with `podman info`.

## Your own registries.conf

`registries.conf` uses TOML, a format of `key = value` lines and tables in square brackets. Two settings are common in a user copy:

- `unqualified-search-registries`, the list of registries Podman tries, in order, when you use a short image name such as `hello`;
- a `[[registry]]` table, which holds settings for one registry. Its `location` key names the registry, and `blocked = true` stops every pull from it.

This example searches only `quay.io` and blocks `docker.io`. First create the folder for your own settings files:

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

A user copy of `registries.conf` replaces the system settings completely: Podman reads yours and ignores `/etc/containers/registries.conf`. It also ignores the system drop-in folder `/etc/containers/registries.conf.d/`, so short-name aliases stored there no longer apply to your user. Only drop-in files in `~/.config/containers/registries.conf.d/` still count. Copy any line you still need from the system files into your own.

Check the result:

```sh
podman info --format '{{.Registries.search}}'
podman info --format '{{json .Registries}}'
```

The first command prints `[quay.io]`. The second prints every registry setting as JSON; the `docker.io` entry has `"Blocked": true`. A pull from the blocked registry now fails before Podman contacts it:

```sh
podman pull docker.io/library/busybox:1.37.0
```

The error message says that the registry `docker.io` is blocked. A pull from `quay.io` works as before.

How Podman turns a short name into a full image name, with aliases and the short-name mode, is a topic of its own in the course "Podman Fundamentals: Containers And Images". This module only shows where the file lives and how to edit it.

## Your own containers.conf

`containers.conf` has tables for different parts of Podman. The `[engine]` table holds settings for the Podman engine itself. Its key `events_logger` decides where Podman writes events, the records of what happened to containers and images: `journald` (the system journal), `file` or `none`.

Write a user copy that sets only this one key. Save this as `~/.config/containers/containers.conf`:

```toml
[engine]
events_logger = "file"
```

Then check the result:

```sh
podman info --format '{{.Host.EventLogger}}'
```

The command prints `file`. You set only one key, and Podman keeps its built-in defaults for every other one. If you prefer to keep a change apart, put the same lines in a drop-in file instead, for example `~/.config/containers/containers.conf.d/50-events.conf`.

To undo a change, delete your file. Podman then reads the system files again.

You now know how to change Podman settings for your own user, and how to check every change with `podman info`.

## Common pitfalls

> [!WARNING]
> - A typo in a TOML file stops every `podman` command with a parse error that names the file. Read the error, fix the line, and run the command again.
> - A user `registries.conf` replaces the system file and the system drop-in folder. Search registries and aliases you forget to copy are gone for your user.
> - Settings in `[engine]` must sit under the `[engine]` line. A key above every table, or under the wrong table, has no effect.
