# Lecture 13: Introduction to Databases — Relational vs NoSQL Databases

## Overview
Covers core database concepts, ACID properties, Relational (SQL) vs NoSQL database models, Polyglot Persistence, and hands-on CRUD operations in PostgreSQL and MongoDB.

## Files Included
- `postgresql/student_management.sql`: Creates `studentmanagement` schema (`students` table), inserts 5 records, and executes `SELECT`, `UPDATE`, and `DELETE` queries.
- `postgresql/postgres_output.txt`: Execution output from `psql`.
- `mongodb/students_mongo.js`: Inserts 3 student documents into the `students` collection and runs equivalent `find`, `updateOne`, and `deleteOne` queries.
- `mongodb/mongo_output.txt`: Execution output from `mongosh`.

## Exercise 6: SQL (PostgreSQL/MySQL) vs MongoDB Comparison
| Aspect | Relational SQL (PostgreSQL / MySQL) | NoSQL Document (MongoDB) |
| :--- | :--- | :--- |
| **Schema Setup** | Requires creating a database and defining strict table columns, types, and constraints (`PRIMARY KEY`, `UNIQUE`, `NOT NULL`) before inserting rows. | Schemaless by default; inserting the first JSON-like document automatically creates the database and `students` collection. |
| **Inserting Data** | Uses structured `INSERT INTO students (...) VALUES (...)` statements matching exact column order and data types. | Uses `db.students.insertMany([...])` with flexible JSON objects (e.g., easily embedding arrays like `courses`). |
| **Querying & Filtering** | Uses declarative SQL (`SELECT * FROM students WHERE branch = 'CSE'`) and standard date comparisons. | Uses JavaScript-style methods (`db.students.find({ branch: "CSE" })`) and `$` operators (`$gt`). |
| **Updates & Deletes** | Uses `UPDATE ... SET ... WHERE` and `DELETE FROM ... WHERE`. | Uses `updateOne(..., { $set: ... })` and `deleteOne(...)`. |
| **Ease of Use** | Best when data is structured, tabular, and requires strict integrity, constraints, or multi-table `JOIN`s. | Faster for rapid prototyping and nested/varying document structures without upfront schema migrations. |
