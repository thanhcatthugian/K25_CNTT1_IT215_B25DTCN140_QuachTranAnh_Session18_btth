from database import Base
from sqlalchemy import Column,Integer,String,Enum
from sqlalchemy.orm import relationship
class Courses(Base):
    __tablename__ = "courses"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False)
    status = Column(Enum("OPEN","CLOSED"),default = "OPEN")

    enrollments = relationship("Enrollments",back_populates="courses")
