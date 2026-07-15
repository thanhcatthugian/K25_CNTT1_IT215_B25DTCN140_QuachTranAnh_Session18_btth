from database import Base
from sqlalchemy import Column,Integer,String,Enum,ForeignKey
from sqlalchemy.orm import relationship
class Students(Base):
    __tablename__ = "students"

    id = Column(Integer,primary_key=True,autoincrement=True)
    full_name = Column(String(50),nullable=False)
    status = Column(Enum("ACTIVE","INACTIVE"),default = "ACTIVE")
    department_id = Column(Integer,ForeignKey("departments.id"),nullable = False)

    department = relationship("Departments",back_populates="students")
    enrollments = relationship("Enrollments",back_populates="students")