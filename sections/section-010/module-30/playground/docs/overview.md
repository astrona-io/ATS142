---
learning_objectives:
- Read the Podman version and host report and follow an image through its life
---
# Playground Guide: First Look Around

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed and the image `quay.io/podman/hello:latest` is in your store. Keep this shell open while you work through the pages of the module.

## Read the reports

```sh
podman version
podman info
podman version --format '{{.Client.Version}}'
podman info --format '{{.Store.GraphRoot}}'
podman info --format '{{range index .Registries "search"}}{{.}}{{"\n"}}{{end}}'
```

Find the same values in the full reports. Then compare your store with root's store:

```sh
sudo podman info --format '{{.Store.GraphRoot}}'
```

## Follow one image

```sh
podman pull quay.io/podman/hello:latest
podman images
podman run --name greeter quay.io/podman/hello:latest
podman ps -a
podman logs greeter
podman rm greeter
podman rmi quay.io/podman/hello:latest
podman images
```

## Common pitfalls

> [!WARNING]
> - `podman rmi` fails while a container still uses the image.
> - Template field names are case-sensitive.
