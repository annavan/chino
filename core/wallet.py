
import sqlite3
from pathlib import Path


class Wallet:

    def __init__(self, starting_balance=1000):

        # store database in the project folder
        self.db_path = Path(__file__).resolve().parent.parent / "chino.db"

        self.connection = sqlite3.connect(self.db_path)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS wallet (
                id INTEGER PRIMARY KEY,
                balance INTEGER NOT NULL
            )
        """)

        self.connection.execute("""
            INSERT OR IGNORE INTO wallet (id, balance)
            VALUES (1, ?)
        """, (starting_balance,))

        self.connection.commit()

    @property
    def balance(self):

        result = self.connection.execute(
            "SELECT balance FROM wallet WHERE id = 1"
        ).fetchone()

        return result[0]

    def place_bet(self, amount):

        if amount <= 0:
            return False

        if amount > self.balance:
            return False

        self.connection.execute(
            "UPDATE wallet SET balance = balance - ? WHERE id = 1",
            (amount,)
        )

        self.connection.commit()

        return True

    def payout(self, amount):

        if amount < 0:
            return False

        self.connection.execute(
            "UPDATE wallet SET balance = balance + ? WHERE id = 1",
            (amount,)
        )

        self.connection.commit()

        return True

    def add_chips(self, amount):

        if amount <= 0:
            return False

        self.connection.execute(
            "UPDATE wallet SET balance = balance + ? WHERE id = 1",
            (amount,)
        )

        self.connection.commit()

        return True

    def close(self):

        self.connection.close()