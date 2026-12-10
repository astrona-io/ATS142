# Install Podman On macOS

macOS has no Linux kernel, so it cannot run Linux containers by itself. On a Mac you install the `podman` command, and Podman then runs your containers inside a small Linux virtual machine. This part installs the command on your own Mac and checks it. The next part creates the virtual machine.

## What you need

Podman for macOS supports Macs with Apple silicon (the M-series chips). The official installer for macOS is built only for Apple silicon; Macs with an Intel chip are no longer supported by current Podman releases. You also need an account that may install software, because the installer asks for your password.

## Install with the official installer

The Podman project publishes a macOS installer package (a `.pkg` file) with every release. Get it from the download link on podman.io or from the release page of the Podman repository on GitHub. The file is named `podman-installer-macos-arm64.pkg`.

Open the file and follow the steps of the macOS installer. It does three things:

- it puts Podman and its helper programs in `/opt/podman`;
- it adds `/opt/podman/bin` to the `PATH` of new terminal windows;
- it runs `podman-mac-helper install`, which lets Docker tools find Podman later.

Open a new terminal window, so it picks up the new `PATH`, and check the command:

```sh
command -v podman
podman --version
```

The first command prints `/opt/podman/bin/podman`, and the second prints `podman version` with the version number.

## What about Homebrew?

Homebrew, a popular package manager for macOS, also has a `podman` formula, and `brew install podman` installs it. The Podman project recommends the official installer instead. The installer comes from the Podman maintainers and holds the exact helper programs that version was tested with, such as the virtual machine tools. A Homebrew build is made by the Homebrew community and can differ in those details.

Use one way only. Two `podman` commands on one Mac, one from Homebrew and one from the installer, lead to confusing errors, because the one that comes first on your `PATH` wins.

## Update and uninstall

To update, download the newer installer and run it over the old install. The virtual machine has its own operating system, which you update separately; the next part shows how.

To uninstall, first remove your virtual machines, then delete the install folder:

```sh
podman machine reset
sudo rm -rf /opt/podman
```

`podman machine reset` removes every Podman machine and its settings. Run it before you delete the folder, because without the `podman` command nothing removes the machine files any more.

You now have the `podman` command on your Mac. It cannot run a container yet, because there is no Linux machine for it to talk to.

## Common pitfalls

> [!WARNING]
> - An open terminal window keeps its old `PATH`. Open a new window after the install, or `podman` is not found.
> - Do not install Podman both with Homebrew and with the installer. Keep one, and remove the other.
> - Deleting `/opt/podman` does not delete the virtual machine files. Run `podman machine reset` first.
