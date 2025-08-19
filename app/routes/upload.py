from fastapi import APIRouter, file, UploadFile
from app.services.storage import upload_file

router= APIRouter()

@router.post("/upload")
async def upload_image(file: UploadFile= File(...)):
    content = await file.read()
    url= upload_file(content, file.filename, file.content_type)
    return{"url":url}