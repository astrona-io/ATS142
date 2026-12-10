# Containers And Images

Podman is a free, open source tool that builds, runs and manages containers. Before you can see what makes Podman different, you need the three words every container tool uses: container, image and registry. This module explains them on a real Linux machine, without any tool-specific details.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain what a container is on a Linux machine, and which kernel features isolate and limit it;
- explain how a container differs from a virtual machine;
- explain what an image is, how its layers are shared and why the OCI format matters;
- name the registry, repository and tag of an image, and explain when a digest is the better choice.

## How the module is laid out

You start with **A Container Is A Process**, which shows what a container really is on a Linux machine and why it needs a Linux kernel. **Images And Registries** then explains where the files of a container come from and how you name one exact image.

## Before you start

You need no container knowledge. It helps to know that Linux runs every program as a process with a process ID (PID), and that every process belongs to a user.
