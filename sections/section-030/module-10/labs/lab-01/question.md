# Record The Podman Version, Store And Registries

You start as `student` on a Fedora 45 machine with Podman installed. A support team asks for three facts about your Podman setup, each in its own file in the folder `~/look-142`.

1. `~/look-142/graphroot.txt` holds the graph root (the main folder) of your own container store, as `podman info` reports it.
2. `~/look-142/registries.txt` lists the registries Podman searches for short image names, one per line, in the order Podman uses them.
3. `~/look-142/version.txt` holds the Podman client version, for example `1.2.3`, and nothing else.

Work as `student`, not as root, and do not change any Podman configuration file.
