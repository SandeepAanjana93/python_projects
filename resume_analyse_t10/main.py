from fastapi import FastAPI, File, UploadFile, Request, Form
from fastapi.responses import HTMLResponse
from analyzer import analyze_resume_logic
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from typing import Optional
import pdfplumber

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

# Set the templates folder to load HTML files
templates = Jinja2Templates(directory="templates")

# 1. HOME PAGE ROUTE: This opens our frontend
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"request": request})

# 2. ANALYZE ROUTE: The file and an optional Job Description will be received here
@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...), 
    job_description: Optional[str] = Form(None)
):
    # Extract text from the PDF
    resume_text = ""
    with pdfplumber.open(file.file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                resume_text += page_text + "\n"
                
    # WE CALLED OUR LOGIC HERE, COMPARING WITH JD OR WITHOUT JD
    analysis_result = analyze_resume_logic(resume_text, job_description)
    
    return analysis_result  # This entire result will be returned to the user in JSON format
                
    # To check in the terminal if text is being extracted or not
    print("--- RESUME TEXT EXTRACTED ---")
    print(resume_text[:500]) # Shows the first 500 characters
    print("-----------------------------")
    print("JOB DESCRIPTION RECEIVED:", job_description)

    # For now, we are just returning a simple message
    return {
        "message": "File successfully read!",
        "text_length": len(resume_text),
        "jd_received": bool(job_description)
    }