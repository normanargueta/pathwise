from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.models.user import User
from app.schemas.course import CourseCreate, CourseOut
from app.schemas.enrollment import EnrollmentCreate

router = APIRouter()

@router.post("/", response_model=CourseOut)
async def create_course(course: CourseCreate, db: AsyncSession = Depends(get_db)):
  new_course = Course(**course.model_dump())
  db.add(new_course)
  await db.commit()
  await db.refresh(new_course)
  return new_course

@router.post("/enroll")
async def enroll(data: EnrollmentCreate, db: AsyncSession = Depends(get_db)):
  enrollment = Enrollment(user_id=1, course_id=data.course_id)
  db.add(enrollment)
  await db.commit()

  return {"status": "enrolled"}

@router.get("/", response_model=list[CourseOut])
async def list_courses(db: AsyncSession = Depends(get_db)):
  result = await db.execute(select(Course))
  return result.scalars().all()
