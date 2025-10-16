# app/schemas.py
from pydantic import BaseModel, EmailStr
from typing import List, Optional

from models import Education, Experience, Publication, Language, Project, Skill

# --- Skill Schemas ---
class SkillBase(BaseModel):
    name: str

class SkillCreate(SkillBase):
    pass

class Skill(SkillBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    resume_url: Optional[str] = None
    skills: List[Skill] = []
    experiences: List[Experience] = []
    education: List[Education] = []
    publications: List[Publication] = []
    languages: List[Language] = []
    projects: List[Project] = []

    class Config:
        from_attributes = True