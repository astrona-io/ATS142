# Summary

Containers need a Linux kernel. On Linux, Podman runs directly, and you install it with the package manager of your distribution. On macOS and Windows, `podman machine init` creates a small Linux virtual machine and `podman machine start` boots it. The `podman` command on your computer is then a remote client, and `podman version` shows a `Client` and a `Server` part. macOS uses libkrun or Apple's virtualization framework; Windows uses WSL 2 or Hyper-V.

Podman Desktop is a free graphical application for Linux, macOS and Windows. It can install Podman, manages the virtual machine and shows containers, images and pods. It uses the same engine as the command line.

Key facts to remember:

- Linux: Podman runs directly.
- macOS and Windows: Podman inside a virtual machine, managed with `podman machine`.
- Start the machine before `podman run`, or the command fails to connect.
