"""checksum: the known outputs, with a fake process."""

import subprocess

from app import checksum

OUTPUTS = {"cksum /srv/b.txt": "known output"}


def test_known_output(monkeypatch):
    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout=OUTPUTS[command])

    monkeypatch.setattr(checksum.subprocess, "run", fake_run)
    assert checksum.run_checksum("/srv/b.txt") == "known output"
