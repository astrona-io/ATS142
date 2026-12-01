# What Is Podman?

Podman is a free, open source tool that builds, runs and manages containers. Its name is short for "pod manager", because it can also group containers into pods. Podman runs on Linux, and on macOS and Windows it runs inside a small Linux virtual machine.

Two things make Podman different from many other container tools. First, it has no daemon: there is no background service that must run before you can start a container. Second, it is rootless by default: a normal user runs containers without administrator rights. This module explains what these two ideas mean and why they matter.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain what a container, an image and a registry are, and how they relate;
- explain how Podman starts a container without a daemon, and what Podman, conmon and the container runtime each do;
- explain what rootless means and why it limits the damage a broken container can do;
- explain how Podman runs on Linux, and how `podman machine` runs it on macOS and Windows.

## How the module is laid out

You start with **Containers And Images**, which explains what a container really is on a Linux machine and where its files come from. **No Daemon And No Root** then shows the programs that start a container and what changes when a normal user runs it. **Podman On Every System** closes the module with the ways Podman runs on Linux, macOS and Windows.

## Before you start

You need no container knowledge. It helps to know that Linux runs every program as a process with a process ID (PID), and that every process belongs to a user.
