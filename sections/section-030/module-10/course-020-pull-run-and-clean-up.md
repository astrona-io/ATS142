# Pull, Run And Clean Up

Every container you start leaves something in your store: the image it came from and the stopped container itself. Over time, these pile up and use disk space. This part follows one image through its whole life on your machine: download it, run it, read its output, and remove everything again.

## Pull an image

`podman pull` downloads an image from a registry into your store, without running it. Use the full name, so Podman does not have to choose a registry:

```sh
podman pull quay.io/podman/hello:latest
```

```text
Trying to pull quay.io/podman/hello:latest...
Getting image source signatures
Copying blob ...
Writing manifest to image destination
...
```

The output is shortened. Podman contacts `quay.io`, compares the image with your copy and stores any missing layers. The last line is the image ID, a long hexadecimal number that names this exact image. If the image was already in your store, Podman copies nothing new.

List the images in your store:

```sh
podman images --format '{{.Repository}}:{{.Tag}}'
```

```text
quay.io/podman/hello:latest
```

## Run it and read the output again

Run a container from the image and give it a name:

```sh
podman run --name greeter quay.io/podman/hello:latest
```

The program prints `!... Hello Podman World ...!`, a drawing and a list of Podman links, and then ends. The container stops, but it stays in the store. List it with its status:

```sh
podman ps -a --format '{{.Names}} {{.Status}}'
```

```text
greeter Exited (0) 6 seconds ago
```

`podman ps` without `-a` lists only running containers, so it would show nothing here. The time in the status differs on your machine.

conmon, the container monitor, saved everything the program printed. You can read it again without running the container:

```sh
podman logs greeter
```

The command prints the same greeting again. `podman logs` works for stopped containers too, which helps when a container ended with an error.

## Remove the container and the image

A stopped container keeps its files until you remove it. Remove it by name:

```sh
podman rm greeter
```

```text
greeter
```

Podman prints the name of each container it removed. Now the image is no longer used by any container, so you can remove it too:

```sh
podman rmi quay.io/podman/hello:latest
```

Podman prints `Untagged:` with the image name and `Deleted:` with the image ID. `podman images` now prints an empty list. When you do not need to keep a container, `podman run --rm` removes it as soon as it stops, so you skip the `podman rm` step.

![Diagram: podman pull stores an image; podman run creates a container that runs and exits; podman logs reads its output; podman rm removes the container and podman rmi removes the image](images/container-life.svg)

The drawing shows the order: an image cannot be removed while a container still uses it.

You followed one image from the registry to your store, ran it, read its output and removed both again. Everything happened in your own store, without a daemon and without root rights.

## Common pitfalls

> [!WARNING]
> - `podman rmi` fails while a container, even a stopped one, still uses the image. Remove the container first.
> - `podman run` with a name that already exists fails. Remove the old container or pick another name.
> - `podman ps` hides stopped containers. Add `-a` when a container seems to be gone.
