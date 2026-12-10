# Edit A User Copy

The safe way to change a setting for your own containers is a file under `~/.config/containers`. It needs no `sudo`, it survives package updates, and it changes nothing for other users. This part writes two small drop-in files, one for `registries.conf` and one for `containers.conf`, and checks each change with `podman info`.

## A drop-in file for registries.conf

`registries.conf` uses TOML, a format of `key = value` lines and tables in square brackets. Two settings are common in a user file:

- `unqualified-search-registries`, the list of registries Podman tries, in order, when you use a short image name such as `hello`;
- a `[[registry]]` table, which holds settings for one registry. Its `location` key names the registry, and `blocked = true` stops every pull from it.

This example searches only `quay.io` and blocks `docker.io`. On Fedora, the search list comes from the system drop-in file `00-vendor.conf`, which Podman reads after every main file. Your settings must therefore go in a drop-in file whose name sorts after it. A name that starts with `50-` does. First create the folder:

```sh
mkdir -p ~/.config/containers/registries.conf.d
```

Save this as `~/.config/containers/registries.conf.d/50-probe.conf`:

```toml
unqualified-search-registries = ["quay.io"]

[[registry]]
location = "docker.io"
blocked = true
```

Your file changes only the keys it sets. Every other system setting, such as the short-name aliases, still applies to your user. If you had written the same lines into `~/.config/containers/registries.conf` instead, the search list would not change on Fedora, because `00-vendor.conf` sets the list again after the main file.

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

## A drop-in file for containers.conf

`containers.conf` has tables for different parts of Podman. The `[engine]` table holds settings for the Podman engine itself. Its key `events_logger` decides where Podman writes events, the records of what happened to containers and images: `journald` (the system journal), `file` or `none`.

`containers.conf` follows the same order: the main file first, then the drop-in files, sorted by name. Write a drop-in file that sets only this one key. First create the folder:

```sh
mkdir -p ~/.config/containers/containers.conf.d
```

Save this as `~/.config/containers/containers.conf.d/50-probe.conf`:

```toml
[engine]
events_logger = "file"
```

Then check the result:

```sh
podman info --format '{{.Host.EventLogger}}'
```

The command prints `file`. You set only one key, and every other key keeps the value from the system files.

To undo a change, delete your drop-in file. Podman then uses the system settings again.

You now know how to change Podman settings for your own user, and how to check every change with `podman info`.

## Common pitfalls

> [!WARNING]
> - A typo in a TOML file stops every `podman` command with a parse error that names the file. Read the error, fix the line, and run the command again.
> - A key in a user `registries.conf` or `containers.conf` loses against the same key in a system drop-in file. Use a drop-in file of your own, with a name that sorts after the system one.
> - A drop-in file must end in `.conf`. A file named `50-probe.toml` or `50-probe.conf.bak` is never read.
> - A drop-in file with the same name as a system one, such as `00-vendor.conf`, hides the system file completely. Pick a name of your own.
> - Settings in `[engine]` must sit under the `[engine]` line. A key above every table, or under the wrong table, has no effect.
