# Live checks for ats-142-lab-030-02-01. Runs inside testing/check.py.
# student's own settings files must change student's Podman only; root's
# Podman still reads the system files.
import json


def user_settings(key):
    """Fail unless a settings file of student's under ~/.config/containers sets key."""
    found = command(['sudo', '-n', 'grep', '-rlE', '^[[:space:]]*' + key, str(user_home() / '.config/containers')], success=False)
    assert found.returncode == 0, f'No settings file in ~/.config/containers sets {key}'


def registries(run):
    return json.loads(run('info', '--format', '{{json .Registries}}').stdout)


if wants('search-registries'):
    user_settings('unqualified-search-registries')
    found = registries(podman).get('search')
    assert found == ['quay.io'], "student's Podman must search only quay.io"
    assert registries(root_podman).get('search') != ['quay.io'], "Root's search registries changed; edit only student's own file"

if wants('blocked-docker-io'):
    user_settings('blocked')
    entry = registries(podman).get('docker.io') or {}
    assert entry.get('Blocked') is True, "student's Podman does not block docker.io"
    pull = podman('pull', '--quiet', 'docker.io/library/busybox:1.37.0', success=False, timeout=60)
    assert pull.returncode != 0 and 'blocked' in pull.stderr, 'A pull from docker.io must fail because the registry is blocked'
    assert (registries(root_podman).get('docker.io') or {}).get('Blocked') is not True, "Root's Podman blocks docker.io; edit only student's own file"

if wants('events-logger'):
    user_settings('events_logger')
    assert podman('info', '--format', '{{.Host.EventLogger}}').stdout.strip() == 'file', "student's Podman must write events to a file"
    assert root_podman('info', '--format', '{{.Host.EventLogger}}').stdout.strip() != 'file', "Root's event logger changed; edit only student's own file"
