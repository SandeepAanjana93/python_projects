# AI Resume Analyzer Pro & ATS Checker

A modern, high-performance web dashboard to evaluate your PDF resume compatibility. It matches your technical skills against industry standards or a specific Job Description to generate a detailed compliance report.


## 🌟 Features

- **Futuristic Dark Interface**: Built using sleek glassmorphism panels, glowing gradients, and clean responsive layouts.
- **Dynamic Score Gauge**: Interactive SVG-based progress circle that counts up and updates its colors dynamically (Red for low compatibility, Yellow for average, Teal for high matches).
- **Interactive Drag & Drop**: Easy resume uploading via simple file drags or standard file browsing.
- **Job Matching (Target Check)**: Compare your resume directly with specific job descriptions to extract missing skills.
- **Futuristic Scanning Animation**: Emulates deep document parsing with an animated laser scanning effect.
- **Skill Badging**: Organized badge cards highlighting both matched and missing keywords.

---

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python), `pdfplumber` (for PDF text extraction)
- **Frontend**: Tailwind CSS, CSS Custom Properties, Vanilla JavaScript (animations and events)

---

## 📁 Project Structure

```
resume_analyse_t10/
│
├── main.py                 # FastAPI routing (Home page and /analyze API endpoint)
├── analyzer.py             # Match metrics, score calculation, and suggestions parser
│
├── templates/
│   └── index.html          # Main HTML structure using Tailwind CSS and inline SVGs
│
├── static/
│   ├── style.css           # Custom glassmorphism styles and laser scanning keyframes
│   └── script.js           # Drag-and-drop handles, count-up animations, and API fetchers

```

---

## 🚀 How to Run Locally

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
Install the required packages using pip:
```bash
pip install fastapi uvicorn pdfplumber jinja2 fpdf2
```

### 3. Run the Server
Launch the local development server:
```bash
uvicorn main:app --reload
```
By default, the application will start on port `8000`. If port 8000 is in use, start on a different port:
```bash
uvicorn main:app --reload --port 8080
```

### 4. Open the Web Application
Open your web browser and navigate to (adjust port if needed):
**[http://127.0.0.1:8000](http://127.0.0.1:8000)** or **[http://127.0.0.1:8080](http://127.0.0.1:8080)**

---


![AI Resume Analyzer Pro Dashboard](output/job_finder.png)
