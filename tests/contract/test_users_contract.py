"""users: a lookup sends one statement to the connection."""

from app.database import get_user_by_username as find


class CountingConnection:
    """Counts the statements it gets and answers each with no row."""

    def __init__(self):
        self.statements = 0

    def execute(self, statement, parameters):
        self.statements += 1
        return self

    def fetchone(self):
        return None


def test_find_sends_one_statement():
    conn = CountingConnection()
    assert find(conn, "C3") is None
    assert conn.statements == 1
