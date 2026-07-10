from fastapi import FastAPI
from app.models import Resume, JobDescription, MatchResult
from app.rag import ResumeJobRAG

app = FastAPI(title="JobMatch RAG API", version="1.0.0")

rag = ResumeJobRAG()

@app.post("/match", response_model=MatchResult)
def match_resume_to_job(resume: Resume, job: JobDescription):
    result = rag.match_resume_to_job(resume.content, job.description)
    return MatchResult(
        match_score=result["match_score"],
        found_skills=result["found_skills"],
        missing_skills=result["missing_skills"],
        recommendations=result["recommendations"]
    )

@app.get("/health")
def health_check():
    return {"status": "ok"}