# Work In Podman Desktop

Podman Desktop shows the same containers, images and pods that `podman` shows, because both talk to one engine. This part tours its main pages, runs a container from the app and shows how extensions add more tools.

![Diagram: Podman Desktop and the podman command both talk to the same Podman engine](images/podman-desktop-and-cli.svg)

## The main pages

The navigation bar on the left opens the main pages:

| Page | What you do there |
| --- | --- |
| **Dashboard** | See whether Podman runs and get notices about missing setup. |
| **Containers** | Start, stop and delete containers, read their logs, open a terminal inside them and deploy them to Kubernetes. |
| **Pods** | See and manage groups of containers that share a network. |
| **Images** | Pull, build, push and run images. |
| **Volumes** | See and delete the named volumes that keep container data. |
| **Kubernetes** | Look at the resources of the Kubernetes cluster you are connected to. |
| **Extensions** | Add and remove extensions. |
| **Settings** | Manage resources such as the Podman machine, registries and preferences. |

## Run a container from the app

To run the `hello` image from the app:

1. Open **Images** and use its pull button.
2. Enter `quay.io/podman/hello:latest` and pull it.
3. Back on **Images**, use the run button next to the image and start the container.
4. Open **Containers**: the new container is in the list, and its logs show the greeting.

Now open a terminal and run:

```sh
podman ps -a
```

The same container is in the list, because the app and the command use the same engine. A container you start with `podman run` shows up in the app in the same way.

## The Podman machine in Settings

On macOS and Windows, **Settings > Resources** shows the Podman machine on a tile. From there you can start and stop it, create another one, and change its CPUs, memory and disk. These are the same machines that `podman machine list` shows.

## Extensions

Extensions add features to Podman Desktop. Some ship with the app, for example:

- **Compose**, which installs the Compose tool and runs Compose files;
- **Kind** and **Minikube**, which create small Kubernetes clusters on your computer;
- **Kubectl CLI**, which installs `kubectl`, the Kubernetes command-line tool;
- **Registries**, which manages the registries you pull from and push to.

More extensions are in the extension catalog on the **Extensions** page, for example one that shows the layers of an image or one for local AI models. Add only those you need, because each extension runs inside the app.

You now know the main pages of Podman Desktop and how it works side by side with the `podman` command.

## Common pitfalls

> [!WARNING]
> - Deleting a container, image or machine in the app deletes it for `podman` too. There is only one engine.
> - An empty **Containers** page often means the Podman machine is stopped. Start it under **Settings > Resources**.
> - Extensions can install other command-line tools. Check what an extension installs before you add it.
