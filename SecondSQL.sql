
-- =========================================
-- STUDENT MANAGEMENT SYSTEM
-- Complete SQL Project in One File
-- =========================================

-- 1. Create Database
CREATE DATABASE IF NOT EXISTS StudentManagement;

USE StudentManagement;

-- 2. Create Students Table
CREATE TABLE IF NOT EXISTS Students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    rollNo VARCHAR(20) UNIQUE NOT NULL,
    marks INT NOT NULL,
    grade VARCHAR(5)
);

-- 3. Insert Student Records
INSERT INTO Students (name, rollNo, marks, grade)
VALUES
('Rahul Sharma', '101', 85, 'A'),
('Priya Singh', '102', 92, 'A+'),
('Aman Kumar', '103', 76, 'B'),
('Neha Verma', '104', 65, 'C'),
('Rohit Sharma', '105', 35, 'Fail');

-- 4. Display All Students
SELECT * FROM Students;

-- 5. Search Student
SELECT * FROM Students
WHERE rollNo = '101';

-- 6. Update Student Details
UPDATE Students
SET marks = 95, grade = 'A+'
WHERE rollNo = '101';

-- 7. Delete Student
DELETE FROM Students
WHERE rollNo = '105';

-- 8. Calculate Average Marks
SELECT AVG(marks) AS AverageMarks
FROM Students;

-- 9. Find Highest Marks
SELECT MAX(marks) AS HighestMarks
FROM Students;

-- 10. Find Lowest Marks
SELECT MIN(marks) AS LowestMarks
FROM Students;

-- 11. Count Total Students
SELECT COUNT(*) AS TotalStudents
FROM Students;

-- 12. Display Passed Students
SELECT * FROM Students
WHERE marks >= 40;

-- 13. Display Failed Students
SELECT * FROM Students
WHERE marks < 40;

-- 14. Calculate Grades Automatically
SELECT
    name,
    rollNo,
    marks,
    CASE
        WHEN marks >= 90 THEN 'A+'
        WHEN marks >= 80 THEN 'A'
        WHEN marks >= 70 THEN 'B'
        WHEN marks >= 60 THEN 'C'
        WHEN marks >= 40 THEN 'D'
        ELSE 'Fail'
    END AS Grade
FROM Students;

-- 15. Sort Students by Marks
SELECT * FROM Students
ORDER BY marks DESC;

-- 16. Search Student by Name
SELECT * FROM Students
WHERE name LIKE '%Rahul%';

-- 17. Display Student Report
SELECT
    COUNT(*) AS TotalStudents,
    AVG(marks) AS AverageMarks,
    MAX(marks) AS HighestMarks,
    MIN(marks) AS LowestMarks,
    SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END) AS PassedStudents,
    SUM(CASE WHEN marks < 40 THEN 1 ELSE 0 END) AS FailedStudents
FROM Students;

-- =========================================
-- PROJECT COMPLETED
-- =========================================
