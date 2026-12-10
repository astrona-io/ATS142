# Where Podman Reads Its Settings

Podman has no daemon with one settings file. Every `podman` command reads a few small text files when it starts, and those files decide which registries it searches, where it stores images and how it logs events. This part names those files, shows where each one lives and explains which copy wins when there is more than one.

## The four files

Podman and the other tools of its family share four settings files. All of them are plain text:

| File | What it decides | Format |
| --- | --- | --- |
| `containers.conf` | How Podman runs containers: the default runtime, the event log, the network helpers and many defaults of `podman run` | TOML |
| `registries.conf` | Which registries Podman searches for short image names, and which registries are blocked, insecure or mirrored | TOML |
| `storage.conf` | Where images and containers are stored, and with which storage driver | TOML |
| `policy.json` | Which images Podman trusts, for example only signed images from one registry | JSON |

TOML (Tom's Obvious Minimal Language) is a simple settings format: `key = value` lines, grouped under table names in square brackets, such as `[engine]`.

## Three places, three owners

Each file can exist in up to three places. Each place belongs to someone else:

| Place | Who writes it | Example |
| --- | --- | --- |
| `/usr/share/containers/` | The package of your distribution | `/usr/share/containers/containers.conf` |
| `/etc/containers/` | The administrator of the machine | `/etc/containers/registries.conf` |
| `~/.config/containers/` | You, for your own rootless Podman | `~/.config/containers/containers.conf` |

The rule for which copy counts is simple: the copy in your home folder wins over `/etc/containers`, and `/etc/containers` wins over `/usr/share/containers`. A package update may replace the files in `/usr/share/containers`, so never edit them. Root's Podman never reads files in your home folder, so a change there touches only your own containers.

Look at what exists on your machine:

```sh
command ls /usr/share/containers /etc/containers
command ls ~/.config/containers
```

On a fresh account, the last command fails because the folder does not exist yet. That is normal: without your own files, Podman uses the system files.

## Main files and drop-in folders

For `containers.conf` and `registries.conf`, Podman uses one main file, the copy with the highest priority that exists. On top of it, it reads drop-in files: small files in a folder named after the main file with `.d` at the end, such as `/etc/containers/registries.conf.d/` or `~/.config/containers/containers.conf.d/`. Podman reads the drop-in files in alphabetical order, and each one changes only the keys it sets.

That is why a distribution or a tool often adds a drop-in file instead of editing the main file. On Fedora, for example, `/etc/containers/registries.conf.d/` holds files with short-name aliases, which map a short name such as `busybox` to a full image name. `registries.conf` has one more rule: once you have your own `~/.config/containers/registries.conf`, Podman reads only your drop-in folder, `~/.config/containers/registries.conf.d/`, and skips the system one.

`policy.json` has no drop-in folder. Podman uses exactly one copy: `~/.config/containers/policy.json` if it exists, otherwise `/etc/containers/policy.json`.

## Ask Podman what it uses

`podman info` reports the values Podman really uses, after it has read every file. Three fields are worth knowing:

```sh
podman info --format '{{.Store.ConfigFile}}'
podman info --format '{{.Registries.search}}'
podman info --format '{{.Host.EventLogger}}'
```

The first prints the path of the `storage.conf` file Podman read, the second the list of search registries, and the third where Podman writes its events. When a setting does not seem to work, compare what you wrote in a file with what `podman info` reports.

Environment variables can point Podman at other files for one shell. `CONTAINERS_CONF` names a different `containers.conf`, and `CONTAINERS_REGISTRIES_CONF` a different `registries.conf`. Scripts use them for tests; for everyday work, use the files in your home folder.

You now know which files hold the settings of Podman, where each copy lives and which copy wins.

## Common pitfalls

> [!WARNING]
> - Editing a file in `/usr/share/containers` works until the next package update replaces it. Put your changes in `/etc/containers` or in your home folder.
> - A change in `~/.config/containers` does nothing for `sudo podman`. Root reads only the system files.
> - A leftover `CONTAINERS_CONF` variable in your shell makes Podman ignore your normal files. Check `env | grep CONTAINERS` when a setting has no effect.
