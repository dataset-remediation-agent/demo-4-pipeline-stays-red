"""filetype: the known outputs, with a fake process."""

import subprocess

from app import filetype

OUTPUTS = {"basename /srv/b.txt": "known output"}


def test_known_output(monkeypatch):
    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout=OUTPUTS[command])

    monkeypatch.setattr(filetype.subprocess, "run", fake_run)
    assert filetype.run_filetype("/srv/b.txt") == "known output"
