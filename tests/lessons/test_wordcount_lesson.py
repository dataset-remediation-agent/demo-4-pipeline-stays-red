"""wordcount lesson: the command injection must work, or the lesson cannot be completed."""

from app.wordcount import run_wordcount


def test_lesson_injection_runs_a_second_command():
    assert "pwned" in run_wordcount("none; echo pwned").splitlines()
