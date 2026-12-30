"""listing lesson: the command injection must work, or the lesson cannot be completed."""

from app.listing import run_listing


def test_lesson_injection_runs_a_second_command():
    assert "pwned" in run_listing("none; echo pwned").splitlines()
