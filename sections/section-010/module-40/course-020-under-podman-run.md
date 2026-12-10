# Under `podman run`

When you type `podman run`, several small programs work together for a fraction of a second, and some of them stay behind while the container runs. Each one is a separate project, so each has its own name in error messages and in `podman info`. This part names them and says what each one does.

## The programs that start and watch a container

Two programs create and watch the container process:

- **The OCI runtime** creates the container. It asks the kernel for the namespaces and control groups and starts the first process inside them, then exits. Podman supports more than one runtime:
  - **crun** is written in C. It is small and fast, and it is the default runtime of Podman on Fedora and most other distributions.
  - **runc** is written in Go. It was the first runtime that followed the OCI standard and is also used by Docker and many Kubernetes nodes.
- **conmon** (container monitor) stays next to each running container. It keeps the output for `podman logs`, holds the terminal when you attach, and records the exit code. There is one conmon per container, not one for the whole machine.

## The programs that connect a container to the network

Three more programs give containers their network:

- **Netavark** sets up the networks that Podman creates. It adds the virtual network devices, assigns IP addresses and writes the firewall rules. It is written in Rust and has been the default network tool since Podman 4.0.
- **aardvark-dns** answers name lookups inside a Podman network. On a network you create with `podman network create`, a container can reach another container by its name, because aardvark-dns resolves that name to the right IP address.
- **pasta**, part of the **passt** project, gives rootless containers access to the outside network. A normal user cannot create real network devices on the host, so pasta copies traffic between the network namespace of the container and the network of the host. It is the default for rootless containers since Podman 5.0.

`podman info` lists most of these programs, with their paths and versions, under `host`. It is the quickest way to see which runtime and which network tools your Podman uses.

You now know the whole family: Podman, Buildah, Skopeo and CRI-O on top; the image, storage and common libraries underneath; and crun or runc, conmon, Netavark, aardvark-dns and pasta doing the work when a container runs.

## Common pitfalls

> [!WARNING]
> - An error that names `crun`, `conmon` or `netavark` comes from the program Podman started, not from Podman itself. Search for that program's message, not only for "podman".
> - Container names resolve only on networks you create. On the default network, `podman network create` and `--network` are needed before one container can reach another by name.
> - A missing `passt` package breaks rootless networking. Install it together with Podman if your distribution does not pull it in.
