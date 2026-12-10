# From kpod To Podman

Every tool is shaped by the problem it was built to solve. Podman did not start as a replacement for another container tool. It started as a small helper inside a Kubernetes project and grew into a full container engine. Knowing where it comes from explains why it works the way it does: no daemon, rootless by default and close to systemd.

This part follows Podman from its first lines of code to its current major version.

## A helper inside CRI-O

Kubernetes is a system that runs containers on many machines at once. On each machine, a program called the kubelet asks a container engine to start and stop containers. CRI-O is a container engine made for exactly this job: it speaks the Container Runtime Interface (CRI), the protocol the kubelet uses.

The CRI-O project also carried a small command-line tool for people, called kpod. It worked with the same images and containers as CRI-O. In November 2017, the team moved kpod out of the CRI-O project into a repository of its own, so it could grow on its own. They named the repository after its library, libpod.

The name kpod did not last. By February 2018, the tool was called Podman, short for "pod manager", because it can group containers into pods the way Kubernetes does. The first tagged release, version 0.2.1, came out the same month. The library kept the name libpod, and Podman is the command-line tool built on top of it.

## The design choices

The Podman team made a few choices early, and they still define the tool today:

- **No daemon.** Podman uses a fork and exec model: the `podman` command starts the container runtime as a normal child process and then exits. No background service has to run first.
- **Audit and limits on the real user.** Because a container is a child of the `podman` process that the user started, the Linux audit system records the real user, and that user's control group and security limits apply to the container.
- **Rootless.** A normal user can run containers without administrator rights.
- **systemd friendly.** A container is a normal process, so systemd can start it, watch it and pass it a socket, without a daemon in between.

Podman 1.0 came out in January 2019. Its announcement stressed the daemonless fork and exec model and rootless use for most commands. In May 2019, Red Hat Enterprise Linux (RHEL) 8 shipped Podman, Buildah and Skopeo as its fully supported container tools.

## Major versions

Since 1.0, each major version of Podman added one or two big features. A major version is a release that may change or remove old behavior, so its number goes up by one.

| Version | Released | What it added |
| --- | --- | --- |
| 1.0 | January 2019 | First stable release: daemonless, rootless for most commands |
| 2.0 | June 2020 | A REST API and a remote client built on it; the repository was renamed from `libpod` to `podman` |
| 3.0 | February 2021 | First support for Docker Compose |
| 4.0 | February 2022 | Netavark for container networks; WSL 2 as the virtual machine provider on Windows |
| 5.0 | March 2024 | `pasta` as the default for rootless networks; Apple's hypervisor on macOS |
| 6.0 | June 2026 | libkrun as the default virtual machine provider on macOS; Intel Macs are no longer supported |

![Diagram: a vertical timeline of Podman from kpod in November 2017 to Podman 6.0 in June 2026](images/podman-timeline.svg)

The drawing puts the releases and the other milestones on one line, from the move out of CRI-O to the CNCF.

You now know that Podman began as kpod, a command-line tool inside CRI-O, and became a daemonless, rootless container engine with its own releases. The open question is who looks after it today.

## Common pitfalls

> [!WARNING]
> - Podman is not a fork of another container tool. It began inside CRI-O and has its own code base.
> - `libpod` is the name of Podman's library and its old repository name. It is not a second tool you need to install.
> - Guides written for an old major version may use options that changed. Check the version in a guide against `podman --version`.
