---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Change Podman Settings For One User — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Editing the system file

Symptom: a check fails with "Root's search registries changed" or "Root's Podman blocks docker.io".

You edited `/etc/containers/registries.conf` or added a file to `/etc/containers/registries.conf.d/`. Undo that change and put the settings in `~/.config/containers/registries.conf`.

## A key in the wrong table

Symptom: `events-logger` fails with "student's Podman must write events to a file".

`events_logger` belongs under the `[engine]` line. A key above every table, or under another table, has no effect. Check the file with `cat ~/.config/containers/containers.conf`.

## A typo in the TOML file

Symptom: every `podman` command fails with an error that names your file.

Read the line number in the error, fix the quotes or brackets, and run `podman info` again.

## The wrong file name or folder

Symptom: a check fails with "Missing file".

The files must be named exactly `registries.conf` and `containers.conf`, in `~/.config/containers`.
