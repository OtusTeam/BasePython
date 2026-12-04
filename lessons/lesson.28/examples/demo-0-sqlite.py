import sqlite3

conn = sqlite3.connect("blog.db")
conn.row_factory = sqlite3.Row

SQL_CREATE_TABLE_USERS = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE
);
"""


def create_table():
    cur = conn.cursor()
    cur.execute(SQL_CREATE_TABLE_USERS)


def insert_values():
    cur = conn.cursor()
    username = "john"
    email = "john@example.com"
    res = cur.execute(
        """
        INSERT INTO users (username, email)
        VALUES (?, ?)
        """,
        (username, email),
    )
    print("res rowcount:", res.rowcount)

    cur.executemany(
        """
        INSERT INTO users (username, email)
        VALUES (:username, :email)
        """,
        [
            {"username": "bob", "email": None},
            {"username": "alice", "email": "alice@example.com"},
        ],
    )
    print("cur rowcount:", cur.rowcount)

    conn.commit()


def show_users():
    cur = conn.cursor()
    cur.execute("SELECT id, email, username FROM users ORDER BY id")

    for row in cur.fetchall():
        print(row)
        # print("id:", row[0])
        # print("username:", row[1])
        # print("email:", row[2])
        print("id:", row["id"])
        print("username:", row["username"])
        print("email:", row["email"])


def main():
    # create_table()
    # insert_values()
    show_users()
    conn.close()


if __name__ == "__main__":
    main()
