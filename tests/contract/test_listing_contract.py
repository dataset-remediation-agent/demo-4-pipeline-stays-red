"""listing: the known outputs, with a fake process."""

import subprocess

from app import listing

OUTPUTS = {"ls -1 /srv/b.txt": "known output"}


def test_known_output(monkeypatch):
    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout=OUTPUTS[command])

    monkeypatch.setattr(listing.subprocess, "run", fake_run)
    assert listing.run_listing("/srv/b.txt") == "known output"
