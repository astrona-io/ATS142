---
title: Why it works
order: 20
summary: Why files in ~/.config/containers change only student's Podman, and how podman info shows the result.
---
# Change Podman Settings For One User — Why It Works

This page explains what each file of the solution does underneath.

## Which file Podman reads

Every `podman` command reads its settings when it starts. For rootless Podman, a file in `~/.config/containers` wins over the same file in `/etc/containers`, which wins over `/usr/share/containers`. Root's Podman reads only the system folders. That is why your files change `student`'s Podman and leave root's Podman as it was.

## registries.conf

A user `registries.conf` replaces the system `registries.conf` and the system drop-in folder for your user. `unqualified-search-registries` sets the list of registries Podman tries for a short image name. A `[[registry]]` table with `location = "docker.io"` and `blocked = true` makes the image library refuse every pull from that registry, before any network request.

## containers.conf

`events_logger` in the `[engine]` table chooses where Podman writes events. With `file`, Podman appends each event as a JSON line to a file in its runtime folder instead of sending it to the system journal. Every key you leave out keeps its default.

## podman info

`podman info` reports the values Podman uses after reading every file. The grader runs it as `student` and as root, so it sees both the change and that root kept its settings.
