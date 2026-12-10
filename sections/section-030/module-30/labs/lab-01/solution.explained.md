---
title: Why it works
order: 20
summary: How Podman records events, why --stream=false makes podman events stop, and where the event logger comes from.
---
# Read What Podman Did — Why It Works

This page explains what each step of the solution does underneath.

## Events are written by every podman command

Podman has no daemon, so there is no central process that watches containers. Instead, each `podman` command writes an event whenever it changes something. `podman run` writes `init` and `start` when the container starts, and `died` when its process ends. These records go to the event logger.

## The event logger

The event logger is set by the `events_logger` key in the `[engine]` table of `containers.conf`. On a system with systemd, the default is `journald`, so events become entries in the journal. `podman info` reports the value Podman uses after reading every settings file, so it is the right source for `~/logger-142.txt`.

## podman events and --stream

`podman events` reads events back from the event logger. With `--stream`, which is on by default, it keeps waiting for new events after it has printed the old ones. `--stream=false` prints the matching events that already exist and stops, so its output can go into a file. `--filter container=probe-142` keeps only the events of that container.

## --help

Every `podman` command prints its own options with `--help`. That text comes from the `podman` program you run, so it always matches its version.
