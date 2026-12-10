# Summary

Podman runs containers, Buildah builds images, Skopeo inspects and copies images without running them, and CRI-O runs containers for the Kubernetes kubelet. They agree because they share three libraries: containers/image (pulls and pushes, reads `registries.conf` and `policy.json`), containers/storage (layers on disk, reads `storage.conf`) and containers/common (shared code and `containers.conf`). The libraries now live together in the container-libs repository. Because storage is shared per user, an image that Buildah builds appears in `podman images` right away.

When a container runs, an OCI runtime creates it: crun by default, or runc. conmon stays next to each container and keeps its output and exit code. Netavark sets up Podman networks, aardvark-dns resolves container names on networks you create, and pasta from the passt project connects rootless containers to the outside network.

Key facts to remember:

- Podman runs, Buildah builds, Skopeo copies, CRI-O serves Kubernetes.
- image, storage and common: the shared libraries.
- crun or runc create; conmon watches.
- Netavark, aardvark-dns and pasta handle networking.
