from fastapi import APIRouter, UploadFile, File, HTTPException

from app.logging.TraceIdFilter import logger

file_upload = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "pdf"}


@file_upload.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    # 1. Validate File Extension
    logger.info(f"Uploaded file {file.filename}")
    file_extension = file.filename.split(".")[-1].lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    # 2. Validate File Size
    # Read the file into memory to check size
    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File is too large. Max size is 5MB."
        )

    # 3. Process the file (e.g., save it, upload to cloud, etc.)
    # For now, we'll just return the filename and size
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(contents),
        "status": "Successfully uploaded!"
    }