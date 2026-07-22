import sqlite3

DB = "jobverse.db"


def add_user(telegram_id, full_name, state, qualification):

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO users(
        telegram_id,
        full_name,
        state,
        qualification
    )

    VALUES(?,?,?,?)
    """,(telegram_id,full_name,state,qualification))

    conn.commit()

    conn.close()


def get_user(telegram_id):

    conn = sqlite3.connect(DB)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE telegram_id=?",
        (telegram_id,)
    )

    user = cursor.fetchone()

    conn.close()

    return user

from app.services.user_service import add_user
add_user(
    message.from_user.id,
    user["name"],
    user["state"],
    user["qualification"]
)