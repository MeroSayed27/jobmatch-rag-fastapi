# JobMatch RAG API

Match your resume to job descriptions using AI-powered Retrieval-Augmented Generation.

## What it does

This app helps job seekers understand how well their resume matches job postings. It extracts skills from both resume and job description, calculates a match score, identifies missing skills, and recommends what to learn next.

## Features

✅ Resume to Job Description matching  
✅ Skill extraction and analysis  
✅ Match score calculation (0-100%)  
✅ Missing skills identification  
✅ Personalized recommendations  
✅ Simple web interface  
✅ Production-ready FastAPI backend  

## Tech Stack

- **Backend**: FastAPI, Python, Pydantic
- **Frontend**: HTML, CSS, JavaScript
- **RAG**: Retrieval-Augmented Generation with skill database
- **Server**: Uvicorn

## Installation

1. Clone repository
2. Install dependencies:
```bash
pip install -r backend/requirements.txt