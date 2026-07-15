from fastapi import APIRouter,Query,HTTPException,status,Depends
from services.enrollment_service import *
from database import *
from model.enrollment_model import *
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/enrollments",
    tags = ["Enrollment"]
)

@router.post("/",response_model=EnrollmentResponse,status_code=status.HTTP_201_CREATED)

def create_new_enrollment(new_student_id:int,new_course_id:int,db:Session = Depends(get_db)):
    new_information = add_enrollment(new_student_id,new_course_id,db)
    if new_information == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh vien khong ton tai"
        )                          
    elif new_information == 2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khoa hoc khong ton tai"
        )        
    elif new_information == 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh vien dang khong o trang thai ACTIVE"
        )  
    elif new_information == 4:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Khoa hoc dang khong o trang thai OPEN"
        )  
    elif new_information == 5:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh vien da dang ky khoa hoc nay"
        )  
    return new_information
