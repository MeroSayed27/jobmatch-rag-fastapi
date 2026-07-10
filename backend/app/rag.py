from app.utils import load_skills, extract_skills, calculate_match_score, get_recommendations
from typing import List

class ResumeJobRAG:
    def __init__(self):
        self.skills_db = load_skills()
    
    def match_resume_to_job(self, resume_text: str, job_text: str) -> dict:
        resume_skills = extract_skills(resume_text, self.skills_db)
        job_skills = extract_skills(job_text, self.skills_db)
        
        missing_skills = list(set(job_skills) - set(resume_skills))
        match_score = calculate_match_score(resume_skills, job_skills)
        recommendations = get_recommendations(missing_skills)
        
        return {
            "match_score": round(match_score, 2),
            "found_skills": resume_skills,
            "missing_skills": missing_skills,
            "recommendations": recommendations
        }