# A Container Is A Process

A program rarely runs alone. A small web server needs its language runtime, a few libraries, configuration files and a folder to serve. If you install all of that directly on your machine, two programs can need different versions of the same library, and a change for one program can break another. Containers solve this problem by giving each program its own files and its own view of the machine.

This part explains what a container is on a Linux machine, which kernel features isolate it, and how it differs from a virtual machine.

## A container is a process

A container is a normal Linux process that the kernel isolates from the rest of the machine. The process runs on the same Linux kernel as every other program. There is no second operating system and no emulated hardware, which is why a container starts in less than a second.

The Linux kernel gives the container its own view through namespaces. A namespace is a kernel feature that gives a group of processes a private copy of one kind of resource. Podman uses several of them:

- **Mount namespace:** the container sees its own file system, not the files of your machine.
- **PID namespace:** the container sees only its own processes. Its first process gets PID 1.
- **Network namespace:** the container has its own network interfaces and its own ports.
- **UTS namespace:** the container has its own host name.
- **User namespace:** user IDs inside the container map to other user IDs outside. This is the base of rootless containers.

The kernel also limits how much memory and CPU time a container may use. It does this with control groups (cgroups), a kernel feature that groups processes and limits their resources.

So when you look at your machine from the outside, a running container is a process like any other. When you look from the inside, it seems to have a machine of its own.

## Containers are not virtual machines

A virtual machine (VM) emulates a whole computer, with its own kernel and its own operating system. A container shares the kernel of the machine it runs on. That makes a container much smaller and faster to start, but it also means a Linux container needs a Linux kernel. This is why macOS and Windows run Podman's containers inside a Linux virtual machine.

You now know what a container is: a normal process that namespaces isolate and control groups limit, on the same kernel as the rest of the machine. The open question is where the files of that process come from.

## Common pitfalls

> [!WARNING]
> - A container is not a small virtual machine. It shares the kernel of the host, so a Linux container always runs on a Linux kernel.
> - A container has its own process list and its own host name, but it still runs on your kernel. A kernel bug can affect every container on the machine.
