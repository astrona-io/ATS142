# Summary

Podman reads four settings files every time a command starts: `containers.conf` for how containers run, `registries.conf` for search registries and blocked or mirrored registries, `storage.conf` for where images and containers live, and `policy.json` for which images Podman trusts. The first three use TOML, a format of `key = value` lines grouped in tables.

Each file can exist in `/usr/share/containers` (written by the package), `/etc/containers` (written by the administrator) and `~/.config/containers` (written by you for rootless Podman). For the main file, Podman uses the first copy it finds: your home folder, then `/etc/containers`, then `/usr/share/containers`. After it, Podman reads the drop-in files from all three `.d` folders, sorted by file name, and a later file overrides earlier keys. A key in a drop-in file therefore wins over the same key in any main file; on Fedora the search list sits in the drop-in file `00-vendor.conf`. Root's Podman never reads your home folder.

To change a setting for yourself, write a small drop-in file whose name sorts after the system ones: `unqualified-search-registries` and a `[[registry]]` table with `blocked = true` in `~/.config/containers/registries.conf.d/50-probe.conf`, or `events_logger` in the `[engine]` table of `~/.config/containers/containers.conf.d/50-probe.conf`. `podman info` shows the values Podman really uses after reading every file.

Key facts to remember:

- Never edit `/usr/share/containers`; package updates replace it.
- Check every change with `podman info`, as your user and, when it matters, as root.
- Delete your own drop-in file to go back to the system settings.

<!-- astrona:playground:destroy -->
