# Linux, macOS And Windows

Containers need a Linux kernel, because they are Linux processes isolated by Linux namespaces. Yet many people write code on a Mac or a Windows laptop. This part explains how Podman runs on each system, so that you know what is happening when you use it outside the practice machine of this course.

## Linux: Podman runs directly

On Linux, Podman runs directly on your machine. You install the `podman` package with the package manager of your distribution: `dnf` on Fedora, CentOS Stream and Red Hat Enterprise Linux (RHEL), `apt` on Debian and Ubuntu, and `zypper` on openSUSE. Every container is a process on your own kernel.

Linux is the main home of Podman, and it is the system this course uses. Every playground and lab runs Fedora Linux with SELinux (Security-Enhanced Linux) turned on. SELinux is a Linux security module that labels every file and process and allows only the access its rules permit. Fedora turns it on by default, and Podman works with it.

## macOS and Windows: Podman inside a Linux virtual machine

On macOS and Windows, there is no Linux kernel. Podman solves this with `podman machine`, a command that creates and manages a small Linux virtual machine for you. The `podman` command on your Mac or Windows computer is then a remote client. It sends each command over a secure connection to the Podman service inside the virtual machine, and the containers run there.

The two commands you need are:

```sh
podman machine init
podman machine start
```

`podman machine init` downloads a Linux image and creates the virtual machine. `podman machine start` boots it. After that, `podman run` on your Mac or Windows computer starts containers inside the virtual machine. On macOS, the virtual machine runs with libkrun or Apple's own virtualization framework, both built on the hypervisor that macOS ships. On Windows, it runs with WSL 2 (Windows Subsystem for Linux) or Hyper-V.

You see the client and the server when you run `podman version` on a Mac. The output has two parts, `Client` (the `podman` program on the Mac) and `Server` (the Podman engine inside the virtual machine). On Linux, the output has only the client part, because there is nothing remote.

![Diagram: on Linux the podman command starts containers directly; on macOS and Windows the podman client talks to Podman inside a virtual machine that podman machine manages](images/podman-on-every-system.svg)

The drawing shows the two cases side by side. In both, the containers run on a Linux kernel; only the place of that kernel changes.

## Podman Desktop: the same engine in a window

Podman Desktop is a free graphical application for Linux, macOS and Windows. It can install Podman, manages the `podman machine` virtual machine on macOS and Windows, and shows your containers, images and pods in a window. It uses the same Podman underneath, so what you learn on the command line applies there too. Most of this course uses the command line, because it works the same on every system and in every lab.

You now know where Podman runs: directly on Linux, and inside a virtual machine that `podman machine` manages on macOS and Windows. In every case, the commands are the same and the containers run on Linux.

## Common pitfalls

> [!WARNING]
> - On macOS and Windows, `podman run` fails with a connection error when the virtual machine is not running. Start it with `podman machine start`.
> - Files on your Mac or Windows disk are not automatically visible inside a container. You still mount them with `-v`, and only folders that the virtual machine can see work: on macOS, Podman shares `/Users` and a few system folders by default.
> - On macOS and Windows, a published port opens on the virtual machine, and Podman forwards it to your computer. On Linux, it opens directly on your machine.
