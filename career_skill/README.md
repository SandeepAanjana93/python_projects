# AI Career Recommendation System 🤖💼

This is a complete end-to-end Machine Learning web application that analyzes the user's **Skills** and **Interests** to suggest the top 3 career paths. The backend uses Python Flask and the Random Forest Classifier algorithm for ML predictions. The application's frontend is now designed exactly like a premium, professional SaaS product.

---

## 🛠️ Tech Stack Used

- **Frontend:** HTML5, CSS3 (Premium SaaS UI Design System, CSS Variables, Plus Jakarta Sans font), Vanilla JavaScript
- **Backend:** Python Flask (Production-ready API architecture)
- **Machine Learning:** Scikit-learn, TF-IDF Vectorizer, Random Forest Classifier
- **Libraries:** Pandas, Numpy, html2pdf (for PDF Reporting)

---

## 🎨 Design System Highlights
- **Typography**: "Plus Jakarta Sans" for crisp, highly readable text.
- **Theme**: Premium light and dark modes controlled via CSS variables (Slate and Indigo color palettes).
- **Layout**: Clean dashboard-style interface instead of generic floating cards.
- **Micro-Interactions**: Smooth hover effects, subtle focus rings, and animated progress bars.

---

## 📂 Folder Structure

```text
career-recommendation-system/
│
├── app.py                     # Main Flask Server Backend
├── train_model.py             # Machine Learning Training Script
├── dataset.csv                # Cleaned Expanded ML Dataset
├── career_model.pkl           # Saved Model & Vectorizer Dictionary
│
├── templates/
│   └── index.html             # Clean Semantic HTML Layout
│
├── static/
│   ├── style.css              # Professional UI Design System (CSS Variables)
│   └── script.js              # Fetch Calls, DOM Controller, PDF Engines
│
└── requirements.txt           # Dependency Stack Libraries
```

---

## 🚀 How to Run

1. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Train the Model:**
   ```bash
   python train_model.py
   ```
3. **Start the Web App:**
   ```bash
   python app.py
   ```
4. Open your browser and go to `http://127.0.0.1:5000/`.

! [AI Resume Analyzer Pro Dashboard](output/career.png)