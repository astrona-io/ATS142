---
title: Why it works
order: 20
summary: Which program does the work at each step, from dnf to crun, and why the container stays in student's store.
---
# Install Podman And Run A Rootless Container — Why It Works

This page explains what each step of the solution does underneath, and which program does the work.

## Installing with dnf

`dnf` is the package manager of Fedora. `sudo dnf install -y podman` downloads the `podman` package and every package it depends on from the configured repositories and installs them. In this lab, only the Fedora 45 release repository is turned on, so `dnf` installs Podman 6.1.3. The dependencies include `conmon` (the container monitor), `crun` (the runtime that asks the Linux kernel to create the container), `netavark` and `aardvark-dns` (container networks and name lookups), `passt` (the `pasta` program for rootless networking) and `containers-common` (the configuration files in `/etc/containers`).

Installing needs root because it writes to system folders such as `/usr/bin`. Running containers does not.

## Running as student

`podman run` as `student` uses the store in `/home/student/.local/share/containers/storage`. The image `quay.io/podman/hello:latest` was already there, so Podman did not download it. Podman then started `conmon`, and `conmon` started `crun`. `crun` created a user namespace that maps the user IDs inside the container to the range in `/etc/subuid` and `/etc/subgid`, set the SELinux label of the container, and started the program of the image.

There is no daemon: when the program ended, `conmon` wrote the exit code 0 into the container's state and exited too. The container stays in the store with the status `Exited (0)` until someone runs `podman rm`. That is why the task asks you not to use `--rm`.

## Two separate stores

Each user has their own container store. Root uses `/var/lib/containers/storage`, and `student` uses a folder in their home directory. `sudo podman ps -a` reads root's store, so it cannot list `hello-142`. A container started with `sudo podman run` would land in root's store instead, run with root rights, and fail the checks `rootless-hello` and `no-root-container`.
