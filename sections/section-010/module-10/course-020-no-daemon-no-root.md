# No Daemon And No Root

Many container tools work with a daemon. A daemon is a program that runs all the time in the background, usually as root, and does work for other programs. With such a tool, the command you type is only a client: it sends a request to the daemon, and the daemon starts the container. If the daemon stops, every tool that talks to it stops working. And because the daemon runs as root, anyone who can send it requests can, in practice, act as root on the machine.

Podman takes another path. This part shows which programs start a container with Podman, and what changes when a normal user runs it.

## Podman starts the container itself

When you type `podman run`, the `podman` program does the work itself. It reads the image from local storage, prepares the file system of the container and then starts two more programs:

- **The container runtime** creates the container. It is a small program that asks the Linux kernel for the namespaces and control groups, and then starts the process of the container inside them. On Fedora the runtime is `crun`. Another common runtime is `runc`. Both follow the OCI runtime standard.
- **conmon** (container monitor) watches the container. It is a tiny program that stays alive next to the container. It holds the container's output so that `podman logs` can show it later, keeps the terminal open when you attach to the container, and writes down the exit code when the container stops.

When the container is running, `podman` exits. It does not stay in the background. The container process keeps running with conmon as its watcher. Every later command, such as `podman ps` or `podman stop`, is a new short-lived `podman` process that reads the state of the containers from disk and talks to conmon and the runtime as needed.

![Diagram: a daemon-based tool sends every request to one root daemon, while Podman starts the runtime and conmon directly and then exits](images/daemon-and-daemonless.svg)

The drawing compares the two models. On the left, every container hangs off one daemon. On the right, each container has its own conmon, and nothing else stays running.

This is called the fork and exec model: `podman` starts (forks) a new process and runs (execs) the runtime in it, the same way a shell starts any program. The containers are children of normal processes on your machine. Tools that manage processes, such as systemd, can therefore manage Podman containers directly, for example to start a container when the machine boots.

## Rootless: containers without administrator rights

On Linux, the user root can do anything: read every file, open any port and load kernel modules. A container that runs as root on the host is dangerous if an attacker breaks out of it, because they land on the host as root.

Podman is rootless by default. A normal user, for example `student`, runs `podman run` without `sudo`, and the container runs with the rights of `student`. Inside the container, the process can still see itself as root (user ID 0), because many images expect that. The kernel maps that root inside the container to the user `student` outside, with the help of a user namespace. If the process breaks out of the container, it has only the rights of `student` on the host.

Every user has their own containers. The images and containers of `student` live in the home directory of `student`, under `~/.local/share/containers/storage`. The containers that root starts with `sudo podman` live in `/var/lib/containers/storage`, a completely separate store. So `podman ps` as `student` and `sudo podman ps` show different lists. This surprises many beginners.

Rootless containers have a few limits. A normal user cannot open a port below 1024 on the host by default, and some kernel features need root. Most applications need neither, and each limit has a simple way around it, such as a port above 1024.

## Podman and Docker

Podman uses the same image format as Docker, and most commands have the same name and the same flags: `podman run`, `podman ps`, `podman build` and `podman pull` work like their Docker counterparts. Many people set `alias docker=podman` and keep their habits. The differences are the ones in this part: no daemon to start, and containers that belong to the user who started them.

You now know who does what when a container starts: `podman` prepares it, the runtime creates it, conmon watches it, and the kernel isolates it. Without a daemon, there is no root service to attack, and without root, a broken container holds only a normal user's rights. What is still open is how this works on a machine that does not run Linux.

## Common pitfalls

> [!WARNING]
> - `podman ps` and `sudo podman ps` list different containers. Rootless and rootful Podman use separate storage. Do not add `sudo` to "fix" a missing container.
> - There is no Podman service to start or restart before you run a container. If a guide tells you to start a daemon, it is written for another tool.
> - Root inside a rootless container is not root on the host. It maps to your own user.
