# Containers And Images

A program rarely runs alone. A small web server needs its language runtime, a few libraries, configuration files and a folder to serve. If you install all of that directly on your machine, two programs can need different versions of the same library, and a change for one program can break another. Containers solve this problem by giving each program its own files and its own view of the machine.

This part explains what a container is, what an image is, and how a registry delivers images to your machine.

## A container is a process

A container is a normal Linux process that the kernel isolates from the rest of the machine. The process runs on the same Linux kernel as every other program. There is no second operating system and no emulated hardware, which is why a container starts in less than a second.

The Linux kernel gives the container its own view through namespaces. A namespace is a kernel feature that gives a group of processes a private copy of one kind of resource. Podman uses several of them:

- **Mount namespace:** the container sees its own file system, not the files of your machine.
- **PID namespace:** the container sees only its own processes. Its first process gets PID 1.
- **Network namespace:** the container has its own network interfaces and its own ports.
- **UTS namespace:** the container has its own host name.
- **User namespace:** user IDs inside the container map to other user IDs outside. This is the base of rootless containers.

The kernel also limits how much memory and CPU time a container may use. It does this with control groups (cgroups), a kernel feature that groups processes and limits their resources.

So when you look at your machine from the outside, a running container is a process like any other. When you look from the inside, it seems to have a machine of its own.

## An image is the container's file system

An image is a read-only package of files and settings. It holds everything the program needs to run: the program, its libraries and its configuration. It also holds settings such as the command to start and the user to run it as. When Podman starts a container, it takes the files of the image and adds one thin writable layer on top. The container can change files in that layer, but the image itself never changes.

An image is built from layers. Each layer holds the files that one build step added or changed. Two images that start from the same base share the layers of that base on disk, so ten images based on the same Linux distribution do not store it ten times.

Podman stores images in the format of the Open Container Initiative (OCI). The OCI is a project of the Linux Foundation that defines open standards for images and container runtimes. Docker uses the same format, so Podman runs images built by Docker, and Docker runs images built by Podman.

## A registry delivers images

A registry is a server that stores images and hands them out over HTTPS. `quay.io`, `docker.io` and `registry.fedoraproject.org` are public registries. Companies often run their own private registry.

You name an image by the registry, the repository and the tag:

```text
quay.io/podman/hello:latest
```

Here `quay.io` is the registry, `podman/hello` is the repository and `latest` is the tag. A tag is a name for one version of an image. Tags can move: the owner can point `latest` at a new image tomorrow. A digest never moves. It is the SHA-256 checksum of the image, written as `sha256:` and 64 hexadecimal characters, and it always names exactly the same content.

When you run a container from an image that is not on your machine yet, Podman first pulls it: it downloads the layers from the registry and stores them locally. The next container from the same image starts from the local copy at once.

![Diagram: Podman pulls an image from a registry into local storage and starts two containers from it, each with its own writable layer](images/image-to-container.svg)

The drawing shows one image in local storage that two containers share. Each container gets only its own thin writable layer.

## Containers are not virtual machines

A virtual machine (VM) emulates a whole computer, with its own kernel and its own operating system. A container shares the kernel of the machine it runs on. That makes a container much smaller and faster to start, but it also means a Linux container needs a Linux kernel. This is why macOS and Windows run Podman's containers inside a Linux virtual machine.

You now know the three words that come back on every page of this course: an image is the read-only package, a container is an isolated process started from it, and a registry is the server that stores images. The open question is which program actually starts the container, and that is where Podman differs most from other tools.

## Common pitfalls

> [!WARNING]
> - A container is not a small virtual machine. It shares the kernel of the host, so a Linux container always runs on a Linux kernel.
> - Changes inside a container live only in its writable layer. When you remove the container, they are gone. The image does not change.
> - A tag such as `latest` can point to a different image tomorrow. Use a digest when you need exactly the same image every time.
