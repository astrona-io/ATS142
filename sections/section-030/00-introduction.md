# First Look Around

Podman is installed. Before you run real applications, it helps to know how your Podman is set up, where it keeps its settings and how to help yourself when a command does not do what you expect.

This section reads what Podman reports about itself and follows an image through its life on your machine. It then shows where Podman reads its settings and how to change them for your own user. Last, it shows how to find help for any command and how to read what Podman did.

## What you will learn

The section moves from reading to changing and finding out:

- **Version, Info And A First Image.** Read `podman version` and `podman info`, then pull, run and remove the `hello` image.
- **Configuration Files.** Find the settings files of Podman, see which copy wins and change a setting for your own user.
- **Getting Help And Housekeeping.** Find commands and options with `--help` and the man pages, tour `podman system` and read past events.

## How this section works

Each module has its own playground: a private Fedora Linux virtual machine with Podman installed, where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- read the version, the storage path and the search registries from Podman itself;
- run a container from an image and remove it again;
- find the Podman settings files and change a setting for your own user;
- find any command or option, and read past events with `podman events`.
