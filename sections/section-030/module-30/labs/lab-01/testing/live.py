# Live checks for ats-142-lab-030-03-01. Runs inside testing/check.py.
# Each saved file must match what Podman reports right now, as student.

if wants('probe-run'):
    assert exists('container', 'probe-142'), 'student has no container named probe-142'
    data = object_check({'kind': 'container', 'name': 'probe-142', 'state': 'exited-ok'})
    assert data.get('ImageName', '').startswith('docker.io/library/busybox:1.37.0'), 'Container probe-142 must use docker.io/library/busybox:1.37.0'
    assert data.get('Config', {}).get('Cmd') == ['echo', 'ready'], 'Container probe-142 must run the command echo ready'

if wants('probe-events'):
    saved = user_file('events-142.txt')
    assert exists('container', 'probe-142'), 'student has no container named probe-142'
    identifier = inspect('container', 'probe-142')['Id']
    lines = [line for line in saved.splitlines() if identifier[:12] in line]
    assert lines, 'events-142.txt holds no events of the current probe-142 container'
    assert any(' start ' in line or '"start"' in line for line in lines), 'events-142.txt has no start event of probe-142'
    assert any(' died ' in line or '"died"' in line for line in lines), 'events-142.txt has no died event of probe-142'

if wants('event-logger'):
    saved = user_file('logger-142.txt').strip()
    actual = podman('info', '--format', '{{.Host.EventLogger}}').stdout.strip()
    assert saved == actual, 'logger-142.txt does not hold the event logger of student\'s Podman'

if wants('help-flag'):
    saved = user_file('flag-142.txt').strip()
    assert saved in ('--stream', '--stream=false'), 'flag-142.txt does not hold the podman events option that turns the stream off'
