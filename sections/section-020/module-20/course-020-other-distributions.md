# Other Distributions

Every major Linux distribution ships Podman, but each one uses its own package manager and ships its own Podman version. This part lists the install command for the common distributions and shows how to find out which version you will get before you install.

## The install command per distribution

You install Podman with the package manager of your distribution. Run the command as a user who may use `sudo`:

| Distribution | Package manager | Install command |
| --- | --- | --- |
| Fedora, CentOS Stream | `dnf` | `sudo dnf -y install podman` |
| Debian, Ubuntu | `apt-get` | `sudo apt-get -y install podman` |
| openSUSE | `zypper` | `sudo zypper install podman` |
| Arch Linux | `pacman` | `sudo pacman -S podman` |
| Alpine Linux | `apk` | `sudo apk add podman` |

On Red Hat Enterprise Linux (RHEL), Podman comes from the subscription repositories of the system. After the install, check subordinate IDs and rootless networking the same way on every distribution: a line for your user in `/etc/subuid` and `/etc/subgid`, and the `pasta` program from `passt`.

## Which version will you get?

A distribution with a long support cycle keeps the Podman version it started with and adds only fixes. A fast-moving distribution, such as Fedora or Arch Linux, follows new Podman releases closely. At the time of writing, the stable releases ship these versions:

| Distribution | Podman version |
| --- | --- |
| Debian 12 | 4.3 |
| Debian 13 | 5.4 |
| Ubuntu 24.04 LTS | 4.9 |
| Ubuntu 26.04 LTS | 5.7 |
| Fedora 45 | 6.1 |

Check the version before you install, with the package manager itself:

```sh
apt-cache policy podman
```

On Fedora and CentOS Stream, `dnf info podman` shows the same information. When a guide uses a command or a flag that your version lacks, `podman --version` and the manual page of the command tell you why.

You now know how to install Podman on any common Linux distribution and how to check the version you will get first.

## Common pitfalls

> [!WARNING]
> - Copying an install command from another distribution fails or installs the wrong package. Use the package manager of your own system.
> - A guide written for a newer Podman may use flags that an older LTS package does not know. Compare the versions before you blame your setup.
> - Do not mix packages from your distribution with Podman builds from other sources. Two `podman` programs on one machine lead to confusing errors.
