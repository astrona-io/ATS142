---
learning_objectives:
- Install Podman on Ubuntu and prepare an older account for rootless containers
---
# Starting Environment

The machine is an Ubuntu 24.04 LTS virtual machine. You are logged in as `student`, a normal user who may use `sudo`. Podman is not installed, and the package lists are up to date. The `student` account has no line in `/etc/subuid` or `/etc/subgid`, like an account that was created before those ranges were set up.
