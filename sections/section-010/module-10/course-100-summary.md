# Summary

A container is a normal Linux process that the kernel isolates with namespaces and limits with control groups. It shares the kernel of the host, so it starts in less than a second and needs a Linux kernel. An image is the read-only package of files and settings that a container starts from. It is built from layers, which images share on disk, and it follows the OCI image format, so Podman and Docker run the same images. A registry stores images; you name an image by registry, repository and tag, and a digest names one exact image.

Podman has no daemon. The `podman` command prepares the container, the container runtime (`crun` on Fedora) creates it, and conmon stays next to it to keep its output and its exit code. Then `podman` exits. Because containers are children of normal processes, tools such as systemd can manage them directly.

Podman is rootless by default. A normal user runs containers without `sudo`. Root inside the container maps to that user outside, through a user namespace, so a process that breaks out has only that user's rights. Each user has their own store: `~/.local/share/containers/storage` for a normal user, `/var/lib/containers/storage` for root. That is why `podman ps` and `sudo podman ps` show different containers.

Podman runs directly on Linux. On macOS and Windows, `podman machine` manages a Linux virtual machine, and the `podman` command becomes a client that sends each command to Podman inside it.

Key facts to remember:

- Podman: no daemon, rootless by default, OCI images.
- `podman` prepares, the runtime creates, conmon watches, the kernel isolates.
- Rootless and rootful Podman use separate storage.
- `podman machine init` and `podman machine start` give macOS and Windows a Linux virtual machine for Podman.
