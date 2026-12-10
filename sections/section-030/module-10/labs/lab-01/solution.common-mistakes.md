---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Record The Podman Version, Store And Registries — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Using sudo

Symptom: `storage-path` fails although `graphroot.txt` holds a path.

`sudo podman info` reports `/var/lib/containers/storage`, root's store. Run the command again as yourself, without `sudo`.

## Saving the whole report

Symptom: a check fails and the file holds many lines.

`podman info > file` saves the whole YAML report. Add the `--format` template, so the file holds only the value.

## Registries on one line or in another order

Symptom: `search-registries` fails.

`{{.Registries.search}}` prints the list in brackets on one line. Use the `range` template, which prints one registry per line. Do not sort the lines: the order is the order Podman uses.

## The wrong folder or file name

Symptom: a check fails with "Missing file ~/look-142/...".

The files must be in `~/look-142`, which is `/home/student/look-142`, with the exact names `graphroot.txt`, `registries.txt` and `version.txt`.

## A wrong version string

Symptom: `client-version` fails.

`podman --version` prints `podman version 6.1.3`. The task asks for the number only, which `podman version --format '{{.Client.Version}}'` prints.
