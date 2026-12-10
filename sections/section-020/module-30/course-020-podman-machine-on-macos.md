# Podman Machine On macOS

The `podman` command on your Mac is a client: it sends every request to a Podman engine. That engine runs inside a Linux virtual machine, which the `podman machine` commands create and manage. This part creates the machine, starts it, checks that the client reaches it, and shows how to look after it.

![Diagram: on a Mac, podman, Docker tools and Podman Desktop all talk to the Podman engine inside a Linux virtual machine](images/podman-on-a-mac.svg)

## Create and start the machine

`podman machine init` downloads a Linux image and creates a virtual machine from it. `--now` starts the machine right after it is created:

```sh
podman machine init --now
```

Without a name, the machine is called `podman-machine-default`. By default it gets 1 CPU, 2048 MiB of memory and a 10 GiB disk. Larger workloads need more, and you can set it when you create the machine:

```sh
podman machine init --cpus 4 --memory 4096 --disk-size 40 --now
```

`--memory` is in MiB and `--disk-size` in GiB. If you create the machine without `--now`, start it yourself:

```sh
podman machine start
```

## Check the connection

List your machines. The `*` marks the default machine, and the `LAST UP` column says whether it runs:

```sh
podman machine list
```

`podman version` now prints two blocks: `Client`, the command on your Mac, and `Server`, the engine inside the machine. Then run the same three checks as on any system:

```sh
podman version
podman info
podman run --rm quay.io/podman/hello:latest
```

`podman info` describes the Linux machine, not your Mac, because that is where the containers run.

The client finds the engine through a connection: a name, an address and a key. `podman machine init` adds the connections for you:

```sh
podman system connection list
```

The connection marked as default is the one every `podman` command uses.

## Rootless and rootful machines

Inside the machine, Podman runs rootless by default, as a normal user of the virtual machine. Some tools need a rootful engine, for example to publish ports below 1024 inside the machine. Switch the machine to rootful while it is stopped:

```sh
podman machine stop
podman machine set --rootful
podman machine start
```

`podman machine set --rootful=false` switches back. `podman machine init --rootful` creates a rootful machine from the start. Either way, the containers still run inside the virtual machine, not on your Mac.

## The virtual machine provider

A provider is the program that runs the virtual machine. On macOS, current Podman uses libkrun by default, a small virtual machine library that uses the Hypervisor framework built into macOS. The other choice is `applehv`, which runs the machine with the Virtualization framework of macOS. You pick the provider for new machines in the `[machine]` table of `~/.config/containers/containers.conf`:

```toml
[machine]
provider = "applehv"
```

The environment variable `CONTAINERS_MACHINE_PROVIDER=applehv` does the same for one shell. Keep the default unless a guide asks for the other provider: each provider has its own machines, and `podman machine list` shows only the machines of the current provider.

## Look after the machine

These commands manage the machine day to day:

| Command | What it does |
| --- | --- |
| `podman machine stop` | Stops the machine and frees its memory. |
| `podman machine inspect` | Prints the settings of the machine as JSON. |
| `podman machine ssh` | Opens a shell inside the machine. |
| `podman machine set --cpus 4` | Changes a setting of a stopped machine. |
| `podman machine os upgrade` | Updates the operating system of the machine to match your client version. |
| `podman machine rm` | Removes one machine and its disk. |
| `podman machine reset` | Removes every machine and its settings. |

When you update the `podman` command, update the machine too, so client and engine stay on the same version. `podman machine os upgrade --restart` upgrades and restarts it in one step.

You now have a working Podman machine on your Mac, and you know how to check it, switch it to rootful and keep it current.

## Common pitfalls

> [!WARNING]
> - `Cannot connect to Podman` after a restart of your Mac means the machine is stopped. Run `podman machine start`.
> - `podman machine set` changes only a stopped machine. Stop it first.
> - `podman machine rm` deletes every container, image and volume inside that machine. Save what you need first.
