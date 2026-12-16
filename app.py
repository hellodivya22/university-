"""
app.py
------
Main Streamlit frontend for the University Administration and Academic
Resource Management System.

Modules:
1. Dashboard
2. Student Management
3. Faculty Management
4. Course Management
5. Academic Resource Management
6. Simple University Chatbot (Rule-based using Python if-elif)

Color Palette:
- Navy Blue:  #142B4A
- Teal:       #256D85
- White:      #FFFFFF
- Light Grey: #F2F5F9
"""

import html
import streamlit as st
import database


# ============================================================================
# PAGE CONFIGURATION & CUSTOM STYLING
# ============================================================================

st.set_page_config(
    page_title="University Administration System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_custom_css():
    """Apply the Navy Blue, Teal, White, and Light Grey theme."""
    st.markdown(
        """
        <style>
            /* Global font and light grey background */
            html, body, [class*="css"] {
                font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
            }

            [data-testid="stAppViewContainer"] {
                background-color: #F2F5F9;
                color: #142B4A;
            }

            [data-testid="stHeader"] {
                background-color: #F2F5F9;
            }

            /* Sidebar styling (Navy Blue #142B4A) */
            [data-testid="stSidebar"] {
                background-color: #142B4A;
            }

            [data-testid="stSidebar"] * {
                color: #FFFFFF;
            }

            /* Sidebar radio navigation styling */
            [data-testid="stSidebar"] .stRadio > div {
                gap: 6px;
            }

            [data-testid="stSidebar"] .stRadio label {
                background-color: rgba(255, 255, 255, 0.06);
                padding: 10px 14px;
                border-radius: 8px;
                border-left: 4px solid transparent;
                transition: background-color 0.2s ease;
                width: 100%;
            }

            [data-testid="stSidebar"] .stRadio label:hover {
                background-color: #256D85;
                border-left: 4px solid #FFFFFF;
            }

            /* Top university portal banner */
            .portal-banner {
                background-color: #142B4A;
                color: #FFFFFF;
                padding: 20px 26px;
                border-radius: 12px;
                border-bottom: 5px solid #256D85;
                margin-bottom: 22px;
                box-shadow: 0 4px 12px rgba(20, 43, 74, 0.12);
            }

            .portal-banner h1 {
                margin: 0;
                font-size: 1.75rem;
                font-weight: 700;
                color: #FFFFFF;
            }

            .portal-banner p {
                margin: 6px 0 0 0;
                font-size: 0.96rem;
                color: #DCE6F2;
            }

            /* Dashboard metric cards */
            .metric-card {
                background-color: #FFFFFF;
                border-radius: 12px;
                padding: 20px 22px;
                border-left: 6px solid #256D85;
                box-shadow: 0 2px 8px rgba(20, 43, 74, 0.08);
                margin-bottom: 14px;
            }

            .metric-card-navy {
                border-left-color: #142B4A;
            }

            .metric-label {
                font-size: 0.88rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.04em;
                color: #256D85;
                margin-bottom: 6px;
            }

            .metric-value {
                font-size: 2.15rem;
                font-weight: 700;
                color: #142B4A;
                line-height: 1.1;
            }

            .metric-sub {
                font-size: 0.82rem;
                color: #5C6F84;
                margin-top: 6px;
            }

            /* White content card wrapper */
            .section-card {
                background-color: #FFFFFF;
                border-radius: 10px;
                padding: 18px 22px;
                border: 1px solid #E1E8F0;
                box-shadow: 0 2px 6px rgba(20, 43, 74, 0.05);
                margin-bottom: 16px;
            }

            .section-title {
                color: #142B4A;
                font-size: 1.1rem;
                font-weight: 700;
                margin-bottom: 6px;
            }

            /* Primary and form buttons */
            .stButton > button,
            .stFormSubmitButton > button {
                background-color: #256D85;
                color: #FFFFFF;
                border: none;
                border-radius: 8px;
                padding: 0.5rem 1.2rem;
                font-weight: 600;
            }

            .stButton > button:hover,
            .stFormSubmitButton > button:hover {
                background-color: #142B4A;
                color: #FFFFFF;
            }

            /* Tabs styling */
            .stTabs [data-baseweb="tab-list"] {
                gap: 8px;
            }

            .stTabs [data-baseweb="tab"] {
                background-color: #FFFFFF;
                border-radius: 8px 8px 0 0;
                padding: 10px 18px;
                color: #142B4A;
                font-weight: 600;
                border: 1px solid #DCE4EE;
            }

            .stTabs [aria-selected="true"] {
                background-color: #142B4A !important;
                color: #FFFFFF !important;
                border-color: #142B4A !important;
            }

            /* Form containers */
            [data-testid="stForm"] {
                background-color: #FFFFFF;
                padding: 20px;
                border-radius: 10px;
                border: 1px solid #DCE4EE;
            }

            /* Chatbot message styling */
            .chat-user {
                background-color: #256D85;
                color: #FFFFFF;
                padding: 12px 16px;
                border-radius: 12px 12px 2px 12px;
                margin: 8px 0;
                max-width: 82%;
                margin-left: auto;
            }

            .chat-bot {
                background-color: #FFFFFF;
                color: #142B4A;
                padding: 12px 16px;
                border-radius: 12px 12px 12px 2px;
                border-left: 4px solid #142B4A;
                border-top: 1px solid #DCE4EE;
                border-right: 1px solid #DCE4EE;
                border-bottom: 1px solid #DCE4EE;
                margin: 8px 0;
                max-width: 88%;
                white-space: pre-line;
            }

            .status-pill-ok {
                background-color: #256D85;
                color: #FFFFFF;
                padding: 6px 12px;
                border-radius: 20px;
                font-size: 0.82rem;
                font-weight: 600;
                display: inline-block;
            }

            .status-pill-err {
                background-color: #B91C1C;
                color: #FFFFFF;
                padding: 6px 12px;
                border-radius: 20px;
                font-size: 0.82rem;
                font-weight: 600;
                display: inline-block;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================================
# HELPER FUNCTIONS FOR UI & VALIDATION
# ============================================================================

DEPARTMENTS = [
    "Computer Science",
    "Electronics",
    "Mechanical Engineering",
    "Civil Engineering",
    "Mathematics",
    "Physics",
    "Business Administration",
]

ACADEMIC_YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year", "Postgraduate"]
RESOURCE_TYPES = ["Classroom", "Laboratory", "Library"]
AVAILABILITY_OPTIONS = ["Available", "Occupied", "Under Maintenance"]


def show_flash_message():
    """Display one-time feedback stored before st.rerun()."""
    flash = st.session_state.pop("flash_message", None)
    if flash:
        msg_type, msg_text = flash
        if msg_type == "success":
            st.success(msg_text)
        else:
            st.error(msg_text)


def set_flash_and_rerun(msg_type, msg_text):
    """Store a status message and rerun so tables and dropdowns refresh from MySQL."""
    st.session_state["flash_message"] = (msg_type, msg_text)
    st.rerun()


def render_banner(title, subtitle):
    """Render the top institutional banner."""
    safe_title = html.escape(title)
    safe_subtitle = html.escape(subtitle)
    st.markdown(
        f"""
        <div class="portal-banner">
            <h1>{safe_title}</h1>
            <p>{safe_subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(label, value, subtitle, navy_accent=False):
    """Render a clean white metric card with Navy or Teal accent."""
    accent_class = "metric-card metric-card-navy" if navy_accent else "metric-card"
    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_sub = html.escape(str(subtitle))
    st.markdown(
        f"""
        <div class="{accent_class}">
            <div class="metric-label">{safe_label}</div>
            <div class="metric-value">{safe_value}</div>
            <div class="metric-sub">{safe_sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def is_valid_email(email):
    """Perform a simple beginner-friendly email format check."""
    cleaned = email.strip()
    return "@" in cleaned and "." in cleaned.split("@")[-1] and " " not in cleaned


def format_rows_for_display(rows, column_labels):
    """
    Convert a list of MySQL dictionaries into user-friendly column headers
    without using Pandas.
    """
    formatted = []
    for row in rows:
        item = {}
        for db_key, display_name in column_labels.items():
            value = row.get(db_key)
            item[display_name] = value if value is not None else "Unassigned"
        formatted.append(item)
    return formatted


# ============================================================================
# MODULE A: DASHBOARD
# ============================================================================

def render_dashboard():
    """Display live university counts and overview fetched directly from MySQL."""
    render_banner(
        "University Administration Dashboard",
        "Real-time overview of students, faculty, courses, and campus academic resources.",
    )

    counts = database.get_dashboard_counts()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card("Total Students", counts["students"], "Enrolled student records", navy_accent=True)
    with col2:
        render_metric_card("Total Faculty", counts["faculty"], "Registered teaching staff", navy_accent=False)
    with col3:
        render_metric_card("Total Courses", counts["courses"], "Active academic courses", navy_accent=True)
    with col4:
        render_metric_card("Academic Resources", counts["resources"], "Classrooms, labs & library", navy_accent=False)

    st.markdown("### Academic Resource Availability Summary")
    available_list = database.filter_resources(availability="Available")
    occupied_list = database.filter_resources(availability="Occupied")
    maintenance_list = database.filter_resources(availability="Under Maintenance")

    rcol1, rcol2, rcol3 = st.columns(3)
    with rcol1:
        render_metric_card("Available Resources", len(available_list), "Ready for scheduling", navy_accent=False)
    with rcol2:
        render_metric_card("Occupied Resources", len(occupied_list), "Currently in use", navy_accent=True)
    with rcol3:
        render_metric_card("Under Maintenance", len(maintenance_list), "Temporarily unavailable", navy_accent=False)

    st.markdown("### Quick Course & Faculty Overview")
    courses = database.get_all_courses()
    if courses:
        display_courses = format_rows_for_display(
            courses,
            {
                "course_id": "Course ID",
                "course_name": "Course Name",
                "department": "Department",
                "faculty_name": "Assigned Faculty",
            },
        )
        st.dataframe(display_courses, use_container_width=True, hide_index=True)
    else:
        st.info("No courses found in the database yet. Add courses in Course Management.")


# ============================================================================
# MODULE B: STUDENT MANAGEMENT
# ============================================================================

def render_student_management():
    """CRUD and search interface for student records."""
    render_banner(
        "Student Management",
        "Add, view, search, update, and delete student records stored in MySQL.",
    )
    show_flash_message()

    tab_view, tab_add, tab_update, tab_delete = st.tabs(
        ["View & Search Students", "Add Student", "Update Student", "Delete Student"]
    )

    # --- View & Search ---
    with tab_view:
        search_keyword = st.text_input(
            "Search Students",
            placeholder="Search by Student ID, Name, Email, Department, or Academic Year...",
            key="student_search_input",
        )
        if search_keyword.strip():
            students = database.search_students(search_keyword)
        else:
            students = database.get_all_students()

        st.write(f"**Showing {len(students)} student record(s)**")
        if students:
            formatted = format_rows_for_display(
                students,
                {
                    "student_id": "Student ID",
                    "name": "Name",
                    "email": "Email",
                    "department": "Department",
                    "academic_year": "Academic Year",
                },
            )
            st.dataframe(formatted, use_container_width=True, hide_index=True)
        else:
            st.info("No matching student records found.")

    # --- Add Student ---
    with tab_add:
        with st.form("add_student_form", clear_on_submit=True):
            st.subheader("Register New Student")
            col1, col2 = st.columns(2)
            with col1:
                student_id = st.text_input("Student ID *", placeholder="e.g., STU105")
                name = st.text_input("Full Name *", placeholder="e.g., Kavya Menon")
                email = st.text_input("Email Address *", placeholder="e.g., kavya.menon@university.edu")
            with col2:
                department = st.selectbox("Department *", DEPARTMENTS)
                academic_year = st.selectbox("Academic Year *", ACADEMIC_YEARS)

            submitted = st.form_submit_button("Add Student")
            if submitted:
                if not student_id.strip() or not name.strip() or not email.strip():
                    st.error("Please fill in Student ID, Full Name, and Email Address.")
                elif not is_valid_email(email):
                    st.error("Please enter a valid email address.")
                else:
                    ok, msg = database.add_student(student_id, name, email, department, academic_year)
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)

    # --- Update Student ---
    with tab_update:
        all_students = database.get_all_students()
        if not all_students:
            st.info("No students available to update. Please add a student first.")
        else:
            student_options = {f"{s['student_id']} - {s['name']}": s for s in all_students}
            selected_label = st.selectbox("Select Student to Update", list(student_options.keys()))
            selected_student = student_options[selected_label]

            dept_list = DEPARTMENTS if selected_student["department"] in DEPARTMENTS else [selected_student["department"]] + DEPARTMENTS
            year_list = ACADEMIC_YEARS if selected_student["academic_year"] in ACADEMIC_YEARS else [selected_student["academic_year"]] + ACADEMIC_YEARS
            dept_index = dept_list.index(selected_student["department"])
            year_index = year_list.index(selected_student["academic_year"])

            with st.form("update_student_form"):
                st.subheader(f"Editing Student: {selected_student['student_id']}")
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("Full Name *", value=selected_student["name"])
                    new_email = st.text_input("Email Address *", value=selected_student["email"])
                with col2:
                    new_department = st.selectbox("Department *", dept_list, index=dept_index)
                    new_year = st.selectbox("Academic Year *", year_list, index=year_index)

                update_submitted = st.form_submit_button("Update Student")
                if update_submitted:
                    if not new_name.strip() or not new_email.strip():
                        st.error("Name and Email Address cannot be empty.")
                    elif not is_valid_email(new_email):
                        st.error("Please enter a valid email address.")
                    else:
                        ok, msg = database.update_student(
                            selected_student["student_id"],
                            new_name,
                            new_email,
                            new_department,
                            new_year,
                        )
                        if ok:
                            set_flash_and_rerun("success", msg)
                        else:
                            st.error(msg)

    # --- Delete Student ---
    with tab_delete:
        all_students = database.get_all_students()
        if not all_students:
            st.info("No students available to delete.")
        else:
            delete_options = {f"{s['student_id']} - {s['name']} ({s['department']})": s for s in all_students}
            selected_del_label = st.selectbox("Select Student to Delete", list(delete_options.keys()), key="del_student_select")
            target_student = delete_options[selected_del_label]

            st.warning(
                f"You are about to permanently delete **{target_student['name']}** "
                f"(ID: `{target_student['student_id']}`, Email: `{target_student['email']}`)."
            )
            confirm_del = st.checkbox("I confirm permanent deletion of this student record.", key="confirm_del_student")
            if st.button("Delete Student", key="btn_delete_student"):
                if not confirm_del:
                    st.error("Please check the confirmation box before deleting.")
                else:
                    ok, msg = database.delete_student(target_student["student_id"])
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)


# ============================================================================
# MODULE C: FACULTY MANAGEMENT
# ============================================================================

def render_faculty_management():
    """CRUD interface for faculty records."""
    render_banner(
        "Faculty Management",
        "Manage university faculty profiles and department assignments in MySQL.",
    )
    show_flash_message()

    tab_view, tab_add, tab_update, tab_delete = st.tabs(
        ["View Faculty", "Add Faculty", "Update Faculty", "Delete Faculty"]
    )

    # --- View Faculty ---
    with tab_view:
        search_keyword = st.text_input(
            "Search Faculty",
            placeholder="Search by Faculty ID, Name, Email, or Department...",
            key="faculty_search_input",
        )
        if search_keyword.strip():
            faculty_list = database.search_faculty(search_keyword)
        else:
            faculty_list = database.get_all_faculty()

        st.write(f"**Showing {len(faculty_list)} faculty record(s)**")
        if faculty_list:
            formatted = format_rows_for_display(
                faculty_list,
                {
                    "faculty_id": "Faculty ID",
                    "name": "Name",
                    "email": "Email",
                    "department": "Department",
                },
            )
            st.dataframe(formatted, use_container_width=True, hide_index=True)
        else:
            st.info("No matching faculty records found.")

    # --- Add Faculty ---
    with tab_add:
        with st.form("add_faculty_form", clear_on_submit=True):
            st.subheader("Add New Faculty Member")
            col1, col2 = st.columns(2)
            with col1:
                faculty_id = st.text_input("Faculty ID *", placeholder="e.g., FAC104")
                name = st.text_input("Faculty Name *", placeholder="e.g., Dr. Vikram Rao")
            with col2:
                email = st.text_input("Email Address *", placeholder="e.g., vikram.rao@university.edu")
                department = st.selectbox("Department *", DEPARTMENTS)

            submitted = st.form_submit_button("Add Faculty")
            if submitted:
                if not faculty_id.strip() or not name.strip() or not email.strip():
                    st.error("Please fill in Faculty ID, Name, and Email Address.")
                elif not is_valid_email(email):
                    st.error("Please enter a valid email address.")
                else:
                    ok, msg = database.add_faculty(faculty_id, name, email, department)
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)

    # --- Update Faculty ---
    with tab_update:
        all_faculty = database.get_all_faculty()
        if not all_faculty:
            st.info("No faculty records available to update.")
        else:
            faculty_options = {f"{f['faculty_id']} - {f['name']}": f for f in all_faculty}
            selected_label = st.selectbox("Select Faculty Member to Update", list(faculty_options.keys()))
            selected_faculty = faculty_options[selected_label]

            dept_list = DEPARTMENTS if selected_faculty["department"] in DEPARTMENTS else [selected_faculty["department"]] + DEPARTMENTS
            dept_index = dept_list.index(selected_faculty["department"])

            with st.form("update_faculty_form"):
                st.subheader(f"Editing Faculty: {selected_faculty['faculty_id']}")
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("Faculty Name *", value=selected_faculty["name"])
                    new_email = st.text_input("Email Address *", value=selected_faculty["email"])
                with col2:
                    new_department = st.selectbox("Department *", dept_list, index=dept_index)

                update_submitted = st.form_submit_button("Update Faculty")
                if update_submitted:
                    if not new_name.strip() or not new_email.strip():
                        st.error("Name and Email Address cannot be empty.")
                    elif not is_valid_email(new_email):
                        st.error("Please enter a valid email address.")
                    else:
                        ok, msg = database.update_faculty(
                            selected_faculty["faculty_id"],
                            new_name,
                            new_email,
                            new_department,
                        )
                        if ok:
                            set_flash_and_rerun("success", msg)
                        else:
                            st.error(msg)

    # --- Delete Faculty ---
    with tab_delete:
        all_faculty = database.get_all_faculty()
        if not all_faculty:
            st.info("No faculty records available to delete.")
        else:
            delete_options = {f"{f['faculty_id']} - {f['name']} ({f['department']})": f for f in all_faculty}
            selected_del_label = st.selectbox("Select Faculty Member to Delete", list(delete_options.keys()), key="del_faculty_select")
            target_faculty = delete_options[selected_del_label]

            st.warning(
                f"Deleting **{target_faculty['name']}** (`{target_faculty['faculty_id']}`) will permanently remove this record "
                "and mark any assigned courses as Unassigned."
            )
            confirm_del = st.checkbox("I confirm permanent deletion of this faculty record.", key="confirm_del_faculty")
            if st.button("Delete Faculty", key="btn_delete_faculty"):
                if not confirm_del:
                    st.error("Please check the confirmation box before deleting.")
                else:
                    ok, msg = database.delete_faculty(target_faculty["faculty_id"])
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)


# ============================================================================
# MODULE D: COURSE MANAGEMENT
# ============================================================================

def render_course_management():
    """CRUD and faculty assignment interface for university courses."""
    render_banner(
        "Course Management",
        "Manage academic courses and assign faculty instructors in MySQL.",
    )
    show_flash_message()

    tab_view, tab_add, tab_update, tab_assign, tab_delete = st.tabs(
        ["View Courses", "Add Course", "Update Course", "Assign Faculty", "Delete Course"]
    )

    all_faculty = database.get_all_faculty()
    faculty_dropdown = {"Unassigned": None}
    for fac in all_faculty:
        faculty_dropdown[f"{fac['faculty_id']} - {fac['name']} ({fac['department']})"] = fac["faculty_id"]

    # --- View Courses ---
    with tab_view:
        search_keyword = st.text_input(
            "Search Courses",
            placeholder="Search by Course ID, Course Name, Department, or Faculty Name...",
            key="course_search_input",
        )
        if search_keyword.strip():
            courses = database.search_courses(search_keyword)
        else:
            courses = database.get_all_courses()

        st.write(f"**Showing {len(courses)} course record(s)**")
        if courses:
            formatted = format_rows_for_display(
                courses,
                {
                    "course_id": "Course ID",
                    "course_name": "Course Name",
                    "department": "Department",
                    "faculty_id": "Faculty ID",
                    "faculty_name": "Assigned Faculty",
                },
            )
            st.dataframe(formatted, use_container_width=True, hide_index=True)
        else:
            st.info("No matching courses found.")

    # --- Add Course ---
    with tab_add:
        with st.form("add_course_form", clear_on_submit=True):
            st.subheader("Create New Course")
            col1, col2 = st.columns(2)
            with col1:
                course_id = st.text_input("Course ID *", placeholder="e.g., CS305")
                course_name = st.text_input("Course Name *", placeholder="e.g., Database Management Systems")
            with col2:
                department = st.selectbox("Department *", DEPARTMENTS)
                selected_fac_label = st.selectbox("Assign Faculty (Optional)", list(faculty_dropdown.keys()))

            submitted = st.form_submit_button("Add Course")
            if submitted:
                if not course_id.strip() or not course_name.strip():
                    st.error("Please enter both Course ID and Course Name.")
                else:
                    fac_id = faculty_dropdown[selected_fac_label]
                    ok, msg = database.add_course(course_id, course_name, department, fac_id)
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)

    # --- Update Course ---
    with tab_update:
        all_courses = database.get_all_courses()
        if not all_courses:
            st.info("No courses available to update.")
        else:
            course_options = {f"{c['course_id']} - {c['course_name']}": c for c in all_courses}
            selected_course_label = st.selectbox("Select Course to Update", list(course_options.keys()))
            selected_course = course_options[selected_course_label]

            dept_list = DEPARTMENTS if selected_course["department"] in DEPARTMENTS else [selected_course["department"]] + DEPARTMENTS
            dept_index = dept_list.index(selected_course["department"])

            # Find current faculty selection index
            faculty_labels = list(faculty_dropdown.keys())
            current_fac_index = 0
            for idx, lbl in enumerate(faculty_labels):
                if faculty_dropdown[lbl] == selected_course["faculty_id"]:
                    current_fac_index = idx
                    break

            with st.form("update_course_form"):
                st.subheader(f"Editing Course: {selected_course['course_id']}")
                col1, col2 = st.columns(2)
                with col1:
                    new_course_name = st.text_input("Course Name *", value=selected_course["course_name"])
                    new_department = st.selectbox("Department *", dept_list, index=dept_index)
                with col2:
                    new_fac_label = st.selectbox("Assigned Faculty", faculty_labels, index=current_fac_index)

                update_submitted = st.form_submit_button("Update Course")
                if update_submitted:
                    if not new_course_name.strip():
                        st.error("Course Name cannot be empty.")
                    else:
                        ok, msg = database.update_course(
                            selected_course["course_id"],
                            new_course_name,
                            new_department,
                            faculty_dropdown[new_fac_label],
                        )
                        if ok:
                            set_flash_and_rerun("success", msg)
                        else:
                            st.error(msg)

    # --- Assign Faculty to Course ---
    with tab_assign:
        all_courses = database.get_all_courses()
        if not all_courses:
            st.info("No courses available. Add a course first.")
        else:
            with st.form("assign_faculty_form"):
                st.subheader("Assign Faculty to Course")
                assign_course_options = {
                    f"{c['course_id']} - {c['course_name']} (Current: {c['faculty_name']})": c["course_id"]
                    for c in all_courses
                }
                chosen_course_label = st.selectbox("Select Course", list(assign_course_options.keys()))
                chosen_fac_label = st.selectbox("Select Faculty Instructor", list(faculty_dropdown.keys()))

                assign_submitted = st.form_submit_button("Save Assignment")
                if assign_submitted:
                    ok, msg = database.assign_faculty_to_course(
                        assign_course_options[chosen_course_label],
                        faculty_dropdown[chosen_fac_label],
                    )
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)

    # --- Delete Course ---
    with tab_delete:
        all_courses = database.get_all_courses()
        if not all_courses:
            st.info("No courses available to delete.")
        else:
            delete_options = {f"{c['course_id']} - {c['course_name']}": c for c in all_courses}
            selected_del_label = st.selectbox("Select Course to Delete", list(delete_options.keys()), key="del_course_select")
            target_course = delete_options[selected_del_label]

            st.warning(
                f"You are about to permanently delete course **{target_course['course_name']}** "
                f"(ID: `{target_course['course_id']}`)."
            )
            confirm_del = st.checkbox("I confirm permanent deletion of this course.", key="confirm_del_course")
            if st.button("Delete Course", key="btn_delete_course"):
                if not confirm_del:
                    st.error("Please check the confirmation box before deleting.")
                else:
                    ok, msg = database.delete_course(target_course["course_id"])
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)


# ============================================================================
# MODULE E: ACADEMIC RESOURCE MANAGEMENT
# ============================================================================

def render_resource_management():
    """Manage Classrooms, Laboratories, Library resources, and availability."""
    render_banner(
        "Academic Resource Management",
        "Manage classrooms, laboratories, and library resources and check live availability.",
    )
    show_flash_message()

    tab_view, tab_add, tab_update, tab_delete = st.tabs(
        ["View & Check Availability", "Add Resource", "Update Resource", "Delete Resource"]
    )

    # --- View & Check Availability ---
    with tab_view:
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            filter_type = st.selectbox("Filter by Resource Type", ["All"] + RESOURCE_TYPES)
        with col2:
            filter_avail = st.selectbox("Check Availability", ["All"] + AVAILABILITY_OPTIONS)
        with col3:
            keyword = st.text_input("Search Keyword", placeholder="Filter by ID, Name, or Location...")

        resources = database.filter_resources(resource_type=filter_type, availability=filter_avail)
        if keyword.strip():
            kw = keyword.strip().lower()
            resources = [
                r
                for r in resources
                if kw in r["resource_id"].lower()
                or kw in r["resource_name"].lower()
                or kw in r["location"].lower()
                or kw in r["resource_type"].lower()
                or kw in r["availability"].lower()
            ]

        st.write(f"**Showing {len(resources)} academic resource(s)**")
        if resources:
            formatted = format_rows_for_display(
                resources,
                {
                    "resource_id": "Resource ID",
                    "resource_name": "Resource Name",
                    "resource_type": "Resource Type",
                    "location": "Location",
                    "availability": "Availability",
                },
            )
            st.dataframe(formatted, use_container_width=True, hide_index=True)
        else:
            st.info("No resources match the selected filters.")

    # --- Add Resource ---
    with tab_add:
        with st.form("add_resource_form", clear_on_submit=True):
            st.subheader("Add Academic Resource")
            col1, col2 = st.columns(2)
            with col1:
                resource_id = st.text_input("Resource ID *", placeholder="e.g., RES105")
                resource_name = st.text_input("Resource Name *", placeholder="e.g., Seminar Hall B-201")
                resource_type = st.selectbox("Resource Type *", RESOURCE_TYPES)
            with col2:
                location = st.text_input("Location *", placeholder="e.g., Academic Block B, 2nd Floor")
                availability = st.selectbox("Availability *", AVAILABILITY_OPTIONS)

            submitted = st.form_submit_button("Add Resource")
            if submitted:
                if not resource_id.strip() or not resource_name.strip() or not location.strip():
                    st.error("Please fill in Resource ID, Resource Name, and Location.")
                else:
                    ok, msg = database.add_resource(resource_id, resource_name, resource_type, location, availability)
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)

    # --- Update Resource ---
    with tab_update:
        all_resources = database.get_all_resources()
        if not all_resources:
            st.info("No resources available to update.")
        else:
            res_options = {f"{r['resource_id']} - {r['resource_name']} ({r['availability']})": r for r in all_resources}
            selected_res_label = st.selectbox("Select Resource to Update", list(res_options.keys()))
            selected_res = res_options[selected_res_label]

            type_list = RESOURCE_TYPES if selected_res["resource_type"] in RESOURCE_TYPES else [selected_res["resource_type"]] + RESOURCE_TYPES
            avail_list = AVAILABILITY_OPTIONS if selected_res["availability"] in AVAILABILITY_OPTIONS else [selected_res["availability"]] + AVAILABILITY_OPTIONS
            type_index = type_list.index(selected_res["resource_type"])
            avail_index = avail_list.index(selected_res["availability"])

            with st.form("update_resource_form"):
                st.subheader(f"Editing Resource: {selected_res['resource_id']}")
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("Resource Name *", value=selected_res["resource_name"])
                    new_type = st.selectbox("Resource Type *", type_list, index=type_index)
                with col2:
                    new_location = st.text_input("Location *", value=selected_res["location"])
                    new_availability = st.selectbox("Availability *", avail_list, index=avail_index)

                update_submitted = st.form_submit_button("Update Resource")
                if update_submitted:
                    if not new_name.strip() or not new_location.strip():
                        st.error("Resource Name and Location cannot be empty.")
                    else:
                        ok, msg = database.update_resource(
                            selected_res["resource_id"],
                            new_name,
                            new_type,
                            new_location,
                            new_availability,
                        )
                        if ok:
                            set_flash_and_rerun("success", msg)
                        else:
                            st.error(msg)

    # --- Delete Resource ---
    with tab_delete:
        all_resources = database.get_all_resources()
        if not all_resources:
            st.info("No resources available to delete.")
        else:
            delete_options = {f"{r['resource_id']} - {r['resource_name']} ({r['resource_type']})": r for r in all_resources}
            selected_del_label = st.selectbox("Select Resource to Delete", list(delete_options.keys()), key="del_resource_select")
            target_res = delete_options[selected_del_label]

            st.warning(
                f"You are about to permanently delete resource **{target_res['resource_name']}** "
                f"(ID: `{target_res['resource_id']}`)."
            )
            confirm_del = st.checkbox("I confirm permanent deletion of this resource.", key="confirm_del_resource")
            if st.button("Delete Resource", key="btn_delete_resource"):
                if not confirm_del:
                    st.error("Please check the confirmation box before deleting.")
                else:
                    ok, msg = database.delete_resource(target_res["resource_id"])
                    if ok:
                        set_flash_and_rerun("success", msg)
                    else:
                        st.error(msg)


# ============================================================================
# MODULE F: SIMPLE RULE-BASED UNIVERSITY CHATBOT (if-elif)
# ============================================================================

def _extract_search_term(text, stop_words):
    """Extract a clean search keyword from a user question for MySQL lookup."""
    cleaned = text.lower()
    for ch in ["?", "!", ".", ",", "'", '"']:
        cleaned = cleaned.replace(ch, " ")
    words = [w for w in cleaned.split() if w not in stop_words]
    return " ".join(words).strip()


def generate_chatbot_reply(user_message):
    """
    Rule-based chatbot using Python if-elif conditions.
    Queries MySQL directly whenever database records are requested.
    """
    text = user_message.strip().lower()
    cleaned_words = [w.strip("!?.,'\"") for w in text.split()]

    if not text:
        return "Please enter a question about students, faculty, courses, resources, or navigation."

    # 1. Greetings and general help
    if any(word in cleaned_words for word in ["hi", "hello", "hey"]) or "help" in text:
        return (
            "Hello! I am the University Administration Assistant.\n"
            "You can ask me about:\n"
            "- Counts & summary (e.g., 'How many students or courses are there?')\n"
            "- Students (e.g., 'Show students' or 'Find student Aarav' or 'Find student STU101')\n"
            "- Faculty (e.g., 'List faculty' or 'Find faculty Computer Science')\n"
            "- Courses (e.g., 'Available courses' or 'Course CS201')\n"
            "- Academic resources (e.g., 'Available laboratories', 'Classrooms', 'Library resources')\n"
            "- App navigation (e.g., 'How do I add a student?' or 'How to assign faculty?')"
        )

    # 2. Application navigation help
    elif any(phrase in text for phrase in ["how do i", "how to", "navigate", "navigation", "where can i", "menu", "sidebar"]):
        if "student" in text:
            return (
                "Navigation Guide - Student Management:\n"
                "1. Select 'Student Management' from the left sidebar.\n"
                "2. Use 'Add Student' to register, 'View & Search Students' to browse/search, "
                "'Update Student' to edit details, or 'Delete Student' to remove a record."
            )
        elif "faculty" in text and "course" in text:
            return (
                "Navigation Guide - Assign Faculty to Course:\n"
                "1. Select 'Course Management' from the left sidebar.\n"
                "2. Open the 'Assign Faculty' tab, pick the course and faculty member, and click 'Save Assignment'."
            )
        elif "faculty" in text:
            return (
                "Navigation Guide - Faculty Management:\n"
                "1. Select 'Faculty Management' from the left sidebar.\n"
                "2. Use the tabs to View, Add, Update, or Delete faculty records."
            )
        elif "course" in text:
            return (
                "Navigation Guide - Course Management:\n"
                "1. Select 'Course Management' from the left sidebar.\n"
                "2. Use the tabs to View, Add, Update, Assign Faculty, or Delete courses."
            )
        elif any(word in text for word in ["resource", "classroom", "lab", "library", "availability"]):
            return (
                "Navigation Guide - Academic Resources:\n"
                "1. Select 'Academic Resources' from the left sidebar.\n"
                "2. In 'View & Check Availability', filter by Resource Type or Availability status.\n"
                "3. Use the other tabs to Add, Update, or Delete resources."
            )
        else:
            return (
                "Application Navigation:\n"
                "Use the Navy Blue sidebar on the left to switch between all six modules:\n"
                "- Dashboard\n- Student Management\n- Faculty Management\n"
                "- Course Management\n- Academic Resources\n- University Chatbot"
            )

    # 3. Total counts / Dashboard statistics (from MySQL)
    elif any(word in text for word in ["how many", "total", "count", "summary", "stats", "dashboard"]):
        counts = database.get_dashboard_counts()
        if "student" in text:
            return f"There are currently {counts['students']} student(s) stored in MySQL."
        elif "faculty" in text or "teacher" in text or "professor" in text:
            return f"There are currently {counts['faculty']} faculty member(s) stored in MySQL."
        elif "course" in text:
            return f"There are currently {counts['courses']} course(s) stored in MySQL."
        elif "resource" in text or "room" in text or "lab" in text or "library" in text:
            return f"There are currently {counts['resources']} academic resource(s) stored in MySQL."
        else:
            return (
                "Live Database Summary (from MySQL):\n"
                f"- Total Students: {counts['students']}\n"
                f"- Total Faculty: {counts['faculty']}\n"
                f"- Total Courses: {counts['courses']}\n"
                f"- Total Academic Resources: {counts['resources']}"
            )

    # 4. Student records (from MySQL)
    elif "student" in text or "stu" in text:
        stop_words = {
            "show", "list", "all", "find", "search", "get", "me", "student", "students",
            "details", "about", "record", "records", "in", "for", "the", "of",
            "which", "what", "who", "are", "is", "there", "please", "tell", "give", "can", "you", "a", "an",
        }
        term = _extract_search_term(text, stop_words)
        results = database.search_students(term) if term else database.get_all_students()
        if not results:
            return f"No student records matched '{term}'." if term else "There are currently no student records in MySQL."
        lines = [f"Found {len(results)} student record(s) in MySQL:"]
        for s in results[:10]:
            lines.append(f"- {s['student_id']}: {s['name']} | {s['department']} | {s['academic_year']} ({s['email']})")
        if len(results) > 10:
            lines.append(f"...and {len(results) - 10} more. Open Student Management to view all.")
        return "\n".join(lines)

    # 5. Faculty details (from MySQL)
    elif any(word in text for word in ["faculty", "professor", "teacher", "instructor", "fac"]):
        stop_words = {
            "show", "list", "all", "find", "search", "get", "me", "faculty", "members",
            "professor", "teacher", "instructor", "details", "about", "in", "for", "the", "of",
            "which", "what", "who", "are", "is", "there", "please", "tell", "give", "can", "you", "a", "an",
        }
        term = _extract_search_term(text, stop_words)
        results = database.search_faculty(term) if term else database.get_all_faculty()
        if not results:
            return f"No faculty records matched '{term}'." if term else "There are currently no faculty records in MySQL."
        lines = [f"Found {len(results)} faculty record(s) in MySQL:"]
        for f in results[:10]:
            lines.append(f"- {f['faculty_id']}: {f['name']} | {f['department']} ({f['email']})")
        if len(results) > 10:
            lines.append(f"...and {len(results) - 10} more. Open Faculty Management to view all.")
        return "\n".join(lines)

    # 6. Course records (from MySQL)
    elif any(word in text for word in ["course", "courses", "subject", "subjects"]):
        stop_words = {
            "show", "list", "all", "available", "find", "search", "get", "me", "course", "courses",
            "subject", "subjects", "details", "about", "in", "for", "the", "of",
            "which", "what", "who", "are", "is", "taught", "by", "assigned", "to", "there", "please", "tell", "give", "can", "you", "a", "an",
        }
        term = _extract_search_term(text, stop_words)
        results = database.search_courses(term) if term else database.get_all_courses()
        if not results:
            return f"No courses matched '{term}'." if term else "There are currently no courses in MySQL."
        lines = [f"Found {len(results)} course(s) in MySQL:"]
        for c in results[:10]:
            lines.append(f"- {c['course_id']}: {c['course_name']} | Dept: {c['department']} | Faculty: {c['faculty_name']}")
        if len(results) > 10:
            lines.append(f"...and {len(results) - 10} more. Open Course Management to view all.")
        return "\n".join(lines)

    # 7. Academic resources & availability (from MySQL)
    elif any(word in text for word in ["resource", "resources", "classroom", "lab", "laboratory", "laboratories", "library", "available", "availability", "occupied"]):
        res_type = "All"
        if "classroom" in text:
            res_type = "Classroom"
        elif "lab" in text or "laboratory" in text or "laboratories" in text:
            res_type = "Laboratory"
        elif "library" in text:
            res_type = "Library"

        avail = "All"
        if "available" in text:
            avail = "Available"
        elif "occupied" in text:
            avail = "Occupied"
        elif "maintenance" in text:
            avail = "Under Maintenance"

        results = database.filter_resources(resource_type=res_type, availability=avail)
        if not results:
            return "No matching academic resources were found in MySQL."
        lines = [f"Found {len(results)} resource(s) (Type: {res_type}, Status: {avail}):"]
        for r in results[:10]:
            lines.append(f"- {r['resource_id']}: {r['resource_name']} [{r['resource_type']}] | {r['location']} | {r['availability']}")
        if len(results) > 10:
            lines.append(f"...and {len(results) - 10} more. Open Academic Resources to view all.")
        return "\n".join(lines)

    # 8. Default fallback
    else:
        return (
            "I am a simple rule-based assistant, so I didn't recognize that request.\n"
            "Try asking with keywords like: 'students', 'faculty', 'courses', 'resources', "
            "'available classrooms', 'total count', or 'how to navigate'."
        )


def render_chatbot():
    """Render the rule-based University Chatbot UI."""
    render_banner(
        "University Assistant Chatbot",
        "Rule-based Python assistant (if-elif) connected directly to the MySQL database.",
    )

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = [
            {
                "role": "bot",
                "text": (
                    "Welcome! Ask me about student records, faculty details, available courses, "
                    "campus resources, or how to navigate the portal."
                ),
            }
        ]

    st.markdown("#### Quick Sample Questions")
    q1, q2, q3, q4 = st.columns(4)
    sample_question = None
    if q1.button("Total Counts"):
        sample_question = "Show total counts"
    if q2.button("Available Resources"):
        sample_question = "Show available resources"
    if q3.button("List Courses"):
        sample_question = "Show all courses"
    if q4.button("Navigation Help"):
        sample_question = "How do I navigate the app?"

    if sample_question:
        st.session_state["chat_history"].append({"role": "user", "text": sample_question})
        st.session_state["chat_history"].append({"role": "bot", "text": generate_chatbot_reply(sample_question)})

    # Render chat conversation
    for entry in st.session_state["chat_history"]:
        safe_text = html.escape(entry["text"])
        if entry["role"] == "user":
            st.markdown(f'<div class="chat-user"><strong>You:</strong><br>{safe_text}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-bot"><strong>University Bot:</strong><br>{safe_text}</div>', unsafe_allow_html=True)

    user_prompt = st.chat_input("Ask a question about students, faculty, courses, resources, or navigation...")
    if user_prompt:
        st.session_state["chat_history"].append({"role": "user", "text": user_prompt})
        reply = generate_chatbot_reply(user_prompt)
        st.session_state["chat_history"].append({"role": "bot", "text": reply})
        st.rerun()

    if st.button("Clear Conversation"):
        st.session_state["chat_history"] = [
            {
                "role": "bot",
                "text": "Conversation cleared. Ask me anything about students, faculty, courses, resources, or navigation!",
            }
        ]
        st.rerun()


# ============================================================================
# MAIN APPLICATION NAVIGATION
# ============================================================================

def main():
    apply_custom_css()

    with st.sidebar:
        st.markdown("## 🎓 UniAdmin Portal")
        st.markdown("Academic & Resource System")
        st.markdown("---")

        selected_module = st.radio(
            "Navigation Menu",
            [
                "Dashboard",
                "Student Management",
                "Faculty Management",
                "Course Management",
                "Academic Resources",
                "University Chatbot",
            ],
        )

        st.markdown("---")
        db_ok, db_msg = database.test_connection()
        if db_ok:
            st.markdown('<span class="status-pill-ok">MySQL: Connected</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="status-pill-err">MySQL: Disconnected</span>', unsafe_allow_html=True)
            st.caption(db_msg)

    # Stop cleanly with a helpful setup guide if MySQL is not reachable yet
    if not db_ok:
        render_banner(
            "University Administration System",
            "Database Connection Required",
        )
        st.error(f"Unable to connect to MySQL database `university_db`.\n\nDetails: {db_msg}")
        st.info(
            "Please verify:\n"
            "1. MySQL is started in XAMPP Control Panel or MySQL Service.\n"
            "2. You have executed `schema.sql` to create `university_db` and its tables.\n"
            "3. Your credentials in `.streamlit/secrets.toml` or environment variables (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) match your MySQL server."
        )
        return

    if selected_module == "Dashboard":
        render_dashboard()
    elif selected_module == "Student Management":
        render_student_management()
    elif selected_module == "Faculty Management":
        render_faculty_management()
    elif selected_module == "Course Management":
        render_course_management()
    elif selected_module == "Academic Resources":
        render_resource_management()
    elif selected_module == "University Chatbot":
        render_chatbot()


if __name__ == "__main__":
    main()
