from pydantic import BaseModel, Field

class EnrollmentCreate(BaseModel):
    student_id:int = Field(...)
    course_id: int = Field(...)

class EnrollmentResponse(BaseModel):
    id: int
    student_id:int 
    course_id: int 