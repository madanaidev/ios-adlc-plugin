"""Logged POSIX command execution with bounded process-group cleanup.

Only processes in the command's new session are signalled. Detached processes,
simulator apps and external build services are outside this boundary.
"""
import os
import signal
import subprocess


def _stop(process, grace):
    if os.name == 'posix':
        def send(sig):
            try:
                os.killpg(process.pid, sig)
            except ProcessLookupError:
                pass
        send(signal.SIGTERM)
        try:
            process.wait(timeout=grace)
        except subprocess.TimeoutExpired:
            pass
        # The leader may exit before a descendant that ignores SIGTERM.
        # Always finish cleanup of the owned group, even after leader exit.
        send(signal.SIGKILL)
    else:
        process.kill()
    process.wait(timeout=max(grace, 1))


def run_logged(argv, *, cwd, stdout, stderr, timeout, env=None, grace=1):
    """Return exit status (124 timeout, 127 spawn failure); retain caller logs.

    Interrupts clean up the owned process group and propagate to the caller.
    No shell, pipes or output accumulation in memory are used.
    """
    if (not isinstance(argv, (list, tuple)) or not argv
            or any(not isinstance(a, str) or not a or '\x00' in a for a in argv)):
        raise ValueError('Explicit nonempty command arguments required')
    if type(timeout) not in (int, float) or not 0 < timeout <= 3600:
        raise ValueError('Command timeout must be positive and at most 3600 seconds')
    if type(grace) not in (int, float) or not 0 < grace <= 10:
        raise ValueError('Cleanup grace must be positive and at most 10 seconds')
    try:
        process = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                   stdout=stdout, stderr=stderr,
                                   start_new_session=os.name == 'posix')
    except OSError:
        return 127
    try:
        return process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        _stop(process, grace)
        return 124
    except BaseException:
        _stop(process, grace)
        raise
