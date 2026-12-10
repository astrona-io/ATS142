# Check Any Installation

You will install Podman on more than one machine: a server, a laptop, perhaps a Mac or a Windows computer. The way you install it differs from system to system, but the way you check it does not. This part gives you one short check that works on every system, and shows what each step proves.

## Three commands that prove Podman works

Run these three commands as your normal user, without `sudo`:

```sh
podman --version
podman info
podman run --rm quay.io/podman/hello:latest
```

Each command proves one more thing:

- `podman --version` prints the version of the `podman` command. It proves that the command is installed and on your `PATH`, but it does not talk to the container engine.
- `podman info` prints a full report of the host, the storage and the registries. It proves that Podman can reach its engine and read its settings. On macOS and Windows, the report describes the Linux virtual machine, because that is where the containers run.
- `podman run --rm quay.io/podman/hello:latest` downloads the `hello` image, runs it and removes the container again (`--rm`). It proves that the whole chain works: registry, storage, runtime and networking.

If one command fails, the ones before it tell you where to look. A missing command is an install problem; an error from `podman info` is an engine or virtual machine problem; an error only from `podman run` is usually a network or registry problem.

## Check that Podman runs rootless

Podman is rootless by default, but a broken setup can push people to add `sudo`. One field of `podman info` tells you which mode you are in:

```sh
podman info --format '{{.Host.Security.Rootless}}'
```

It prints `true` when Podman runs as your own user. On Linux, it should print `true` for every normal user. On macOS and Windows, the field describes the Podman engine inside the virtual machine, so a machine set to rootful mode prints `false`.

You now have one check for every system: the version, the full report, a first container and the rootless field.

## Common pitfalls

> [!WARNING]
> - `podman --version` works even when the engine is not reachable. Always run `podman info` as well.
> - Do not add `sudo` to make a failing command work. On Linux, `sudo podman` uses a different store and hides the real problem.
> - `podman run` without `--rm` leaves a stopped container behind. That is not an error; remove it with `podman rm` when you no longer need it.
