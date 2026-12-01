from datetime import date, datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class BranchEnum(str, Enum):
    CSE = "CSE"
    ECE = "ECE"
    IT = "IT"
    ME = "ME"
    CE = "CE"


class DepartmentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    branch: BranchEnum


class StudentCreate(StudentBase):
    department_id: Optional[int] = None
    enrollment_date: Optional[date] = None


class StudentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    branch: Optional[BranchEnum] = None
    department_id: Optional[int] = None


class StudentResponse(StudentBase):
    id: int
    enrollment_date: Optional[date]
    department_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class StudentListResponse(BaseModel):
    data: List[StudentResponse]
    total: int
    page: int
    limit: int
    total_pages: int


class CourseBase(BaseModel):
    id: str = Field(..., min_length=2, max_length=10)
    title: str = Field(..., min_length=1, max_length=100)
    credits: int = Field(..., ge=1, le=6)


class CourseCreate(CourseBase):
    department_id: Optional[int] = None


class CourseResponse(CourseBase):
    department_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class EnrollmentCreate(BaseModel):
    course_id: str
    semester: str
    grade: Optional[str] = None


class EnrollmentResponse(BaseModel):
    student_id: int
    course_id: str
    semester: str
    grade: Optional[str]
    enrolled_at: datetime

    class Config:
        from_attributes = True
