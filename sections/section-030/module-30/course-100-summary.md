# Summary

Podman carries its own help. `podman help` lists the commands, and `--help` after any command or subcommand prints its usage, examples and options. Filter long help text with `grep --`. The man pages, such as `man podman-run` and `man 5 containers.conf`, hold the full reference and match the version you run; docs.podman.io has the same pages online.

`podman system` groups the commands that look after Podman itself: `info` for the full report, `connection list` for remote engines, `df` for disk use, `migrate` after settings changes, and `prune` and `reset`, which delete data.

Every `podman` command writes events when it changes something, such as `start` and `died` for a container. `podman events` prints them; `--stream=false` prints past events and stops, and `--since`, `--until` and `--filter` narrow the list. `podman info` shows the event logger, usually `journald`, set by `events_logger` in `containers.conf`.

Key facts to remember:

- `podman events` waits for new events unless you add `--stream=false`.
- `podman system reset` removes every container, image and volume of your user.

<!-- astrona:playground:destroy -->
