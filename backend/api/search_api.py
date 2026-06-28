from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging
import os

from services.search_service import ask_question

router = APIRouter()
logger = logging.getLogger(__name__)

class SearchRequest(BaseModel):
    question: str

@router.post("/search")
async def search(request: SearchRequest):
    try:
        # Validate question
        if not request.question or not request.question.strip():
            logger.warning("Search attempted with empty question")
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        if len(request.question) > 500:
            logger.warning("Search attempted with overly long question")
            raise HTTPException(status_code=400, detail="Question cannot exceed 500 characters")
        
        # Check if vector store exists
        if not os.path.exists("vectorstore"):
            logger.warning("Vector store not found")
            raise HTTPException(status_code=400, detail="No indexed documents found. Please upload a PDF first.")
        
        logger.info(f"Processing search query: {request.question[:50]}...")
        answer = ask_question(request.question)
        logger.info("Search completed successfully")
        
        return {
            "question": request.question,
            "answer": answer
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during search: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to process search query. Please try again.")