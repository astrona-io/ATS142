# Podman On Other Systems

The practice machine runs Fedora, but you will meet Podman on many other systems: a Debian server at work, an Ubuntu laptop, a Mac or a Windows computer. The commands to run containers are the same everywhere. Only the installation differs. This part shows how each system installs Podman, so you can set it up on your own computer later.

## Other Linux distributions

Every major Linux distribution ships Podman in its own package repository. You install it with the package manager of the distribution:

| Distribution | Install command |
| --- | --- |
| Fedora, CentOS Stream, RHEL | `sudo dnf install -y podman` |
| Debian, Ubuntu | `sudo apt-get install -y podman` |
| openSUSE | `sudo zypper install podman` |
| Arch Linux | `sudo pacman -S podman` |

A distribution with a long support cycle, such as Debian stable or Ubuntu LTS (long-term support), often ships an older Podman version than Fedora. The commands in this course work on recent versions; when an older version lacks a command, `podman --version` tells you why.

On Debian and Ubuntu, check two more things after the install. First, `/etc/subuid` and `/etc/subgid` must have a line for your user; `useradd` adds it for new users, but older accounts may lack it. Second, rootless networking needs the `passt` package, which gives Podman the `pasta` program. Install it with `sudo apt-get install -y passt` if `podman info` does not list it.

## macOS

On macOS, you install the `podman` command with the official Podman installer package for macOS, or with Homebrew:

```sh
brew install podman
```

The `podman` command on a Mac is a client. Containers need a Linux kernel, so you create and start a Linux virtual machine once:

```sh
podman machine init
podman machine start
```

`podman machine init` downloads a Linux image and creates the virtual machine, and `podman machine start` boots it. After that, `podman run` on your Mac runs containers inside the virtual machine. Run `podman machine start` again after each restart of your Mac, or start the machine from Podman Desktop.

## Windows

On Windows, install Podman with the official installer, or with the Windows package manager `winget`:

```sh
winget install RedHat.Podman
```

Podman on Windows uses WSL 2 (Windows Subsystem for Linux) to run its Linux virtual machine. The same two commands create and start it:

```sh
podman machine init
podman machine start
```

If WSL 2 is not installed yet, `podman machine init` offers to install it, and Windows may ask you to restart.

## Check any installation

On every system, the same three commands tell you whether Podman works:

```sh
podman --version
podman info
podman run --rm quay.io/podman/hello:latest
```

The first prints the version, the second prints the full report of the host, storage and registries, and the third downloads and runs the `hello` image and removes the container again (`--rm`). On macOS and Windows, `podman info` describes the virtual machine, because that is where the containers run.

You now know how to install Podman on Linux, macOS and Windows. On Linux it is one package; on macOS and Windows it is an installer plus `podman machine`. In every case, the rest of this course works the same way.

## Common pitfalls

> [!WARNING]
> - On macOS and Windows, `podman machine init` is needed only once, but `podman machine start` is needed after every restart of the computer.
> - An old distribution package may lack newer commands. Check `podman --version` before you follow a guide written for a newer version.
> - On Debian and Ubuntu, a missing `/etc/subuid` line for an older user account breaks rootless Podman. Add the range with `sudo usermod --add-subuids` and `--add-subgids`.
