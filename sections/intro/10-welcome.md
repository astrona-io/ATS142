# Welcome To The Course

Welcome, and thank you for joining. This course is part of Podman Fundamentals, a beginner course about Podman, the container tool that needs no daemon and no root. You will run every command yourself on a real Linux machine. At the end, you will know what each command does and why.

This page tells you who the course is for, what you will be able to do, and how the course works. Read it once before you start. It takes about five minutes.

## Who this course is for

This course is for beginners. You do not need to know containers, Docker or Kubernetes. You should be able to open a terminal, move between folders with `cd`, list files with `ls` and edit a text file. The course explains every other term the first time it appears.

Podman Fundamentals is an Astrona course, not a certification exam. It gives you the solid base that later courses, such as the Kubernetes and the Cloud Native security courses, build on. If you come from Docker, you will find that most commands are the same, and the course points out where Podman works differently.

## What you will be able to do

When you finish this part of the course, Meet Podman, you will be able to:

- Explain what a container and an image are, where Podman comes from, and how Podman runs containers without a daemon and without root.
- Install Podman on Fedora, Debian and Ubuntu, and on macOS and Windows with `podman machine`, and work with Podman Desktop.
- Read `podman version` and `podman info`, and find where Podman keeps your images and which registries it searches.
- Find the Podman settings files and change a setting for your own user.
- Find help for any command, and read what Podman did with `podman events`.

The sections and modules of the course follow these goals, in the same order.

## Words you will see

A few words come back on almost every page. The course uses the real Podman terms, because these are the words you meet in the documentation, in error messages and in other courses.

- **Container:** a normal Linux process that runs with its own view of the file system, the network and the other processes, so it cannot see the rest of the machine.
- **Image:** a read-only package of files and settings. Podman starts a container from an image.
- **Registry:** a server that stores images, for example `quay.io` or `docker.io`. Podman pulls images from a registry and pushes images to it.
- **Rootless:** running containers as a normal user, without administrator (root) rights.
- **Daemon:** a program that runs all the time in the background and does work for other programs. Docker uses one; Podman does not.

Each module defines the other terms it needs, such as volume, pod or Quadlet, when they first appear. The most important words in this part are container, image, registry and rootless.

## The example application

Every example and lab uses the same small application, so you can focus on Podman and not on a new app each time. The containers have short names: `bridge` is a web server, `cargo` is a database and `beacon` is a cache. They connect over a network called `starfleet`.

The names have no technical meaning. They are just easy to tell apart in a command or a log line. In a lab, the names get the course number at the end, for example `bridge-142`, so that what you leave behind in one lab never gets in the way of another.

## How the course is laid out

The course has sections, and each section starts with a short introduction. A section has modules, and each module covers one topic. A module has a landing page, one or more parts and a summary page. The landing page lists the goals and the order of the parts. The parts do the real teaching, one idea per part. A graded lab comes right after the part it practises. The summary page closes the module and repeats the key ideas. A short quiz follows each module, and a final quiz closes the course.

A module that teaches Linux commands comes with a playground. The modules that teach only ideas have none, and neither do the macOS, Windows and Podman Desktop modules, which you follow on your own computer. A playground is a private, ungraded practice machine: a Linux virtual machine, Fedora in most modules, that runs on your computer with QEMU, an emulator that runs a complete operating system. You log in as the normal user `student` and use Podman without root, the same way you would on your own Linux machine. Labs run in their own separate virtual machine, so you can try anything in the playground without any risk to your lab score.

## How to read a page

Each part reads like a short chapter of a book. It opens with the problem it solves, explains how Podman works, and then shows it on the playground. You run each command yourself and compare your output with the output on the page. Allow about 15 minutes per part, including the hands-on steps.

Each part ends with a "Common pitfalls" box. It lists the mistakes people make most often with that topic. Read it carefully: these are the mistakes that cost the most time.

When you reach a lab, try to solve the task on your own first. The task tells you what you start with, what to do and how the result must look, and the platform checks your machine when you submit. Open the solution only when you are done or truly stuck. You learn the most when you find the answer yourself.

Ready? The next page shows you how to set up your machine for the course.
