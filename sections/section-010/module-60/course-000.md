# Podman On Every System

Containers need a Linux kernel, yet many people work on a Mac or a Windows laptop. Podman runs directly on Linux and inside a small Linux virtual machine on macOS and Windows. This module explains both cases and the graphical application that can manage them for you.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain why Podman runs directly on Linux and needs a virtual machine on macOS and Windows;
- describe what `podman machine init` and `podman machine start` do;
- read the `Client` and `Server` parts of `podman version` on a Mac or Windows computer;
- say what Podman Desktop is and how it relates to the `podman` command.

## How the module is laid out

The module has one part, **Linux, macOS And Windows**, which covers Linux first, then the virtual machine on macOS and Windows, and last Podman Desktop.

## Before you start

It helps to know that a container is a Linux process and that it always needs a Linux kernel.
