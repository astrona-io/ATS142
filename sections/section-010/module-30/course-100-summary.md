# Summary

`podman version` prints the version report. On Linux it has only a `Client` section, because the `podman` command does all the work itself; on macOS and Windows a `Server` section describes the Podman inside the `podman machine` virtual machine. `podman info` prints the longer host report in YAML, with the parts `host`, `store`, `registries` and `version`.

The `--format` flag takes a Go template and prints single fields: `{{.Client.Version}}` for the version, `{{.Store.GraphRoot}}` for the store folder and `{{.Host.Security.Rootless}}` for the rootless flag. Field names are case-sensitive, and single quotes keep the shell away from the template. The shell's `>` saves the result in a file.

A rootless user keeps images and containers in `~/.local/share/containers/storage`; root uses `/var/lib/containers/storage`, and the two stores share nothing. Short image names are resolved with the search list in `/etc/containers/registries.conf` (`unqualified-search-registries`), which a personal `~/.config/containers/registries.conf` can replace. Full image names avoid the question of which registry to use.

An image goes through a short life on your machine: `podman pull` stores it, `podman run` creates a container from it, `podman logs` reads the saved output of the container even after it stopped, `podman rm` removes the container and `podman rmi` removes the image once no container uses it. `podman run --rm` removes the container when it stops.

Key facts to remember:

- `podman ps -a` lists stopped containers; `podman ps` lists running ones only.
- `podman info --format '{{.Store.GraphRoot}}'` prints your store folder.
- Remove the container before the image.

<!-- astrona:playground:destroy -->
