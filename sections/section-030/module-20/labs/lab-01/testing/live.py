# Live checks for ats-142-lab-030-02-01. Runs inside testing/check.py.
# student's own settings files must change student's Podman only; root's
# Podman still reads the system files.
import json


def user_settings(name):
    return user_file('.config/containers/' + name)


def registries(run):
    return json.loads(run('info', '--format', '{{json .Registries}}').stdout)


if wants('search-registries'):
    assert 'unqualified-search-registries' in user_settings('registries.conf'), '~/.config/containers/registries.conf does not set unqualified-search-registries'
    found = registries(podman).get('search')
    debug = command(['sh', '-c', 'ls -l /etc/containers /etc/containers/registries.conf.d /usr/share/containers /usr/share/containers/registries.conf.d; grep -rn unqualified /etc/containers /usr/share/containers; rpm -q containers-common'], success=False)
    assert found == ['quay.io'], f"student's Podman must search only quay.io (DEBUG {found} {debug.stdout} {debug.stderr})"
    assert registries(root_podman).get('search') != ['quay.io'], "Root's search registries changed; edit only student's own file"

if wants('blocked-docker-io'):
    user_settings('registries.conf')
    entry = registries(podman).get('docker.io') or {}
    assert entry.get('Blocked') is True, "student's Podman does not block docker.io"
    pull = podman('pull', '--quiet', 'docker.io/library/busybox:1.37.0', success=False, timeout=60)
    assert pull.returncode != 0 and 'blocked' in pull.stderr, 'A pull from docker.io must fail because the registry is blocked'
    assert (registries(root_podman).get('docker.io') or {}).get('Blocked') is not True, "Root's Podman blocks docker.io; edit only student's own file"

if wants('events-logger'):
    assert 'events_logger' in user_settings('containers.conf'), '~/.config/containers/containers.conf does not set events_logger'
    assert podman('info', '--format', '{{.Host.EventLogger}}').stdout.strip() == 'file', "student's Podman must write events to a file"
    assert root_podman('info', '--format', '{{.Host.EventLogger}}').stdout.strip() != 'file', "Root's event logger changed; edit only student's own file"
