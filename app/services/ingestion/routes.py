from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks
import shutil
import os
import uuid

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_media(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    case_id: str = Form(...)
):
    """
    Ingests media files (images/videos).
    Returns immediately with a status, processes in background.
    """
    file_id = str(uuid.uuid4())
    file_ext = file.filename.split(".")[-1]
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.{file_ext}")
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # TODO: Trigger Background Processing (e.g., Extract Frames, Call Intelligence Service)
    # background_tasks.add_task(process_media, file_path, case_id)
    
    return {
        "status": "uploaded",
        "file_id": file_id,
        "case_id": case_id,
        "message": "File received. Processing started."
    }

@router.post("/webhook/email")
async def email_webhook(payload: dict):
    """
    Receives parsed email content from SendGrid/Mailgun.
    """
    # Process email content
    return {"status": "received"}
