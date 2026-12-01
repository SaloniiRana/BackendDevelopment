-- Exercise 1: Create database (run as superuser outside DB)
-- CREATE DATABASE studentmanagement;
-- \c studentmanagement

-- Exercise 2: Create students table
CREATE TABLE students (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    branch VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    enrollment_date DATE NOT NULL
);

-- Exercise 3: Insert at least 5 student records
INSERT INTO students (name, branch, email, enrollment_date) VALUES
    ('Aarav Sharma', 'CSE', 'aarav@upes.ac.in', '2023-08-15'),
    ('Diya Verma', 'ECE', 'diya@upes.ac.in', '2024-02-10'),
    ('Rohan Singh', 'IT', 'rohan@upes.ac.in', '2023-09-01'),
    ('Priya Nair', 'CSE', 'priya@upes.ac.in', '2024-03-22'),
    ('Kabir Das', 'ME', 'kabir@upes.ac.in', '2024-01-05');

-- Exercise 4a: Retrieve all students in the 'CSE' branch
SELECT * FROM students WHERE branch = 'CSE';

-- Exercise 4b: Find students enrolled after January 2024
SELECT * FROM students WHERE enrollment_date > '2024-01-31';

-- Exercise 4c: Update a student's branch
UPDATE students SET branch = 'ECE' WHERE name = 'Aarav Sharma';
SELECT * FROM students WHERE name = 'Aarav Sharma';

-- Exercise 4d: Delete a student record
DELETE FROM students WHERE name = 'Kabir Das';
SELECT * FROM students;
