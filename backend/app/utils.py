import json
from typing import List

def load_skills():
    with open("app/data/skills.json", "r") as f:
        return json.load(f)

def extract_skills(text: str, skills_db: dict) -> List[str]:
    text_lower = text.lower()
    found = []
    all_skills = []
    for category, skill_list in skills_db.items():
        all_skills.extend(skill_list)
    
    for skill in all_skills:
        if skill.lower() in text_lower:
            found.append(skill)
    return list(set(found))

def calculate_match_score(resume_skills: List[str], job_skills: List[str]) -> float:
    if len(job_skills) == 0:
        return 0.0
    matched = len(set(resume_skills) & set(job_skills))
    return (matched / len(job_skills)) * 100

def get_recommendations(missing_skills: List[str]) -> List[str]:
    return [f"Learn {skill} to improve your match score" for skill in missing_skills[:3]]