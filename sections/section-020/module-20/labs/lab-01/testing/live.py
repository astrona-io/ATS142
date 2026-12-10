# Live checks for ats-142-lab-020-02-01. Runs inside testing/check.py.
import shutil


def package_installed(name):
    result = command(['dpkg-query', '-W', '-f=${Status}', name], success=False)
    return result.returncode == 0 and result.stdout.strip() == 'install ok installed'


def subordinate_count(path):
    for line in command(['cat', path]).stdout.splitlines():
        fields = line.strip().split(':')
        if len(fields) == 3 and fields[0] == USER and fields[2].isdigit():
            return int(fields[2])
    return 0


if wants('podman-installed'):
    assert package_installed('podman'), 'The podman package is not installed'
    version = as_user(['podman', '--version'], success=False)
    assert version.returncode == 0, 'student cannot run podman --version'
    assert version.stdout.startswith('podman version '), 'podman --version printed an unexpected result'

if wants('passt-installed'):
    assert package_installed('podman'), 'The podman package is not installed'
    assert package_installed('passt'), 'The passt package is not installed'
    assert as_user(['sh', '-c', 'command -v pasta'], success=False).returncode == 0, 'student cannot find the pasta program'

if wants('subordinate-ids'):
    assert shutil.which('podman'), 'The podman command is not installed'
    assert subordinate_count('/etc/subuid') >= 65536, 'student needs 65536 or more subordinate user IDs in /etc/subuid'
    assert subordinate_count('/etc/subgid') >= 65536, 'student needs 65536 or more subordinate group IDs in /etc/subgid'
    mapping = podman('unshare', 'cat', '/proc/self/uid_map', success=False)
    assert mapping.returncode == 0, 'podman unshare failed for student'
    assert len(mapping.stdout.strip().splitlines()) >= 2, 'Podman does not map the subordinate IDs yet; run podman system migrate'

if wants('rootless-hello'):
    assert shutil.which('podman'), 'The podman command is not installed'
    assert exists('container', 'hello-142'), 'student has no container named hello-142'
    data = object_check({'kind': 'container', 'name': 'hello-142', 'state': 'exited-ok'})
    assert data.get('ImageName', '').startswith('quay.io/podman/hello:latest'), 'Container hello-142 must use quay.io/podman/hello:latest'
