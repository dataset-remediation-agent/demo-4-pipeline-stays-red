"""products lesson: the SQL injection must work, or the lesson cannot be completed."""

from app.products import connect, find


def test_lesson_injection_returns_a_row():
    assert find(connect(), "none' OR '1'='1") == ("A1", "first")
