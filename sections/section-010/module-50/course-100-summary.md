# Summary

Podman and Docker use the same OCI images and the same registries, and most commands have the same name and flags. `podman build` reads a Dockerfile or a Containerfile. Podman can serve a Docker-compatible API through `podman system service` or `podman.socket`, so tools such as Docker Compose work with it, and `podman compose` runs a Compose tool for you.

The differences come from the design. Podman has no daemon, runs rootless by default without a `docker` group, and keeps one store per user. It resolves short image names through the search registries in `registries.conf` and may ask which one to use. It can also group containers into pods and run them as systemd services.

Key facts to remember:

- Same images, same registries, mostly the same commands.
- `alias docker=podman` changes the command, not the store.
- Use fully qualified image names in scripts.
