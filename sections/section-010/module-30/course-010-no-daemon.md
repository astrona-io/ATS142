# No Daemon

Many container tools work with a daemon. A daemon is a program that runs all the time in the background, usually as root, and does work for other programs. With such a tool, the command you type is only a client: it sends a request to the daemon, and the daemon starts the container. If the daemon stops, every tool that talks to it stops working. And because the daemon runs as root, anyone who can send it requests can, in practice, act as root on the machine.

Podman takes another path. This part shows which programs start a container with Podman, and what stays running afterwards.

## Podman starts the container itself

When you type `podman run`, the `podman` program does the work itself. It reads the image from local storage, prepares the file system of the container and then starts two more programs:

- **The container runtime** creates the container. It is a small program that asks the Linux kernel for the namespaces and control groups, and then starts the process of the container inside them. On Fedora the runtime is `crun`. Another common runtime is `runc`. Both follow the OCI runtime standard.
- **conmon** (container monitor) watches the container. It is a tiny program that stays alive next to the container. It holds the container's output so that `podman logs` can show it later, keeps the terminal open when you attach to the container, and writes down the exit code when the container stops.

When the container is running, `podman` exits. It does not stay in the background. The container process keeps running with conmon as its watcher. Every later command, such as `podman ps` or `podman stop`, is a new short-lived `podman` process that reads the state of the containers from disk and talks to conmon and the runtime as needed.

![Diagram: a daemon-based tool sends every request to one root daemon, while Podman starts the runtime and conmon directly and then exits](images/daemon-and-daemonless.svg)

The drawing compares the two models. On the left, every container hangs off one daemon. On the right, each container has its own conmon, and nothing else stays running.

This is called the fork and exec model: `podman` starts (forks) a new process and runs (execs) the runtime in it, the same way a shell starts any program. The containers are children of normal processes on your machine. Tools that manage processes, such as systemd, can therefore manage Podman containers directly, for example to start a container when the machine boots.

You now know who does what when a container starts: `podman` prepares it, the runtime creates it, conmon watches it, and the kernel isolates it. Without a daemon, there is no root service to attack and no single process whose crash stops every container. The open question is whose rights the container runs with.

## Common pitfalls

> [!WARNING]
> - There is no Podman service to start or restart before you run a container. If a guide tells you to start a daemon, it is written for another tool.
> - When `podman run -d` returns, the `podman` process is gone. The container keeps running with conmon; this is normal, not a crash.
