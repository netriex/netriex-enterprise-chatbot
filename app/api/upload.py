from fastapi import APIRouter, UploadFile, File, Depends
from app.core.dependencies import get_current_user
from app.services.ocr_service import extract_text_from_image
import uuid
import os

router = APIRouter(prefix="/upload")

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/image")
def upload_image(
    file: UploadFile = File(...),
    user=Depends(get_current_user)
):
    file_path = f"{UPLOAD_DIR}/{uuid.uuid4()}.png"

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    extracted_text = extract_text_from_image(file_path)

    return {
        "extracted_text": extracted_text
    }
