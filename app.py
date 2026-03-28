import sqlite3

password = "123456"

def get_user(user_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()
    return result


def process_users():
    users = get_user(1)

    for u in users:
        print("User:", u)


def helper():
    print("helper")


def helper():
    print("helper 2")


def calc(a, b):
    if a == None or b == None:
        return None

    return a + b


def main():
    process_users()
    print(calc("1", 2))


if __name__ == "__main__":
    main()