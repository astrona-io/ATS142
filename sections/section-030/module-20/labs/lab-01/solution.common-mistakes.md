---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Change Podman Settings For One User — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Editing the system file

Symptom: a check fails with "Root's search registries changed" or "Root's Podman blocks docker.io".

You edited a file in `/etc/containers` or added a file to `/etc/containers/registries.conf.d/`. Undo that change and put the settings in a drop-in file under `~/.config/containers/registries.conf.d/`.

## A user registries.conf alone

Symptom: `search-registries` fails with "student's Podman must search only quay.io", although `~/.config/containers/registries.conf` holds the right line.

Podman reads the drop-in files after the main file, and the Fedora drop-in file `/usr/share/containers/registries.conf.d/00-vendor.conf` sets the search list again. Move the settings to a drop-in file whose name sorts after it, such as `~/.config/containers/registries.conf.d/50-probe.conf`.

## A key in the wrong table

Symptom: `events-logger` fails with "student's Podman must write events to a file".

`events_logger` belongs under the `[engine]` line. A key above every table, or under another table, has no effect. Check the file with `cat ~/.config/containers/containers.conf.d/50-probe.conf`.

## A typo in the TOML file

Symptom: every `podman` command fails with an error that names your file.

Read the line number in the error, fix the quotes or brackets, and run `podman info` again.

## The wrong file name or folder

Symptom: a check fails with "No settings file in ~/.config/containers sets ...", or `podman info` still shows the old value.

A drop-in file must end in `.conf` and sit in `~/.config/containers/registries.conf.d/` or `~/.config/containers/containers.conf.d/`. A file with another ending, or in another folder, is never read.
