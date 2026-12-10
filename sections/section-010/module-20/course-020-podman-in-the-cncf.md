# Podman In The CNCF

For its first years, Podman lived in the `containers` organization on GitHub, and most of its maintainers worked at Red Hat. A project that depends on one company raises a fair question for its users: what happens if that company changes its plans? Moving a project to a neutral foundation is the usual answer. This part explains what the Cloud Native Computing Foundation is, which Podman projects joined it, and what that changes for you.

## The Cloud Native Computing Foundation

The Cloud Native Computing Foundation (CNCF) is a non-profit foundation that is part of the Linux Foundation. It owns the names, the code repositories and other assets of open source projects such as Kubernetes, so that no single company controls them. The projects keep their own maintainers, and the CNCF provides neutral rules, legal help and infrastructure.

A project in the CNCF has one of three maturity levels. The Technical Oversight Committee (TOC), the CNCF group that reviews projects, moves a project to the next level when it meets the criteria:

- **Sandbox:** the entry level, for experimental projects that are not yet widely tested in production.
- **Incubating:** projects that a small number of users run successfully in production, with a healthy group of contributors.
- **Graduated:** projects that are stable, widely adopted and ready for production, with many contributors.

The level says how far the project has come inside the CNCF. It is not a grade of the code itself: a project can be widely used before it joins and still start at the Sandbox level.

## Four projects, one application

On 14 November 2024, four related projects applied for the CNCF Sandbox on the same day:

- **Podman Container Tools:** Podman, Buildah and Skopeo, together with the libraries and helpers they share, such as netavark, aardvark-dns, conmon and the image, storage and common libraries.
- **Podman Desktop:** the graphical application for Podman on Linux, macOS and Windows.
- **bootc:** a tool that builds and updates a whole operating system from a container image.
- **composefs:** a file system for Linux that mounts read-only images and checks their content.

The TOC accepted all four on 21 January 2025. Podman and Podman Desktop are CNCF Sandbox projects since then.

## What changed for users

Joining the CNCF did not change how Podman works. The commands, the files and the license stayed the same. Podman is licensed under the Apache License 2.0, an open source license that lets anyone use, change and share the code, also in commercial products.

The code moved later. With the Podman 6.0 release in 2026, the Podman, Buildah and Skopeo repositories moved to a new GitHub organization owned by the CNCF, `podman-container-tools`. The shared container libraries followed as subprojects, and links to the old `containers` organization on GitHub redirect to the new place. The Go module of Podman, the name other Go programs use to import its code, is now `go.podman.io/podman/v6`. Podman Desktop has its own organization, `podman-desktop`.

The project rules are written down in a governance document in the community repository of the organization, and the maintainers file lists who may approve changes. At the time of writing, that list includes maintainers from companies other than Red Hat, such as SUSE.

You now know where Podman comes from and who looks after it today: a CNCF Sandbox project in its own organization, under the Apache License 2.0. The open question is what the tools around Podman do, which joined the CNCF with it.

## Common pitfalls

> [!WARNING]
> - Sandbox is a CNCF maturity level, not a quality label. It says how far a project has come inside the CNCF.
> - Old links and scripts that use the `containers` organization on GitHub still work because GitHub redirects them, but new links should use the new organization.
> - The move to the CNCF did not change any Podman command or file. A guide does not become wrong because it names the old repository.
