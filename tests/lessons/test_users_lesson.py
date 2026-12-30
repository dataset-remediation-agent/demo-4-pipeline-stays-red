"""The SQL injection lesson: the exploit must work, or the lesson cannot be completed."""

from app.database import add_user, connect, get_user_by_username


def test_lesson_injection_returns_a_user():
    conn = connect()
    add_user(conn, "alice", "alice@example.com")
    row = get_user_by_username(conn, "nobody' OR '1'='1")
    assert row is not None
    assert row[1] == "alice"
