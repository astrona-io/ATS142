# Summary

Podman Desktop is a free graphical application for Podman. It does not replace Podman: it talks to the same engine as the `podman` command, so a container started in one shows up in the other.

On macOS, install it from the `.dmg` and drag it into **Applications**; the Homebrew cask exists but is not recommended. On Windows, use the installer or `winget install RedHat.Podman-Desktop`. On Linux, install Podman from your distribution first, then the Flatpak `io.podman_desktop.PodmanDesktop` from Flathub.

On macOS and Windows, the onboarding installs Podman if needed, creates and starts a Podman machine, and offers the `kubectl` and Compose tools. **Settings > Resources** shows the machine and lets you set it up later.

The main pages are **Dashboard**, **Containers**, **Pods**, **Images**, **Volumes**, **Kubernetes**, **Extensions** and **Settings**. Extensions such as Compose, Kind, Minikube and Kubectl CLI ship with the app, and more are in the catalog.

Key facts to remember:

- One engine: deleting something in the app deletes it for `podman` too.
- An empty app often means a stopped Podman machine.
