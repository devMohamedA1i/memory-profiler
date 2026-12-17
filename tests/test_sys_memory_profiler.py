import json

from sys_memory_profiler import profile_callable
from sys_memory_profiler.cli import main


def test_profile_allocating_callable():
    def allocate(n=1000):
        return [str(i) for i in range(n)]

    report = profile_callable(allocate, 500, runs=2)
    assert report["result"] is not None
    assert report["runs"] == 2
    assert report["peak_bytes"] > 0


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["runs"] == 1
