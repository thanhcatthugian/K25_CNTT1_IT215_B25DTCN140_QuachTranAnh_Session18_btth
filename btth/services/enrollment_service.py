from schema.enrollment_schema import *
from model.enrollment_model import *
from model.student_model import *
from model.course_model import *
from sqlalchemy.orm import Session

def add_enrollment(new_student_id:int,new_course_id:int,db:Session):
    student_information = db.query(Students).filter(Students.id==new_student_id).first()
    course_information = db.query(Courses).filter(Courses.id==new_course_id).first()
    register_exists = db.query(Enrollments).filter(Enrollments.course_id==new_course_id,Enrollments.student_id==new_student_id).first()
    if not student_information:
        return 1
    elif not course_information:
        return 2
    elif student_information.status != "ACTIVE":
        return 3
    elif course_information == "CLOSED":
        return 4
    elif register_exists:
        return 5
    totally_new = Enrollments(
        student_id = new_student_id,
        course_id = new_course_id
    )
    db.add(totally_new)
    db.commit()
    db.refresh(totally_new)
    return totally_new