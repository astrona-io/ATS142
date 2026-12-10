# System Commands And Events

`podman system` groups the commands that look after Podman itself, not after one container. `podman events` shows what Podman has done: every container that started, stopped or was removed. This part tours both, so you can see what Podman knows about itself and what it did.

## The podman system commands

List the subcommands of `podman system`:

```sh
podman system --help
```

The ones you will use first are these:

| Command | What it does |
| --- | --- |
| `podman system info` | The same report as `podman info`: host, storage, registries and settings. |
| `podman system connection list` | Lists the remote Podman engines this client can talk to. |
| `podman system df` | Shows how much disk space images, containers and volumes use. |
| `podman system migrate` | Updates existing containers and restarts the pause process after Podman or its settings change, for example after a change of `/etc/subuid`. |
| `podman system prune` and `podman system reset` | Remove unused data, or every container, image and volume. |

`podman system prune` and `podman system reset` delete data, so this module does not use them. Cleaning up is a topic of its own in the course "Podman Fundamentals: Containers And Images".

## Connections

A connection is a name, an address and a key that let a `podman` client use a Podman engine on another machine, or inside a Podman machine on macOS or Windows. On Linux, Podman talks to the engine on the same machine, so the list is usually empty:

```sh
podman system connection list
```

The output has only the header line. `podman system connection add` adds a remote engine, and `podman system connection default` picks the one every command uses. The settings live in `~/.config/containers/podman-connections.json`.

## Events

An event is a short record that Podman writes whenever something happens to a container, an image, a pod, a volume or a network: a container is created, started, stops (`died`) or is removed, an image is pulled. Run a short container so there is something to see:

```sh
podman run --name probe docker.io/library/busybox:1.37.0 echo ready
```

`podman events` waits for new events and prints them as they happen, until you press Ctrl+C. To print the events that already happened and stop, turn the stream off:

```sh
podman events --stream=false --filter container=probe
```

Each line has the time, the type (`container`), the status (`init`, `start`, `died` and so on), the container ID and, in brackets, the image and the name. Filters narrow the list down:

```sh
podman events --stream=false --since 10m --filter event=died
podman events --stream=false --filter type=image
```

`--since` and `--until` take a length of time, such as `10m`, or a timestamp. `--filter` takes `container=`, `image=`, `type=`, `event=` and more, and you can give it several times. `--format json` prints each event as one line of JSON for scripts.

## Where events are stored

Podman writes events with an event logger. `podman info` shows which one it uses:

```sh
podman info --format '{{.Host.EventLogger}}'
```

On a system with systemd, it is usually `journald`, the system journal. The other values are `file`, which writes to a file in the runtime folder of the user, and `none`, which turns events off. The `events_logger` key in the `[engine]` table of `containers.conf` sets it. With `none`, `podman events` has nothing to show.

You now know the main `podman system` commands and how to read what Podman did with `podman events`.

## Common pitfalls

> [!WARNING]
> - `podman events` without `--stream=false` waits for new events and looks stuck. Press Ctrl+C, or add `--stream=false`.
> - `podman system reset` removes every container, image and volume of your user. Never run it to fix one problem.
> - Events of a removed container are still in the log. Filter by name and `--since` to see only what you need.
