# Summary

A container is a normal Linux process that the kernel isolates with namespaces and limits with control groups. Namespaces give it its own file system, process list, network, host name and user IDs. It shares the kernel of the host, so it starts in less than a second, and a Linux container always needs a Linux kernel. A virtual machine, in contrast, runs a whole operating system with its own kernel.

An image is the read-only package of files and settings that a container starts from. Podman adds a thin writable layer on top for each container, so changes inside a container never change the image. Images are built from layers, which images share on disk, and they follow the OCI image format, so Podman and Docker run the same images.

A registry stores images and hands them out over HTTPS. You name an image by registry, repository and tag, for example `quay.io/podman/hello:latest`. A tag can move to another image; a digest is the SHA-256 checksum of the content and always names exactly the same image.

Key facts to remember:

- A container is a process, not a virtual machine.
- Namespaces isolate a container; control groups limit its resources.
- An image is read-only; each container has its own writable layer.
- Registry, repository, tag: `quay.io/podman/hello:latest`.
