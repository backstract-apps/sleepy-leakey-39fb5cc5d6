from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Courses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadCourses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class NumbersA(BaseModel):
    num1: Optional[int]=None
    num2: Optional[int]=None


class ReadNumbersA(BaseModel):
    num1: Optional[int]=None
    num2: Optional[int]=None
    class Config:
        from_attributes = True


class NumbersB(BaseModel):
    num3: Optional[int]=None
    num4: Optional[int]=None


class ReadNumbersB(BaseModel):
    num3: Optional[int]=None
    num4: Optional[int]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None


class ReadStudents(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostNumbersA(BaseModel):
    num1: Optional[int]=None
    num2: Optional[int]=None

    class Config:
        from_attributes = True



class PutNumbersBId(BaseModel):
    id: int = Field(...)
    num3: Optional[int]=None
    num4: Optional[int]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: int = Field(...)
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNumbersAId(BaseModel):
    id: int = Field(...)
    num1: Optional[int]=None
    num2: Optional[int]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCache(BaseModel):
    keys: str = Field(..., max_length=100)
    keys1: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostNumbersB(BaseModel):
    num3: Optional[int]=None
    num4: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: int = Field(...)
    course_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteNumbersAIdQueryParams(BaseModel):
    """Query parameter validation for delete_numbers_a_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for get_students_student_id"""
    student_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_student_id"""
    student_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetCoursesCourseIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_course_id"""
    course_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetNumbersAIdQueryParams(BaseModel):
    """Query parameter validation for get_numbers_a_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesCourseIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_course_id"""
    course_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetNumbersBIdQueryParams(BaseModel):
    """Query parameter validation for get_numbers_b_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNumbersBIdQueryParams(BaseModel):
    """Query parameter validation for delete_numbers_b_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
