---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Install Podman On Ubuntu For An Older Account — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Installing without recommended packages

Symptom: `passt-installed` fails with "The passt package is not installed".

`apt-get install --no-install-recommends podman` skips `passt`. Install it on its own:

```sh
sudo apt-get install -y passt
```

## Forgetting podman system migrate

Symptom: `subordinate-ids` fails with "Podman does not map the subordinate IDs yet".

If you ran a `podman` command before you added the ranges, Podman still holds the old namespace. Run `podman system migrate`, then check `podman unshare cat /proc/self/uid_map` again.

## A range that is too small or only in one file

Symptom: `subordinate-ids` fails and names `/etc/subuid` or `/etc/subgid`.

The range needs 65536 or more IDs in both files. Add the missing one with `sudo usermod --add-subuids` or `--add-subgids`.

## Running the container with sudo or --rm

Symptom: `rootless-hello` fails with "student has no container named hello-142".

`sudo podman run` puts the container in root's store, and `--rm` deletes it when it stops. Run the command again as `student`, without either.
