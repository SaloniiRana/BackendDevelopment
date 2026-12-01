# Lecture 14B: Database Normalization — From Raw Data to BCNF

## Summary of Normalization Stages
- **UNF (Unnormalized Form):** Contains multi-valued cells and repeating groups (e.g., multiple products and phone numbers in a single row).
- **1NF (First Normal Form):** Ensures atomic values in each attribute with no repeating groups; composite candidate key `(OrderID, ProductID)`.
- **2NF (Second Normal Form):** Removes partial dependencies on part of a composite candidate key (`OrderID -> Customer/OrderDate`, `ProductID -> ProductName/UnitPrice`).
- **3NF (Third Normal Form):** Removes transitive dependencies (`OrderID -> CustomerID -> CustomerName, Street, City, Zip`). Formal rule: for every non-trivial FD `X -> A`, either `X` is a superkey or `A` is a prime attribute.
- **BCNF (Boyce-Codd Normal Form):** Every determinant `X` in a non-trivial FD `X -> Y` must be a superkey (eliminating the prime-attribute exception seen in `StudentCourseInstructor(StudentID, CourseID, InstructorID)` where `InstructorID -> CourseID`).
