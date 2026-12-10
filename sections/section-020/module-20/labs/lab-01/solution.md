---
title: Terminal walkthrough
order: 10
summary: Install podman with apt-get, check passt, add a free subordinate ID range, then run hello-142 as student.
---
# Install Podman On Ubuntu For An Older Account — Solution

You solve this lab with `apt-get`, `usermod` and a few `podman` commands. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Check that Podman is missing and that `student` has no subordinate ID ranges:

```sh
podman --version
grep '^student:' /etc/subuid /etc/subgid
```

The first command fails with `command not found`. The second prints nothing. Every check fails at this point.

## Step 2: install Podman (check `podman-installed`)

Installing a package changes the system, so it needs `sudo`:

```sh
sudo apt-get install -y podman
```

Then check the result:

```sh
podman --version
dpkg -s podman | grep '^Version'
```

The first command prints `podman version` and the version number, and the second prints the version of the Ubuntu package. The check `podman-installed` passes.

## Step 3: check passt (check `passt-installed`)

`apt-get` installs recommended packages by default, and `passt` is one of them. Check it:

```sh
dpkg -s passt | grep '^Status'
command -v pasta
```

The first command prints `Status: install ok installed` and the second prints the path of `pasta`. If either fails, install the package with `sudo apt-get install -y passt`. The check `passt-installed` passes.

## Step 4: add a subordinate ID range (check `subordinate-ids`)

Look at the ranges other users already have:

```sh
cat /etc/subuid /etc/subgid
```

Pick a range of 65536 IDs that starts after the last range in the files. If the highest range ends below 200000, the range 200000 to 265535 is free. Add it to both files:

```sh
sudo usermod --add-subuids 200000-265535 --add-subgids 200000-265535 student
grep '^student:' /etc/subuid /etc/subgid
```

```text
/etc/subuid:student:200000:65536
/etc/subgid:student:200000:65536
```

Tell Podman to use the new ranges, then check the mapping:

```sh
podman system migrate
podman unshare cat /proc/self/uid_map
```

The output has two lines: your own user ID mapped to 0, and the new range mapped to the IDs from 1 upward. The check `subordinate-ids` passes.

## Step 5: run the container as student (check `rootless-hello`)

Run the `hello` image as yourself, without `sudo`:

```sh
podman run --name hello-142 quay.io/podman/hello:latest
podman ps -a --format '{{.Names}} {{.Image}} {{.Status}}'
```

The container prints a greeting and stops. The list shows `hello-142` with the status `Exited (0)`. The check `rootless-hello` passes.

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
