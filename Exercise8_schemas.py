from pydantic import BaseModel, Field
from typing import Optional

class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float = Field(..., gt=0) # price ต้องมากกว่า 0

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int

    class Config:
        from_attributes = True