# Install Podman

Podman is in the package archives of every major Linux distribution, and it has installers for macOS and Windows. The way you install it differs from system to system, and so do the details that make rootless containers work. This section installs Podman on the systems you are most likely to use.

You install Podman on Fedora and on Ubuntu, each on a fresh virtual machine, and check that a normal user can run a container. Then you install it on your own Mac or Windows computer, where Podman runs its containers inside a small Linux virtual machine. Last, you meet Podman Desktop, a graphical application for Podman.

## What you will learn

The section covers each system in turn:

- **Install On Fedora.** Install Podman with `dnf`, check the rootless setup and run a first container, then check any installation the same way.
- **Install On Debian And Ubuntu.** Install Podman with `apt-get`, check the networking helper and the subordinate ID ranges, and see how other distributions install it.
- **Install On macOS.** Install Podman with the official installer and run a Podman machine.
- **Install On Windows.** Prepare WSL 2 or Hyper-V, install Podman and run a Podman machine.
- **Podman Desktop.** Install the graphical application and use it beside the `podman` command.

## How this section works

The Fedora and Ubuntu modules each have their own playground: a private Linux virtual machine where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read. A graded lab follows the page it practises. The lab gives you a short task on a fresh machine and checks your result.

The macOS, Windows and Podman Desktop modules have no playground, because they need your own computer. Follow their steps on your own Mac or Windows computer if you have one. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- install Podman on Fedora, Debian and Ubuntu, and check that it works for a normal user;
- check and fix subordinate user and group ID ranges;
- install Podman on macOS and Windows and run a Podman machine;
- connect Docker tools, files and ports to a Podman machine;
- install Podman Desktop and work with it beside the `podman` command.
