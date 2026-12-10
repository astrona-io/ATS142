# Podman And Docker

Docker is the tool that made containers popular, and many guides, scripts and tools expect it. Podman was designed so that most of that knowledge carries over. This part shows what stays the same and what is different, so that you know what to expect when you follow a guide written for Docker.

## What stays the same

Most of what you know from Docker works in Podman:

- **Images.** Both tools use the OCI image format and pull from the same registries. An image built with Docker runs with Podman, and the other way around.
- **Commands.** Most commands have the same name and the same flags: `podman run`, `podman ps`, `podman build`, `podman pull` and `podman exec` work like their Docker counterparts. Many people set `alias docker=podman` and keep their habits. On Fedora, the `podman-docker` package installs a `docker` command that runs Podman.
- **Containerfiles.** `podman build` reads a Dockerfile as it is. Podman also looks for a file called `Containerfile`, which uses the same format.
- **The API.** Podman can serve an API that is compatible with the Docker API, through `podman system service` or the `podman.socket` systemd unit. Tools that talk to Docker over its socket, such as Docker Compose, can talk to Podman this way. `podman compose` runs a Compose tool against Podman for you.

## What is different

The differences come from Podman's design:

- **No daemon.** There is no service to start before you run a container. Each `podman` command is a short-lived process.
- **Rootless by default.** You run Podman as your normal user, without `sudo` and without a special group. The `docker` group, which in practice gives root rights, has no counterpart.
- **One store per user.** Each user has their own images and containers, and root has a separate store. `podman ps` and `sudo podman ps` show different lists.
- **Short names.** Docker always adds `docker.io` to a short image name such as `nginx`. Podman uses the list of search registries in `registries.conf`, and it may ask you which registry to use. Fully qualified names, such as `docker.io/library/nginx`, avoid the question.
- **Pods and systemd.** Podman can group containers into pods, like Kubernetes, and can run containers as systemd services. Docker has neither.

You now know that Podman reads the same images and accepts the same commands as Docker, and that its differences come from having no daemon and no root.

## Common pitfalls

> [!WARNING]
> - `alias docker=podman` changes the command, not the store. Images you pulled with Docker are not in Podman's store; pull them again.
> - A guide that adds your user to the `docker` group or starts `dockerd` does not apply to Podman. Skip those steps.
> - A short image name may make Podman ask for a registry, which breaks a script that cannot answer. Use fully qualified image names in scripts.
