# Build And Move Images

Podman is not a single program that does everything. It is one tool in a small family of open source tools and libraries that share the same images, the same storage and the same settings. Knowing the family helps you choose the right tool and read error messages that name a library instead of Podman. This part covers the tools that build, copy and serve images, and the libraries they share.

## Three tools for people, one for Kubernetes

Each tool of the family has one main job. All of them read and write OCI images, the open standard format for container images.

- **Podman** runs and manages containers, pods, images, volumes and networks. It is the tool you use every day.
- **Buildah** builds images. It reads a Containerfile (the same format as a Dockerfile) or lets you build an image step by step with shell commands such as `buildah from`, `buildah run` and `buildah commit`. `podman build` uses the Buildah code inside Podman, so you need the separate `buildah` command only for scripted, step-by-step builds.
- **Skopeo** inspects, copies and signs images without running them. `skopeo inspect` reads the details of an image straight from the registry, without pulling all its layers. `skopeo copy` copies an image from one registry to another, or to a directory or an archive file, with no container and no local image store in between.
- **CRI-O** runs containers for Kubernetes. The kubelet, the Kubernetes agent on every node, talks to CRI-O through the Container Runtime Interface (CRI). CRI-O is not meant to be used by hand; on a Kubernetes node it does the job that Podman does on your laptop.

None of these tools needs a daemon for its own work, and Podman, Buildah and Skopeo all work rootless.

## The shared libraries

The tools agree with each other because they share three Go libraries:

- **containers/image** pulls, pushes, copies and inspects images, and checks signatures. It reads `registries.conf`, the file that lists registries, mirrors and short-name aliases, and `policy.json`, the file that says which images you trust.
- **containers/storage** keeps image layers and container file systems on disk. It reads `storage.conf`, which sets the storage driver (usually `overlay`) and the storage paths.
- **containers/common** holds the code and settings that the tools have in common, such as `containers.conf`, the main settings file for Podman and Buildah.

The three libraries now live together in one repository called container-libs. The tools import them under the `go.podman.io` name.

Because the tools share storage, an image that Buildah builds as your user appears right away in `podman images` for the same user. No export or import step is needed. The same is true for the settings: a mirror you add to `registries.conf` works for `podman pull`, `buildah from` and `skopeo copy` alike.

You now know the tools that build, copy and serve images, and the three libraries that keep them in step. The open question is which small programs do the work when a container actually runs.

## Common pitfalls

> [!WARNING]
> - `skopeo copy` does not put the image into your Podman store unless you name the store as the target. To use an image in a container, pull it with Podman or copy it to `containers-storage:`.
> - Buildah and Podman share storage per user. An image built with `sudo buildah` is in the root store, so your normal user does not see it.
> - CRI-O is for Kubernetes nodes. Installing it on a workstation does not give you a command to run containers by hand.
