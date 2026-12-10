# Install On macOS

A Mac cannot run Linux containers by itself, so Podman on macOS has two parts: the `podman` command on your Mac and a Linux virtual machine that runs the containers. This module installs both on your own Mac, shows how to check and look after the machine, and connects it to Docker tools, your files and your browser.

## What you will learn

After this module, you can:

- install Podman on a Mac with the official installer, and explain why the project recommends it over Homebrew;
- create, start, check, update and remove a Podman machine with `podman machine`;
- switch a machine between rootless and rootful mode, and name the default virtual machine provider on macOS;
- make Docker tools, bind mounts and published ports work with the machine.

## How the module is laid out

You start with **Install Podman On macOS**, which installs the command, then updates and uninstalls it. **Podman Machine On macOS** creates and runs the Linux machine. **Docker Tools, Files And Ports** connects the machine to the rest of your Mac.

## Before you start

You need a Mac with Apple silicon and an account that may install software. This module has no playground, because the lab machines run Linux. Follow the steps on your own Mac if you have one.
