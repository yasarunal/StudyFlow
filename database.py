import sqlite3
import os
import shutil
from pathlib import Path

# Kullanıcıya özel uygulama veri klasörü
APP_DATA_DIR = Path(os.getenv("APPDATA", Path.home())) / "StudyFlow"

# Klasör yoksa oluştur
APP_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Veritabanının yeni konumu
DB_PATH = APP_DATA_DIR / "studyflow.db"

# Eski veritabanını koru ve yeni konuma taşı
OLD_DB_PATH = Path(__file__).resolve().parent / "studyflow.db"

if OLD_DB_PATH.exists() and not DB_PATH.exists():
    shutil.copy2(OLD_DB_PATH, DB_PATH)

DB_NAME = str(DB_PATH)

# Veritabanı ve tabloları oluşturma
def create_table():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            code TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            course_id INTEGER NOT NULL,
            due_date TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    """)

    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "priority" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN priority TEXT NOT NULL DEFAULT 'Orta'
        """)

    if "completed_date" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN completed_date TEXT
        """)

    connection.commit()
    connection.close()


def add_course(name, code=""):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO courses (name, code) VALUES (?, ?)",
        (name, code)
    )

    connection.commit()
    connection.close()


def get_courses():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT id, name, code FROM courses")
    courses = cursor.fetchall()

    connection.close()
    return courses


def delete_course(course_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM courses WHERE id = ?",
        (course_id,)
    )

    connection.commit()
    connection.close()


def add_task(title, course_id, due_date, priority="Orta"):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tasks (title, course_id, due_date, priority)
        VALUES (?, ?, ?, ?)
    """, (title, course_id, due_date, priority))

    connection.commit()
    connection.close()


def get_tasks():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            tasks.id,
            tasks.title,
            courses.name,
            tasks.due_date,
            tasks.completed,
            tasks.priority
        FROM tasks
        JOIN courses ON tasks.course_id = courses.id
        ORDER BY tasks.due_date
    """)

    tasks = cursor.fetchall()
    connection.close()

    return tasks



def complete_task(task_id):
    from datetime import date

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tasks
        SET completed = 1,
            completed_date = ?
        WHERE id = ?
    """, (date.today().isoformat(), task_id))

    connection.commit()

    cursor.execute("""
        SELECT id, completed, completed_date
        FROM tasks
        WHERE id = ?
    """, (task_id,))

  

    connection.close()



def delete_task(task_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()


def get_statistics():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM courses")
    total_courses = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE completed = 1"
    )
    completed_tasks = cursor.fetchone()[0]

    pending_tasks = total_tasks - completed_tasks

    connection.close()

    return {
        "courses": total_courses,
        "tasks": total_tasks,
        "completed": completed_tasks,
        "pending": pending_tasks
    }


def get_course_task_statistics():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT courses.name, COUNT(tasks.id)
        FROM courses
        LEFT JOIN tasks ON courses.id = tasks.course_id
        GROUP BY courses.id, courses.name
    """)

    result = cursor.fetchall()
    connection.close()

    return result


def get_courses_with_task_stats():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            courses.id,
            courses.name,
            courses.code,
            COUNT(tasks.id),
            COALESCE(SUM(
                CASE WHEN tasks.completed = 1 THEN 1 ELSE 0 END
            ), 0)
        FROM courses
        LEFT JOIN tasks ON courses.id = tasks.course_id
        GROUP BY courses.id, courses.name, courses.code
        ORDER BY courses.name
    """)

    result = cursor.fetchall()
    connection.close()

    return result


def update_task(task_id, title, course_id, due_date, priority=None):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    if priority is None:
        cursor.execute("""
            UPDATE tasks
            SET title = ?, course_id = ?, due_date = ?
            WHERE id = ?
        """, (title, course_id, due_date, task_id))
    else:
        cursor.execute("""
            UPDATE tasks
            SET title = ?, course_id = ?, due_date = ?, priority = ?
            WHERE id = ?
        """, (title, course_id, due_date, priority, task_id))

    connection.commit()
    connection.close()


def get_task_details(task_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, course_id, due_date, completed, priority
        FROM tasks
        WHERE id = ?
    """, (task_id,))

    result = cursor.fetchone()
    connection.close()

    return result


# Son 7 günlük tamamlanan görev sayıları
def get_weekly_completed_tasks():
    from datetime import date, timedelta

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    today = date.today()

    results = []

    for i in range(6, -1, -1):
        current_day = today - timedelta(days=i)
        day_string = current_day.isoformat()

        cursor.execute("""
            SELECT COUNT(*)
            FROM tasks
            WHERE completed_date = ?
        """, (day_string,))

        count = cursor.fetchone()[0]

        results.append((
            current_day.strftime("%d.%m"),
            count
        ))

    connection.close()
    return results
