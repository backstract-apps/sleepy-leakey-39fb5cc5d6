from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_numbers_b(db: Session, resources: ResourceManager):

    query = db.query(models.NumbersB)

    numbers_b_all = query.all()
    numbers_b_all = (
        [new_data.to_dict() for new_data in numbers_b_all]
        if numbers_b_all
        else numbers_b_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_all": numbers_b_all},
    }
    return res


async def get_numbers_a(db: Session, resources: ResourceManager):

    query = db.query(models.NumbersA)

    numbers_a_all = query.all()
    numbers_a_all = (
        [new_data.to_dict() for new_data in numbers_a_all]
        if numbers_a_all
        else numbers_a_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_all": numbers_a_all},
    }
    return res


async def get_courses(db: Session, resources: ResourceManager):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def post_numbers_a(
    db: Session, resources: ResourceManager, raw_data: schemas.PostNumbersA
):
    num1: int = raw_data.num1
    num2: int = raw_data.num2

    record_to_be_added = {"num1": num1, "num2": num2}
    new_numbers_a = models.NumbersA(**record_to_be_added)
    db.add(new_numbers_a)
    db.commit()
    db.refresh(new_numbers_a)
    numbers_a_inserted_record = new_numbers_a.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_inserted_record": numbers_a_inserted_record},
    }
    return res


async def delete_numbers_a_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        numbers_a_deleted = record_to_delete.to_dict()
    else:
        numbers_a_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_deleted": numbers_a_deleted},
    }
    return res


async def get_students(db: Session, resources: ResourceManager):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def put_numbers_b_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutNumbersBId
):
    id: int = raw_data.id
    num3: int = raw_data.num3
    num4: int = raw_data.num4

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))
    numbers_b_edited_record = query.first()

    if numbers_b_edited_record:
        for key, value in {"id": id, "num3": num3, "num4": num4}.items():
            setattr(numbers_b_edited_record, key, value)

        db.commit()

        db.refresh(numbers_b_edited_record)

        numbers_b_edited_record = (
            numbers_b_edited_record.to_dict()
            if hasattr(numbers_b_edited_record, "to_dict")
            else vars(numbers_b_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_edited_record": numbers_b_edited_record},
    }
    return res


async def get_students_student_id(
    db: Session, resources: ResourceManager, student_id: int
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_students_student_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutStudentsStudentId
):
    student_id: int = raw_data.student_id
    name: str = raw_data.name
    email: str = raw_data.email
    age: int = raw_data.age
    course_id: int = raw_data.course_id
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "age": age,
            "name": name,
            "email": email,
            "course_id": course_id,
            "created_at": created_at,
            "student_id": student_id,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()

        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(
    db: Session, resources: ResourceManager, student_id: int
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def post_students(
    db: Session, resources: ResourceManager, raw_data: schemas.PostStudents
):
    name: str = raw_data.name
    email: str = raw_data.email
    age: int = raw_data.age
    course_id: int = raw_data.course_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "age": age,
        "name": name,
        "email": email,
        "course_id": course_id,
        "created_at": created_at,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_numbers_a_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutNumbersAId
):
    id: int = raw_data.id
    num1: int = raw_data.num1
    num2: int = raw_data.num2

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))
    numbers_a_edited_record = query.first()

    if numbers_a_edited_record:
        for key, value in {"id": id, "num1": num1, "num2": num2}.items():
            setattr(numbers_a_edited_record, key, value)

        db.commit()

        db.refresh(numbers_a_edited_record)

        numbers_a_edited_record = (
            numbers_a_edited_record.to_dict()
            if hasattr(numbers_a_edited_record, "to_dict")
            else vars(numbers_a_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_edited_record": numbers_a_edited_record},
    }
    return res


async def post_courses(
    db: Session, resources: ResourceManager, raw_data: schemas.PostCourses
):
    course_name: str = raw_data.course_name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "course_name": course_name,
        "description": description,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def get_courses_course_id(
    db: Session, resources: ResourceManager, course_id: int
):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_cache(
    db: Session, resources: ResourceManager, raw_data: schemas.PostCache
):
    keys: str = raw_data.keys
    keys1: str = raw_data.keys1

    # Cache Set Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_e5f7747fb87242ed8ccb8fe450917ee6"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            url = f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}"
            print(f"Sending request to: {url}")
            set_response = await client.post(
                url,
                headers=await resources.get_platform_auth_headers(),
                json={"value": keys1, "metadata": {}},
            )
            print(f"Response: {set_response.status_code} - {set_response.text}")

        if set_response.status_code in [200, 201]:
            response_data = set_response.json()
            set_cache = {
                "success": True,
                "key": keys,
                "value": keys1,
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size", len(str(keys1).encode("utf-8"))),
                "metadata": response_data.get("metadata", {}),
            }
        else:
            set_cache = {
                "success": False,
                "error": f"HTTP {set_response.status_code}: {set_response.text}",
                "key": keys,
            }
    except Exception as e:
        set_cache = {"success": False, "error": str(e), "key": keys}

    # Cache Get Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_e5f7747fb87242ed8ccb8fe450917ee6"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            get_response = await client.get(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}",
                headers=await resources.get_platform_auth_headers(),
            )

        if get_response.status_code == 200:
            response_data = get_response.json()
            get_cache = {
                "success": True,
                "key": keys,
                "value": response_data.get("value"),
                "exists": response_data.get("exists", True),
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size"),
            }
        elif get_response.status_code == 404:
            get_cache = {
                "success": True,
                "key": keys,
                "value": None,
                "exists": False,
                "ttl": -2,
                "size": 0,
            }
        else:
            get_cache = {
                "success": False,
                "error": f"HTTP {get_response.status_code}: {get_response.text}",
                "key": keys,
                "exists": False,
            }
    except Exception as e:
        get_cache = {"success": False, "error": str(e), "key": keys, "exists": False}

    # Cache List Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_e5f7747fb87242ed8ccb8fe450917ee6"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            list_response = await client.get(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys",
                headers=await resources.get_platform_auth_headers(),
                params={"pattern": "*", "page": 1, "page_size": 100},
            )

        if list_response.status_code == 200:
            response_data = list_response.json()
            list_cache = {
                "success": True,
                "keys": response_data.get("keys", []),
                "total_count": response_data.get("total_count", 0),
                "page": 1,
                "page_size": 100,
                "total_pages": response_data.get("total_pages", 0),
                "pattern": "*",
            }
        else:
            list_cache = {
                "success": False,
                "error": f"HTTP {list_response.status_code}: {list_response.text}",
                "keys": [],
                "pattern": "*",
            }
    except Exception as e:
        list_cache = {"success": False, "error": str(e), "keys": [], "pattern": "*"}

    # Cache Expire Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_e5f7747fb87242ed8ccb8fe450917ee6"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            expire_response = await client.post(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{keys}/expire",
                headers=await resources.get_platform_auth_headers(),
                json={"ttl": 1},
            )

        if expire_response.status_code == 200:
            response_data = expire_response.json()
            cache = {
                "success": True,
                "key": keys,
                "ttl": 1,
                "exists": response_data.get("exists", True),
                "expire_set": response_data.get("expire_set", True),
            }
        elif expire_response.status_code == 404:
            cache = {
                "success": True,
                "key": keys,
                "ttl": 1,
                "exists": False,
                "expire_set": False,
            }
        else:
            cache = {
                "success": False,
                "error": f"HTTP {expire_response.status_code}: {expire_response.text}",
                "key": keys,
                "exists": False,
            }
    except Exception as e:
        cache = {"success": False, "error": str(e), "key": keys, "exists": False}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {
            "cach": cache,
            "get_cache": get_cache,
            "set_cache": set_cache,
            "list_cache": list_cache,
        },
    }
    return res


async def get_numbers_a_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.NumbersA)
    query = query.filter(and_(models.NumbersA.id == id))

    numbers_a_one = query.first()

    numbers_a_one = (
        (
            numbers_a_one.to_dict()
            if hasattr(numbers_a_one, "to_dict")
            else vars(numbers_a_one)
        )
        if numbers_a_one
        else numbers_a_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_one": numbers_a_one},
    }
    return res


async def post_numbers_b(
    db: Session, resources: ResourceManager, raw_data: schemas.PostNumbersB
):
    num3: int = raw_data.num3
    num4: int = raw_data.num4

    record_to_be_added = {"num3": num3, "num4": num4}
    new_numbers_b = models.NumbersB(**record_to_be_added)
    db.add(new_numbers_b)
    db.commit()
    db.refresh(new_numbers_b)
    numbers_b_inserted_record = new_numbers_b.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_inserted_record": numbers_b_inserted_record},
    }
    return res


async def delete_courses_course_id(
    db: Session, resources: ResourceManager, course_id: int
):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_numbers_b_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))

    numbers_b_one = query.first()

    numbers_b_one = (
        (
            numbers_b_one.to_dict()
            if hasattr(numbers_b_one, "to_dict")
            else vars(numbers_b_one)
        )
        if numbers_b_one
        else numbers_b_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_one": numbers_b_one},
    }
    return res


async def delete_numbers_b_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.NumbersB)
    query = query.filter(and_(models.NumbersB.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        numbers_b_deleted = record_to_delete.to_dict()
    else:
        numbers_b_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_deleted": numbers_b_deleted},
    }
    return res


async def put_courses_course_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutCoursesCourseId
):
    course_id: int = raw_data.course_id
    course_name: str = raw_data.course_name
    description: str = raw_data.description
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "course_id": course_id,
            "created_at": created_at,
            "course_name": course_name,
            "description": description,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()

        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res
