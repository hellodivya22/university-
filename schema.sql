-- ============================================================================
-- University Administration and Academic Resource Management System
-- MySQL Database Schema
-- ============================================================================

-- 1. Create and select the database
CREATE DATABASE IF NOT EXISTS university_db;
USE university_db;

-- 2. Students Table
CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    academic_year VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Faculty Table
CREATE TABLE IF NOT EXISTS faculty (
    faculty_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Courses Table (links to faculty via foreign key)
CREATE TABLE IF NOT EXISTS courses (
    course_id VARCHAR(20) PRIMARY KEY,
    course_name VARCHAR(150) NOT NULL,
    department VARCHAR(100) NOT NULL,
    faculty_id VARCHAR(20) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_courses_faculty
        FOREIGN KEY (faculty_id)
        REFERENCES faculty(faculty_id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

-- 5. Academic Resources Table (Classrooms, Laboratories, Library resources)
CREATE TABLE IF NOT EXISTS resources (
    resource_id VARCHAR(20) PRIMARY KEY,
    resource_name VARCHAR(150) NOT NULL,
    resource_type VARCHAR(50) NOT NULL,
    location VARCHAR(150) NOT NULL,
    availability VARCHAR(30) NOT NULL DEFAULT 'Available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- Optional Starter Sample Data (Safe to run multiple times using INSERT IGNORE)
-- ============================================================================

INSERT IGNORE INTO faculty (faculty_id, name, email, department) VALUES
('FAC101', 'Dr. Ananya Sharma', 'ananya.sharma@university.edu', 'Computer Science'),
('FAC102', 'Prof. Rajesh Verma', 'rajesh.verma@university.edu', 'Electronics'),
('FAC103', 'Dr. Meera Nair', 'meera.nair@university.edu', 'Mathematics');

INSERT IGNORE INTO students (student_id, name, email, department, academic_year) VALUES
('STU101', 'Aarav Patel', 'aarav.patel@university.edu', 'Computer Science', '2nd Year'),
('STU102', 'Priya Iyer', 'priya.iyer@university.edu', 'Electronics', '3rd Year'),
('STU103', 'Rohan Gupta', 'rohan.gupta@university.edu', 'Computer Science', '1st Year'),
('STU104', 'Sneha Reddy', 'sneha.reddy@university.edu', 'Mathematics', '4th Year');

INSERT IGNORE INTO courses (course_id, course_name, department, faculty_id) VALUES
('CS201', 'Data Structures and Algorithms', 'Computer Science', 'FAC101'),
('EC301', 'Digital Signal Processing', 'Electronics', 'FAC102'),
('MA101', 'Linear Algebra', 'Mathematics', 'FAC103');

INSERT IGNORE INTO resources (resource_id, resource_name, resource_type, location, availability) VALUES
('RES101', 'Lecture Hall A-101', 'Classroom', 'Academic Block A, 1st Floor', 'Available'),
('RES102', 'AI & Computing Lab', 'Laboratory', 'Tech Wing, 2nd Floor', 'Occupied'),
('RES103', 'Digital Electronics Lab', 'Laboratory', 'Academic Block B, Ground Floor', 'Available'),
('RES104', 'Central Reference Section', 'Library', 'Main Library, 1st Floor', 'Available');
