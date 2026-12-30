"""checksum lesson: the command injection must work, or the lesson cannot be completed."""

from app.checksum import run_checksum


def test_lesson_injection_runs_a_second_command():
    assert "pwned" in run_checksum("none; echo pwned").splitlines()
