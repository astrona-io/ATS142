# Images And Registries

A container needs files: the program, its libraries and its configuration. Those files do not come from your own machine. They come from an image, and the image usually comes from a registry on the internet. This part explains what an image is, how a registry delivers it, and how you name one exact image.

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

You now know the three words that come back on every page of this course: an image is the read-only package, a container is an isolated process started from it, and a registry is the server that stores images. The open question is which program actually starts the container, and that is where Podman differs most from other tools.

## Common pitfalls

> [!WARNING]
> - Changes inside a container live only in its writable layer. When you remove the container, they are gone. The image does not change.
> - A tag such as `latest` can point to a different image tomorrow. Use a digest when you need exactly the same image every time.
> - A short name such as `hello` does not say which registry it comes from. Write the full name, with the registry, so you always get the image you mean.
