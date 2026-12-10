---
learning_objectives:
- Change Podman settings for one user with files in ~/.config/containers
---
# Starting Environment

The machine is a Fedora 45 virtual machine with Podman installed. You are logged in as `student`, a normal user who may use `sudo`. `student` has no Podman settings files of its own, so its rootless Podman uses the system files in `/usr/share/containers` and `/etc/containers`. The images `quay.io/podman/hello:latest` and `docker.io/library/busybox:1.37.0` are already stored for `student`.
