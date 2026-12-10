---
title: Terminal walkthrough
order: 10
summary: Write a user registries.conf and a user containers.conf in ~/.config/containers, then check each change with podman info.
---
# Change Podman Settings For One User — Solution

You solve this lab with two small files in `~/.config/containers` and a few `podman info` commands. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Check the values Podman uses now:

```sh
podman info --format '{{.Registries.search}}'
podman info --format '{{.Host.EventLogger}}'
command ls ~/.config/containers
```

The first command prints the search registries from the system file, the second prints `journald`, and the last one shows that you have no `registries.conf` or `containers.conf` of your own. Every check fails at this point.

## Step 2: search only quay.io (check `search-registries`)

Write your own `registries.conf`. Add the blocked registry in the same file, because the next step needs it too. First create the folder:

```sh
mkdir -p ~/.config/containers
```

Save this as `~/.config/containers/registries.conf`:

```toml
unqualified-search-registries = ["quay.io"]

[[registry]]
location = "docker.io"
blocked = true
```

Check the result for `student` and for root:

```sh
podman info --format '{{.Registries.search}}'
sudo podman info --format '{{.Registries.search}}'
```

The first command prints `[quay.io]`. The second still prints the system list, because root never reads your home folder. The check `search-registries` passes.

## Step 3: block docker.io (check `blocked-docker-io`)

The `[[registry]]` table from the last step already blocks `docker.io`. Check it:

```sh
podman info --format '{{json .Registries}}'
podman pull docker.io/library/busybox:1.37.0
```

The JSON shows `"Blocked": true` for `docker.io`, and the pull fails with an error that says the registry is blocked. The check `blocked-docker-io` passes.

## Step 4: write events to a file (check `events-logger`)

Write your own `containers.conf` with one key in the `[engine]` table. Save this as `~/.config/containers/containers.conf`:

```toml
[engine]
events_logger = "file"
```

Then check the result for `student` and for root:

```sh
podman info --format '{{.Host.EventLogger}}'
sudo podman info --format '{{.Host.EventLogger}}'
```

The first `podman info` prints `file`, and root's still prints `journald`. The check `events-logger` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
