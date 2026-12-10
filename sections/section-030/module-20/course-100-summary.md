# Summary

Podman reads four settings files every time a command starts: `containers.conf` for how containers run, `registries.conf` for search registries and blocked or mirrored registries, `storage.conf` for where images and containers live, and `policy.json` for which images Podman trusts. The first three use TOML, a format of `key = value` lines grouped in tables.

Each file can exist in `/usr/share/containers` (written by the package), `/etc/containers` (written by the administrator) and `~/.config/containers` (written by you for rootless Podman). The copy in your home folder wins, then `/etc/containers`, then `/usr/share/containers`. Drop-in folders ending in `.d` add small changes on top. A user `registries.conf` replaces the system file and the system drop-in folder for your user. Root's Podman never reads your home folder.

To change a setting for yourself, write a small file in `~/.config/containers`: `unqualified-search-registries` and a `[[registry]]` table with `blocked = true` in `registries.conf`, or `events_logger` in the `[engine]` table of `containers.conf`. `podman info` shows the values Podman really uses after reading every file.

Key facts to remember:

- Never edit `/usr/share/containers`; package updates replace it.
- Check every change with `podman info`, as your user and, when it matters, as root.
- Delete your own file to go back to the system settings.

<!-- astrona:playground:destroy -->
