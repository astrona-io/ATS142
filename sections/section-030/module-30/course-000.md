# Getting Help And Housekeeping

Nobody remembers every Podman command and option, and you do not need to. Podman carries its own help, and it keeps a record of what it does. This module shows how to find any command or option, which `podman system` commands look after Podman itself, and how to read past events.

## What you will learn

After this module, you can:

- find commands and options with `podman help`, `--help` and the man pages;
- choose the right kind of help for a question;
- name the main `podman system` commands and what each one does;
- read past events with `podman events`, filter them and find the event logger.

## How the module is laid out

You start with **Find Help**, which covers the help text and the man pages. **System Commands And Events** then tours `podman system` and `podman events`. A graded lab follows right after it.

## Before you start

You should know how to run a container with `podman run` and how `>` saves the output of a command to a file.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with Podman installed. You are logged in as `student`, a normal user who may use `sudo`. The image `docker.io/library/busybox:1.37.0` is already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
