# Install Podman On Windows

Like macOS, Windows cannot run Linux containers by itself. Podman for Windows runs them inside a Linux virtual machine, and the `podman` command on Windows sends its requests there. This part prepares Windows for that virtual machine and installs the command.

## What you need

Current Podman releases support Windows 11. Windows 10 is no longer supported. Podman can run its virtual machine in one of two ways, called providers:

| Provider | What it uses | Needs |
| --- | --- | --- |
| WSL 2 (the default) | Windows Subsystem for Linux, the Linux layer built into Windows | Any edition of Windows 11, with WSL installed |
| Hyper-V | The Windows hypervisor, which runs full virtual machines | Windows 11 Pro, Enterprise or Education, and administrator rights for setup |

Choose WSL 2 unless you have a reason not to. It works on every edition and needs no administrator rights once WSL is installed. Hyper-V suits companies that block WSL, or that already manage Hyper-V virtual machines.

## Prepare WSL

The Podman installer does not install WSL for you. Open PowerShell as administrator, install WSL and restart Windows:

```powershell
wsl --install
```

After the restart, check that WSL is current, because Podman needs a recent WSL version:

```powershell
wsl --update
wsl --version
```

If you choose Hyper-V instead, enable it in an administrator PowerShell and restart:

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All
```

## Install with the official installer

The Podman project publishes a Windows installer (an `.msi` file) with every release, for 64-bit Intel and AMD computers (`amd64`) and for Arm computers (`arm64`). Get it from the download link on podman.io or from the release page of the Podman repository on GitHub, for example `podman-installer-windows-amd64.msi`.

Run the file. The installer asks for the scope of the install:

- **Just for you** (the default) needs no administrator rights and installs to `%LOCALAPPDATA%\Programs\Podman`.
- **For all users** needs administrator rights and installs to `%PROGRAMFILES%\Podman`.

It also asks which provider new machines use, WSL or Hyper-V. Open a new terminal, so it picks up the new `PATH`, and check the command:

```powershell
podman --version
```

## Install with winget

`winget`, the package manager built into Windows, also knows Podman under the id `RedHat.Podman`:

```powershell
winget install RedHat.Podman
```

The winget package can lag behind the newest release, so compare `podman --version` with the version on podman.io. At the time of writing, winget offers an older major version than the installer on the release page.

## Update and uninstall

To update, run the newer installer over the old install. To uninstall, first remove your virtual machines with `podman machine reset`, then remove Podman under **Settings > Apps > Installed apps**. The uninstaller does not remove machines or their data.

You now have the `podman` command on Windows. It needs a Podman machine before it can run a container.

## Common pitfalls

> [!WARNING]
> - `podman machine init` fails when WSL is missing or too old. Run `wsl --install` or `wsl --update` as administrator first.
> - Hyper-V is not available on Windows 11 Home. Use the WSL provider there.
> - Uninstalling Podman leaves the machines behind. Run `podman machine reset` before you uninstall.
