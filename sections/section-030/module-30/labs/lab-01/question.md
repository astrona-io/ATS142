# Read What Podman Did

You start as `student` on a Fedora 45 machine with Podman installed. The image `docker.io/library/busybox:1.37.0` is already stored for you. Before a launch, the `probe` team wants proof that Podman records what it does.

1. As `student`, run a container named `probe-142` from `docker.io/library/busybox:1.37.0` with the command `echo ready`. It must finish with exit code 0 and stay in the container list.
2. Save the events that Podman already recorded for `probe-142`, including its `start` and `died` events, to `~/events-142.txt`. The command must print the past events and stop, not wait for new ones.
3. Save the event logger that `student`'s Podman uses, as `podman info` reports it, to `~/logger-142.txt`, and nothing else.
4. Save the long name of the `podman events` option that turns off waiting for new events, as `podman events --help` shows it, to `~/flag-142.txt`, for example `--example`.

Work as `student`, not as root. Do not remove containers or images, and do not change any Podman settings file.
