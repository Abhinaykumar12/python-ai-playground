from urllib.request import Request

from fastapi import HTTPException
from starlette.responses import JSONResponse

from main import app


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "status": "FAILED",
            "code": 500,
            "message": "Internal Server Error",
            "details": str(exc)
        }
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": "FAILED",
            "code": exc.status_code,
            "message": exc.detail
        }
    )