# Configuration Files

Podman has no daemon with one central setting. Each `podman` command reads a few small text files when it starts, and those files decide which registries it searches, where it stores images and how it logs events. This module shows where those files live, which copy wins, and how to change a setting for your own user without touching the system.

## What you will learn

After this module, you can:

- name the four settings files of Podman and what each one decides;
- find the system and user copies of each file, and explain the order in which Podman reads main files and drop-in files;
- write a user drop-in file for `registries.conf` that sets the search registries and blocks a registry;
- write a user drop-in file for `containers.conf` and check every change with `podman info`.

## How the module is laid out

You start with **Where Podman Reads Its Settings**, which names the files, their places and the rules between them. **Edit A User Copy** then writes your own drop-in files for `registries.conf` and `containers.conf`. A graded lab follows right after it.

## Before you start

You should know how to create a folder, write a small text file and run `podman info`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with Podman installed. You are logged in as `student`, a normal user who may use `sudo`. `student` has no Podman settings files of its own yet. The images `quay.io/podman/hello:latest` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
