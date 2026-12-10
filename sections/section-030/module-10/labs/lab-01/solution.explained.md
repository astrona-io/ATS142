---
title: Why it works
order: 20
summary: How --format templates pick single fields from the Podman reports, and where the values come from.
---
# Record The Podman Version, Store And Registries — Why It Works

This page explains where each value comes from and why the commands print exactly one value.

## Templates pick fields

`podman info` and `podman version` build a report in memory and print it as YAML or as a table. With `--format`, Podman fills a Go template instead. In a template, `{{.Store.GraphRoot}}` means "the field `GraphRoot` inside the field `Store`". The names are the field names of the report, so they are case-sensitive and differ slightly from the lowercase YAML keys.

`{{range index .Registries "search"}}...{{end}}` takes the entry `search` out of the `Registries` map and repeats the inner text once per registry. `{{"\n"}}` prints a new line after each one.

## Where the values come from

The graph root comes from the storage configuration. For a rootless user, the default is `~/.local/share/containers/storage`, so Podman writes only to folders that `student` owns. Root uses `/var/lib/containers/storage`. That is why the task says to work as `student`: `sudo podman info` would report root's store.

The search registries come from `unqualified-search-registries` in `registries.conf` or one of its drop-in files; on Fedora, the system drop-in file `/usr/share/containers/registries.conf.d/00-vendor.conf` sets it. Podman uses them, in order, when an image name has no registry.

The client version is the version of the `podman` program you run. On Linux there is no server part, because no daemon exists.

## How the check compares

The grader runs the same `podman` commands as `student` and compares the output with your files. Spaces and new lines at the start and end of a file do not matter, so `>` and copying by hand both work.
