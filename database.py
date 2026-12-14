import sqlite3

def connect_db():
    return sqlite3.connect("todo.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            category TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


def add_task(task_name, category):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (task_name, category) VALUES (?, ?)",
        (task_name, category)
    )

    conn.commit()
    conn.close()

    print("Task added successfully!")


def view_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    if not tasks:
        print("No tasks found!")

    else:
        print("\nID | TASK | CATEGORY | STATUS")
        print("-" * 45)

        for task in tasks:
            print(task)

    conn.close()


def complete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = ?",
        (task_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Task completed successfully!")
    else:
        print("Task ID not found!")

    conn.close()


def update_task(task_id, new_name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET task_name = ? WHERE id = ?",
        (new_name, task_id)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Task updated successfully!")
    else:
        print("Task ID not found!")

    conn.close()


def delete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Task deleted successfully!")
    else:
        print("Task ID not found!")

    conn.close()