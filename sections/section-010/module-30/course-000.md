# No Daemon And No Root

Many container tools need a background service that runs as root. Podman needs neither. These two design choices decide how Podman starts a container, who owns it and what an attacker can do if a container is broken into. This module explains both.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain what a daemon is and why a root daemon is a risk;
- describe how `podman`, the container runtime and conmon start and watch a container;
- explain the fork and exec model and why it lets systemd manage containers;
- explain what rootless means and how a user namespace maps root inside a container to a normal user;
- say where rootless and rootful Podman keep their containers and images.

## How the module is laid out

You start with **No Daemon**, which follows `podman run` from the command to the running container. **No Root** then explains whose rights the container runs with and where each user's containers live.

## Before you start

It helps to know that a container is an isolated Linux process started from an image, and that Linux runs every process as some user.
