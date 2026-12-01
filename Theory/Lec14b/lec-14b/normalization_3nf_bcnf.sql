-- ==========================================
-- Order Management Schema Normalized to 3NF / BCNF
-- ==========================================
CREATE TABLE Customers (
    CustomerID VARCHAR(10) PRIMARY KEY,
    CustomerName VARCHAR(100) NOT NULL,
    Street VARCHAR(150) NOT NULL,
    City VARCHAR(80) NOT NULL,
    Zip VARCHAR(20) NOT NULL
);

CREATE TABLE Orders (
    OrderID VARCHAR(10) PRIMARY KEY,
    CustomerID VARCHAR(10) NOT NULL REFERENCES Customers(CustomerID),
    OrderDate DATE NOT NULL
);

CREATE TABLE Products (
    ProductID VARCHAR(10) PRIMARY KEY,
    ProductName VARCHAR(100) NOT NULL,
    UnitPrice NUMERIC(10, 2) NOT NULL CHECK (UnitPrice >= 0)
);

CREATE TABLE OrderDetails (
    OrderID VARCHAR(10) NOT NULL REFERENCES Orders(OrderID),
    ProductID VARCHAR(10) NOT NULL REFERENCES Products(ProductID),
    Qty INTEGER NOT NULL CHECK (Qty > 0),
    PRIMARY KEY (OrderID, ProductID)
);

-- ==========================================
-- University BCNF Decomposition Example
-- (3NF relation StudentCourseInstructor decomposed into BCNF)
-- ==========================================
CREATE TABLE InstructorCourse (
    InstructorID VARCHAR(10) PRIMARY KEY,
    CourseID VARCHAR(10) NOT NULL
);

CREATE TABLE StudentInstructor (
    StudentID VARCHAR(10) NOT NULL,
    InstructorID VARCHAR(10) NOT NULL REFERENCES InstructorCourse(InstructorID),
    PRIMARY KEY (StudentID, InstructorID)
);
