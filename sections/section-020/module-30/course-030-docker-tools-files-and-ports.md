# Docker Tools, Files And Ports

A Podman machine is useful only if your Mac can reach it: your tools must find the engine, your project files must be visible to containers, and a web server in a container must answer in your browser. This part shows how Podman connects the machine to your Mac in each of these three ways.

## Docker tools and the API socket

Many tools talk to a container engine through the Docker API, a set of HTTP requests sent over a Unix socket file. Podman offers the same API. When the machine starts, Podman forwards its API socket to a file on your Mac.

The installer ran `podman-mac-helper install`, which links the standard Docker socket path, `/var/run/docker.sock`, to the Podman machine. Tools that look for Docker there, such as the `docker` command or Docker Compose, then reach Podman without more setup. `podman machine start` prints whether this link works.

If the helper is not set up, point the tool at the Podman socket with the `DOCKER_HOST` environment variable. Ask the machine for the path of its socket:

```sh
podman machine inspect --format '{{.ConnectionInfo.PodmanSocket.Path}}'
export DOCKER_HOST="unix://$(podman machine inspect --format '{{.ConnectionInfo.PodmanSocket.Path}}')"
```

`podman compose` runs a Compose file with a Compose program it finds on your Mac, such as `docker-compose` or `podman-compose`, and points that program at the Podman machine for you.

## Your files inside containers

The machine mounts your Mac folders `/Users`, `/private` and `/var/folders` at the same paths inside the virtual machine. That is why a bind mount from your home folder works the same way as on Linux:

```sh
podman run --rm -v "$HOME/project:/src:ro" quay.io/podman/hello:latest
```

A folder outside those paths is not visible inside the machine, and a bind mount of it fails or shows an empty folder. Choose the shared folders when you create the machine with `podman machine init --volume`.

## Ports in your browser

When a container publishes a port with `-p`, Podman forwards that port from the machine to your Mac. A container started with `-p 8080:80` answers on `http://localhost:8080` in your Mac browser, as it would on Linux. If another program on your Mac already uses the port, the container cannot start; pick a free port instead.

You now know how Docker tools, project files and published ports reach the Podman machine from your Mac.

## Common pitfalls

> [!WARNING]
> - Docker Desktop and the Podman helper both want `/var/run/docker.sock`. With both installed, check which engine a tool really talks to.
> - A bind mount of a folder outside `/Users`, `/private` or `/var/folders` does not show your files. Move the project into your home folder.
> - A `DOCKER_HOST` value from an old machine points to a missing socket. Ask `podman machine inspect` for the current path.
