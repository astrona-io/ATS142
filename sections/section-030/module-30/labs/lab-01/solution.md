---
title: Terminal walkthrough
order: 10
summary: Run probe-142, save its past events with podman events --stream=false, save the event logger from podman info and the option name from podman events --help.
---
# Read What Podman Did — Solution

You solve this lab with `podman run`, `podman events`, `podman info` and `podman events --help`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Check that there is no `probe-142` container and no answer file yet:

```sh
podman ps -a
command ls ~
```

Every check fails at this point.

## Step 2: run the container (check `probe-run`)

Run the container as yourself, without `--rm`, so it stays in the list:

```sh
podman run --name probe-142 docker.io/library/busybox:1.37.0 echo ready
podman ps -a --format '{{.Names}} {{.Status}}'
```

The container prints `ready` and stops. The list shows `probe-142` with the status `Exited (0)`. The check `probe-run` passes.

## Step 3: find the option (check `help-flag`)

Read the help of `podman events` and look for the option that turns off waiting for new events:

```sh
podman events --help | grep -- --stream
```

The line describes `--stream`, which is on by default. Save the option name:

```sh
echo '--stream' > ~/flag-142.txt
```

The check `help-flag` passes.

## Step 4: save the events (check `probe-events`)

Print the past events of the container and stop, then save them:

```sh
podman events --stream=false --filter container=probe-142
podman events --stream=false --filter container=probe-142 > ~/events-142.txt
```

The lines show the `init`, `start` and `died` events of `probe-142`, among others. The check `probe-events` passes.

## Step 5: save the event logger (check `event-logger`)

Ask `podman info` for the event logger and save it:

```sh
podman info --format '{{.Host.EventLogger}}' > ~/logger-142.txt
cat ~/logger-142.txt
```

The file holds one word, such as `journald`. The check `event-logger` passes.

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
