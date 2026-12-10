---
title: Why it works
order: 20
summary: What apt-get installs, why passt matters, and how /etc/subuid and /etc/subgid turn into a user namespace mapping.
---
# Install Podman On Ubuntu For An Older Account — Why It Works

This page explains what each step of the solution does underneath.

## apt-get and recommended packages

`apt-get install podman` installs the `podman` package and the packages it depends on: `conmon`, an OCI runtime and the shared settings in `golang-github-containers-common`. By default, `apt-get` also installs the packages that `podman` recommends, such as `passt`, `slirp4netns` and `uidmap`. That is why `passt` is usually there without a second command. With `--no-install-recommends`, it would be missing.

## passt and pasta

A rootless container cannot get a real network device on the host, because only root can create one. A helper program copies network traffic between the container and the host instead. `pasta`, from the `passt` package, is that helper in newer Podman versions. The Podman 4.9 package of Ubuntu 24.04 still uses `slirp4netns` by default, but `passt` lets you choose `--network pasta` and keeps the machine ready for a newer Podman.

## Subordinate IDs and the user namespace

Container images hold files that belong to many user IDs, not only to root. A rootless container maps those IDs onto IDs that the host lets your user own. `/etc/subuid` and `/etc/subgid` list those extra IDs for each user. `usermod --add-subuids` and `--add-subgids` add a range to both files.

When Podman creates the user namespace of a rootless container, the `newuidmap` and `newgidmap` programs from `uidmap` read these files and write the mapping: user ID 0 inside maps to `student`, and the IDs from 1 upward map to the subordinate range. `podman unshare` runs a command inside such a namespace, so `/proc/self/uid_map` shows the mapping directly.

Podman keeps a small pause process per user that holds the namespace. `podman system migrate` stops it, so the next command builds the namespace again with the new ranges.
