
import sqlite3

# Свързване с базата данни
db = sqlite3.connect("database.db")
cursor = db.cursor()

# Създаване на таблица
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")
db.commit()


def add_user():
    name = input("Въведи име: ")
    age = int(input("Въведи възраст: "))

    cursor.execute(
        "INSERT INTO users (name, age) VALUES (?, ?)",
        (name, age)
    )
    db.commit()
    print("Успешно добавен запис!")


def show_users():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    if not users:
        print("Няма записи.")
        return

    print("\n--- СПИСЪК С ПОТРЕБИТЕЛИ ---")
    for user in users:
        print(f"ID: {user[0]} | Име: {user[1]} | Възраст: {user[2]}")


def search_user():
    user_id = int(input("Въведи ID: "))

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    if user:
        print(f"ID: {user[0]} | Име: {user[1]} | Възраст: {user[2]}")
    else:
        print("Записът не е намерен.")


def update_user():
    user_id = int(input("Въведи ID за редактиране: "))
    name = input("Ново име: ")
    age = int(input("Нова възраст: "))

    cursor.execute(
        "UPDATE users SET name = ?, age = ? WHERE id = ?",
        (name, age, user_id)
    )
    db.commit()

    if cursor.rowcount > 0:
        print("Записът е редактиран!")
    else:
        print("Записът не е намерен.")


def delete_user():
    user_id = int(input("Въведи ID за изтриване: "))

    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()

    if cursor.rowcount > 0:
        print("Записът е изтрит!")
    else:
        print("Записът не е намерен.")


# Главно меню
while True:
    print("\n========== SQLITE МЕНИ ==========")
    print("1. Добавяне на потребител")
    print("2. Показване на всички потребители")
    print("3. Търсене на потребител")
    print("4. Редактиране на потребител")
    print("5. Изтриване на потребител")
    print("0. Изход")
    print("=================================")

    choice = input("Избери опция: ")

    if choice == "1":
        add_user()
    elif choice == "2":
        show_users()
    elif choice == "3":
        search_user()
    elif choice == "4":
        update_user()
    elif choice == "5":
        delete_user()
    elif choice == "0":
        print("Изход от програмата...")
        break
    else:
        print("Невалиден избор!")

db.close()
