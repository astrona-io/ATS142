# Version And Info

When something does not work, the first questions are always the same: which Podman version is this, and how is it set up? A guide written for another version can show flags that your version lacks. A wrong storage folder or registry list explains many strange errors. Podman answers both questions with two commands.

## The version report

Start with the version:

```sh
podman version
```

```text
Client:        Podman Engine
Version:       6.1.3
...
OS/Arch:       linux/amd64
```

The output is shortened here: it also lists the API version, the Go version, the Git commit and the build date. On Linux, the report has one section, `Client`, because the `podman` command does all the work itself. On macOS and Windows, the report also has a `Server` section: that is the Podman inside the `podman machine` virtual machine.

Most of the time you need one value, not the whole report. The `--format` flag takes a Go template, a small text pattern in which `{{.Field}}` stands for a field of the report:

```sh
podman version --format '{{.Client.Version}}'
```

```text
6.1.3
```

`.Client.Version` picks the field `Version` inside the section `Client`. A script can save or compare this one line.

## The host report

`podman info` prints a much longer report in YAML (a text format of keys and values). It describes the host, the store and the registries. The report has several top-level parts:

- `host`: the kernel, the operating system, the runtime (`crun`), conmon, the network tools and whether Podman runs rootless;
- `store`: where images and containers live, and how many there are;
- `registries`: the registries Podman searches for short image names;
- `version`: the same data as `podman version`.

Read the whole report once, then pick single fields with `--format`. The rootless flag you already know:

```sh
podman info --format '{{.Host.Security.Rootless}}'
```

```text
true
```

## Where your images and containers live

The store is the folder where Podman keeps image layers and container files. Its main folder is called the graph root. Ask for it:

```sh
podman info --format '{{.Store.GraphRoot}}'
```

```text
/home/student/.local/share/containers/storage
```

The store sits in your home directory, under `.local/share/containers`. That is why you need no root rights to run containers: Podman writes only to folders you own. Root uses a different store, `/var/lib/containers/storage`. The two stores never share images or containers.

![Diagram: student's podman uses /home/student/.local/share/containers/storage, while sudo podman uses /var/lib/containers/storage; the two stores do not share images or containers](images/two-stores.svg)

The drawing shows the two stores side by side. The same image can exist in both, as two separate copies.

## Which registries Podman searches

A registry is a server that stores images, such as `quay.io` or `docker.io`. A full image name starts with the registry: `quay.io/podman/hello:latest`. A short name such as `hello` leaves the registry out, and Podman must choose one. The list it chooses from is the search list, the key `unqualified-search-registries` in the settings file `registries.conf` or in one of its drop-in files. On Fedora, the list sits in `/usr/share/containers/registries.conf.d/00-vendor.conf`. Print the list, one registry per line:

```sh
podman info --format '{{range index .Registries "search"}}{{.}}{{"\n"}}{{end}}'
```

```text
registry.fedoraproject.org
registry.access.redhat.com
docker.io
```

The template walks through the list (`range`) and prints each entry followed by a new line. Fedora searches its own registries first. Other systems ship other lists, so always check yours. A user can change the list for their own Podman with a small settings file in the home folder; the module on configuration files shows how.

Because the same short name can exist on several registries, Podman asks you which one to use when it runs in a terminal. This course always writes full image names, so you never need to answer that question.

## Save a value to a file

A support request or a lab often asks you to save a value. The shell's `>` writes the output of a command to a file:

```sh
mkdir -p ~/podman-facts
podman version --format '{{.Client.Version}}' > ~/podman-facts/version.txt
cat ~/podman-facts/version.txt
```

```text
6.1.3
```

You can now read the version, the store folder and the search registries, and you can save each one in a file. What is still open is what happens in that store when you pull and run an image.

## Common pitfalls

> [!WARNING]
> - Field names in `--format` are case-sensitive: `{{.Store.GraphRoot}}` works, `{{.store.graphroot}}` fails.
> - Use single quotes around a template, so the shell does not change `{{` or `"`.
> - `sudo podman info` describes root's store, not yours. Run `podman info` as yourself.
> - The search list can come from several files. Check `podman info` instead of reading one file.
