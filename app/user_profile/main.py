from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from contextlib import asynccontextmanager
import logging
import schemas# Use relative import

import sqlalchemy 

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)



@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up...")
    yield
    logger.info("Shutting down...")

app = FastAPI(lifespan=lifespan)
fake_db = {}

@app.get("/")
async def read_root():
    logger.info("Root endpoint called")
    return {"message": "Hello Services!"}

@app.post("/users/", response_model=schemas.User, status_code=201)
def create_user(user: schemas.UserCreate):
    global user_id_counter
    if any(u['email'] == user.email for u in fake_db.values()):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = user.model_dump()
    new_user['id'] = user_id_counter
    new_user['skills'] = []
    new_user['experiences'] = []
    new_user['resume_url'] = None
    
    fake_db[user_id_counter] = new_user
    user_id_counter += 1
    return new_user