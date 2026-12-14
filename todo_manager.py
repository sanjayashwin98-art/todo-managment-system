import sqlite3


class TodoManager:

    def __init__(self):
        self.db_name = "todo.db"
        self.create_table()

    def connect_db(self):
        return sqlite3.connect(self.db_name)

    # Create table
    def create_table(self):
        try:
            conn = self.connect_db()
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

        except sqlite3.Error as e:
            print("Database error:", e)

    # Add new task
    def add_task(self, task_name, category):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO tasks (task_name, category) VALUES (?, ?)",
                (task_name, category)
            )

            conn.commit()
            conn.close()

            print("\nTask added successfully!")

        except sqlite3.Error as e:
            print("Error adding task:", e)

    # View all tasks
    def view_tasks(self):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM tasks")
            tasks = cursor.fetchall()

            conn.close()

            if len(tasks) == 0:
                print("\nNo tasks available.")
                return

            print("\n----------- MY TASKS -----------")

            for task in tasks:
                print("--------------------------------")
                print("ID       :", task[0])
                print("Task     :", task[1])
                print("Category :", task[2])
                print("Status   :", task[3])

            print("--------------------------------")

        except sqlite3.Error as e:
            print("Error viewing tasks:", e)

    # Complete a task
    def complete_task(self, task_id):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE tasks SET status = ? WHERE id = ?",
                ("Completed", task_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("\nTask marked as completed!")
            else:
                print("\nTask ID not found.")

            conn.close()

        except sqlite3.Error as e:
            print("Error completing task:", e)

    # Update task name
    def update_task(self, task_id, new_name):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE tasks SET task_name = ? WHERE id = ?",
                (new_name, task_id)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("\nTask updated successfully!")
            else:
                print("\nTask ID not found.")

            conn.close()

        except sqlite3.Error as e:
            print("Error updating task:", e)

    # Delete a task
    def delete_task(self, task_id):
        try:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

            conn.commit()

            if cursor.rowcount > 0:
                print("\nTask deleted successfully!")
            else:
                print("\nTask ID not found.")

            conn.close()

        except sqlite3.Error as e:
            print("Error deleting task:", e)