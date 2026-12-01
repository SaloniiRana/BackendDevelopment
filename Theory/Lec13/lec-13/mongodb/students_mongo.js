use studentmanagement;
db.students.drop();

// Exercise 5: Create collection 'students' with at least 3 documents
db.students.insertMany([
  {
    name: "Aarav Sharma",
    branch: "CSE",
    email: "aarav@upes.ac.in",
    enrollment_date: new Date("2023-08-15"),
    courses: ["CS301", "CS302"]
  },
  {
    name: "Diya Verma",
    branch: "ECE",
    email: "diya@upes.ac.in",
    enrollment_date: new Date("2024-02-10"),
    courses: ["EC201", "EC205"]
  },
  {
    name: "Priya Nair",
    branch: "CSE",
    email: "priya@upes.ac.in",
    enrollment_date: new Date("2024-03-22"),
    courses: ["CS301", "MA201"]
  }
]);

// Query CSE students
db.students.find({ branch: "CSE" });

// Query students enrolled after January 2024
db.students.find({ enrollment_date: { $gt: new Date("2024-01-31") } });

// Update a student's branch
db.students.updateOne({ name: "Aarav Sharma" }, { $set: { branch: "ECE" } });

// Delete a student document
db.students.deleteOne({ name: "Diya Verma" });

// Final collection state
db.students.find();
