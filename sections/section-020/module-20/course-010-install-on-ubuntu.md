# Install Podman On Ubuntu

Debian and Ubuntu ship Podman in their main package archives, so one `apt-get` command installs it. Two details need more care than on Fedora: the networking helper for rootless containers, and the ranges of extra user IDs that rootless Podman needs. This part installs Podman on Ubuntu 24.04 LTS (long-term support), checks both details and runs a first container. The same steps work on Debian.

## Install the podman package

`apt-get` installs packages from the archives listed on the machine. Refresh its package lists first, then install Podman:

```sh
sudo apt-get update
sudo apt-get install -y podman
```

The `podman` package depends on the programs it cannot work without: `conmon`, an OCI runtime (`crun` or `runc`) and `golang-github-containers-common`, which holds the shared settings files of Podman and its sister tools. It also recommends more packages, and `apt-get` installs recommended packages by default. On Ubuntu 24.04 these include:

- `passt`, which gives Podman the `pasta` program for rootless networking;
- `slirp4netns`, the older rootless networking program;
- `uidmap`, which holds the `newuidmap` and `newgidmap` programs that set up user ID ranges;
- `buildah`, `catatonit` and `dbus-user-session`.

Check the version you got:

```sh
podman --version
dpkg -s podman | grep '^Version'
```

At the time of writing, Ubuntu 24.04 ships Podman 4.9. That is older than Fedora's Podman, because an LTS release keeps the versions it started with and adds only fixes. The basic commands of this course work the same way.

## Check the rootless networking helper

A rootless container needs a program that connects its network to the network of the host, because a normal user cannot create real network devices. Podman 4.9 uses `slirp4netns` for this by default. Newer Podman versions use `pasta` from the `passt` package instead, and Podman 6.0 no longer supports `slirp4netns` at all.

Check that `passt` is installed and that the `pasta` program is on your `PATH`:

```sh
dpkg -s passt | grep '^Status'
command -v pasta
```

The first command prints `Status: install ok installed` and the second prints the path of `pasta`. If you or a script installed Podman with `--no-install-recommends`, `passt` is missing. Install it on its own:

```sh
sudo apt-get install -y passt
```

With `passt` installed, you can pick `pasta` for one container with `--network pasta`, and the machine is ready for a newer Podman.

## Check the subordinate user ID ranges

A rootless container uses many user IDs, not just yours. The files `/etc/subuid` and `/etc/subgid` give each user a range of extra IDs, called subordinate IDs. Each line has three fields: the user name, the first ID of the range and the number of IDs.

```sh
grep '^student:' /etc/subuid /etc/subgid
```

On Ubuntu, `useradd` normally adds a range of 65536 IDs for every new user, set by `SUB_UID_COUNT` and `SUB_GID_COUNT` in `/etc/login.defs`. An account that another tool created, or an account older than the setting, may have no line. Without a line, Podman can map only your own user ID into a container, and images whose files belong to other users fail to unpack.

To add a range, first look at the ranges other users already have, so the new range does not overlap them:

```sh
cat /etc/subuid /etc/subgid
```

Then add a free range of 65536 IDs to both files. This example uses 200000 to 265535:

```sh
sudo usermod --add-subuids 200000-265535 --add-subgids 200000-265535 student
```

If Podman ran for this user before, it still uses the old mapping. Tell it to pick up the new ranges:

```sh
podman system migrate
```

Check the mapping from inside a user namespace that Podman creates:

```sh
podman unshare cat /proc/self/uid_map
```

The output has two lines. The first maps user ID 0 inside to your own user ID outside; the second maps the next 65536 IDs to your subordinate range. A single line means the ranges are still missing.

## Run a first container

Run the `hello` image as yourself, without `sudo`:

```sh
podman run --name hello quay.io/podman/hello:latest
podman ps -a
```

The container prints a greeting and stops with exit code 0. `podman ps -a` lists it with the status `Exited (0)`.

Ubuntu 24.04 also restricts unprivileged user namespaces through AppArmor, a Linux security module that limits what each program may do. The `podman` package works with this restriction, because Ubuntu ships AppArmor rules for Podman and its runtimes. Do not turn the restriction off to make Podman work.

You now know how to install Podman on Ubuntu and Debian, how to check the networking helper and how to add missing subordinate ID ranges.

## Common pitfalls

> [!WARNING]
> - `apt-get install --no-install-recommends podman` skips `passt` and `uidmap`. Install them on their own, or leave out the flag.
> - Adding subordinate IDs does not change a running setup. Run `podman system migrate` after you edit `/etc/subuid` or `/etc/subgid`.
> - Two users with overlapping ranges share host user IDs, so their container files are no longer kept apart. Choose a range that no other user has.
