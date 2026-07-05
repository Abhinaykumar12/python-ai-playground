

import os

from fastapi import FastAPI,HTTPException

from app.controller.fileUpload import file_upload
from app.controller.test import test_api, bad_request_api
from app.logging.otel import configure_otel

app = FastAPI()

app.include_router(test_api)
app.include_router(bad_request_api)
app.include_router(file_upload)

configure_otel(app)


print("Starting application...")

if __name__ == "__main__":
    print("Launching uvicorn...")
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)