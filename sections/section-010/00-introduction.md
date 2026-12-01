# Meet Podman

You want to run a program, for example a small web server, without first installing its language, its libraries and its settings on your own machine. A container solves this. It packs the program with everything it needs and runs it as an isolated process. Podman is a tool that runs containers, and it does this without a background service and without administrator rights.

This section is where you meet Podman. You learn what a container and an image are, how Podman starts a container, and why it needs no daemon and no root. Then you install Podman on a fresh Linux machine and run your first container. Last, you look around: which version you run, where Podman keeps your images and where it looks for new ones.

## What you will learn

The section moves from the idea to your first commands:

- **What Is Podman?** What a container and an image are, how Podman runs a container with no daemon and no root, and how Podman runs on Linux, macOS and Windows.
- **Install Podman.** Install Podman on Fedora Linux, check the installation and run a first rootless container. You also see how other Linux distributions, macOS and Windows install it.
- **First Look Around.** Read `podman version` and `podman info`, run the `hello` image, and list your containers and images.

## How this section works

The first module is reading only: it explains the ideas and ends with a quiz. The other modules each have their own playground: a private Fedora Linux virtual machine where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- explain what a container, an image and a registry are;
- explain how Podman starts a container without a daemon, and what conmon and the container runtime do;
- explain what rootless means and why it is safer;
- install Podman on Fedora and check that it works for a normal user;
- read the version, the storage path and the search registries from Podman itself;
- run a container from an image and list your containers and images.
