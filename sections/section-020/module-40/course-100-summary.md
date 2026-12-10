# Summary

On Windows, the `podman` command talks to a Linux virtual machine. Current Podman supports Windows 11. The default provider is WSL 2, which works on every edition; Hyper-V needs Windows 11 Pro, Enterprise or Education and administrator rights for setup. The installer does not install WSL, so run `wsl --install` as administrator first and restart.

Install Podman with the official `.msi` installer from podman.io or the Podman release page, just for you or for all users, or with `winget install RedHat.Podman`, which can lag behind. `podman machine init` and `podman machine start` create and boot `podman-machine-default`, and `podman version` shows a `Client` and a `Server` block.

Change the provider in `%APPDATA%\containers\containers.conf`, with `CONTAINERS_MACHINE_PROVIDER` or with `podman machine init --provider hyperv`. Docker tools reach Podman through the named pipe `npipe:////./pipe/docker_engine`, or through `npipe:////./pipe/podman-machine-default` with `DOCKER_HOST`. Bind mounts accept `C:\Users\...` and `/c/Users/...`, and published ports answer on `localhost`.

Key facts to remember:

- Start the machine after every restart of Windows with `podman machine start`.
- Update a WSL machine with `podman machine ssh sudo dnf upgrade -y`.
- Run `podman machine reset` before you uninstall Podman.
