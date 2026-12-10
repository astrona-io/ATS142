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
| `/etc/containers/` | The administrator of the machine | `/etc/containers/containers.conf` |
| `~/.config/containers/` | You, for your own rootless Podman | `~/.config/containers/containers.conf` |

For the main file, the rule is simple: Podman uses only the first copy it finds. It looks in your home folder first, then in `/etc/containers`, then in `/usr/share/containers`. A package update may replace the files in `/usr/share/containers`, so never edit them. Root's Podman never reads files in your home folder, so a change there touches only your own containers.

Look at what exists on your machine:

```sh
command ls /usr/share/containers /etc/containers
command ls ~/.config/containers
```

On a fresh account, the last command fails because the folder does not exist yet. That is normal: without your own files, Podman uses the system files. On Fedora, `/etc/containers` holds mostly empty folders at the time of writing, and the real defaults sit in `/usr/share/containers`. Other distributions ship more files in `/etc/containers`, so always look on your own machine.

## Main files and drop-in folders

For `containers.conf` and `registries.conf`, the main file is only the start. Podman also reads drop-in files: small files in a folder named after the main file with `.d` at the end, such as `~/.config/containers/registries.conf.d/` or `/usr/share/containers/containers.conf.d/`. A drop-in file must end in `.conf`; Podman ignores every other file in the folder.

Podman handles them in three steps:

1. It reads the main file, the first copy it finds.
2. It collects the drop-in files from the `.d` folders in your home folder, in `/etc/containers` and in `/usr/share/containers`, and sorts them by file name. The folder does not matter for the order, only the name. When two folders hold a file with the same name, Podman uses only the one in the folder it looks at first, so your own file of that name hides the system one.
3. It reads the drop-in files in that order. Every key in a file overrides the same key from the main file and from the files before it. Keys a file does not set keep their earlier value.

That is why a distribution or a tool usually adds a drop-in file instead of editing the main file. On Fedora, for example, the search registries come from the drop-in file `/usr/share/containers/registries.conf.d/00-vendor.conf`, and another drop-in file holds short-name aliases, which map a short name such as `busybox` to a full image name.

The order has one important result: a key in any drop-in file wins over the same key in every main file, even your own. On Fedora, a user `registries.conf` with its own search list therefore changes nothing, because `00-vendor.conf` sets the list again after it. To change a key that a system drop-in file sets, write your own drop-in file with a name that sorts after it, such as `50-mine.conf`.

`policy.json` has no drop-in folder. Podman uses exactly one copy: `~/.config/containers/policy.json` if it exists, otherwise `/etc/containers/policy.json`, otherwise `/usr/share/containers/policy.json`.

## Ask Podman what it uses

`podman info` reports the values Podman really uses, after it has read every file. Three fields are worth knowing:

```sh
podman info --format '{{.Store.ConfigFile}}'
podman info --format '{{.Registries.search}}'
podman info --format '{{.Host.EventLogger}}'
```

The first prints the path of the `storage.conf` file Podman read, the second the list of search registries, and the third where Podman writes its events. When a setting does not seem to work, compare what you wrote in a file with what `podman info` reports.

Environment variables can point Podman at other files for one shell. `CONTAINERS_CONF` names a different `containers.conf`, and `CONTAINERS_REGISTRIES_CONF` a different `registries.conf`; with that variable set, Podman reads no drop-in files for `registries.conf` at all. Scripts use them for tests; for everyday work, use the files in your home folder.

You now know which files hold the settings of Podman, where each copy lives, and in which order Podman reads the main files and the drop-in files.

## Common pitfalls

> [!WARNING]
> - Editing a file in `/usr/share/containers` works until the next package update replaces it. Put your changes in `/etc/containers` or in your home folder.
> - A key in a user main file loses against the same key in any drop-in file, including a system one. When a change in `~/.config/containers/registries.conf` has no effect, look for the key in the `.d` folders and use a drop-in file of your own.
> - A change in `~/.config/containers` does nothing for `sudo podman`. Root reads only the system files.
> - A leftover `CONTAINERS_CONF` variable in your shell makes Podman ignore your normal files. Check `env | grep CONTAINERS` when a setting has no effect.
