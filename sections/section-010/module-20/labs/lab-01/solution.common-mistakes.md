---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Install Podman And Run A Rootless Container — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Running the container with sudo

Symptom: `rootless-hello` fails with "student has no container named hello-142", and `no-root-container` fails too.

`sudo podman run` creates the container in root's store. Remove it there and run it again as yourself:

```sh
sudo podman rm hello-142
podman run --name hello-142 quay.io/podman/hello:latest
```

## Using --rm

Symptom: `rootless-hello` fails with "student has no container named hello-142".

`podman run --rm` deletes the container as soon as it stops. Run the command again without `--rm`.

## A different name or image

Symptom: `rootless-hello` fails because the container is missing or uses the wrong image.

The check looks for the exact name `hello-142` and the image `quay.io/podman/hello:latest`. If a container with the name already exists, remove it first with `podman rm hello-142`, then run it again with the right image.

## Turning SELinux off

Symptom: nothing in the checks, but the machine is less safe, and other labs expect `Enforcing`.

Podman on Fedora works with SELinux in enforcing mode. If you ran `sudo setenforce 0`, turn it back on with `sudo setenforce 1`.
