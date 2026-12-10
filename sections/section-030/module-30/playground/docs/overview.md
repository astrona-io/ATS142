---
learning_objectives:
- Find help for Podman commands and read past events
---
# Playground Guide: Getting Help And Housekeeping

You work in a shell on a Fedora 45 virtual machine with Podman installed, logged in as `student`. Keep this shell open while you work through the pages of the module.

## Starting state

The image `docker.io/library/busybox:1.37.0` is stored for `student`, and there are no containers yet.

```sh
podman images
podman ps -a
```

## Suggested exercises

Find commands and options:

```sh
podman help
podman system --help
podman events --help | grep -- --since
man podman-events
```

Look at the system commands that only read:

```sh
podman system info --format '{{.Host.EventLogger}}'
podman system connection list
podman system df
```

Run a short container and read its events:

```sh
podman run --name probe docker.io/library/busybox:1.37.0 echo ready
podman events --stream=false --filter container=probe
podman events --stream=false --since 10m --filter event=died
```

Remove the container when you are done:

```sh
podman rm probe
```

## Common pitfalls

> [!WARNING]
> - `podman events` without `--stream=false` waits for new events. Press Ctrl+C to stop it.
> - Do not run `podman system reset` here or anywhere to fix one problem. It removes all your containers, images and volumes.
