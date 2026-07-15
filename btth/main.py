from fastapi import FastAPI,HTTPException,status,Request

from database import engine,Base
from router.student_router import router as student_router
from router.enrollment_router import router as enrollment_router
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from datetime import datetime
import model
app = FastAPI()
Base.metadata.create_all(bind = engine)

def create_response(
        status_code:int,
        message:str,
        error = None,
        data = None,
        path = ""
):
    return JSONResponse(
        status_code= status_code,
        content={
            "status_code": status_code,
            "message": message,
            "error": error,
            "data": data,
            "timestamp": datetime.now().isoformat(),
            "path": path
        }
    )

@app.exception_handler(RequestValidationError)
def request_validation_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        message= "Du lieu khong hop le",
        error=exc.errors(),
        path=request.url.path
    )

@app.exception_handler(HTTPException)
def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path = request.url.path
    )

@app.exception_handler(Exception)
def exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL SERVER ERROR] Path: {request.url.path} | {str(exc)}")
    return create_response(
        status_code=500,
        message="Server gap loi, vui long thu lai sau",
        path = request.url.path
    )
app.include_router(student_router)
app.include_router(enrollment_router)

