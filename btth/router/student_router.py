from fastapi import APIRouter,Depends,HTTPException,status,Path
from database import *
from sqlalchemy.orm import Session
from services.student_service import *

router = APIRouter(prefix="/student",tags=["Student"])

@router.get("/{student_id}",status_code=status.HTTP_200_OK)

def show_information_through_id(student_id:int = Path(...),db:Session = Depends(get_db)):
    student_information = show_through_id(student_id,db)
    if student_information is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay thong tin hoc sinh"
        )
    return student_information