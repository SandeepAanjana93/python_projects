import re

# Some common industry skills (for generic checks)
GLOBAL_SKILLS = ["python", "java", "javascript", "html", "css", "sql", "git", "aws", "docker", "communication", "agile", "project management"]

def analyze_resume_logic(resume_text: str, job_description: str = None):
    # Convert text to lower-case to avoid case-sensitivity issues
    resume_text = resume_text.lower()
    
    found_skills = []
    missing_skills = []
    suggestions = []
    
    # --- CONDITION 1: If the user has provided a Job Description ---
    if job_description:
        jd_text = job_description.lower()
        
        # Extract words/keywords from the JD (Simple split, can be made more advanced later)
        # Check which of the GLOBAL_SKILLS are present in the JD
        jd_skills = [skill for skill in GLOBAL_SKILLS if skill in jd_text]
        
        # If no specific skills are found in the JD, we will match based on the entire JD text
        if not jd_skills:
            # A backup list if keywords in the JD are not recognized
            jd_skills = ["python", "javascript", "sql", "git"] 
            
        for skill in jd_skills:
            if skill in resume_text:
                found_skills.append(skill)
            else:
                missing_skills.append(skill)
                
        # Targeted Score Calculation
        if len(jd_skills) > 0:
            score = int((len(found_skills) / len(jd_skills)) * 100)
        else:
            score = 50
            
        suggestions.append("Your score matches well with the keywords in the Job Description.")
        if missing_skills:
            suggestions.append(f"According to the job, these skills are missing: {', '.join(missing_skills)}. Please add them to your resume.")

    # --- CONDITION 2: If the user has not provided a Job Description (Generic Check) ---
    else:
        # Check how many globally used skills are present in the resume
        for skill in GLOBAL_SKILLS:
            if skill in resume_text:
                found_skills.append(skill)
                
        # Check basic formatting rules
        word_count = len(resume_text.split())
        
        # Generic score logic
        score = 40  # Base score
        if len(found_skills) >= 3: score += 30
        if 200 <= word_count <= 600: score += 30  # Ideal resume length
        
        suggestions.append("This is a generic score. For a perfect score, please provide a Job Description.")
        if word_count < 200:
            suggestions.append("Your resume is too short; please add more details.")
        if len(found_skills) < 3:
            suggestions.append("Technical keywords are quite low; please update your skills section.")

    # Final result to be shown on the frontend
    return {
        "ats_score": min(score, 100),  # Score should not exceed 100
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }