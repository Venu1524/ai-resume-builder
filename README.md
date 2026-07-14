# AI Resume Builder

## Overview
This is an end-to-end AI-powered Resume Builder that uses CrewAI, FastAPI, and React.js to generate ATS-friendly resumes tailored to specific job descriptions based on a student profile.

## Features
- **CrewAI Multi-Agent System**: Includes Resume Writer, ATS Reviewer, and Career Coach.
- **FastAPI Backend**: Handles AI execution and API endpoints.
- **React UI**: Responsive interface to upload profiles, job descriptions, and view generated reports.
- **Job Search**: Placeholder integration for finding LinkedIn jobs.

## Folder Structure
```
ai_resume_builder/
├── main.py
├── agents.py
├── tasks.py
├── crew.py
├── requirements.txt
├── README.md
├── inputs/
│   ├── student_profile.txt
│   └── job_description.txt
├── output/
│   ├── resume.md
│   ├── ats_report.md
│   └── improvement_plan.md
└── resume-builder-ui/
```

## How to Run

### Backend
1. Ensure Python is installed.
2. Install requirements: `pip install -r requirements.txt`
3. Set your OpenAI API key as an environment variable:
   - Windows: `set OPENAI_API_KEY=your_key_here`
   - Linux/Mac: `export OPENAI_API_KEY=your_key_here`
4. Run the FastAPI server: `uvicorn main:app --reload`

### Frontend
1. Ensure Node.js is installed.
2. Navigate to `resume-builder-ui` folder.
3. Install dependencies: `npm install`
4. Run the dev server: `npm run dev`
