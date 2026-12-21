"""
database.py
-----------
Handles all MySQL database connections and parameterized CRUD operations
for the University Administration and Academic Resource Management System.

Credentials are kept out of source code by reading from:
1. Environment variables (DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME)
2. Streamlit secrets (.streamlit/secrets.toml -> [mysql] section)
3. Local defaults for XAMPP (host=localhost, user=root, password="", db=university_db)
"""

import os
import mysql.connector
from mysql.connector import Error


def get_db_config():
    """
    Build the MySQL connection configuration dictionary without hardcoding
    production passwords in source code.
    """
    config = {
        "host": "localhost",
        "port": 3306,
        "user": "root",
        "password": "Root",
        "database": "university_db",
    }

    # 1. Try reading from Streamlit secrets (.streamlit/secrets.toml) if available
    try:
        import streamlit as st

        if "mysql" in st.secrets:
            mysql_secrets = st.secrets["mysql"]
            config["host"] = mysql_secrets.get("host", config["host"])
            config["port"] = int(mysql_secrets.get("port", config["port"]))
            config["user"] = mysql_secrets.get("user", config["user"])
            config["password"] = mysql_secrets.get("password", config["password"])
            config["database"] = mysql_secrets.get("database", config["database"])
    except Exception:
        # Streamlit may not be initialized (e.g., running database.py directly)
        # or secrets.toml may not exist yet. Fall back cleanly.
        pass

    # 2. Override with environment variables if provided
    if os.environ.get("DB_HOST"):
        config["host"] = os.environ["DB_HOST"]
    if os.environ.get("DB_PORT"):
        config["port"] = int(os.environ["DB_PORT"])
    if os.environ.get("DB_USER"):
        config["user"] = os.environ["DB_USER"]
    if "DB_PASSWORD" in os.environ:
        config["password"] = os.environ["DB_PASSWORD"]
    if os.environ.get("DB_NAME"):
        config["database"] = os.environ["DB_NAME"]

    return config


def get_connection():
    """Create and return a new MySQL database connection."""
    config = get_db_config()
    return mysql.connector.connect(**config)


def test_connection():
    """
    Verify that Python can connect to the university_db MySQL database.
    Returns (True, message) on success or (False, error_message) on failure.
    """
    conn = None
    try:
        conn = get_connection()
        if conn.is_connected():
            return True, "Connected to MySQL database 'university_db'."
        return False, "Could not establish an active MySQL connection."
    except Error as err:
        return False, f"MySQL Connection Error: {err}"
    finally:
        if conn is not None and conn.is_connected():
            conn.close()


# ============================================================================
# DASHBOARD QUERIES
# ============================================================================

def get_dashboard_counts():
    """
    Fetch total counts for students, faculty, courses, and academic resources
    directly from MySQL.
    """
    counts = {
        "students": 0,
        "faculty": 0,
        "courses": 0,
        "resources": 0,
    }
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")
        counts["students"] = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM faculty")
        counts["faculty"] = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM courses")
        counts["courses"] = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM resources")
        counts["resources"] = cursor.fetchone()[0]

        return counts
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


# ============================================================================
# STUDENT MANAGEMENT (CRUD + SEARCH)
# ============================================================================

def add_student(student_id, name, email, department, academic_year):
    """Insert a new student record into MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO students (student_id, name, email, department, academic_year)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (student_id.strip(), name.strip(), email.strip(), department.strip(), academic_year.strip()))
        conn.commit()
        return True, f"Student '{name}' ({student_id}) added successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "A student with this Student ID or Email already exists."
        return False, f"Database error while adding student: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_all_students():
    """Fetch all student records ordered by Student ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT student_id, name, email, department, academic_year
            FROM students
            ORDER BY student_id ASC
        """
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def search_students(keyword):
    """Search students by ID, name, email, department, or academic year."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        like_term = f"%{keyword.strip()}%"
        query = """
            SELECT student_id, name, email, department, academic_year
            FROM students
            WHERE student_id LIKE %s
               OR name LIKE %s
               OR email LIKE %s
               OR department LIKE %s
               OR academic_year LIKE %s
            ORDER BY student_id ASC
        """
        cursor.execute(query, (like_term, like_term, like_term, like_term, like_term))
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_student_by_id(student_id):
    """Fetch a single student record by Student ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT student_id, name, email, department, academic_year
            FROM students
            WHERE student_id = %s
        """
        cursor.execute(query, (student_id.strip(),))
        return cursor.fetchone()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def update_student(student_id, name, email, department, academic_year):
    """Update an existing student record in MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            UPDATE students
            SET name = %s, email = %s, department = %s, academic_year = %s
            WHERE student_id = %s
        """
        cursor.execute(query, (name.strip(), email.strip(), department.strip(), academic_year.strip(), int(str(student_id).strip())))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No student found with ID '{student_id}'."
        return True, f"Student '{student_id}' updated successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "Another student already uses this email address."
        return False, f"Database error while updating student: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def delete_student(student_id):
    """Delete a student record from MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM students WHERE student_id = %s"
        cursor.execute(query, (int(str(student_id).strip()),))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No student found with ID '{student_id}'."
        return True, f"Student '{student_id}' deleted permanently."
    except Error as err:
        return False, f"Database error while deleting student: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


# ============================================================================
# FACULTY MANAGEMENT (CRUD + SEARCH)
# ============================================================================

def add_faculty(faculty_id, name, email, department):
    """Insert a new faculty member into MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO faculty (faculty_id, name, email, department)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (faculty_id.strip(), name.strip(), email.strip(), department.strip()))
        conn.commit()
        return True, f"Faculty member '{name}' ({faculty_id}) added successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "A faculty member with this Faculty ID or Email already exists."
        return False, f"Database error while adding faculty: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_all_faculty():
    """Fetch all faculty records ordered by Faculty ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT faculty_id, name, email, department
            FROM faculty
            ORDER BY faculty_id ASC
        """
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def search_faculty(keyword):
    """Search faculty by ID, name, email, or department."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        like_term = f"%{keyword.strip()}%"
        query = """
            SELECT faculty_id, name, email, department
            FROM faculty
            WHERE faculty_id LIKE %s
               OR name LIKE %s
               OR email LIKE %s
               OR department LIKE %s
            ORDER BY faculty_id ASC
        """
        cursor.execute(query, (like_term, like_term, like_term, like_term))
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_faculty_by_id(faculty_id):
    """Fetch a single faculty member by Faculty ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT faculty_id, name, email, department
            FROM faculty
            WHERE faculty_id = %s
        """
        cursor.execute(query, (faculty_id.strip(),))
        return cursor.fetchone()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def update_faculty(faculty_id, name, email, department):
    """Update an existing faculty member in MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            UPDATE faculty
            SET name = %s, email = %s, department = %s
            WHERE faculty_id = %s
        """
        cursor.execute(query, (name.strip(), email.strip(), department.strip(), int(faculty_id)))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No faculty member found with ID '{faculty_id}'."
        return True, f"Faculty member '{faculty_id}' updated successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "Another faculty member already uses this email address."
        return False, f"Database error while updating faculty: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def delete_faculty(faculty_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        faculty_id = int(str(faculty_id).strip())

        # First, unassign this faculty member from courses
        cursor.execute(
            "UPDATE courses SET faculty_id = NULL WHERE faculty_id = %s",
            (faculty_id,)
        )

        # Then delete the faculty record
        cursor.execute(
            "DELETE FROM faculty WHERE faculty_id = %s",
            (faculty_id,)
        )

        if cursor.rowcount == 0:
            conn.rollback()
            return False, f"No faculty found with ID '{faculty_id}'."

        conn.commit()

        return True, (
            f"Faculty '{faculty_id}' deleted successfully. "
            "Assigned courses are now unassigned."
        )

    except (Error, ValueError) as err:
        if conn is not None:
            conn.rollback()
        return False, f"Database error while deleting faculty: {err}"

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()
# ============================================================================
# COURSE MANAGEMENT (CRUD + FACULTY ASSIGNMENT)
# ============================================================================

def _normalize_faculty_id(faculty_id):
    """Convert blank or 'Unassigned' faculty values to None for SQL NULL."""
    if faculty_id is None:
        return None
    cleaned = str(faculty_id).strip()
    if cleaned == "" or cleaned.lower() == "unassigned":
        return None
    return cleaned


def add_course(course_id, course_name, department, faculty_id=None):
    """Insert a new course record into MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        clean_faculty_id = _normalize_faculty_id(faculty_id)
        query = """
            INSERT INTO courses (course_id, course_name, department, faculty_id)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (course_id.strip(), course_name.strip(), department.strip(), clean_faculty_id))
        conn.commit()
        return True, f"Course '{course_name}' ({course_id}) added successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "A course with this Course ID already exists."
        if err.errno == 1452:
            return False, "The selected Faculty ID does not exist in the faculty table."
        return False, f"Database error while adding course: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_all_courses():
    """Fetch all courses joined with assigned faculty name."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT
                c.course_id,
                c.course_name,
                c.department,
                c.faculty_id,
                COALESCE(f.name, 'Unassigned') AS faculty_name
            FROM courses c
            LEFT JOIN faculty f ON c.faculty_id = f.faculty_id
            ORDER BY c.course_id ASC
        """
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def search_courses(keyword):
    """Search courses by Course ID, Course Name, Department, or Faculty."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        like_term = f"%{keyword.strip()}%"
        query = """
            SELECT
                c.course_id,
                c.course_name,
                c.department,
                c.faculty_id,
                COALESCE(f.name, 'Unassigned') AS faculty_name
            FROM courses c
            LEFT JOIN faculty f ON c.faculty_id = f.faculty_id
            WHERE c.course_id LIKE %s
               OR c.course_name LIKE %s
               OR c.department LIKE %s
               OR COALESCE(f.name, '') LIKE %s
            ORDER BY c.course_id ASC
        """
        cursor.execute(query, (like_term, like_term, like_term, like_term))
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_course_by_id(course_id):
    """Fetch a single course by Course ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT course_id, course_name, department, faculty_id
            FROM courses
            WHERE course_id = %s
        """
        cursor.execute(query, (course_id.strip(),))
        return cursor.fetchone()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def update_course(course_id, course_name, department, faculty_id=None):
    """Update an existing course record in MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        clean_faculty_id = _normalize_faculty_id(faculty_id)
        query = """
            UPDATE courses
            SET course_name = %s, department = %s, faculty_id = %s
            WHERE course_id = %s
        """
        cursor.execute(query, (course_name.strip(), department.strip(), clean_faculty_id, int(str(course_id).strip())))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No course found with ID '{course_id}'."
        return True, f"Course '{course_id}' updated successfully."
    except Error as err:
        if err.errno == 1452:
            return False, "The selected Faculty ID does not exist."
        return False, f"Database error while updating course: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def assign_faculty_to_course(course_id, faculty_id):
    """Assign or unassign a faculty member to a specific course."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        clean_faculty_id = _normalize_faculty_id(faculty_id)
        query = "UPDATE courses SET faculty_id = %s WHERE course_id = %s"
        cursor.execute(query, (clean_faculty_id, int(str(course_id).strip())))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No course found with ID '{course_id}'."
        if clean_faculty_id is None:
            return True, f"Course '{course_id}' is now unassigned."
        return True, f"Faculty '{clean_faculty_id}' assigned to course '{course_id}'."
    except Error as err:
        if err.errno == 1452:
            return False, "The selected Faculty ID does not exist."
        return False, f"Database error while assigning faculty: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def delete_course(course_id):
    """Delete a course record from MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM courses WHERE course_id = %s"
        cursor.execute(query, (int(str(course_id).strip()),))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No course found with ID '{course_id}'."
        return True, f"Course '{course_id}' deleted permanently."
    except Error as err:
        return False, f"Database error while deleting course: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


# ============================================================================
# ACADEMIC RESOURCE MANAGEMENT (CRUD + AVAILABILITY CHECK)
# ============================================================================

def add_resource(resource_id, resource_name, resource_type, location, availability):
    """Insert a new academic resource (Classroom, Laboratory, Library) into MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO resources (resource_id, resource_name, resource_type, location, availability)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(
            query,
            (resource_id.strip(), resource_name.strip(), resource_type.strip(), location.strip(), availability.strip()),
        )
        conn.commit()
        return True, f"Resource '{resource_name}' ({resource_id}) added successfully."
    except Error as err:
        if err.errno == 1062:
            return False, "A resource with this Resource ID already exists."
        return False, f"Database error while adding resource: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_all_resources():
    """Fetch all academic resources ordered by Resource ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT resource_id, resource_name, resource_type, location, availability
            FROM resources
            ORDER BY resource_id ASC
        """
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def filter_resources(resource_type="All", availability="All"):
    """Filter academic resources by type and/or availability status."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        conditions = []
        params = []

        if resource_type and resource_type != "All":
            conditions.append("resource_type = %s")
            params.append(resource_type)
        if availability and availability != "All":
            conditions.append("availability = %s")
            params.append(availability)

        query = """
            SELECT resource_id, resource_name, resource_type, location, availability
            FROM resources
        """
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY resource_id ASC"

        cursor.execute(query, tuple(params))
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def search_resources(keyword):
    """Search academic resources by ID, name, type, location, or availability."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        like_term = f"%{keyword.strip()}%"
        query = """
            SELECT resource_id, resource_name, resource_type, location, availability
            FROM resources
            WHERE resource_id LIKE %s
               OR resource_name LIKE %s
               OR resource_type LIKE %s
               OR location LIKE %s
               OR availability LIKE %s
            ORDER BY resource_id ASC
        """
        cursor.execute(query, (like_term, like_term, like_term, like_term, like_term))
        return cursor.fetchall()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_resource_by_id(resource_id):
    """Fetch a single resource record by Resource ID."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT resource_id, resource_name, resource_type, location, availability
            FROM resources
            WHERE resource_id = %s
        """
        cursor.execute(query, (resource_id.strip(),))
        return cursor.fetchone()
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def update_resource(resource_id, resource_name, resource_type, location, availability):
    """Update an existing academic resource record in MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            UPDATE resources
            SET resource_name = %s, resource_type = %s, location = %s, availability = %s
            WHERE resource_id = %s
        """
        cursor.execute(
            query,
            (resource_name.strip(), resource_type.strip(), location.strip(), availability.strip(), int(str(resource_id).strip())))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No resource found with ID '{resource_id}'."
        return True, f"Resource '{resource_id}' updated successfully."
    except Error as err:
        return False, f"Database error while updating resource: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def delete_resource(resource_id):
    """Delete an academic resource record from MySQL."""
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM resources WHERE resource_id = %s"
        cursor.execute(query, (int(str(resource_id).strip()),))
        conn.commit()
        if cursor.rowcount == 0:
            return False, f"No resource found with ID '{resource_id}'."
        return True, f"Resource '{resource_id}' deleted permanently."
    except Error as err:
        return False, f"Database error while deleting resource: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


# ============================================================================
# QUICK COMMAND-LINE DATABASE CHECK
# ============================================================================

if __name__ == "__main__":
    ok, msg = test_connection()
    print(msg)
    if ok:
        print("Current Record Counts:", get_dashboard_counts())
