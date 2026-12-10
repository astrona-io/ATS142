# What Is Podman

You want to run a program, for example a small web server, without first installing its language, its libraries and its settings on your own machine. A container solves this. It packs the program with everything it needs and runs it as an isolated process. Podman is a tool that runs containers, and it does this without a background service and without administrator rights.

This section explains what Podman is before you install it. You learn what a container and an image are, where Podman comes from and who looks after it today, why it needs no daemon and no root, which tools work beside it, how it compares with Docker, and how it runs on Linux, macOS and Windows.

## What you will learn

The section moves from the basic ideas to Podman on your own computer:

- **Containers And Images.** What a container, an image and a registry are.
- **Where Podman Comes From.** How Podman grew out of the CRI-O project, and how it joined the Cloud Native Computing Foundation.
- **No Daemon And No Root.** How Podman starts containers without a background service, and why rootless containers are safer.
- **The Containers Tool Family.** Buildah, Skopeo, CRI-O and the programs that run under `podman run`.
- **Podman And Docker.** What is the same and what is different.
- **Podman On Every System.** How Podman runs on Linux, and through a virtual machine on macOS and Windows.

## How this section works

This section is reading only. It has no playgrounds and no labs: each module explains ideas, with diagrams, and ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- explain what a container, an image and a registry are;
- describe where Podman comes from and how it is governed today;
- explain how Podman starts a container without a daemon, and what rootless means;
- name the tools that work beside Podman and the programs that run under it;
- compare Podman with Docker;
- explain how Podman runs containers on Linux, macOS and Windows.
