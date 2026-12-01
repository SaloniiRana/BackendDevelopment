from datetime import date
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine("sqlite:///students_modeling.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)

    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    branch = Column(String(50), nullable=False)
    enrollment_date = Column(Date, default=date.today)
    department_id = Column(Integer, ForeignKey("departments.id"))

    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")


class Course(Base):
    __tablename__ = "courses"
    id = Column(String(10), primary_key=True)
    title = Column(String(100), nullable=False)
    credits = Column(Integer, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))

    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="course")


class Enrollment(Base):
    __tablename__ = "enrollments"
    student_id = Column(Integer, ForeignKey("students.id"), primary_key=True)
    course_id = Column(String(10), ForeignKey("courses.id"), primary_key=True)
    semester = Column(String(20))
    grade = Column(String(2))

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")


if __name__ == "__main__":
    Base.metadata.create_all(engine)

    # Create Department & Student
    dept = Department(name="School of Computer Science")
    session.add(dept)
    session.commit()

    student = Student(
        name="Aarav",
        email="aarav@upes.ac.in",
        branch="CSE",
        enrollment_date=date(2024, 8, 1),
        department_id=dept.id,
    )
    session.add(student)
    session.commit()

    # Read
    cse_students = session.query(Student).filter(Student.branch == "CSE").all()
    print("CSE Students:", [s.name for s in cse_students])

    # Update
    student.branch = "ECE"
    session.commit()
    print("Updated Branch:", student.branch)

    # Delete
    session.delete(student)
    session.commit()
    print("Student deleted successfully.")
