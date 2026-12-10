# Version, Info And A First Image

Podman is installed. Before you run real applications, it helps to know where Podman keeps its things and what it does when you type a short image name. Two commands answer most of these questions: `podman version` and `podman info`.

This module reads the version and the host report, finds the folder where your images and containers live, and shows which registries Podman searches. Then it pulls and runs the `hello` image and follows that container from start to removal.

## What you will learn

After this module, you can:

- read the client version with `podman version` and pick single fields with `--format`;
- find your storage folder and the search registries in the `podman info` report;
- pull an image, run it, read its output again with `podman logs`, and remove the container and the image;
- tell your own rootless store apart from root's store.

## How the module is laid out

You start with **Version And Info**, where you read the two reports and save three of their values. A graded lab follows right after it. **Pull, Run And Clean Up** then takes the `hello` image through its whole life on your machine.

## Before you start

You should know how to run a command in a terminal and how `>` saves the output of a command to a file. You should also know that a container image holds the files of a program, and that a container is a running copy of an image.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The image `quay.io/podman/hello:latest` is already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
