from pydantic import BaseModel

class CourseCreate(BaseModel):
  title: str
  description: str | None = None

class CourseOut(CourseCreate):
  id: int
  title: str
  description: str | None = None

  class Config:
    orm_mode = True
