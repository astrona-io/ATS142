# Summary

Podman began in 2017 as kpod, a command-line tool inside CRI-O, the container engine that the Kubernetes kubelet uses. In November 2017 it moved into a repository of its own, named libpod after its library, and by February 2018 it was called Podman, short for "pod manager". Podman 1.0 came out in January 2019, and Red Hat Enterprise Linux 8 shipped Podman, Buildah and Skopeo in May 2019.

The early design choices still define Podman: a fork and exec model with no daemon, audit records and limits that follow the real user, rootless containers and close ties to systemd. Each major version since then added big features, such as the REST API in 2.0, Docker Compose support in 3.0, Netavark and WSL 2 in 4.0, `pasta` in 5.0 and libkrun on macOS in 6.0.

The Cloud Native Computing Foundation (CNCF) is a neutral foundation for open source projects, with the maturity levels Sandbox, Incubating and Graduated. Podman Container Tools (Podman, Buildah, Skopeo and their shared libraries), Podman Desktop, bootc and composefs applied together in November 2024 and joined the CNCF Sandbox in January 2025. With Podman 6.0, the repositories moved to the CNCF-owned `podman-container-tools` organization on GitHub. Podman stays under the Apache License 2.0, and no command changed.

Key facts to remember:

- kpod, then libpod, then Podman: "pod manager".
- Podman 1.0: January 2019.
- CNCF Sandbox: accepted January 2025.
- License: Apache License 2.0.
