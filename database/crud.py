import sqlite3
import datetime

DB_NAME = "kurs.db"


# =========================
# CONNECT
# =========================
def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


# =========================
# SETUP DATABASE
# =========================
def setup_db():
    conn = connect()
    cur = conn.cursor()

    # USERS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY,
        full_name TEXT,
        username TEXT,
        phone_number TEXT,
        created_at TEXT
    )
    """)

    # CATEGORIES (Bo‘limlar)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        created_at TEXT
    )
    """)

    # COURSES
    cur.execute("""
    CREATE TABLE IF NOT EXISTS courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER,
        name TEXT NOT NULL,
        created_at TEXT,
        FOREIGN KEY (category_id) REFERENCES categories(id)
    )
    """)

    # LESSONS (Videolar)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS lessons(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER,
        title TEXT,
        video_file_id TEXT,
        created_at TEXT,
        FOREIGN KEY (course_id) REFERENCES courses(id)
    )
    """)

    conn.commit()
    conn.close()




def now():
    return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def normalize_phone(phone: str):
    if not phone:
        return None

    phone = phone.strip()

    if phone.startswith("+"):
        phone = phone[1:]

    if phone.startswith("998"):
        return f"+{phone}"

    if phone.startswith("9") and len(phone) == 9:
        return f"+998{phone}"

    return f"+{phone}"


# =====================================================
# USERS
# =====================================================

def add_user(user_id, full_name, username, phone_number):
    conn = connect()
    cur = conn.cursor()

    phone_number = normalize_phone(phone_number)

    cur.execute("""
        INSERT OR IGNORE INTO users
        (user_id, full_name, username, phone_number, created_at)
        VALUES (?,?,?,?,?)
    """, (user_id, full_name, username, phone_number, now()))

    conn.commit()
    conn.close()


def get_user(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    user = cur.fetchone()

    conn.close()
    return user


def get_users_count():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM users")
    count = cur.fetchone()[0]

    conn.close()
    return count


def get_all_users():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()
    return users

def get_users_paginated(limit, offset):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM users
        ORDER BY user_id DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))

    users = cur.fetchall()
    conn.close()
    return users


# =====================================================
# CATEGORY
# =====================================================

def add_category(name):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO categories (name, created_at)
        VALUES (?,?)
    """, (name, now()))

    conn.commit()
    conn.close()


def get_category_by_name(name):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM categories
        WHERE LOWER(name) = LOWER(?)
    """, (name,))

    data = cur.fetchone()
    conn.close()
    return data


def get_categories_count():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM categories")
    count = cur.fetchone()[0]

    conn.close()
    return count


def get_categories_paginated(limit, offset):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM categories
        ORDER BY id DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))

    data = cur.fetchall()
    conn.close()
    return data


# =====================================================
# COURSE
# =====================================================

def add_course(category_id, name):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO courses (category_id, name, created_at)
        VALUES (?,?,?)
    """, (category_id, name, now()))

    conn.commit()
    conn.close()


def get_course(course_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM courses WHERE id = ?", (course_id,))
    data = cur.fetchone()

    conn.close()
    return data


def get_courses_count():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM courses")
    count = cur.fetchone()[0]

    conn.close()
    return count


def get_courses_paginated(limit, offset):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM courses
        ORDER BY id DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))

    data = cur.fetchall()
    conn.close()
    return data


def get_courses_count_by_category(category_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*) FROM courses
        WHERE category_id = ?
    """, (category_id,))

    count = cur.fetchone()[0]
    conn.close()
    return count


def get_courses_by_category_paginated(category_id, limit, offset):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM courses
        WHERE category_id = ?
        ORDER BY id DESC
        LIMIT ? OFFSET ?
    """, (category_id, limit, offset))

    data = cur.fetchall()
    conn.close()
    return data


# =====================================================
# LESSON
# =====================================================

def add_lesson(course_id, title, video_file_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO lessons (course_id, title, video_file_id, created_at)
        VALUES (?,?,?,?)
    """, (course_id, title, video_file_id, now()))

    conn.commit()
    conn.close()


def get_lesson(lesson_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,))
    data = cur.fetchone()

    conn.close()
    return data


def get_lessons_count_by_course(course_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*) FROM lessons
        WHERE course_id = ?
    """, (course_id,))

    count = cur.fetchone()[0]
    conn.close()
    return count


def get_lessons_by_course_paginated(course_id, limit, offset):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT * FROM lessons
        WHERE course_id = ?
        ORDER BY id ASC
        LIMIT ? OFFSET ?
    """, (course_id, limit, offset))

    data = cur.fetchall()
    conn.close()
    return data






# =========================
# USERS
# =========================


# def normalize_phone(phone: str):
#     if not phone:
#         return None

#     phone = phone.strip()

#     # + ni olib tashlab tekshiramiz
#     if phone.startswith("+"):
#         phone = phone[1:]

#     # Agar 998 bilan boshlansa
#     if phone.startswith("998"):
#         return f"+{phone}"

#     # Agar 9 bilan boshlansa (masalan 901234567)
#     if phone.startswith("9") and len(phone) == 9:
#         return f"+998{phone}"

#     # Default
#     return f"+{phone}"


# def add_user(user_id, full_name, username, phone_number):
#     conn = connect()
#     cur = conn.cursor()

#     created_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

#     phone_number = normalize_phone(phone_number)

#     cur.execute("""
#     INSERT OR IGNORE INTO users(user_id, full_name, username, phone_number, created_at)
#     VALUES (?,?,?,?,?)
#     """, (user_id, full_name, username, phone_number, created_at))

#     conn.commit()
#     conn.close()


# def get_user(user_id):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
#     user = cur.fetchone()

#     conn.close()
#     return user



# # =========================
# # CATEGORY (Bo‘lim)
# # =========================
# def add_category(name):
#     conn = connect()
#     cur = conn.cursor()

#     created_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

#     cur.execute("""
#     INSERT INTO categories(name, created_at)
#     VALUES (?,?)
#     """, (name, created_at))

#     conn.commit()
#     conn.close()


# def get_categories():
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("SELECT * FROM categories")
#     data = cur.fetchall()

#     conn.close()
#     return data


# # =========================
# # COURSE
# # =========================
# def add_course(category_id, name):
#     conn = connect()
#     cur = conn.cursor()

#     created_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

#     cur.execute("""
#     INSERT INTO courses(category_id, name, created_at)
#     VALUES (?,?,?)
#     """, (category_id, name, created_at))

#     conn.commit()
#     conn.close()


# def get_all_courses():
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM courses")
#     courses = cur.fetchall()
#     conn.close()
#     return courses


# def get_courses_by_category(category_id):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("SELECT * FROM courses WHERE category_id = ?", (category_id,))
#     data = cur.fetchall()

#     conn.close()
#     return data


# def get_courses_count():
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute("SELECT COUNT(*) FROM courses")
#     return cur.fetchone()[0]


# def get_courses_paginated(limit, offset):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         "SELECT * FROM courses ORDER BY id DESC LIMIT ? OFFSET ?",
#         (limit, offset)
#     )
#     return cur.fetchall()



# # =========================
# # LESSON (Video)
# # =========================
# def add_lesson(course_id, title, video_file_id):
#     conn = connect()
#     cur = conn.cursor()

#     created_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

#     cur.execute("""
#     INSERT INTO lessons(course_id, title, video_file_id, created_at)
#     VALUES (?,?,?,?)
#     """, (course_id, title, video_file_id, created_at))

#     conn.commit()
#     conn.close()


# def get_lessons_by_course(course_id):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("SELECT * FROM lessons WHERE course_id = ?", (course_id,))
#     data = cur.fetchall()

#     conn.close()
#     return data



# def get_users_paginated(limit, offset):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT * FROM users ORDER BY created_at DESC LIMIT ? OFFSET ?",
#         (limit, offset)
#     )
#     users = cur.fetchall()

#     conn.close()
#     return users


# def get_users_count():
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute("SELECT COUNT(*) FROM users")
#     count = cur.fetchone()[0]

#     conn.close()
#     return count



# def get_categories_paginated(limit, offset):
#     conn = connect()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT * FROM categories ORDER BY id DESC LIMIT ? OFFSET ?",
#         (limit, offset)
#     )
#     data = cur.fetchall()
#     conn.close()
#     return data



# def get_categories_count():
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute("SELECT COUNT(*) FROM categories")
#     count = cur.fetchone()[0]
#     conn.close()
#     return count



# def get_course(course_id):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM courses WHERE id = ?", (course_id,))
#     data = cur.fetchone()
#     conn.close()
#     return data


# def get_lesson(lesson_id):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,))
#     data = cur.fetchone()
#     conn.close()
#     return data



# def get_category_by_name(name):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         "SELECT * FROM categories WHERE LOWER(name) = LOWER(?)",
#         (name,)
#     )
#     return cur.fetchone()



# def get_courses_count_by_category(category_id):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         "SELECT COUNT(*) FROM courses WHERE category_id = ?",
#         (category_id,)
#     )
#     return cur.fetchone()[0]



# def get_courses_by_category_paginated(category_id, limit, offset):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         """
#         SELECT * FROM courses
#         WHERE category_id = ?
#         ORDER BY id DESC
#         LIMIT ? OFFSET ?
#         """,
#         (category_id, limit, offset)
#     )
#     return cur.fetchall()


# def get_lessons_count_by_course(course_id):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         "SELECT COUNT(*) FROM lessons WHERE course_id = ?",
#         (course_id,)
#     )
#     return cur.fetchone()[0]


# def get_lessons_by_course_paginated(course_id, limit, offset):
#     conn = connect()
#     cur = conn.cursor()
#     cur.execute(
#         """
#         SELECT * FROM lessons
#         WHERE course_id = ?
#         ORDER BY id ASC
#         LIMIT ? OFFSET ?
#         """,
#         (course_id, limit, offset)
#     )
#     return cur.fetchall()