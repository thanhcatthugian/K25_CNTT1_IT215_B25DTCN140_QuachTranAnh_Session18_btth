from model.student_model import *

from sqlalchemy.orm import Session

def show_through_id(student_id:int,db:Session):
    student_information = db.query(Students).filter(Students.id==student_id).first()
    if not student_information:
        return None
    return{
        "student_id": student_information.id,
        "full_name": student_information.full_name,
        "status": student_information.status,
        "department": student_information.department,
        "Courses": student_information.enrollments
    }

