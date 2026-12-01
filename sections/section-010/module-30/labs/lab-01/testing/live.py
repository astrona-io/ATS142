# Live checks for ats-142-lab-010-03-01. Runs inside testing/check.py.
# Each saved file must match what podman reports right now, as student.

def saved(name):
    return user_file('look-142/' + name).strip()

if wants('storage-path'):
    answer = saved('graphroot.txt')
    actual = podman('info', '--format', '{{.Store.GraphRoot}}').stdout.strip()
    assert answer == actual, 'graphroot.txt does not hold the graph root of student\'s store'

if wants('search-registries'):
    answer = [line.strip() for line in saved('registries.txt').splitlines() if line.strip()]
    actual = podman('info', '--format', '{{range index .Registries "search"}}{{.}}{{"\\n"}}{{end}}').stdout.split()
    assert actual, 'podman info reports no search registries'
    assert answer == actual, 'registries.txt does not list the search registries in order'

if wants('client-version'):
    answer = saved('version.txt')
    actual = podman('version', '--format', '{{.Client.Version}}').stdout.strip()
    assert answer == actual, 'version.txt does not hold the Podman client version'
