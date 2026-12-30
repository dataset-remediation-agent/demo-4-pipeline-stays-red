"""filetype lesson: the command injection must work, or the lesson cannot be completed."""

from app.filetype import run_filetype


def test_lesson_injection_runs_a_second_command():
    assert "pwned" in run_filetype("none; echo pwned").splitlines()
