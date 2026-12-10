---
title: Why it works
order: 20
summary: Why drop-in files under ~/.config/containers change only student's Podman, and how podman info shows the result.
---
# Change Podman Settings For One User — Why It Works

This page explains what each file of the solution does underneath.

## Which file Podman reads

Every `podman` command reads its settings when it starts. First it reads one main file: your own copy in `~/.config/containers` if it exists, otherwise the copy in `/etc/containers`, otherwise the one in `/usr/share/containers`. Then it collects the drop-in files from the `.d` folders in your home folder, in `/etc/containers` and in `/usr/share/containers`, sorts them by file name and reads them in that order. A key in a later file overrides the same key in an earlier one.

Root's Podman never reads your home folder. That is why your files change `student`'s Podman and leave root's Podman as it was.

## registries.conf

On Fedora, the system drop-in file `/usr/share/containers/registries.conf.d/00-vendor.conf` sets the search list. Because drop-in files come after the main file, a user `registries.conf` cannot override it. Your file `50-probe.conf` sorts after `00-vendor.conf`, so its list wins. `unqualified-search-registries` sets the list of registries Podman tries for a short image name. A `[[registry]]` table with `location = "docker.io"` and `blocked = true` makes the image library refuse every pull from that registry, before any network request.

## containers.conf

`containers.conf` follows the same order: the main file first, then every drop-in file, sorted by name. `events_logger` in the `[engine]` table chooses where Podman writes events. With `file`, Podman appends each event as a JSON line to a file in its runtime folder instead of sending it to the system journal. Every key you leave out keeps its default.

## podman info

`podman info` reports the values Podman uses after reading every file. The grader runs it as `student` and as root, so it sees both the change and that root kept its settings.
