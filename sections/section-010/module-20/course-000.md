# Where Podman Comes From

Podman did not appear from nowhere. It started as a small tool inside a Kubernetes project, grew into a container engine of its own, and is now looked after by a neutral foundation. This history explains the design choices you meet on every page of this course: no daemon, no root and close ties to systemd.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain how Podman started as kpod inside the CRI-O project and why it was renamed;
- name the design choices of Podman and the reasons behind them;
- name the main milestones of Podman's major versions;
- explain what the CNCF is, what its Sandbox, Incubating and Graduated levels mean, and which Podman projects joined it.

## How the module is laid out

You start with **From kpod To Podman**, which follows the tool from its first repository to its current major version. **Podman In The CNCF** then explains the foundation that looks after Podman today and what the move changed.

## Before you start

You need no container knowledge for this module. It helps to know that a container is an isolated process started from an image, and that Kubernetes is a system that runs containers on many machines.
