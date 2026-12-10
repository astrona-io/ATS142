# Install Podman Desktop

Podman Desktop is a free graphical application for working with containers. It shows your containers, images, pods and volumes in windows and lists, and it can install Podman and create the Podman machine for you. It does not replace Podman: it talks to the same Podman engine as the `podman` command. This part installs Podman Desktop on macOS, Windows and Linux and walks through its first start.

## Install on macOS

The Podman Desktop project recommends its `.dmg` disk image, which holds one app for both Apple silicon and Intel Macs. Download it from the Podman Desktop website, open it and drag **Podman Desktop** into the **Applications** folder. Then start it from **Applications**.

Homebrew also has a cask for it, `brew install --cask podman-desktop`, but the project does not recommend it. Mixing a Podman installed by Homebrew with one installed by Podman Desktop causes problems, so keep to one source.

## Install on Windows

Download the Windows installer from the Podman Desktop website and run it. It asks whether to install for all users, which needs administrator rights, or only for you. `winget` installs it as well:

```powershell
winget install RedHat.Podman-Desktop
```

Prepare WSL or Hyper-V first, as for Podman itself, because Podman Desktop creates a Podman machine on one of them.

## Install on Linux

On Linux, Podman Desktop comes as a Flatpak, a package format that runs the same app on most distributions. Install Podman from your distribution first, because the Flatpak does not bring it. Then add the Flathub repository for your user and install the app:

```sh
flatpak remote-add --if-not-exists --user flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install --user flathub io.podman_desktop.PodmanDesktop
flatpak run io.podman_desktop.PodmanDesktop
```

On Linux, Podman Desktop uses the Podman engine of your own machine. There is no Podman machine to create.

## The first start: onboarding

On macOS and Windows, the first start offers an onboarding, a short guided setup. Choose **Start Onboarding** and follow the steps:

1. If Podman is missing, Podman Desktop installs it. On macOS it asks for your password.
2. It creates and starts a Podman machine.
3. It offers to install the `kubectl` and Compose command-line tools.
4. It opens the **Dashboard**.

You can skip the onboarding and set Podman up later: the **Dashboard** shows a notice when Podman is missing, and **Settings > Resources** has a **Setup** button on the Podman tile. **Settings > Resources** is also where you check that the Podman machine runs.

If you already installed Podman and created a machine with the `podman` command, Podman Desktop finds them and uses them. It does not create a second engine.

You now have Podman Desktop on your computer, connected to Podman.

## Common pitfalls

> [!WARNING]
> - Installing Podman Desktop with Homebrew next to the `.dmg` leads to two installs that conflict. Keep one source.
> - On Linux, the Flatpak does not install Podman. Install the `podman` package from your distribution first.
> - On Windows, Podman Desktop cannot create a machine until WSL or Hyper-V is ready.
