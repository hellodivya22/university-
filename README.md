# University Administration and Academic Resource Management System

A beginner-friendly, full-stack university administration web portal built strictly with **Python**, **Streamlit**, and **MySQL** (`mysql-connector-python`).

All records (students, faculty, courses, and academic resources) are stored permanently in a MySQL database (`university_db`) using parameterized SQL queries.

---

## Features & Modules

1. **Dashboard** – Displays live totals for Students, Faculty, Courses, and Academic Resources fetched directly from MySQL, plus resource availability summaries.
2. **Student Management** – Add, View, Search, Update, and Delete student records (`Student ID`, `Name`, `Email`, `Department`, `Academic Year`).
3. **Faculty Management** – Add, View, Search, Update, and Delete faculty records (`Faculty ID`, `Name`, `Email`, `Department`).
4. **Course Management** – Add, View, Search, Update, Delete courses, and assign faculty instructors (`Course ID`, `Course Name`, `Department`, `Faculty ID`).
5. **Academic Resource Management** – Manage Classrooms, Laboratories, and Library resources (`Resource ID`, `Resource Name`, `Resource Type`, `Location`, `Availability`) and check live availability.
6. **Simple University Chatbot** – Rule-based assistant written with Python `if-elif` statements that queries MySQL directly for counts, students, faculty, courses, resources, and portal navigation help.

---

## Project Structure

```text
university_management/
├── app.py              # Streamlit UI, custom theme, navigation, and chatbot
├── database.py         # MySQL connection and parameterized CRUD functions
├── schema.sql          # SQL script to create university_db, tables, and sample data
├── requirements.txt    # Python dependencies (streamlit, mysql-connector-python)
├── .gitignore          # Keeps secrets, virtual environments, and cache files out of GitHub
└── README.md           # Setup, testing, and GitHub deployment guide
```

---

## Step 1: Set Up MySQL Database

### Option A: Using XAMPP
1. Open **XAMPP Control Panel** and click **Start** next to **Apache** and **MySQL**.
2. Click **Admin** next to MySQL to open **phpMyAdmin** (`http://localhost/phpmyadmin`).
3. Click the **SQL** tab (or **Import** tab), paste/upload the contents of `schema.sql`, and click **Go**.
4. Verify that `university_db` appears with 4 tables: `students`, `faculty`, `courses`, `resources`.

### Option B: Using MySQL Workbench
1. Ensure the MySQL server service is running.
2. Open **MySQL Workbench** and connect to your local MySQL instance.
3. Go to **File -> Open SQL Script...** and select `schema.sql`.
4. Click the **Execute (lightning bolt)** icon to create `university_db`, the 4 tables, and starter records.

---

## Step 2: Configure Database Credentials Securely

Never hardcode your MySQL password inside `database.py` or `app.py`.

### Method 1: Streamlit Secrets File (Recommended for Local & Cloud)
1. Inside `university_management/`, create a folder named `.streamlit` and a file `.streamlit/secrets.toml` (already ignored by `.gitignore`):
   ```toml
   [mysql]
   host = "localhost"
   port = 3306
   user = "root"
   password = "YOUR_MYSQL_PASSWORD"
   database = "university_db"
   ```
   *(If you use XAMPP with the default empty password, leave `password = ""`.)*

### Method 2: Environment Variables (PowerShell)
```powershell
$env:DB_HOST="localhost"
$env:DB_PORT="3306"
$env:DB_USER="root"
$env:DB_PASSWORD="YOUR_MYSQL_PASSWORD"
$env:DB_NAME="university_db"
```

---

## Step 3: Install Dependencies & Run the Application

Open a terminal inside `university_management/`:

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install required libraries:
   ```powershell
   pip install -r requirements.txt
   ```
3. Test the MySQL connection from Python:
   ```powershell
   python database.py
   ```
   Expected output:
   `Connected to MySQL database 'university_db'.`
   `Current Record Counts: {'students': 4, 'faculty': 3, 'courses': 3, 'resources': 4}`
4. Launch the Streamlit application:
   ```powershell
   streamlit run app.py
   ```
5. Open the URL shown in the terminal (usually `http://localhost:8501`).

---

## Step 4: Test All CRUD Operations

Verify permanent MySQL persistence by performing these tests in the web app and refreshing the page (`F5`):
- **Student Management**: Add a student -> Search by name/ID -> Update department/year -> Delete student.
- **Faculty Management**: Add a faculty member -> View in table -> Update email/department -> Delete faculty.
- **Course Management**: Add a course -> Assign a faculty member -> Update course -> Delete course.
- **Academic Resources**: Add a Classroom/Laboratory/Library resource -> Filter by availability -> Update status to `Occupied` -> Delete resource.
- **Dashboard & Chatbot**: Confirm Dashboard metric cards match MySQL counts and ask the chatbot `"How many students?"` or `"Show available laboratories"`.

---

## Step 5: Upload to GitHub Safely (From VS Code)

1. Confirm `.gitignore` contains `.streamlit/secrets.toml`, `.env`, and `.venv/` so passwords and environments are never uploaded.
2. Create a new empty repository on [GitHub](https://github.com/new) (e.g., `university-administration-system`).
3. Open the `university_management/` folder in **VS Code**.
4. Open the VS Code terminal (`Ctrl + ~`) and run:
   ```bash
   git init
   git add .
   git status
   ```
   *(Verify `.streamlit/secrets.toml` and `.env` do NOT appear in `git status`.)*
5. Commit and push to GitHub:
   ```bash
   git commit -m "Initial commit: University Administration System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/university-administration-system.git
   git push -u origin main
   ```

---

## Important Note About Online Deployment

GitHub **only stores your source code**—it does not run Python apps or host MySQL databases.

To run this application live on the internet:
1. **Host the MySQL Database remotely** using a managed cloud MySQL provider (such as Railway, Aiven, Clever Cloud, or AWS RDS) and run `schema.sql` on that remote database.
2. **Host the Streamlit App** on a service like **Streamlit Community Cloud** (connected to your GitHub repository).
3. **Add your remote MySQL credentials** inside the hosting platform's **Secrets / Environment Variables** settings (`[mysql]` in Streamlit Cloud Secrets), keeping passwords completely out of GitHub.
