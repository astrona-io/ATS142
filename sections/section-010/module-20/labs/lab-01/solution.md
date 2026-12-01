---
title: Terminal walkthrough
order: 10
summary: Install the podman package with dnf, then run hello-142 as student without sudo.
---
# Install Podman And Run A Rootless Container — Solution

You solve this lab with one `dnf` command and one `podman run` command. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Check that Podman is missing and that SELinux is enforcing:

```sh
podman --version
getenforce
```

```text
bash: podman: command not found
Enforcing
```

The shell has no `podman` program, and SELinux applies its rules. Every check fails at this point.

## Step 2: install Podman (check `podman-installed`)

Installing a package changes the system, so this is the one command that needs `sudo`:

```sh
sudo dnf install -y podman
```

Then check the result:

```sh
podman --version
rpm -q podman
```

```text
podman version 6.1.3
podman-6.1.3-1.fc45.x86_64
```

The check `podman-installed` passes.

## Step 3: run the container as student (check `rootless-hello`)

Run the `hello` image as yourself, without `sudo`, and give the container the name the task asks for:

```sh
podman run --name hello-142 quay.io/podman/hello:latest
```

The container prints `!... Hello Podman World ...!`, a drawing and a list of Podman links, then stops. Then check the result:

```sh
podman ps -a --format '{{.Names}} {{.Image}} {{.Status}}'
```

```text
hello-142 quay.io/podman/hello:latest Exited (0) 4 seconds ago
```

The time in the status is when the container stopped, so yours differs. `Exited (0)` means the program ended with exit code 0. The check `rootless-hello` passes.

## Step 4: confirm that root has no such container (check `no-root-container`)

Root has its own container store. Because you ran the container without `sudo`, root's store stays empty:

```sh
sudo podman ps -a --format '{{.Names}}'
```

The command prints nothing. The check `no-root-container` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
