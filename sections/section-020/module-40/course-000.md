# Install On Windows

Windows runs Linux containers the same way macOS does: the `podman` command on Windows talks to a Linux virtual machine where the containers run. On Windows you also choose how that machine runs, with WSL 2 or with Hyper-V. This module prepares Windows, installs Podman, creates the machine and connects it to Docker tools, your files and your browser.

## What you will learn

After this module, you can:

- compare the WSL 2 and Hyper-V providers, and prepare Windows for either;
- install Podman with the official installer or with `winget`, and choose the install scope;
- create, start, check and update a Podman machine on Windows;
- make Docker tools, Windows paths and published ports work with the machine.

## How the module is laid out

You start with **Install Podman On Windows**, which prepares WSL or Hyper-V and installs the command. **Podman Machine On Windows** creates and runs the Linux machine and connects it to the rest of Windows.

## Before you start

You need a Windows 11 computer and an account that may run an administrator PowerShell once. This module has no playground, because the lab machines run Linux. Follow the steps on your own Windows computer if you have one.
