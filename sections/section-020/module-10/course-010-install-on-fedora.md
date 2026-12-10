# Install Podman On Fedora

A fresh Linux machine often has no container tool at all. Before you can run anything, you need the `podman` command and the small programs it relies on. On Fedora, one package brings them all. This part installs that package, checks that it works, and runs a first container as a normal user.

## Check what is there

Start by asking the shell whether it knows the `podman` command:

```sh
podman --version
```

```text
bash: podman: command not found
```

The shell found no program called `podman`, so Podman is not installed. On some Fedora editions, the shell also offers to install the package for you; answer `n` and install it yourself in the next step. Fedora needs SELinux in enforcing mode for this course, so check that too:

```sh
getenforce
```

```text
Enforcing
```

`Enforcing` means SELinux applies its rules and blocks what they do not allow. Podman on Fedora works with SELinux and labels the files of each container, so you never need to turn SELinux off.

## Install the package

On Fedora, the package manager is `dnf`. Installing software changes the system, so it needs root rights. Install Podman with `sudo`:

```sh
sudo dnf install -y podman
```

The `-y` flag answers yes to the question "Is this ok?". `dnf` installs the `podman` package and the packages it depends on. The most important ones are:

- `conmon`, the container monitor that stays next to each running container;
- `crun`, the container runtime that asks the kernel to create the container;
- `netavark` and `aardvark-dns`, which create container networks and answer name lookups inside them;
- `passt`, which gives rootless containers their network connection (its program is called `pasta`);
- `containers-common`, the shared settings files. On Fedora they sit in `/usr/share/containers`, and `/etc/containers` is left for the administrator.

This is the only step that needs `sudo`. From now on, you run Podman as yourself.

![Diagram: sudo dnf install -y podman installs podman with conmon, crun, netavark, aardvark-dns, pasta and the containers-common settings files; after that, student runs podman without sudo](images/podman-packages.svg)

The drawing shows the package and the programs that come with it. Only the install needs root.

## Check the installation

Ask Podman for its version:

```sh
podman --version
```

```text
podman version 6.1.3
```

The package manager can tell you the exact package that it installed:

```sh
rpm -q podman
```

```text
podman-6.1.3-1.fc45.x86_64
```

`fc45` means the package was built for Fedora 45, and `x86_64` is the processor type.

## Check the rootless setup

A rootless container needs a range of extra user IDs for its user namespace. Linux keeps these ranges in two files: `/etc/subuid` for user IDs and `/etc/subgid` for group IDs. Fedora adds a range for every new user automatically. Look at yours:

```sh
grep student /etc/subuid /etc/subgid
```

The command prints one line from each file. A line such as `/etc/subuid:student:524288:65536` says: the user `student` may use 65536 user IDs, starting at ID 524288. The start number depends on how many users the machine had before `student`, so yours can differ. Podman maps the IDs inside a container into this range. Without such a line, rootless Podman cannot start most images.

Now ask Podman itself whether it runs rootless:

```sh
podman info --format '{{.Host.Security.Rootless}}'
```

```text
true
```

The `--format` flag picks one field out of the long `podman info` report. `true` confirms that Podman runs as your own user, without root.

## Run your first container

Everything is ready. Run the `hello` image that the Podman project publishes:

```sh
podman run --name hello quay.io/podman/hello:latest
```

```text
!... Hello Podman World ...!

         .--"--.
       / -     - \
      / (O)   (O) \
   ~~~| -=(,Y,)=- |
    .---. /`  \   |~~
 ~/  o  o \~~~~.----. ~~
  | =(X)= |~  / (O (O) \
   ~~~~~~~  ~| =(Y_)=-  |
  ~~~~    ~~~|   U      |~~

Project:   https://github.com/containers/podman
Website:   https://podman.io
Desktop:   https://podman-desktop.io
Documents: https://docs.podman.io
YouTube:   https://youtube.com/@Podman
X/Twitter: @Podman_io
Mastodon:  @Podman_io@fosstodon.org
```

Podman found the image in your local store, so it did not download anything. The runtime created the container, the program inside printed its message, and the container stopped. The `--name hello` flag gave the container a name you can use in later commands.

The container still exists after it stopped. List all your containers, including stopped ones, with `-a`:

```sh
podman ps -a --format '{{.Names}} {{.Status}}'
```

```text
hello Exited (0) 5 seconds ago
```

`Exited (0)` means the program ended with exit code 0, which on Linux means success. The time is when it stopped, so yours differs.

Last, prove that the container belongs to you and not to root. Root has its own, separate store:

```sh
sudo podman ps -a
```

```text
CONTAINER ID  IMAGE       COMMAND     CREATED     STATUS      PORTS       NAMES
```

The list is empty. Your container lives in your home directory, and root cannot see it with `podman ps`.

You installed Podman with one `dnf` command, checked that SELinux and the user ID ranges are ready, and ran a rootless container without `sudo`. What is still open is how the same installation looks on other systems.

## Common pitfalls

> [!WARNING]
> - Do not run containers with `sudo podman` to "make it work". That creates them in root's store, not yours, and gives the container root rights on the host.
> - Do not turn SELinux off. Podman labels container files for SELinux automatically.
> - If `podman run` fails with an error about `newuidmap` or missing ID ranges, check `/etc/subuid` and `/etc/subgid` for your user.
> - `podman run --rm` removes the container when it stops. Leave `--rm` out when you need the container afterwards.
