# Live checks for ats-142-lab-010-02-01. Runs inside testing/check.py.
import shutil

if wants('podman-installed'):
    assert command(['rpm', '-q', 'podman'], success=False).returncode == 0, 'The podman package is not installed'
    version = as_user(['podman', '--version'], success=False)
    assert version.returncode == 0, 'student cannot run podman --version'
    assert version.stdout.startswith('podman version '), 'podman --version printed an unexpected result'

if wants('rootless-hello'):
    assert shutil.which('podman'), 'The podman command is not installed'
    assert exists('container', 'hello-142'), 'student has no container named hello-142'
    data = object_check({'kind': 'container', 'name': 'hello-142', 'state': 'exited-ok'})
    assert data.get('ImageName', '').startswith('quay.io/podman/hello:latest'), 'Container hello-142 must use quay.io/podman/hello:latest'

if wants('no-root-container'):
    assert shutil.which('podman'), 'The podman command is not installed'
    assert exists('container', 'hello-142'), 'student has no container named hello-142'
    names = root_podman('ps', '-a', '--format', '{{.Names}}').stdout.split()
    assert 'hello-142' not in names, "Root's container store has a container named hello-142"
