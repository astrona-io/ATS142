# The Containers Tool Family

Podman shares its images, storage and settings with a family of other open source tools and libraries. Each one has a single job, and several of them run every time you start a container. This module names the family and says what each member does, so that you can pick the right tool and read error messages that name one of them.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- say what Podman, Buildah, Skopeo and CRI-O are each for;
- name the image, storage and common libraries and the settings file each one reads;
- explain why an image that Buildah builds appears in Podman at once;
- name the OCI runtime, conmon, Netavark, aardvark-dns and pasta, and say what each does when a container runs.

## How the module is laid out

You start with **Build And Move Images**, which covers the tools that build, copy and serve images and the libraries they share. **Under `podman run`** then names the small programs that create a container, watch it and connect it to the network.

## Before you start

It helps to know what an image and a registry are, and that Podman starts each container without a daemon.
