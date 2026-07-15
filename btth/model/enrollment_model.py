from database import Base
from sqlalchemy import Column,Integer,ForeignKey
from sqlalchemy.orm import relationship
class Enrollments(Base):
    __tablename__ = "enrollments"

    id = Column(Integer,primary_key=True,autoincrement=True)
    student_id = Column(Integer,ForeignKey("students.id"),nullable=False)
    course_id = Column(Integer,ForeignKey("courses.id"),nullable=False)
    

    courses = relationship("Courses",back_populates="enrollments")
    students = relationship("Students",back_populates="enrollments")