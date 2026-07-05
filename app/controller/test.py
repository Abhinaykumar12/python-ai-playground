from fastapi import APIRouter, HTTPException

test_api = APIRouter()
bad_request_api = APIRouter()

@test_api.get("/test")
def read_root():
    return {"message": "Welcome to my FastAPI application!"}


@bad_request_api.get("/bad-request")
def bad_request():
    raise HTTPException(status_code=400, detail="Invalid Request")