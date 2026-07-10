from pydantic import BaseModel
from typing import List, Optional

class Resume(BaseModel):
    name: str
    email: str
    content: str

class JobDescription(BaseModel):
    title: str
    company: str
    description: str

class SkillMatch(BaseModel):
    skill: str
    found: bool
    category: str

class MatchResult(BaseModel):
    match_score: float
    found_skills: List[str]
    missing_skills: List[str]
    recommendations: List[str]