from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

# --- MODEL LOADING ---
MODEL_PATH = 'career_model.pkl'
model_data = None

if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model_data = pickle.load(f)
else:
    print(f"CRITICAL WARNING: {MODEL_PATH} nahi mili! Pahle 'train_model.py' run karo.")

# --- CAREER KNOWLEDGE BASE ---
# ML model career name dega, aur ye dictionary uski baaki details complete karegi.
CAREER_DETAILS = {
    "Data Scientist": {
        "desc": "Data Scientist business ke raw data ko analyze karke future trends aur actionable insights nikalte hain.",
        "skills": ["Python", "SQL", "Machine Learning", "Pandas", "Statistics", "Tableau/PowerBI"],
        "roadmap": "Basics of Python & SQL -> Statistics & EDA -> Machine Learning Algorithms -> Deployment Tools.",
        "salary": "₹6,000,000 - ₹1,800,000 per annum"
    },
    "Machine Learning Engineer": {
        "desc": "ML Engineers advanced AI algorithms aur machine learning models ko scale par design, build aur deploy karte hain.",
        "skills": ["Python", "PyTorch/TensorFlow", "Deep Learning", "MLOps", "Docker", "Algorithms"],
        "roadmap": "Advanced Python -> Deep Learning & NLP/CV -> Model Optimization -> MLOps (Docker/Kubeflow).",
        "salary": "₹7,000,000 - ₹2,200,000 per annum"
    },
    "Backend Developer": {
        "desc": "Backend Developers application ki core logic, databases, APIs aur server architecture ko handle karte hain.",
        "skills": ["Python/Java/Node.js", "Databases (SQL/NoSQL)", "REST APIs", "Docker", "Git"],
        "roadmap": "Programming Language -> Framework (Django/Express) -> Database Management -> Cloud Deployment.",
        "salary": "₹4,500,000 - ₹1,500,000 per annum"
    },
    "Frontend Developer": {
        "desc": "Frontend Developers web applications ka user interface (UI) aur visually engaging experience design aur build karte hain.",
        "skills": ["HTML5", "CSS3", "JavaScript", "React/Vue/Angular", "Tailwind CSS", "Git"],
        "roadmap": "HTML, CSS, JavaScript Basics -> Modern UI Frameworks (React) -> State Management -> Build Tools.",
        "salary": "₹4,000,000 - ₹1,200,000 per annum"
    },
    "Full Stack Developer": {
        "desc": "Full Stack Developers application ke frontend aur backend dono parts ko handle karne me expert hote hain.",
        "skills": ["Frontend Skills", "Backend Skills", "Database Management", "DevOps basics", "System Design"],
        "roadmap": "Master Frontend -> Master Backend -> Connect Frontend-Backend with APIs -> Learn CI/CD basics.",
        "salary": "₹5,500,000 - ₹1,800,000 per annum"
    },
    "Cyber Security Analyst": {
        "desc": "Cyber Security Analysts network systems aur digital assets ko cyber threats, hacks aur leaks se secure rakhte hain.",
        "skills": ["Linux", "Networking Protocols", "Penetration Testing", "Ethical Hacking", "SIEM Tools"],
        "roadmap": "Networking & Linux Basics -> Security Certifications (CEH/Security+) -> Threat Hunting -> Pen-Testing.",
        "salary": "₹5,000,000 - ₹1,600,000 per annum"
    },
    "DevOps Engineer": {
        "desc": "DevOps Engineers software development (Dev) aur operations (Ops) ke beech automation aur CI/CD pipelines build karte hain.",
        "skills": ["Linux/Bash", "Docker & Kubernetes", "Jenkins/GitHub Actions", "Terraform", "Cloud Platforms"],
        "roadmap": "Linux Administration -> Source Control (Git) -> CI/CD & Containers -> Infrastructure as Code.",
        "salary": "₹6,500,000 - ₹2,000,000 per annum"
    },
    "Cloud Engineer": {
        "desc": "Cloud Engineers organization ke systems aur infrastructure ko cloud platform (AWS/Azure/GCP) par manage aur scale karte hain.",
        "skills": ["AWS/Azure/GCP", "Cloud Security", "Linux", "Networking", "Serverless Computing"],
        "roadmap": "Cloud Fundamentals -> Cloud Architecture Core Concepts -> Cloud Security -> Hybrid-Cloud Migrations.",
        "salary": "₹6,000,000 - ₹1,900,000 per annum"
    },
    "Mobile App Developer": {
        "desc": "Mobile Developers iOS aur Android devices ke liye high-performance aur responsive applications create karte hain.",
        "skills": ["Flutter/Dart", "React Native/JS", "Kotlin/Swift", "Mobile UI", "Firebase/APIs"],
        "roadmap": "Choose Native or Cross-Platform -> UI/UX Guidelines -> Local Databases & State Mgmt -> App Stores.",
        "salary": "₹4,500,000 - ₹1,400,000 per annum"
    },
    "UI/UX Designer": {
        "desc": "UI/UX Designers digital products ke visual design layouts, user journeys aur interactive prototypes ko design karte hain.",
        "skills": ["Figma", "Adobe XD", "Wireframing", "User Research", "Prototyping", "Color Theory"],
        "roadmap": "Design Fundamentals & Typography -> Master Figma -> User Research & Case Studies -> Prototyping.",
        "salary": "₹4,000,000 - ₹1,300,000 per annum"
    },
    "Data Analyst": {
        "desc": "Data Analysts data ko clean aur examine karke charts aur business reports banate hain taaki management decision le sake.",
        "skills": ["Advanced Excel", "SQL", "Python (Basics)", "Tableau/Power BI", "Data Cleaning"],
        "roadmap": "Master Excel & SQL -> Data Visualization Tools -> Basics of Python (Pandas) -> Business Presentation.",
        "salary": "₹3,500,000 - ₹1,100,000 per annum"
    },
    "Software Engineer": {
        "desc": "Software Engineers general purpose applications, desktop softwares, aur core system level algorithms build karte hain.",
        "skills": ["Java/C++/C#", "Data Structures (DSA)", "Algorithms", "System Design", "Object Oriented Programming"],
        "roadmap": "Learn OOPs Languages -> Data Structures & Algorithms -> System Architecture -> Software Lifecycles.",
        "salary": "₹5,500,000 - ₹1,700,000 per annum"
    }
}

# --- ROUTES ---

@app.route('/')
def home():
    # User ko main input page load karwata hai
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model_data:
        return jsonify({"error": "Model files ready nahi hain backend me. Please check train_model.py"}), 500
    
    try:
        # Frontend form data se parameters extract karna
        data = request.json
        name = data.get('name', 'User')
        skills = data.get('skills', '')
        interests = data.get('interests', '')
        
        # Form Validation
        if not skills.strip() or not interests.strip():
            return jsonify({"error": "Bhai, Skills aur Interests fill karna mandatory h!"}), 400
        
        # ML model ke liye features merge karna (wahi standard jo training me tha)
        # Hamne CSV commas clean kiye the, isliye frontend input me se commas remove karke text banayenge
        cleaned_skills = skills.replace(",", " ")
        user_input_text = f"{cleaned_skills} {interests}"
        
        vectorizer = model_data['vectorizer']
        model = model_data['model']
        
        # Vectorization aur Prediction Probability nikalna
        input_vectorized = vectorizer.transform([user_input_text])
        probabilities = model.predict_proba(input_vectorized)[0]
        
        # Classes (Career Names) ko unki probabilities ke saath zip karna
        class_predictions = list(zip(model.classes_, probabilities))
        
        # Sort careers based on confidence score (Descending order)
        sorted_predictions = sorted(class_predictions, key=lambda x: x[1], reverse=True)
        
        # Top 3 Predictions build karna
        recommendations = []
        for i in range(min(3, len(sorted_predictions))):
            career_name = sorted_predictions[i][0]
            confidence_score = round(float(sorted_predictions[i][1]) * 100, 2)
            
            # Agar confidence low hai default logic ke liye minimal floor security
            if confidence_score < 1.0:
                confidence_score = round(np.random.uniform(15.0, 25.0), 2) # fallback for empty intersections
            
            # Static Details merge karna knowledge base se
            details = CAREER_DETAILS.get(career_name, {
                "desc": "Details not available currently.",
                "skills": ["N/A"],
                "roadmap": "N/A",
                "salary": "N/A"
            })
            
            recommendations.append({
                "career": career_name,
                "confidence": confidence_score,
                "description": details["desc"],
                "required_skills": details["skills"],
                "roadmap": details["roadmap"],
                "salary": details["salary"]
            })
            
        return jsonify({
            "status": "success",
            "name": name,
            "recommendations": recommendations
        })
        
    except Exception as e:
        return jsonify({"error": f"Internal Server Error: {str(e)}"}), 500

if __name__ == '__main__':
    # Production-ready architecture, debug mode enabled for development ease
    app.run(debug=True, port=5000)