# Install Podman

Before you can run a container, Podman must be on your machine. On Linux, Podman is a normal package that the package manager of your distribution installs in one command. On macOS and Windows, an installer puts the `podman` command on your computer, and `podman machine` creates the Linux virtual machine where the containers run.

This module installs Podman on a fresh Fedora Linux machine, checks that a normal user can use it, and runs a first rootless container. It also shows how the installation looks on other Linux distributions, on macOS and on Windows.

## What you will learn

After this module, you can:

- install Podman on Fedora with `dnf` and check the installed version;
- check that the machine is ready for rootless containers: SELinux, `/etc/subuid` and `/etc/subgid`;
- run a first container as a normal user, without `sudo`;
- name the install commands for Debian and Ubuntu, macOS and Windows.

## How the module is laid out

You start with **Install Podman On Fedora**, where you install the package, check it and run your first container. A graded lab follows right after it. **Podman On Other Systems** then shows the same steps on other Linux distributions, on macOS and on Windows.

## Before you start

You should be able to open a terminal and type commands. You should also know that `sudo` runs one command with administrator (root) rights after it asks for your password.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on. You are logged in as `student`, a normal user who may use `sudo`. Podman is not installed yet: installing it is the first thing you do. The image `quay.io/podman/hello:latest` is already stored for `student`, so your first container starts without a download.

The machine installs packages only from the Fedora 45 release repository, so you get the same Podman version as the pages show. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
