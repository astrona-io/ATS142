# Podman Machine On Windows

The Podman machine on Windows works like the one on macOS: `podman machine init` creates a Linux virtual machine, `podman machine start` boots it, and the `podman` command sends every request there. This part creates the machine on Windows and shows what is different there: the provider, the Docker API pipe, your Windows files and how to update the machine.

## Create and start the machine

In a normal PowerShell window, create the default machine and start it:

```powershell
podman machine init
podman machine start
```

`init` downloads a Linux image and creates `podman-machine-default`. With the WSL provider, the machine is a WSL distribution; with Hyper-V, it is a Hyper-V virtual machine. Then check it the same way as on any system:

```powershell
podman machine list
podman version
podman info
podman run --rm quay.io/podman/hello:latest
```

`podman version` shows a `Client` block for Windows and a `Server` block for the Linux machine.

## Choose the provider

The installer stores your provider choice in a settings file. To change it later, set `provider` in the `[machine]` table of `%APPDATA%\containers\containers.conf`, set the environment variable `CONTAINERS_MACHINE_PROVIDER`, or pass it for one machine:

```powershell
podman machine init --provider hyperv
```

With Hyper-V, the first `podman machine init` and the last `podman machine rm` need an administrator terminal. Run `podman system hyperv-prep` once as administrator to remove that need. WSL and Hyper-V machines cannot run at the same time.

## Rootful mode

Inside the machine, Podman runs rootless by default. Switch a stopped machine to rootful mode if a tool needs it:

```powershell
podman machine stop
podman machine set --rootful
podman machine start
```

## Docker tools and the named pipe

Windows tools reach a container engine through a named pipe, a Windows way for programs to talk to each other. When the machine starts, Podman listens on the standard Docker pipe, `npipe:////./pipe/docker_engine`, if no other engine uses it. The `docker` command and Docker Compose then talk to Podman without more setup.

If Docker Desktop holds that pipe, point a tool at the Podman pipe of the machine instead:

```powershell
$env:DOCKER_HOST = 'npipe:////./pipe/podman-machine-default'
```

## Windows files and ports

A bind mount can use a Windows path. Both forms below name the same folder:

```powershell
podman run --rm -v C:\Users\me\project:/src quay.io/podman/hello:latest
podman run --rm -v /c/Users/me/project:/src quay.io/podman/hello:latest
```

A published port, such as `-p 8080:80`, answers on `http://localhost:8080` in your Windows browser. In rootless mode, the port on Windows must be above 1023.

## Update the machine

With the WSL provider, update the Linux system of the machine with its own package manager:

```powershell
podman machine ssh sudo dnf upgrade -y
```

`podman machine os upgrade` does not work for WSL machines; it works for Hyper-V machines.

You now have a working Podman machine on Windows, and you know how Docker tools, files and ports reach it.

## Common pitfalls

> [!WARNING]
> - After a restart of Windows, the machine is stopped. Run `podman machine start` before your first `podman` command.
> - With Docker Desktop running, the `docker_engine` pipe may belong to Docker. Set `DOCKER_HOST` to the Podman pipe to be sure which engine you use.
> - `podman machine rm` deletes every container, image and volume inside the machine. Save what you need first.
