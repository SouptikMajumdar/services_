from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional, List

# Base schemas for nested objects
class SkillBase(BaseModel):
    name: str

class Skill(SkillBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

class ExperienceBase(BaseModel):
    title: str
    company: str
    duration: Optional[str] = None

class Experience(ExperienceBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

class EducationBase(BaseModel):
    institution: str
    degree: str
    field_of_study: str
    duration: Optional[str] = None

class Education(EducationBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

class PublicationBase(BaseModel):
    title: str
    publication_type: str
    journal: Optional[str] = None
    conference: Optional[str] = None
    year: Optional[str] = None

class Publication(PublicationBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

class LanguageBase(BaseModel):
    name: str
    proficiency: Optional[str] = None

class Language(LanguageBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    link: Optional[str] = None

class Project(ProjectBase):
    id: int
    user_id: int
    
    model_config = {"from_attributes": True}

# User schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    google_scholar_url: Optional[str] = None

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
    
    model_config = {"from_attributes": True}