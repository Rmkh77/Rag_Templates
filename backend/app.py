import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.index_api import router as index_router
from api.search_api import router as search_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Simple RAG APIs")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info("FastAPI application initialized")

app.include_router(index_router)
app.include_router(search_router)