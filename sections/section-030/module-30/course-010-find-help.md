# Find Help

Podman has dozens of commands and many more options. Nobody remembers all of them, and you do not need to: Podman carries its own help, and every command has a manual page. This part shows the three places to look, from the quickest to the most complete.

## podman help and --help

`podman help` lists the main commands with one line each. `podman --help` prints the same list:

```sh
podman help
```

Every command and subcommand also takes `--help`. It prints what the command does, how to call it, a few examples and every option with a short description:

```sh
podman ps --help
podman system --help
```

`podman system --help` lists the subcommands of `podman system`, and `podman system df --help` would describe one of them. Read the `Usage:` line first: it shows which parts are required and which are optional, in square brackets.

`--help` is the fastest way to answer questions like "what is the long name of `-a`?" or "does this option take a value?". To find one option in a long list, filter the help text:

```sh
podman events --help | grep -- --since
```

The `--` tells `grep` that `--since` is the text to search for, not an option of `grep`.

## Manual pages

Each Podman command has a manual page (a man page), the longer reference that `man` shows in the terminal. The page name is the command with dashes:

```sh
man podman-run
man podman-events
```

Inside `man`, press `/` and type a word to search, `n` for the next match and `q` to quit. The settings files have man pages too, in section 5 of the manual, which holds file formats: `man 5 containers.conf` and `man 5 containers-registries.conf`.

Some minimal systems leave out man pages to save space. If `man podman-run` says there is no manual entry, use `--help`, or read the same pages online at docs.podman.io, the official Podman documentation.

## Which help to use

Each source answers a different question:

| Question | Where to look |
| --- | --- |
| Which command does this job? | `podman help`, or `podman <command> --help` for subcommands |
| Which options does this command take? | `podman <command> --help` |
| What exactly does an option do, and what are its limits? | `man podman-<command>` |
| Which keys does a settings file know? | `man 5 containers.conf` and the other section 5 pages |

The help text and the man pages on your machine match the Podman version you run. Pages online may describe a newer version, with options yours does not have yet.

You now know how to find any command, option or setting without leaving the terminal.

## Common pitfalls

> [!WARNING]
> - `man podman run` with a space opens two pages, `podman` and `run`. Use the dash: `man podman-run`.
> - `grep --since` treats `--since` as an option of `grep`. Put `--` before the search text.
> - An answer found online may be for another Podman version. Check `podman --version` and the local help.
