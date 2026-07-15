from database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship

class Departments(Base):
    __tablename__ = "departments"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(50),nullable=False)

    students = relationship("Students",back_populates="department")
