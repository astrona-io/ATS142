# No Root

A container is a process, and every process on Linux runs as some user. If that user is root, a container that an attacker breaks out of gives the attacker the whole machine. Podman avoids this by running containers as the normal user who starts them. This part explains how that works and where each user's containers live.

## Rootless: containers without administrator rights

On Linux, the user root can do anything: read every file, open any port and load kernel modules. A container that runs as root on the host is dangerous if an attacker breaks out of it, because they land on the host as root.

Podman is rootless by default. A normal user, for example `student`, runs `podman run` without `sudo`, and the container runs with the rights of `student`. Inside the container, the process can still see itself as root (user ID 0), because many images expect that. The kernel maps that root inside the container to the user `student` outside, with the help of a user namespace. If the process breaks out of the container, it has only the rights of `student` on the host.

Every user has their own containers. The images and containers of `student` live in the home directory of `student`, under `~/.local/share/containers/storage`. The containers that root starts with `sudo podman` live in `/var/lib/containers/storage`, a completely separate store. So `podman ps` as `student` and `sudo podman ps` show different lists. This surprises many beginners.

Rootless containers have a few limits. A normal user cannot open a port below 1024 on the host by default, and some kernel features need root. Most applications need neither, and each limit has a simple way around it, such as a port above 1024.

You now know what rootless means: the container runs with the rights of the user who started it, root inside maps to that user outside, and each user has a store of their own. The open question is which other tools work next to Podman, since they share the same storage and libraries.

## Common pitfalls

> [!WARNING]
> - `podman ps` and `sudo podman ps` list different containers. Rootless and rootful Podman use separate storage. Do not add `sudo` to "fix" a missing container.
> - Root inside a rootless container is not root on the host. It maps to your own user.
> - A rootless container cannot open a host port below 1024 by default. Publish a higher port, such as 8080.
