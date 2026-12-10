# Install Podman And Run A Rootless Container

You start on a fresh Fedora 45 machine as `student`. SELinux is enforcing and Podman is not installed.

1. Install the `podman` package, so `student` can run `podman --version`.
2. As `student`, without `sudo`, run a container named `hello-142` from the image `quay.io/podman/hello:latest`. It must finish with exit code 0 and stay in the container list.
3. Root's container store must not have a container named `hello-142`.

Do not turn SELinux off and do not remove the container when it stops.
