from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
import logging

from services.indexing_service import create_index

router = APIRouter()
logger = logging.getLogger(__name__)

UPLOAD_DIR = "data/pdfs"
ALLOWED_EXTENSIONS = {'.pdf'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

@router.post("/index")
async def index_pdf(file: UploadFile = File(...)):
    try:
        # Validate file type
        if not file.filename:
            logger.warning("Upload attempted with no filename")
            raise HTTPException(status_code=400, detail="Filename is required")
        
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            logger.warning(f"Invalid file type attempted: {file_ext}")
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Create upload directory
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        file_path = f"{UPLOAD_DIR}/{file.filename}"
        
        # Save file
        logger.info(f"Starting upload of file: {file.filename}")
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Check file size
        file_size = os.path.getsize(file_path)
        if file_size > MAX_FILE_SIZE:
            os.remove(file_path)
            logger.warning(f"File too large: {file.filename} ({file_size} bytes)")
            raise HTTPException(status_code=413, detail="File size exceeds 50MB limit")
        
        # Create index
        logger.info(f"Creating index for: {file.filename}")
        create_index(file_path)
        logger.info(f"Successfully indexed: {file.filename}")
        
        return {
            "message": "PDF indexed successfully",
            "file": file.filename,
            "size": file_size
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error indexing PDF: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to index PDF. Please try again.")