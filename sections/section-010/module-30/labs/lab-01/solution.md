---
title: Terminal walkthrough
order: 10
summary: Read three fields with podman info and podman version --format and save each one in its own file.
---
# Record The Podman Version, Store And Registries — Solution

You solve this lab with three `--format` commands and the shell's `>`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

Read the two reports once, and check that the folder does not exist yet:

```sh
podman version
podman info
ls ~/look-142
```

The last command prints `ls: cannot access '/home/student/look-142': No such file or directory`. Every check fails at this point. Create the folder:

```sh
mkdir -p ~/look-142
```

## Step 2: save the graph root (check `storage-path`)

The graph root is the field `GraphRoot` in the `store` part of `podman info`:

```sh
podman info --format '{{.Store.GraphRoot}}' > ~/look-142/graphroot.txt
cat ~/look-142/graphroot.txt
```

```text
/home/student/.local/share/containers/storage
```

The check `storage-path` passes.

## Step 3: save the search registries (check `search-registries`)

The search list is the entry `search` in the `registries` part. The template prints each registry on its own line:

```sh
podman info --format '{{range index .Registries "search"}}{{.}}{{"\n"}}{{end}}' > ~/look-142/registries.txt
cat ~/look-142/registries.txt
```

```text
registry.fedoraproject.org
registry.access.redhat.com
docker.io
```

The order is the order Podman tries them. The check `search-registries` passes.

## Step 4: save the client version (check `client-version`)

```sh
podman version --format '{{.Client.Version}}' > ~/look-142/version.txt
cat ~/look-142/version.txt
```

```text
6.1.3
```

The check `client-version` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
