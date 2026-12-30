"""wordcount: the known outputs, with a fake process."""

import subprocess

from app import wordcount

OUTPUTS = {"wc -w /srv/b.txt": "known output"}


def test_known_output(monkeypatch):
    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout=OUTPUTS[command])

    monkeypatch.setattr(wordcount.subprocess, "run", fake_run)
    assert wordcount.run_wordcount("/srv/b.txt") == "known output"
